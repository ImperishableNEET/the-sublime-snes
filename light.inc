; Photonic chamber. DB=0. No enhancement processor.
stage=$60
phase=$62
lit=$64
frame=$66
pix=$68
pass=$6a
rng=$6c
rays=$6e
tests=$70
bounces=$72
cam=$74
xx=$76
yy=$78
dx=$7a
dy=$7c
dz=$7e
rad=$80
acc=$82
red=$84
green=$86
blue=$88
rx=$8a
ry=$8c
rz=$8e
vx=$90
vy=$92
vz=$94
loops=$96
value=$98
factor=$9a
beamdir=$9c
beamx=$9e
beamy=$a0
mirror=$a2
source=$a4
light:
 stz stage
 write16 last,$ffff
 write16 rng,$5e17
newlight:
 sep #$20
 stz $420c
 stz $2123
 stz $2125
 stz $212e
 stz $2130
 rep #$20
 stz phase
 stz frame
 stz cam
 stz mirror
 write16 $c8,60
 write16 $ca,20
 write16 $cc,15
 write16 $d0,10
 stz $ce
 write16 source,10
 lda stage
 sta lit
 jsr restart
 sep #$20
 write8 $2100,128
 rep #$20
 stz $2116
 write16 $4300,$1801
 write16 $4302,$8000
 write16 $4304,$93
 write16 $4305,$6000
 sep #$20
 write8 $420b,1
 rep #$20
 lda stage
 cmp #2
 bcs photo
 write16 $2116,$5000
 lda stage
 xba
 asl
 asl
 asl
 asl
 asl
 asl
 ora #$8000
 sta $4302
 write16 $4304,$94
 write16 $4305,$4000
 sep #$20
 write8 $420b,1
 rep #$20
photo:
 lda stage
 cmp #2
 bcs fields
 jsr normals
 bra title
fields:
 cmp #7
 bcs live
 cmp #4
 bne baked
 jsr optics
 bra title
baked:
 lda stage
 cmp #2
 bne :+
 jsr sunmap
 bra title
:
 jsr field
 jsr effects
 bra title
live:
 cmp #9
 bne render
 jsr cave
 bra title
render:
 jsr progressive
title:
 lda showflag
 bne :+
 jsr header
 jsr meters
:
 sep #$20
phwait:
 bit $4212
 bmi phwait
phblank:
 bit $4212
 bpl phblank
 lda stage
 cmp #2
 bne :+
 jsr circle
:
 write8 $2100,15
 stz $2121
 rep #$20
 write16 $4300,$2200
 lda stage
 cmp #2
 bcs simplepal
 cmp #0
 beq silver
 lda mirror
 and #3
 beq silver
 dec
 xba
 asl
 asl
 asl
 asl
 asl
 clc
 adc #$a000
 sta value
 lda phase
 and #30
 xba
 ora value
 sta $4302
 write16 $4304,$d4
 bra transfer
silver:
 lda stage
 asl
 asl
 asl
 asl
 asl
 sta value
 lda phase
 and #31
 ora value
 asl
 ora #$80
 xba
 sta $4302
 write16 $4304,$96
 bra transfer
simplepal:
 write16 $4302,$8000
 write16 $4304,$95
transfer:
 write16 $4305,512
 sep #$20
 write8 $420b,1
 rep #$20
 write16 $2116,$4000
 write16 $4300,$1801
 write16 $4302,$1000
 write16 $4304,$7e
 write16 $4305,$700
 sep #$20
 write8 $420b,1
 rep #$20
 inc frame
 lda $4218
 sta pad
 eor last
 and pad
 sta pressed
 lda pad
 sta last
 lda showflag
 beq usepad
 lda scene
 cmp #65
 bcc inshow
 sep #$20
 write8 $4200,1
 rep #$20
 lda serial
 sta $ba
 stz $bc
 jsr endingstart
 rts
inshow:
 sec
 sbc #55
 cmp stage
 beq samecut
 sta stage
 jmp newlight
samecut:
 lda frame
 cmp #10
 bcc unseen
 write16 lit,1
 lda stage
 cmp #4
 bne noflip
 lda frame
 lsr
 lsr
 lsr
 lsr
 lsr
 sta mirror
