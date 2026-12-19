; THE SUBLIME. Separate timebase for each movement.
mv=$b0
clock=$b2
choice=$b4
decl=$b6
cue=$b8
seq=$ba
voice=$bc
camera=$be
seconds=$c0
timer=$c2
anim=$c4
apuok=$1e02
.include "score.inc"
endingstart:
 stz mv
 stz clock
 stz choice
 stz decl
 stz camera
 stz cue
 write16 seconds,77
 write16 timer,60
 write16 last,$ffff
 lda apuok
 cmp #$adc1
 beq warm
 jsr upload
warm:
 jsr quiet
 jsr cityload
evening:
 jsr cleanmap
 jsr citymotion
 jsr streetlife
 jsr declarations
 jsr music
 jsr vwait
 jsr map2
 sep #$20
 lda camera
 sta $210d
 lda camera+1
 sta $210d
 rep #$20
 jsr sunset
 jsr dusk
 jsr waterwarp
 jsr buttons
 lda pressed
 bit #$2000
 beq noleave
 jmp leave
noleave:
 inc clock
 lda mv
 cmp #8
 bne waitphase
 lda pad
 bit #$100
 beq notpanright
 lda camera
 cmp #14
 bpl notpanright
 inc camera
notpanright:
 lda pad
 bit #$200
 beq realhold
 lda camera
 cmp #$fff2
 bmi realhold
 dec camera
realhold:
 jmp evening
waitphase:
 cmp #2
 bcs stopped
 dec timer
 bne stopped
 write16 timer,60
 dec seconds
stopped:
 lda mv
 cmp #2
 bne regulartime
 lda pressed
 bit #$8000
 beq affirm
 inc choice
 jmp progress
affirm:
 bit #$80
 beq holding
 inc decl
 lda decl
 cmp #3
 beq third
 asl
 asl
 tax
 lda f:$da0000+score,x
 jsr note
holding:
 jmp evening
third:
 jsr quiet
 ldx #224
 ldy #$600
 jsr line32
 jsr vwait
 jsr map2
 write16 count,44
thirdhold:
 jsr vwait
 dec count
 bne thirdhold
 jmp progress
regulartime:
 lda pressed
 bit #$1000
 bne progress
 lda mv
 asl
 tax
 lda clock
 cmp f:$da0000+durations,x
 bcs progress
 jmp evening
progress:
 inc mv
 stz clock
 lda mv
 cmp #2
 bne notdecl
 jsr quiet
 write16 seconds,2
notdecl:
 lda mv
 cmp #5
 beq dimensions
 jmp evening
dimensions:
 sep #$20
 stz $420c
 rep #$20
 jsr quiet
 jsr planes
 jsr hyperspace
 jsr paletteall
 jsr chord
 jsr quiet
 write16 mv,8
 stz clock
 jsr cityload
 jmp evening
durations: .word 2700,1800,0,180,1800
leave:
 sep #$20
 stz $420c
 rep #$20
 jsr quiet
 rts
cleanmap:
 ldx #$6fe
 lda #0
wm:
 sta $1000,x
 dex
 dex
 bpl wm
 rts
buttons:
 lda $4218
 sta pad
 eor last
 and pad
 sta pressed
 lda pad
 sta last
 rts
vwait:
 sep #$20
vw1:
 bit $4212
 bmi vw1
vw2:
 bit $4212
 bpl vw2
 write8 $2100,15
 rep #$20
 rts
map2:
 write16 $2116,$4400
 write16 $4300,$1801
 write16 $4302,$1000
 write16 $4304,$7e
 write16 $4305,1792
 sep #$20
 write8 $420b,1
 rep #$20
 rts
.macro sendv dest,bank,loc,size
 write16 $2116,dest
 write16 $4300,$1801
 write16 $4302,loc
 write16 $4304,bank
 write16 $4305,size
 sep #$20
 write8 $420b,1
 rep #$20
.endmacro
cityload:
 write16 lastSun,$ffff
 sep #$20
 write8 $2100,128
 write8 $2115,128
 write8 $2105,1
 write8 $2107,64
 write8 $2108,68
 write8 $210b,$50
 write8 $212c,3
 rep #$20
 sendv $4000,$9f,$8000,2048
 sendv $0000,$9f,$8800,30720
 sendv $5000,$db,$c200,11392
 sendv $6900,$da,streetart,3072
 sendv $4800,$df,$f000,2048
 ldx #2046
 lda #0
