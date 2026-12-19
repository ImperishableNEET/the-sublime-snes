.setcpu "65816"
.smart
.i16
.a8
.segment "CODE"
; 16-bit state. World storage is shared by all three projections.
ch=$20
view=$22
player=$24
target=$26
dir=$28
mat=$2a
tick=$2c
pad=$2e
pressed=$30
last=$32
temp=$34
tile=$36
depth=$38
ptr=$3a
ix=$3c
row=$3e
savecell=$40
kind=$42
newval=$44
oldbyte=$46
work=$48
count=$4a
offset=$4c
time=$4e
paint=$50
col=$52
.macro write8 addr,v
 lda #v
 sta addr
.endmacro
.macro write16 addr,v
 lda #v
 sta addr
.endmacro
jmp entry
jmp initshow
jmp scoreirq
jmp manualtitle
entry:
 rep #$20
 stz $54
 sep #$20
load10:
 write8 $420c,0
 write8 $2100,$80
 write8 $2105,3
 write8 $212c,1
 write8 $2107,$40
 stz $210b
 stz $212e
 stz $2130
 stz $2133
 stz $210d
 stz $210d
 stz $210e
 stz $210e
 stz $2121
 rep #$20
 write16 $4300,$2200
 write16 $4302,$c000
 write16 $4304,$db
 write16 $4305,160
 sep #$20
 write8 $420b,1
 rep #$20
 stz $2116
 write16 $4300,$1801
 write16 $4302,$8000
 write16 $4304,$dc
 write16 $4305,$4000
 sep #$20
 write8 $420b,1
 rep #$20
 lda $1e00
 cmp #$cafe
 beq ready
 write16 $1e00,$cafe
 phb
 ldx #$8000
 ldy #0
 lda #16383
 mvn #$db,#$7f
 plb
ready:
 lda $54
 beq fresh10
 jmp main
fresh10:
 stz ch
 stz tick
 write16 last,$ffff
 jsr preset
main:
 lda ch
 bne notgen
 lda time
 cmp #24
 bcs notgen
 and #$fffe
 asl
 asl
 sta $56
notgen:
 lda ch
 cmp #9
 bne nofilm
 lda time
 cmp #180
 bcs nofilm
 lsr
 lsr
 lsr
 lsr
 asl
 tax
 lda f:$da0000+montage,x
 sta player
 lda f:$da0000+cuts,x
 sta view
nofilm:
 jsr aim
 jsr simulate
 ldx #$6fe
 lda #0
clear:
 sta $1000,x
 dex
 dex
 bpl clear
 lda view
 beq drawiso
 cmp #1
 beq drawfp
 jsr section
 bra hud
drawiso:
 jsr iso
 bra hud
drawfp:
 jsr walk
hud:
 lda showflag
 bne :+
 jsr captions
:
 jsr environment
 lda ch
 cmp #9
 bne nocr
 lda time
 cmp #180
 bcc nocr
 ldx #0
 ldy #0
creditsloop:
 lda f:$da0000+credits,x
 and #127
 ora #128
 sta $1200,y
 inx
 iny
 iny
 cpx #224
 bcc creditsloop
nocr:
 sep #$20
sync1:
 bit $4212
 bmi sync1
sync2:
 bit $4212
 bpl sync2
 write8 $2100,15
 rep #$20
 write16 $2116,$4000
 write16 $4300,$1801
 write16 $4302,$1000
 write16 $4304,$7e
 write16 $4305,$700
 sep #$20
 write8 $420b,1
 rep #$20
 inc tick
 inc time
 lda $4218
 sta pad
 eor last
 and pad
 sta pressed
 lda pad
 sta last
 lda showflag
 beq noauto
 lda scene
 cmp #55
 bcs launchlight
 sec
 sbc #45
 cmp ch
 beq keepstage
 sta ch
 jsr preset
keepstage:
 lda ch
 cmp #5
 bne showwalk
 lda time
 cmp #10
 bne proceed
 lda target
 jsr erase
 bra proceed
showwalk:
 cmp #7
 bne proceed
 lda time
 cmp #10
 bne walknext
 lda target
 jsr erase
walknext:
 lda time
 cmp #18
 bne proceed
 inc player
proceed:
 jmp main
launchlight:
 lda #$2030
 sta pad