noflip:
 lda stage
 cmp #1
 bne :+
 lda frame
 lsr
 lsr
 lsr
 lsr
 lsr
 sta mirror
:
 lda stage
 cmp #2
 beq :+
 inc phase
:
 inc phase
 lda stage
 cmp #9
 bne unseen
 lda #7*1024+12*32+16
 jsr erase
unseen:
 jmp photo
usepad:
 lda pressed
 bit #$2000
 beq phstay
 sep #$20
 stz $420c
 stz $2123
 stz $2125
 stz $212e
 stz $2130
 rep #$20
 rts
phstay:
 bit #$1000
 beq pcontrols
 inc stage
 lda stage
 cmp #10
 bcc enterstage
 jsr endingstart
 rts
enterstage:
 jmp newlight
pcontrols:
 lda stage
 cmp #7
 bcc artctrl
 cmp #9
 beq cavectrl
 lda pressed
 bit #$200
 beq notminus
 dec cam
notminus:
 bit #$100
 beq notplus
 inc cam
notplus:
 bit #$380
 beq runmore
 jsr restart
runmore:
 jmp photo
cavectrl:
 lda pressed
 bit #$8080
 beq runmore
 lda #7*1024+12*32+16
 jsr erase
 stz frame
 jmp photo
artctrl:
 lda stage
 cmp #4
 bne otheroptics
 lda pressed
 bit #$200
 beq gopr
 dec $d0
gopr:
 bit #$100
 beq stoppr
 inc $d0
stoppr:
 lda $d0
 cmp #3
 bcs prmin
 write16 $d0,3
prmin:
 cmp #14
 bcc otheroptics
 write16 $d0,13
otheroptics:
 lda stage
 cmp #6
 bne notroom
 lda pressed
 and #$f0
 lsr
 lsr
 lsr
 lsr
 sta value
 lda pressed
 and #$c000
 xba
 lsr
 lsr
 ora value
 eor $c8
 sta $c8
 jmp nlower
notroom:
 lda pressed
 bit #$20
 beq norleft
 dec $cc
norleft:
 bit #$10
 beq norright
 inc $cc
norright:
 lda $cc
 and #31
 sta $cc
 lda pressed
 bit #$4000
 beq noprism
 inc $ca
 lda $ca
 cmp #28
 bcc noprism
 write16 $ca,14
noprism:
 lda pressed
 bit #$80
 beq passive
 write16 lit,1
 inc mirror
passive:
 lda pressed
 bit #$800
 beq nraise
 dec source
nraise:
 bit #$400
 beq nlower
 inc source
 jmp nlower
localrun:
 jmp photo
nlower:
 lda source
 and #15
 sta source
 lda frame
 and #3
 bne localrun
 lda pad
 bit #$200
 beq turnright
 dec phase
 jmp photo
turnright:
 bit #$100
 bne rotate
 lda stage
 beq localrun
rotate:
 inc phase
 jmp photo
restart:
 stz pix
 stz pass
 stz rays
 stz tests
 stz bounces
 ldx #$6fe
 lda #0
phclear:
 sta $1000,x
 dex
 dex
 bpl phclear
 ldx #3838
acczero:
 sta f:$7e4000,x
 dex
 dex
 bpl acczero
 rts
normals:
 lda lit
 beq black
 ldy #0
 lda #640
nrow:
 ldx #16
ncol:
 sta $1190,y
 inc
 iny
 iny
 dex
 bne ncol
 pha
 tya
 clc
 adc #32
 tay
 pla
 cmp #896
 bcc nrow
black:
 rts
field:
 lda stage
 cmp #5
 bcc early
 sec
 sbc #5
 bra offsetfield
early:
 sec
 sbc #2
offsetfield:
 asl
 asl
 asl
 asl
 sta ptr
 lda phase
 and #15
 ora ptr
 xba
 sta ptr
 lsr
 clc
 adc ptr
 adc ptr
 tax
 ldy #0
 lda stage
 cmp #5
 bcs late
fielda:
 lda f:$de8000,x
 and #255
 sta $1100,y
 inx
 iny
 iny
 cpy #1280
 bcc fielda
 rts
late:
 lda f:$df8000,x
 and #255
 sta $1100,y
 inx
 iny
 iny
 cpy #1280
 bcc late
 rts