clearstars:
 sta $1000,x
 dex
 dex
 bpl clearstars
 sendv $3000,$7e,$1000,2048
 sep #$20
 write8 $2109,$48
 write8 $210c,3
 write8 $2121,33
 write8 $2122,$ff
 write8 $2122,$7f
 rep #$20
 sep #$20
 stz $2121
 rep #$20
 write16 $4300,$2200
 lda mv
 cmp #8
 bne sun
 lda #$f620
 bra skycolor
sun:
 lda #$f600
skycolor:
 sta $4302
 write16 $4304,$db
 write16 $4305,32
 sep #$20
 write8 $420b,1
 rep #$20
 rts
citymotion:
 lda clock
 lsr
 lsr
 and #31
 asl
 tax
 lda #$2158
 sta $13c0,x
 lda #$2158
 sta $13c2,x
 lda #$2158
 sta $13c4,x
 lda clock
 lsr
 lsr
 and #7
 clc
 adc #$2159
 sta $1556
 sta $1558
 sta $155a
 lda mv
 cmp #1
 bne people
 lda clock
 lsr
 lsr
 and #31
 asl
 tax
 lda #$2161
 sta $10c0,x
 lda #$2161
 sta $118c,x
 lda #$2161
 sta $1260,x
 lda clock
 lsr
 and #31
 asl
 tax
 lda #$2161
 sta $1400,x
people:
 lda mv
 cmp #3
 bcc together
 beq fold
 cmp #8
 beq morning
 bra after
together:
 lda #0
 bra leftfigure
fold:
 lda clock
 lsr
 lsr
 lsr
 cmp #15
 bcc leftfigure
 lda #15
leftfigure:
 ldx #$4dc
 jsr actor
 bra witness
morning:
 lda #17
 ldx #$4dc
 jsr actor
after:
 lda choice
 beq empty
witness:
 lda #16
 ldx #$4e2
 jsr actor
empty:
 rts
actor:
 asl
 asl
 sta anim
 asl
 clc
 adc anim
 adc #$2080
 ldy #4
bodyrow:
 sta $1000,x
 inc
 sta $1002,x
 inc
 sta $1004,x
 inc
 pha
 txa
 clc
 adc #64
 tax
 pla
 dey
 bne bodyrow
 rts
declarations:
 lda mv
 cmp #3
 bcc :+
 jmp quietcity
:
 ldx #0
 ldy #$70
 jsr line32
 lda seconds
 ldx #0
tens:
 cmp #10
 bcc ones
 sec
 sbc #10
 inx
 bra tens
ones:
 clc
 adc #$2030
 sta $107e
 txa
 clc
 adc #$2030
 sta $107c
 lda seconds
 cmp #60
 bcc explain
 sec
 sbc #60
 cmp #10
 bcc firstten
 sec
 sbc #10
 write16 $107c,$2031
 lda seconds
 sec
 sbc #70
 bra timeput
firstten:
 pha
 write16 $107c,$2030
 pla
timeput:
 clc
 adc #$2030
 sta $107e
 write16 $1078,$2031
explain:
 lda mv
 cmp #2
 bne nothingelse
 ldx #32
 ldy #$640
 jsr line32
 lda decl
 beq nothingelse
 ldx #64
 ldy #$580
 jsr line32
 lda decl
 cmp #2
 bne nothingelse
 ldx #64
 ldy #$5c0
 jsr line32
 bra nothingelse
quietcity:
 cmp #8
 bne nothingelse
 lda clock
 cmp #480
 bcc nothingelse
 ldx #96
 cmp #1500
 bcc sentence
 ldx #128
sentence:
 ldy #$600
 jsr line32
 cmp #0
 lda clock
 cmp #1500
 bcc nothingelse
 ldx #160
 ldy #$680
 jsr line32
nothingelse:
 rts
line32:
 lda #32
 sta count
linechar:
 lda f:$da0000+textblock,x
 and #127
 cmp #32
 beq gap
 ora #$2000
 sta $1000,y
gap:
 inx
 iny
 iny
 dec count
 bne linechar
 rts
textblock:
 label32 "00:00:00"
 label32 "   A  I SUBLIME.    B  I STAY."
 label32 "          I SUBLIME."
 label32 "    They are no longer here."
 label32 "    That is all that can be"
 label32 "        shown from here."
 label32 "    REPRESENTATION EXHAUSTED"
 label32 "          I SUBLIME."
 label32 "           THE SUBLIME"
hyperspace:
 sep #$20
 write8 $2100,128
 stz $2105
 write8 $212c,1
 stz $210b
 stz $2121
 stz $2122
 stz $2122
 write8 $2122,255
 write8 $2122,127
 rep #$20
 jsr cleanmap
 ldx #0
 ldy #$254
 lda #1