noauto:
 lda pad
 and #$2030
 cmp #$2030
 bne ordinary
 jsr light
 lda showflag
 bne showreturn
 write16 $54,1
 write16 last,$ffff
 sep #$20
 jmp load10
showreturn:
 stz showflag
 sep #$20
 rtl
ordinary:
 rep #$20
 lda pressed
 bit #$2000
 beq stay
 sep #$20
 rtl
stay:
 rep #$20
 bit #$1000
 beq same
 inc ch
 lda ch
 cmp #10
 bcc next
 stz ch
next:
 jsr preset
 jmp main
same:
 bit #$40
 beq sameview
 inc view
 lda view
 cmp #3
 bcc sameview
 stz view
sameview:
 lda pressed
 bit #$4000
 beq nochange
 inc mat
 lda mat
 cmp #16
 bcc nochange
 write16 mat,1
nochange:
 lda pressed
 bit #$8000
 beq nodig
 lda target
 jsr get
 cmp #10
 bne dig
 jsr explode
dig:
 lda target
 jsr erase
nodig:
 lda pressed
 bit #$80
 beq noplace
 lda mat
 sta newval
 lda target
 jsr put
noplace:
 lda tick
 and #3
 bne singles
 lda pad
 ora pressed
 sta pressed
singles:
 lda pressed
 bit #$20
 beq noup
 lda player
 clc
 adc #1024
 and #$7fff
 sta player
noup:
 lda pressed
 bit #$10
 beq nodown
 lda player
 sec
 sbc #1024
 and #$7fff
 sta player
nodown:
 lda view
 cmp #1
 beq fps
 lda pressed
 bit #$100
 beq skipr
 inc player
skipr:
 bit #$200
 beq skipl
 dec player
skipl:
 bit #$800
 beq skipu
 lda player
 sec
 sbc #32
 sta player
skipu:
 lda pressed
 bit #$400
 beq finish
 lda player
 clc
 adc #32
 sta player
finish:
 lda player
 and #$7fff
 sta player
 jmp main
fps:
 lda pressed
 bit #$100
 beq notright
 inc dir
 inc dir
notright:
 bit #$200
 beq notleft
 dec dir
 dec dir
notleft:
 lda dir
 and #6
 sta dir
 jsr aim
 lda pressed
 bit #$800
 beq backward
 lda target
 bra try
backward:
 bit #$400
 beq finish
 ldx dir
 lda player
 sec
 sbc f:$da0000+steps,x
try:
 sta temp
 jsr get
 bne finish
 lda temp
 sta player
 bra finish
aim:
 ldx dir
 lda player
 clc
 adc f:$da0000+steps,x
 and #$7fff
 sta target
 rts
steps: .word 1,32,$ffff,$ffe0
preset:
 stz time
 stz dir
 lda ch
 asl
 tax
 lda f:$da0000+locations,x
 sta player
 lda f:$da0000+initial,x
 sta view
 lda f:$da0000+materials,x
 sta mat
 rts
locations:
 .word 15+15*32+11*1024,22+5*32+16*1024,4+6*32+7*1024,12+12*32+7*1024,23+24*32+17*1024
 .word 6+24*32+12*1024,15+15*32+26*1024,15+12*32+7*1024,14+16*32+12*1024,22+7*32+18*1024
initial: .word 0,2,2,2,0,0,0,1,2,0
materials: .word 1,15,11,2,15,4,8,1,3,11
get:
 and #$7fff
 lsr
 tax
 lda f:$7f0000,x
 bcc low
 lsr
 lsr
 lsr
 lsr
low:
 and #15
 rts
erase:
 stz newval
put:
 and #$7fff
 lsr
 tax
 lda f:$7f0000,x
 bcs high
 and #$fff0
 ora newval
 bra store
high:
 and #$ff0f
 sta oldbyte
 lda newval
 asl
 asl
 asl
 asl
 ora oldbyte
store:
 sta f:$7f0000,x
 rts
explode:
 ldy #0
blast:
 tyx
 lda f:$da0000+blastoffset,x
 clc
 adc target
 jsr erase
 iny
 iny
 cpy #54
 bne blast
 rts
blastoffset:
.repeat 3,Z
 .repeat 3,J
  .repeat 3,I
   .word ((Z-1)*1024+(J-1)*32+I-1) & $ffff
  .endrepeat
 .endrepeat
.endrepeat
iso:
 stz $58
 lda ch
 beq rotateiso
 cmp #1
 bne fixediso