; Grid-based optics. Three wavelength paths and a reversible diagonal mirror.
optics:
 stz $10be
 ldx #1278
 lda #0
oclear:
 sta $1100,x
 dex
 dex
 bpl oclear
 ; Receiver and markers for the two adjustable optical elements.
 lda $ca
 asl
 tax
 lda #251
 sta $10c0,x
 lda $d0
 asl
 tax
 lda #31
 sta $10c0,x
 write16 value,224
 write16 factor,$ffff
 jsr tracebeam
 write16 value,28
 stz factor
 jsr tracebeam
 write16 value,3
 write16 factor,1
 jsr tracebeam
 lda $13fc
 cmp #255
 bne nosensor
 ldx #62
lightbar:
 lda #63
 sta $1600,x
 dex
 dex
 bpl lightbar
 rts
nosensor:
 lda #0
 ldx #62
clearbar:
 sta $1600,x
 dex
 dex
 bpl clearbar
 write16 $13fe,146
 rts
tracebeam:
 lda source
 inc
 asl
 sta beamy
 stz beamx
 stz beamdir
beam:
 lda beamy
 lsr
 asl
 asl
 asl
 asl
 asl
 clc
 adc beamx
 asl
 tax
 lda value
 ora $1100,x
 sta $1100,x
 lda beamx
 cmp $d0
 bne checkmirror
 lda #255
 sta $1100,x
 lda factor
 sta beamdir
checkmirror:
 lda beamx
 cmp $ca
 bne straight
 lda mirror
 and #1
 beq straight
 jsr bounce
 lda #255
 sta $1100,x
straight:
 inc beamx
 lda beamx
 cmp #32
 bcs beamdone
 lda beamy
 clc
 adc beamdir
 bmi boundary
 cmp #40
 bcc inside
boundary:
 jsr bounce
 lda beamy
 clc
 adc beamdir
inside:
 sta beamy
 jmp beam
beamdone:
 rts
bounce:
 lda #0
 sec
 sbc beamdir
 sta beamdir
 rts


; Orthographic primary rays. Sphere z is the positive root of r^2 - x^2 - y^2.
; All depths and dot products are generated here on the 5A22.
square:
 clc
 adc #64
 and #127
 asl
 tax
 lda f:$958200,x
 rts
rand:
 lda rng
 lsr
 bcc noxor
 eor #$b400
noxor:
 sta rng
 rts
progressive:
 lda pass
 cmp #32
 bcc computing
 rts
computing:
 write16 loops,32
onepixel:
 inc rays
 lda pix
 and #31
 sec
 sbc #16
 clc
 adc cam
 sta xx
 lda pix
 lsr
 lsr
 lsr
 lsr
 lsr
 sec
 sbc #10
 sta yy
 lda stage
 cmp #7
 bne scatter
 jsr raytrace
 bra result
scatter:
 jsr pathtrace
 jsr accumulate
result:
 lda pix
 asl
 tax
 lda value
 sta $1100,x
 inc pix
 dec loops
 bne onepixel
 lda pix
 cmp #640
 bcc donepixels
 stz pix
 inc pass
 lda stage
 cmp #7
 bne donepixels
 write16 pass,32
donepixels:
 rts
raytrace:
 lda xx
 clc
 adc #5
 sta dx
 lda yy
 sta dy
 write16 rad,36
 jsr sphere
 bcc :+
 jmp reflection
:
 lda xx
 sec
 sbc #7
 sta dx
 lda yy
 dec
 dec
 sta dy
 write16 rad,16
 jsr sphere
 bcc :+
 jmp reflection
:
 lda yy
 cmp #5
 bmi sky
 lda xx
 sta rx
 lda yy
 sec
 sbc #5
 asl
 asl
 sta rz
 ; Shadow rays against first sphere for diagonal lighting.
 inc tests
 jsr square
 asl
 sta acc
 lda xx
 dec
 jsr square
 clc
 adc acc
 cmp #72
 bcc shadefloor
 jsr checker
 rts
shadefloor:
 write16 value,36
 rts
sky:
 lda yy
 clc
 adc #10
 lsr
 asl
 asl
 ora #3
 sta value
 rts