hyperrow:
 ldx #12
hypercol:
 sta $1000,y
 inc
 iny
 iny
 dex
 bne hypercol
 pha
 tya
 clc
 adc #40
 tay
 pla
 cmp #121
 bcc hyperrow
 sendv $4000,$7e,$1000,1792
 ; zero unused plane
 ldx #2046
 lda #0
zero:
 sta $1000,x
 dex
 dex
 bpl zero
 sendv 0,$7e,$1000,2048
 jsr unfolding
 stz cue
 stz clock
hframe:
 jsr vwait
 lda clock
 bne hcontinue
 lda cue
 cmp #34
 bcc earlycue
 sec
 sbc #34
 ldx #$dd
 ldy #$9900
 bra hsrc
earlycue:
 ldx #$d5
 ldy #$8000
hsrc:
 stx $4304
 sty ptr
 xba
 asl
 asl
 sta value
 lsr
 lsr
 lsr
 lsr
 sta offset
 lda value
 sec
 sbc offset
 clc
 adc ptr
 sta $4302
 stz $4300
 sep #$20
 stz $2115
 write8 $4301,$18
 rep #$20
 write16 $2116,8
 write16 $4305,960
 sep #$20
 write8 $420b,1
 rep #$20
 jsr paired
hcontinue:
 jsr buttons
 lda pressed
 bit #$1000
 bne hdone
 inc clock
 lda clock
 cmp #24
 bcc hnext
 stz clock
 inc cue
 lda cue
 cmp #55
 bcs hdone
hnext:
 jmp hframe
hdone:
 sep #$20
 write8 $2115,128
 rep #$20
 jsr quiet
 rts
paletteall:
 sep #$20
 write8 $2100,128
 write8 $2105,3
 rep #$20
 sendv 0,$93,$8000,$4000
 ldx #0
colorset:
 txa
 lsr
 and #255
 sta $1000,x
 inx
 inx
 cpx #1792
 bcc colorset
 sendv $4000,$7e,$1000,1792
 stz cue
rainbow:
 lda cue
 xba
 ldx #0
ramp:
 sta $1000,x
 inc
 inx
 inx
 cpx #512
 bcc ramp
 jsr vwait
 sep #$20
 stz $2121
 rep #$20
 write16 $4300,$2200
 write16 $4302,$1000
 write16 $4304,$7e
 write16 $4305,512
 sep #$20
 write8 $420b,1
 rep #$20
 jsr vwait
 inc cue
 lda cue
 cmp #128
 bcc rainbow
 jsr cityload
 sep #$20
 write8 $212c,2
 stz $2121
 stz $2122
 stz $2122
 rep #$20
 jsr cleanmap
 ldx #192
 ldy #$340
 jsr line32
 jsr vwait
 jsr map2
 write16 clock,120
textwait:
 jsr vwait
 dec clock
 bne textwait
 rts
chord:
 jsr cleanmap
 ldx #256
 ldy #$340
 jsr line32
 jsr vwait
 jsr map2
 sep #$20
 lda #255
 jsr command
 rep #$20
 write16 clock,300
chold:
 jsr vwait
 dec clock
 bne chold
 stz anim
release:
 lda anim
 asl
 inc
 sta anim
 sep #$20
 sta $2141
 lda #253
 jsr command
 rep #$20
 write16 clock,12
releasewait:
 jsr vwait
 dec clock
 bne releasewait
 lda anim
 cmp #255
 bne release
 jsr quiet
 jsr cleanmap
 jsr vwait
 jsr map2
 write16 clock,135
ctail:
 jsr vwait
 dec clock
 bne ctail
 rts
music:
 lda mv
 cmp #2
 beq nomusic
 cmp #3
 beq nomusic
 cmp #8
 beq nomusic
 cmp #4
 bne phrases
 lda clock
 cmp #300
 bcc nomusic
phrases:
 lda clock
 and #63
 bne nomusic
 lda clock
 lsr
 lsr
 lsr
 lsr
 lsr
 lsr
 and #15
 cmp #11
 bcc playing
 lda mv
 cmp #4
 bne quiet
 lda #10
playing:
 asl
 tax
 lda f:$da0000+melody,x
 jsr note
nomusic:
 rts
melody:
 .word 1802,2319,1919,3384,2181,2632,1802,2474,1919,2803,3604
note:
 sta $2141
 lda voice
 inc voice
 and #7
 sep #$20
 jsr command
 rep #$20
 rts