rotateiso:
 lda time
 lsr
 lsr
 lsr
 lsr
 lsr
 and #3
 xba
 asl
 asl
 sta $58
fixediso:
 stz ix
isocol:
 ldx ix
 lda ch
 bne fullsize
 lda time
 cmp #24
 bcs fullsize
 lda ix
 sec
 sbc #436
 bpl radius
 eor #$ffff
 inc
radius:
 lsr
 lsr
 cmp $56
 beq fullsize
 bcc fullsize
 jmp isonext
fullsize:
 txa
 clc
 adc $58
 tax
 lda f:$ded000,x
 clc
 adc target
 sta ptr
 lda f:$ded002,x
 sta row
 lda #9
 sta depth
scan:
 lda ptr
 jsr get
 bne surface
scanlower:
 lda ptr
 sec
 sbc #1024
 sta ptr
 lda row
 clc
 adc #64
 sta row
 dec depth
 bpl scan
 jmp isonext
surface:
 sta tile
 cmp #15
 bne glitter
 lda ch
 cmp #4
 bne glitter
 lda time
 cmp #48
 bcs built
 lsr
 lsr
 lsr
 sta work
 lda #6
 sec
 sbc work
 sec
 sbc #1
 bmi built
 cmp depth
 bcc built
 lda #0
 jmp scanlower
built:
 lda row
 eor tick
 and #8
 beq glitter
 write16 tile,13
glitter:
 lda tile
 cmp #11
 bne displayed
 lda tick
 and #8
 beq displayed
 write16 tile,13
displayed:
 lda tile
 ldy row
 sta $1000,y
 clc
 adc #32
 sta $1040,y
 sta $1080,y
isonext:
 lda ix
 clc
 adc #4
 sta ix
 cmp #876
 bcs isodone
 jmp isocol
isodone:
 lda target
 jsr get
 ora #112
 sta $12e0
 rts
section:
 lda target
 clc
 adc #10240-16
 sta ptr
 write16 row,192
 write16 count,20
srow:
 stz col
scell:
 lda ptr
 clc
 adc col
 jsr get
 beq sempty
 ora #16
sempty:
 ldy row
 sta $1000,y
 inc row
 inc row
 inc col
 lda col
 cmp #32
 bcc scell
 lda ptr
 sec
 sbc #1024
 sta ptr
 dec count
 bne srow
 lda target
 jsr get
 ora #112
 sta $1360
 rts
walk:
 lda dir
 xba
 asl
 sta ix
 stz col
ray:
 stz depth
probe:
 lda ix
 clc
 adc depth
 tax
 lda f:$dd8800,x
 clc
 adc player
 jsr get
 bne hit
 inc depth
 inc depth
 lda depth
 cmp #32
 bcc probe
 bra nextray
hit:
 sta tile
 ldx depth
 lda f:$dd9800,x
 sta count
 asl
 asl
 asl
 asl
 asl
 asl
 sta row
 lda #832
 sec
 sbc row
 clc
 adc col
 tay
 lda depth
 cmp #4
 bcc near
 cmp #10
 bcc mid
 lda #32
 bra shade
mid:
 lda #48
 bra shade
near:
 lda #64
shade:
 ora tile
 sta tile
 lda count
 asl
 sta count
wall:
 lda tile
 sta $1000,y
 tya
 clc
 adc #64
 tay
 dec count
 bne wall
nextray:
 lda ix
 clc
 adc #32
 sta ix
 inc col
 inc col
 lda col
 cmp #64
 bcs endwalk
 jmp ray
endwalk:
 write16 $1360,128
 rts
; Bounded local rule sweep near the editing cursor
simulate:
 lda ch
 cmp #5
 bne otheractive
 lda #7+24*32+12*1024
 jsr get
 cmp #1
 bne active
 rts
otheractive:
 lda ch
 cmp #8
 beq active
 rts
active:
 lda tick
 and #1
 beq simgo
 rts
simgo:
 lda target
 sec
 sbc #2048+3*32+4
 sta savecell
 write16 count,4
simlayer:
 write16 row,6
simrow:
 write16 col,8
simcell:
 lda savecell
 jsr get
 sta kind
 cmp #3
 beq fall
 cmp #4
 beq fall
 cmp #5
 beq fall
 cmp #8
 beq smoke
 cmp #9
 beq burn
 cmp #12
 beq grow
 jmp simnext