sphere:
 inc tests
 lda dx
 jsr square
 sta acc
 lda dy
 jsr square
 clc
 adc acc
 sta acc
 lda rad
 sec
 sbc acc
 bcc miss
 asl
 tax
 lda f:$958300,x
 sta dz
 sec
miss:
 rts
reflection:
 inc rays
 inc bounces
 ; R = (2*x*z, 2*y*z, r^2-2*z^2) in sphere-radius-squared units.
 lda dx
 jsr twiceproduct
 sta vx
 lda dy
 jsr twiceproduct
 sta vy
 lda dz
 jsr square
 asl
 sta acc
 lda rad
 sec
 sbc acc
 sta vz
 lda vy
 beq refsky
 bmi refsky
 lda xx
 asl
 asl
 asl
 asl
 asl
 sta rx
 lda yy
 asl
 asl
 asl
 asl
 asl
 sta ry
 stz rz
 ldy #48
floortest:
 lda rx
 clc
 adc vx
 sta rx
 lda rz
 clc
 adc vz
 sta rz
 lda ry
 clc
 adc vy
 sta ry
 cmp #192
 bpl hitfloor
 dey
 bne floortest
refsky:
 lda dx
 clc
 adc #3
 jsr square
 sta acc
 lda dy
 clc
 adc #3
 jsr square
 clc
 adc acc
 cmp #4
 bcc glint
 lda vy
 eor #$ffff
 inc
 lsr
 lsr
 lsr
 and #3
 asl
 asl
 ora #$53
 sta value
 rts
glint:
 write16 value,255
 rts
hitfloor:
 lda rx
 lsr
 lsr
 lsr
 lsr
 lsr
 sta rx
 lda rz
 lsr
 lsr
 lsr
 lsr
 lsr
 sta rz
checker:
 lda rx
 eor rz
 and #4
 beq darkcheck
 write16 value,215
 rts
darkcheck:
 write16 value,41
 rts
twiceproduct:
 ldy dz
 beq nothing
 sta acc
 lda #0
multiple:
 clc
 adc acc
 dey
 bne multiple
 asl
 rts
nothing:
 lda #0
 rts
; One stochastic diffuse bounce in a small room. Sample an outgoing
; direction from a back-wall hit. Trace to an emitter, side wall or sphere.
pathtrace:
 stz red
 stz green
 stz blue
 lda xx
 sta rx
 lda yy
 sta ry
 stz rz
 jsr rand
 and #7
 sec
 sbc #3
 sta vx
 jsr rand
 and #7
 sec
 sbc #5
 sta vy
 inc rays
 inc bounces
pathstep:
 inc rz
 lda rx
 clc
 adc vx
 sta rx
 lda ry
 clc
 adc vy
 sta ry
 cmp #$fff6
 bmi ceiling
 cmp #10
 bpl floorhit
 lda rx
 cmp #$fff0
 bmi redwall
 cmp #16
 bpl greenwall
 inc tests
 jsr square
 sta acc
 lda ry
 sec
 sbc #3
 jsr square
 clc
 adc acc
 sta acc
 lda rz
 sec
 sbc #5
 jsr square
 clc
 adc acc
 cmp #22
 bcc occluded
 lda rz
 cmp #13
 bcc pathstep
floorhit:
 write16 red,1
 write16 green,1
 rts
redwall:
 write16 red,5
 rts
greenwall:
 write16 green,5
 rts
ceiling:
 lda rx
 clc
 adc #9
 cmp #19
 bcs floorhit
 write16 red,7
 write16 green,7
 write16 blue,3
occluded:
 rts
accumulate:
 lda pix
 asl
 tax
 lda pass
 xba
 asl
 sta acc
 .repeat 3,I
 lda f:$7e4000+1280*I,x
 clc
 adc red+2*I
 sta f:$7e4000+1280*I,x
 asl
 clc
 adc acc
 phx
 tax
 lda f:$958500,x
 plx
 sta red+2*I
 .endrepeat
 lda red
 asl
 asl
 asl
 ora green
 asl
 asl
 ora blue
 sta value
 rts
cave:
 lda #7*1024+12*32+16
 jsr get
 sta lit
 lda lit
 beq triggered
 lda #0
 bra chamberindex
triggered:
 lda frame
 lsr
 lsr
 lsr
 and #7
 inc
