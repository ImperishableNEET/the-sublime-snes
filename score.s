; Native NMI. Absolute WRAM registers reserved outside all scene buffers.
showflag=$1e10
beat=$1e12
scene=$1e14
cursor=$1e16
serial=$1e18
glow=$1e1a
initshow:
 rep #$20
 jsr upload
 write16 showflag,1
 stz cursor
 stz serial
 stz beat
 stz scene
 write16 glow,15
 stz mv
 jsr frontispiece
 sep #$20
 lda $4210
 write8 $4200,129
rep #$20
waittitle:
 lda cursor
 cmp #68
 bcc waittitle
 sep #$20
 rtl
scoreirq:
 rep #$30
 pha
 phx
 phy
 phb
 sep #$20
 lda #0
 pha
 plb
 lda $4210
 lda beat
 bne decay
 ldx cursor
 lda f:$da0000+playbook,x
 sta scene
 lda f:$da0003+playbook,x
 cmp #255
 beq skipnote
 sta $2143
 rep #$20
 lda f:$da0001+playbook,x
 sta $2141
 sep #$20
 inc serial
 lda serial
 sta $2140
skipnote:
 rep #$20
 txa
 clc
 adc #4
 sta cursor
 sep #$20
 lda #12
 sta beat
decay:
 dec beat
 lda beat
 clc
 adc #13
 cmp #15
 bcc safe
 lda #15
safe:
 sta glow
 plb
 rep #$30
 ply
 plx
 pla
 rti
.a8
manualtitle:
 rep #$20
 jsr frontispiece
 write16 clock,180
holdfront:
 jsr vwait
 dec clock
 bne holdfront
 sep #$20
 rtl
.a16
frontispiece:
 jsr cityload
 sendv $4000,$80,$d400,2048
 sendv 0,$80,$dc00,8192
 sep #$20
 write8 $212c,1
 rep #$20
 jsr vwait
 rts
playbook:
.incbin "play.dat"