grow:
 lda savecell
 clc
 adc #1024
 sta ptr
 jsr get
 bne simnext
 write16 newval,11
 lda ptr
 jsr put
 bra simnext
smoke:
 lda tick
 and #14
 bne riser
 lda savecell
 jsr erase
 jmp simnext
riser:
 lda savecell
 clc
 adc #1024
 bra moveif
burn:
 jsr ignite
 bra simnext
fall:
 lda savecell
 sec
 sbc #1024
 sta ptr
 jsr get
 beq move
 lda kind
 cmp #3
 beq simnext
 cmp #5
 bne spread
 jsr ignite
spread:
 lda ch
 cmp #5
 bne normalspread
 lda savecell
 and #31
 cmp #11
 bcs normalspread
 lda savecell
 inc
 bra moveif
normalspread:
 lda tick
 lsr
 and #3
 asl
 tax
 lda f:$da0000+steps,x
 clc
 adc savecell
moveif:
 sta ptr
 jsr get
 bne simnext
move:
 lda kind
 sta newval
 lda ptr
 jsr put
 lda savecell
 jsr erase
simnext:
 inc savecell
 dec col
 beq simendrow
 jmp simcell
simendrow:
 lda savecell
 clc
 adc #24
 sta savecell
 dec row
 beq simendlayer
 jmp simrow
simendlayer:
 lda savecell
 clc
 adc #832
 sta savecell
 dec count
 beq simdone
 jmp simlayer
simdone:
 rts
ignite:
 lda savecell
 inc
 sta ptr
 jsr get
 cmp #6
 beq fire
 cmp #7
 bne extinguish
 write16 newval,4
 bra apply
fire:
 write16 newval,9
apply:
 lda ptr
 jsr put
extinguish:
 lda kind
 cmp #9
 bne donefire
 write16 newval,8
 lda savecell
 jsr put
donefire:
 rts
captions:
 lda ch
 asl
 asl
 asl
 asl
 asl
 tax
 ldy #0
head:
 lda f:$da0000+titles,x
 and #127
 ora #128
 sta $1040,y
 inx
 iny
 iny
 cpy #64
 bne head
 lda view
 asl
 asl
 asl
 asl
 asl
 tax
 ldy #0
bottom:
 lda f:$da0000+lines,x
 and #127
 ora #128
 sta $1640,y
 inx
 iny
 iny
 cpy #64
 bne bottom
 lda mat
 sta $167a
 lda target
 jsr get
 sta $167e
 rts
.macro label32 str
 .byte str
 .res 32-.strlen(str),32
.endmacro
titles:
 label32 " M10  01  GENESIS"
 label32 " M10  02  ANATOMY"
 label32 " M10  03  GEODE"
 label32 " M10  04  STRATA"
 label32 " M10  05  THE LIVING CITY"
 label32 " M10  06  DELUGE"
 label32 " M10  07  ATMOSPHERE"
 label32 " M10  08  THE EXCAVATOR"
 label32 " M10  09  ALCHEMY"
 label32 " M10  10  THE UNIVERSE WITHIN"
lines:
 label32 " ISO    B DIG   A PUT   Y MAT"
 label32 " WALK   B DIG   A PUT   Y MAT"
 label32 " SLICE  B DIG   A PUT   Y MAT"



montage: .word 27119,18199,18199,16566,16566,7428,7430,16566,18199,27119,11759,11759
cuts: .word 0,0,1,2,0,2,1,2,0,0,0,2
credits:
 label32 "            MODE 10"
 label32 "         32,768 VOXELS"
 label32 "    65,536 MASTER COLOURS?"
 label32 "      JUST KIDDING. 32,768."
 label32 "    128 KB WRAM / 64 KB VRAM"
 label32 "     ZERO ENHANCEMENT CHIPS"
 label32 "          MATTER / 10"
.include "light.inc"

environment:
 lda ch
 cmp #4
 bne storm
 lda view
 bne noenv
 lda tick
 and #15
 asl
 tax
 lda #13
 sta $132c,x
 rts
storm:
 cmp #6
 bne noenv
 lda tick
 and #63
 cmp #4
 bcs noenv
 ldx #0
bolt:
 lda #13
 sta $10a0,x
 sta $10de,x
 sta $111c,x
 txa
 clc
 adc #192
 tax
 cpx #960
 bcc bolt
noenv:
 rts


.include "score.s"