chamberindex:
 xba
 sta ptr
 lsr
 clc
 adc ptr
 adc ptr
 tax
 ldy #0
cavecopy:
 lda f:$dee200,x
 and #255
 sta $1100,y
 inx
 iny
 iny
 cpy #1280
 bcc cavecopy
 lda showflag
 bne noend
 lda lit
 bne noend
 lda frame
 cmp #120
 bcc noend
 ldx #0
 ldy #0
ending:
 lda f:$da0000+epilogue,x
 and #127
 ora #256
 sta $1200,y
 inx
 iny
 iny
 cpx #256
 bcc ending
noend:
 rts
header:
 lda stage
 asl
 asl
 asl
 asl
 asl
 tax
 ldy #0
letters:
 lda f:$da0000+chapters,x
 and #127
 ora #256
 sta $1040,y
 inx
 iny
 iny
 cpy #64
 bcc letters
 lda stage
 cmp #7
 bcs :+
 jmp hint
:
 cmp #9
 bne :+
 jmp hint
:
 ldx #0
 ldy #0
metric:
 lda f:$da0000+stats,x
 and #127
 ora #256
 sta $1640,y
 inx
 iny
 iny
 cpy #64
 bcc metric
 ldy #6
 lda rays
 jsr hex
 ldy #22
 lda tests
 jsr hex
 ldy #38
 lda bounces
 jsr hex
 ldy #54
 lda pass
 cmp #32
 bne showpass
 lda stage
 cmp #7
 bne allpasses
 lda #1
 bra showpass
allpasses:
 lda #32
showpass:
 jsr hex
 ldy #6
 lda pix
 bne progresscount
 lda pass
 beq progresscount
 lda #640
progresscount:
 jsr hextop
 ldy #40
 lda frame
 jsr hextop
 write16 $1080,$150
 write16 $1082,$158
 write16 $10a0,$154
 write16 $10a2,$149
 write16 $10a4,$143
 write16 $10a6,$14b
 rts
hint:
 lda stage
 asl
 asl
 asl
 asl
 asl
 tax
 ldy #0
hintloop:
 lda f:$da0000+hints,x
 and #127
 ora #256
 sta $1640,y
 inx
 iny
 iny
 cpy #64
 bcs :+
 jmp hintloop
:
 rts
hex:
 sta acc
 ldx #4
hexloop:
 lda acc
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 cmp #10
 bcc digit
 adc #6
digit:
 clc
 adc #304
 sta $1640,y
 iny
 iny
 asl acc
 asl acc
 asl acc
 asl acc
 dex
 bne hexloop
 rts
chapters:
 label32 " M11   01   FIAT LUX"
 label32 " M11   02   THE HALL OF MIRRORS"
 label32 " M11   03   ECLIPSE"
 label32 " M11   04   CATHEDRAL OF GLASS"
 label32 " M11   05   PRISM"
 label32 " M11   06   ABYSS"
 label32 " M11   07   CORNELL BOX"
 label32 " M11   08   RAYSTORM"
 label32 " M11   09   CONVERGENCE"
 label32 " M11   10   LET THERE BE LIGHT"
hints:
 label32 " A LIGHT   LEFT RIGHT   START >"
 label32 " A METAL   LEFT RIGHT TURN"
 label32 " LEFT RIGHT    HDMA ECLIPSE"
 label32 " LEFT RIGHT    BAKED GLASS"
 label32 " D PAD PRISM   A FLIP  Y MOVE"
 label32 " L R / UP DOWN   A TORCH"
 label32 " R L X A Y B   SIX LIGHT LAYERS"
 label32 " "
 label32 " "
 label32 " B OPEN CAVE   START FINALE"
stats:
 label32 " R:0000  T:0000  B:0000  P:0000"
epilogue:
 label32 "          THE ELEVENTH"
 label32 " "
 label32 "     SPACE LEARNS PERSPECTIVE"
 label32 "     GEOMETRY BECOMES MATTER"
 label32 "     MATTER LETS THE LIGHT IN"
 label32 " "
 label32 "    128K WRAM    64K VRAM"
 label32 "     ZERO ENHANCEMENT CHIPS"


.include "ending.inc"
effects:
 lda stage
 cmp #6
 beq roomfx
 cmp #3
 bne :+
 jmp motes