quiet:
 sep #$20
 lda #254
 jsr command
 rep #$20
 rts
.a8
command:
 sta $2143
 inc seq
 lda seq
 sta $2140
 ldx #512
ack:
 cmp $2140
 beq acked
 dex
 bne ack
acked:
 rts
.a16
upload:
 lda $2140
 cmp #$bbaa
 bne upload
 write16 $2142,$0200
 write16 $2140,$01cc
 sep #$20
 lda #$cc
ipl:
 cmp $2140
 bne ipl
 ldx #0
apubytes:
 lda f:$95c600,x
 sta $2141
 txa
 sta $2140
sent:
 cmp $2140
 bne sent
 inx
 cpx #APULEN
 bne apubytes
 rep #$20
 write16 $2142,$0200
 sep #$20
 stz $2141
 txa
 clc
 adc #2
 sta $2140
 lda #123
bootwait:
 cmp $2140
 bne bootwait
 rep #$20
 write16 apuok,$adc1
 stz seq
 stz voice
 rts

planes:
 sep #$20
 write8 $2100,128
 write8 $2105,7
 write8 $212c,1
 stz $2115
 stz $211a
 rep #$20
 stz $2116
 write16 $4300,$1800
 write16 $4302,$c000
 write16 $4304,$dc
 write16 $4305,16384
 sep #$20
 write8 $420b,1
 write8 $2115,128
 rep #$20
 stz $2116
 write16 $4300,$1900
 write16 $4302,$e000
 write16 $4304,$93
 write16 $4305,8192
 sep #$20
 write8 $420b,1
 stz $211f
 write8 $211f,2
 stz $2120
 write8 $2120,2
 write8 $210d,128
 write8 $210d,1
 write8 $210e,128
 write8 $210e,2
 rep #$20
 write16 $4310,$1b03
 write16 $4320,$1d03
 stz $4312
 stz $4322
 stz clock
world:
 jsr vwait
 sep #$20
 stz $420c
 lda clock
 lsr
 and #15
 asl
 asl
 asl
 ora #128
 sta $4313
 ora #4
 sta $4323
 rep #$20
 lda clock
 cmp #96
 bcs twin
 lsr
 lsr
 lsr
 lsr
 lsr
 clc
 adc #$a0
 bra planeaddr
twin:
 and #32
 lsr
 lsr
 lsr
 lsr
 lsr
 ora #$e0
planeaddr:
 sep #$20
 sta $4314
 sta $4324
 write8 $420c,6
 rep #$20
 inc clock
 lda clock
 cmp #224
 bcc world
 jsr vwait
 sep #$20
 stz $420c
 stz $210d
 stz $210d
 stz $210e
 stz $210e
 rep #$20
 rts
streetart:
.incbin "extraart.dat"
river:
.incbin "ripple.dat"
waterwarp:
 sep #$20
 stz $420c
 rep #$20
 lda mv
 cmp #1
 bne nowarp
 lda clock
 lsr
 lsr
 and #31
 sta work
 asl
 asl
 asl
 asl
 sta count
 asl
 asl
 clc
 adc count
 sec
 sbc work
 sec
 sbc work
 clc
 adc #river
 sta $4352
 write16 $4350,$0d02
 sep #$20
 write8 $4354,$da
 write8 $420c,32
 rep #$20
nowarp:
 rts
streetlife:
 ldx #0
windowloop:
 lda mv
 cmp #8
 beq morninglights
 lda clock
 lsr
 lsr
 lsr
 lsr
 lsr
 eor f:$da0000+windowlist,x
 and #3
 ora #$219c
 bra lightwindow
morninglights:
 lda #$219c
lightwindow:
 ldy #0
 pha
 lda f:$da0000+windowlist,x
 tay
 pla
 sta $1000,y
 inx
 inx
 cpx #20
 bcc windowloop
 lda #$2190
 ldx #$300
 jsr restaurant
 lda #$2192
 ldx #$33c
 jsr restaurant
 lda mv
 cmp #4
 bcc walkers
 cmp #8
 beq citydone
 lda clock
 cmp #340
 bcs citydone
walkers:
 lda clock
 lsr
 lsr
 lsr
 and #31
 asl
 tax
 and #3
 ora #$2198
 sta $14c0,x
 lda mv
 cmp #4
 bne citydone
 lda clock
 cmp #56
 bcs citydone
 lsr
 lsr
 lsr
 lsr
 asl
 clc
 adc #$21b0
 sta $149c
 inc
 sta $149e
citydone:
 rts