:
 cmp #5
 bne :+
 jmp torch
:
 rts
roomfx:
 lda $c8
 bit #1
 beq end0
 ldx #1278
layer0:
 lda $1100,x
 clc
 adc f:$dfd000,x
 and #255
 sta $1100,x
 dex
 dex
 bpl layer0
end0:
 lda $c8
 bit #2
 beq end1
 ldx #1278
layer1:
 lda $1100,x
 clc
 adc f:$dfd500,x
 and #255
 sta $1100,x
 dex
 dex
 bpl layer1
end1:
 lda $c8
 bit #4
 beq end2
 ldx #1278
layer2:
 lda $1100,x
 clc
 adc f:$dfda00,x
 and #255
 sta $1100,x
 dex
 dex
 bpl layer2
end2:
 lda $c8
 bit #8
 beq end3
 ldx #1278
layer3:
 lda $1100,x
 clc
 adc f:$dfdf00,x
 and #255
 sta $1100,x
 dex
 dex
 bpl layer3
end3:
 lda $c8
 bit #16
 beq end4
 ldx #1278
layer4:
 lda $1100,x
 clc
 adc f:$dfe400,x
 and #255
 sta $1100,x
 dex
 dex
 bpl layer4
end4:
 lda $c8
 bit #32
 beq end5
 ldx #1278
layer5:
 lda $1100,x
 clc
 adc f:$dfe900,x
 and #255
 sta $1100,x
 dex
 dex
 bpl layer5
end5:
 rts
motes:
 ldx #0
dust:
 txa
 asl
 asl
 asl
 clc
 adc frame
 and #255
 asl
 asl
 sta value
 txa
 asl
 clc
 adc value
 tay
 lda #255
 sta $1140,y
 inx
 inx
 cpx #32
 bcc dust
 rts
torch:
 lda mirror
 and #1
 bne darkwater
 stz row
torchrow:
 lda row
 sec
 sbc source
 sec
 sbc #2
 jsr square
 sta value
 stz col
torchcol:
 lda col
 sec
 sbc $cc
 jsr square
 clc
 adc value
 cmp #32
 bcs unlit
 pha
 lda row
 asl
 asl
 asl
 asl
 asl
 clc
 adc col
 asl
 tax
 pla
 cmp #10
 bcs soft
 lda #255
 bra lightpixel
soft:
 lda $1100,x
 ora #$b6
lightpixel:
 sta $1100,x
unlit:
 inc col
 lda col
 cmp #32
 bcc torchcol
 inc row
 lda row
 cmp #20
 bcc torchrow
darkwater:
 rts
meters:
 lda stage
 cmp #6
 bne notmeter
 ldx #0
 lda $c8
meter:
 lsr
 pha
 lda #$12d
 bcc :+
 lda #$12b
:
 sta $1602,x
 pla
 inx
 inx
 cpx #12
 bne meter
notmeter:
 rts


.a8
circle:
 stz $420c
 write8 $2123,3
 write8 $212e,1
 write8 $2125,128
 write8 $2130,128
 write8 $4364,$de
 rep #$20
 write16 $4360,$2604
 lda phase
 and #15
 xba
 sta work
 lsr
 clc
 adc work
 adc work
 ora #$8000
 sta $4362
 sep #$20
 write8 $420c,64
 rts
.a16
sunmap:
 ldx #0
sunpixel:
 cpx #128
 bcc blackband
 cpx #1152
 bcc insideband
blackband:
 lda #0
 bra colour
insideband:
 txa
 and #62
 lsr
 sec
 sbc #16
 phx
 jsr square
 sta value
 pla
 pha
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 sec
 sbc #10
 jsr square
 clc
 adc value
 plx
 cmp #42
 bcc inner
 lda #244
 bra colour
inner:
 cmp #20
 bcc core
 lda #249
 bra colour
core:
 lda #255
colour:
 sta $1100,x
 inx
 inx
 cpx #1280
 bcc sunpixel
 rts



hextop:
 sta acc
 ldx #4
tlp:
 lda acc
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 cmp #10
 bcc tdigit
 adc #6
tdigit:
 clc
 adc #304
 sta $1080,y
 iny
 iny
 asl acc
 asl acc
 asl acc
 asl acc
 dex
 bne tlp
 rts