restaurant:
 sta anim
 lda mv
 cmp #8
 beq absent
 cmp #4
 bne populated
 txa
 and #63
 asl
 asl
 adc #100
 cmp clock
 bcs populated
absent:
 inc anim
 inc anim
 inc anim
 inc anim
populated:
 lda anim
 sta $1000,x
 inc
 sta $1002,x
 clc
 adc #15
 sta $1040,x
 inc
 sta $1042,x
 rts
windowlist:
 .word $202,$212,$284,$2a6,$23a,$336,$276,$2cc,$24e,$1bc

.a16
unfolding:
 write16 ptr,rise
 write16 offset,8
ldim:
 jsr vwait
 stz $4300
 sep #$20
 stz $2115
 write8 $4301,$18
 rep #$20
 lda ptr
 sta $4302
 clc
 adc #960
 sta ptr
 write16 $4304,$da
 write16 $2116,8
 write16 $4305,960
 sep #$20
 write8 $420b,1
 rep #$20
 write16 count,17
dimhold:
 jsr vwait
 dec count
 bne dimhold
 dec offset
 bne ldim
 ldx #20
 lda #0
initstrings:
 sta $1d00,x
 sta $1d20,x
 sta $1d40,x
 dex
 dex
 bpl initstrings
 rts
; Record the last pitch, DSP assignment and cue per logical string.
paired:
 stz $1d80
bow:
 lda cue
 asl
 clc
 adc $1d80
 tax
 lda f:$da0000+indices,x
 and #255
 tay
 txa
 asl
 tax
 lda f:$da0000+score,x
 sta $1d00,y
 lda voice
 and #7
 sta $1d20,y
 lda cue
 inc
 sta $1d40,y
 lda $1d00,y
 jsr note
 inc $1d80
 lda $1d80
 cmp #2
 bcc bow
 rts
indices:
.incbin "string.dat"
rise:
.incbin "rise.dat"

dusk:
 lda mv
 cmp #8
 bne :+
 rts
:
 lda mv
 bne dusksecond
 lda clock
 lsr
 lsr
 lsr
 lsr
 lsr
 cmp #32
 bcc duskset
 lda #32
 bra duskset
dusksecond:
 lda #32
 ldx mv
 cpx #4
 bne duskset
 lda clock
 lsr
 lsr
 lsr
 lsr
 lsr
 clc
 adc #32
 cmp #64
 bcc duskset
 lda #63
duskset:
 asl
 asl
 asl
 asl
 asl
 clc
 adc #$f640
 sta $4302
 sep #$20
 stz $2121
 rep #$20
 write16 $4300,$2200
 write16 $4304,$db
 write16 $4305,32
 sep #$20
 write8 $420b,1
 write8 $2105,1
 write8 $212c,3
 rep #$20
 lda mv
 cmp #1
 beq apparition
 rts
apparition:
 lda clock
 cmp #300
 bcc noapparition
 cmp #1580
 bcs noapparition
 sep #$20
 write8 $2105,9
 write8 $212c,7
 rep #$20
 lda clock
 and #15
 bne noapparition
 lda clock
 lsr
 lsr
 lsr
 lsr
 and #31
 xba
 asl
 asl
 sta value
 lsr
 lsr
 lsr
 lsr
 sta offset
 lda value
 sec
 sbc offset
 ora #$8000
 sta $4302
 write16 $4304,$d5
 write16 $4300,$1800
 write16 $2116,$3008
 write16 $4305,960
 sep #$20
 stz $2115
 write8 $420b,1
 write8 $2115,128
 rep #$20
noapparition:
 rts

; Sunset tile strip, seven tiles across by nine high. Schedule one row
; group every 96 refreshes. Use only the first two movements for motion.
lastSun=$1e20
sunset:
 lda mv
 cmp #8
 beq sunexit
 cmp #2
 bcs gone
 lda clock
 ldx mv
 beq :+
 clc
 adc #2700
:
 ldx #0
sunstep:
 cmp #96
 bcc readySun
 sec
 sbc #96
 inx
 bra sunstep
gone:
 ldx #47
readySun:
 cpx lastSun
 beq sunexit
 stx lastSun
 txa
 xba
 lsr
 clc
 adc #$c000
 sta $4302
 write16 $4304,$87
 write16 $4300,$1801
 ldx #$40d2
sunrow:
 stx $2116
 write16 $4305,14
 sep #$20
 write8 $420b,1
 rep #$20
 txa
 clc
 adc #32
 tax
 cpx #$41f2
 bcc sunrow
sunexit:
 rts
