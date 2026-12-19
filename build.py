import sys
show="--show" in sys.argv
direct="--direct" in sys.argv
from PIL import Image,ImageDraw,ImageFont
from math import *
import numpy as np, random,struct
from pathlib import Path
W=lambda v:struct.pack('<H',int(v)&65535)
rom=bytearray(4194304)
def put(bank,data,pos=0):
 assert len(data)+pos<=32768,(bank,len(data),pos)
 rom[bank*32768+pos:bank*32768+pos+len(data)]=data
def font(n):return ImageFont.truetype('consolab.ttf',n)
def planar(a,b):
 return b''.join(np.packbits((a[:,:,None]>>np.array([i,i+1]))&1,axis=1).tobytes() for i in range(0,b,2))
def tiles(im):
 a=np.asarray(im);h,w=a.shape
 return a.reshape(h//8,8,w//8,8).transpose(0,2,1,3).reshape(-1,8,8)
def rgb(c):return tuple(bytes.fromhex(c))
ink=list(map(rgb,'080d24 222450 434182 9361ae f06590 ff9668 ffda91 fff5dc 133556 156282 169eaa 56e4cd b2ffe0 381f52 873961 d94f60'.split()))
names=[
('FOUR TIDES','4 PLANES   2 + 2 + 2 + 2 BPP'),
('NIGHT EXPRESS','3 PLANES   4 + 4 + 2 BPP'),
('FAULT LINE','4 + 4   COLUMN DISPLACEMENT'),
('SOLAR PORT','8 + 4   INDEXED COLOUR'),
('RADIO CITY','8 + 2   COLUMN DISPLACEMENT'),
('FINE PRINT','512 DOTS   4 + 2 BPP'),
('SIGNAL LOSS','512 DOTS   COLUMN DISPLACEMENT'),
('ORBITAL PRESS','AFFINE   ROTATE AND SCALE'),
('AFTERBURN','PERSPECTIVE   BANKED CIRCUIT'),
('DOUBLE EXPOSURE','TWO CAMERAS   ONE TILEMAP'),
('TIDAL LOCK','REFLECTION   PHASE DELAY'),
('BARREL ORGAN','CYLINDRICAL PRINT DRUM'),
('PAPER ENGINE','ACCORDION   REVERSED FACES'),
('GRAVITY WELL','DIFFERENTIAL ROW ROTATION'),
('TYPE LOOM','WOVEN TYPE   OPPOSING FEEDS'),
('RADIO ECHO','DAMPED WAVE   SCAN CONVERSION'),
('CUT CRYSTAL','FACETED MAGNIFYING GLASS'),
('INFINITE STACK','RECURSIVE STRIP ZOOM'),
('PHOTOFINISH','SLIT SCAN   TIME AS DISTANCE'),
('SOLAR SAIL','DIRECT COLOUR   RGB FROM VRAM'),
('NORTH WINDOW','OUTSIDE MAP   TRANSPARENT'),
('LAST TRANSMISSION','OUTSIDE MAP   TILE ZERO'),
('DEPTH CHARGE','EXTBG   PRIORITY BIT CUTOUT')]
names+=list(zip(['GEMINI','CATHEDRAL','MOBIUS','EVENT HORIZON','ORRERY','LOOKING GLASS','ESCHER','STARGATE','INCEPTION','MODE 8','NO SUPER FX / NO SA-1'],['INTERLEAVED COUNTERROTATION','OPPOSED PERSPECTIVE FIELDS','TWISTED RIBBON','GRAVITATIONAL LENS','LATITUDE AND CHORD','REFLECTED CITY','FOLDED SPACE','WAVEFRONT APERTURE','CURLING SKYLINE','CONTINUOUS FLIGHT','NO DSP / JUST MODE 7']))
names+=list(zip(['GENESIS','SOLID STATE','PRISM','PAPERCRAFT','MERCURY','MONUMENT','VOXEL EARTH','ASSEMBLY','FREE FLIGHT','THE IMPOSSIBLE MACHINE','MODE 9'],['LIVE WIREFRAME','BACKFACE CULLING','FACETED CRYSTAL','HINGED DIAMOND','32 FACES   NORMAL LIGHTING','THREE TOWERS','TRIANGLE TERRAIN','FRAGMENT CONVERGENCE','B Y PITCH    UP DOWN YAW','LIVE DISPLAY AND CONSOLE','ZERO ENHANCEMENT CHIPS']))
N=len(names)
def captions(i):
 im=Image.new('L',(256,16),1);d=ImageDraw.Draw(im)
 for y,s in enumerate([f' M{(9 if i>=34 else 8 if i>=23 else min(i,7))} / {names[i][0]}', ' '+names[i][1]]):
  d.text((1,y*8),s,fill=2,font=font(10),anchor='lt')
 d.text((218,0),(f'{i+1:02}/23' if i<23 else f'X {i-22 if i<34 else i-33:02}'),fill=3,font=font(10),anchor='lt')
 o=b''.join(bytes([x*8,y,j*32+x,0x38]) for j,y in enumerate([7,207]) for x in range(32))
 return b''.join(planar(a,4) for a in tiles(im)),o+bytes([0,235,0,0])*64+bytes(32)
def skyline(m,p,b):
 r=random.Random(100+p);w=512 if m>=5 else 256
 im=Image.new('L',(w,256));d=ImageDraw.Draw(im)
 k=(1<<b)-1
 if p==0:
  for y in range(256):d.line((0,y,w,y),1+int((k-1)*min(1,y/154)))
  for j in range(60):
   x=r.randrange(w);y=r.randrange(90);d.point((x,y),k)
  x=w*2//3
  for y in range(-37,38):
   t=int(sqrt(37**2-y*y))*(w//256)
   if y<8 or y%6<4:d.line((x-t,83+y,x+t,83+y),k)
  if m==6:
   for x in range(0,w,24):d.rectangle((x,129-r.randrange(55),x+22,256),1)
   for x in range(0,w,6):d.line((x,140,x,205),k)
 elif p==1:
  for x in range(0,w,16):
   y=r.randrange(9,18)*8
   d.rectangle((x,y,x+15,255),1)
   d.line((x,y,x+15,y),k)
   for j in range(y+4,185,8):
    for a in [2,6,10]:
     if r.random()<.65:d.rectangle((x+a,j,x+a+1,j+2),r.choice([2,k]))
  d.rectangle((0,184,w,255),1)
  for y in range(187,223,4):d.line((0,y,w,y),2)
  if m>=5:
   for x in range(0,w,2):d.line((x,166,x,180),k)
 elif p==2:
  for x in range(0,w,64):
   d.rectangle((x,156,x+61,178),1);d.line((x,156,x+61,156),3)
   for j in range(5):d.rectangle((x+4+j*11,160,x+10+j*11,168),2)
  d.rectangle((0,179,w,183),3)
 else:
  for x in range(0,w,32):d.line((x,189,x,225),1,3)
  d.rectangle((0,190,w,193),3)
 if p<=1 and m<2:d.rectangle((0,156,w,183),0)
 if p<=1 and m==0:d.rectangle((0,189,w,224),0)
 if p==3:d.rectangle((0,196,w,198),2)
 return im
def standard(m,pal):
 bits=[[2]*4,[4,4,2],[4,4],[8,4],[8,2],[4,2],[4]][m]
 data=bytearray(32768);maps=bytearray(8192);bases=[]
 for p,b in enumerate(bits):
  base=[0,2 if bits[0]<8 else 3,3,1][p] if m==0 else [0,2 if bits[0]<8 else 3,3][p]
  bases.append(base);start=base*8192
  limit=([8192]*4 if m==0 else [24576 if b==8 else 16384,8192,8192])[p]//(8*b)
  group=0 if m==0 or b==8 else (2 if b==4 else 6) if p else 0
  for j in range(1,1<<b):
   a=(p*32 if m==0 else group*(1<<b))+j
   if p==0:
    t=(j-1)/max(1,(1<<b)-2)
    colors=[ink[0],ink[2],ink[4],ink[6],ink[7]]
    u=t*3.999
    pal[a]=tuple(int(x+(y-x)*(u%1)) for x,y in zip(colors[int(u)],colors[int(u)+1]))
   else:pal[a]=[ink[0],ink[10],ink[6]][min(2,j-1)] if p!=2 else [ink[13],ink[6],ink[4]][j-1]
  ts=tiles(skyline(m,p,b));cache={};width=64 if m>=5 else 32
  for y in range(32):
   for x in range(32):
    unit=ts[y*width+x*(width//32):y*width+(x+1)*(width//32)]
    key=unit.tobytes()
    if key not in cache and len(cache)*len(unit)<limit:
     n=len(cache)*len(unit);cache[key]=n
     for a in unit:
      z=planar(a,b);data[start:start+len(z)]=z;start+=len(z)
    pos=p*2048+2*(y*32+x)
    maps[pos:pos+2]=W(cache.get(key,0)+group*1024+(8192 if p else 0))
 if m in [2,4,6]:
  for x in range(32):
   for y in range(32):
    a=0x2000+int(9+8*sin(x*.63))
    if m==4:a|=0x8000
    elif y%2==0:a=0
    z=4096+y*64+x*2;maps[z:z+2]=W(a)
 return data,maps,sum(v<<(4*j) for j,v in enumerate(bases)),(1<<len(bits))-1
def texture(i,pal):
 im=Image.new('L',(128,128),1);d=ImageDraw.Draw(im)
 for j in range(1,128):pal[j]=ink[(j-1)%16]
 for j in range(128,256):pal[j]=pal[j-128]
 if i in [8,9,10,18]:
  for x in range(0,128,8):
   for y in range(0,128,8):
    d.rectangle((x,y,x+7,y+7),2+(x//8+y//8)%2)
  d.rectangle((18,0,110,127),1)
  for x in [18,109]:
   d.line((x,0,x,127),12,3)
   for y in range(0,128,16):d.rectangle((x-3,y,x+3,y+7),5)
  for y in range(0,128,32):
   for x in [43,85]:d.rectangle((x,y,x+1,y+13),7)
   for x in [7,120]:d.polygon([(x-5,y+9),(x,y),(x+5,y+9),(x,y+5)],12)
  for y in [45,55,65]:d.line([(54,y),(64,y-6),(74,y)],6,3)
 elif i in [11,12,14,17]:
  for y in range(0,128,32):
   d.rectangle((0,y,127,y+30),[12,5,7,3][y//32])
   d.text((3,y+4),['ROTARY','SEVEN!','OPTICS','MOTION'][y//32],1,font(34),anchor='lt')
   d.rectangle((120,y+3,124,y+27),1)
 elif i==19:
  for y in range(128):
   for x in range(128):im.putpixel((x,y),1+((x//8+16*(y//8))%255))
 else:
  for x in range(0,128,8):
   d.line((x,0,x,128),2);d.line((0,x,128,x),2)
  for r,c in [(62,3),(60,1),(55,11),(53,1),(45,4),(41,1)]:
   d.ellipse((64-r,64-r,64+r,64+r),c)
  for j in range(48):
   a=j*pi/24
   d.line([(64+r*cos(a),64+r*sin(a)) for r in (46,53 if j%4 else 59)],8 if j%4 else 6,2)
  d.polygon([(34,42),(99,42),(65,92),(45,92),(74,55),(34,55)],134 if i==22 else 6)
  d.line((37,67,86,67),140 if i==22 else 12,4)
  for x in [5,122]:
   for y in [5,122]:d.ellipse((x-3,y-3,x+3,y+3),5)
 if i==23:
  for y in range(64):
   for x in range(128):
    if im.getpixel((x,y))==1:im.putpixel((x,y),2)
 if i in [26,28,31]:
  im=skyline(3,1,4).crop((0,64,128,192))
  ar=np.array(im);ar=np.where(ar==0,np.arange(128)[:,None]//24+2,np.where(ar==1,1,12)).astype('uint8');im=Image.fromarray(ar)
 if i in [27,32]:
  for y in range(128):
   for x in range(128):
    z=sin(x*tau/64+1.8*cos(y*.16))+cos(y*.23+sin(x*.24))+sin(x*.38+y*.34)*.38
    im.putpixel((x,y),[9,10,11,12,7,6,5,4][max(0,min(7,int(3+z*2)))])
  if i==32:
   d.rectangle((0,4,127,10),2)
   for x in range(0,128,8):d.rectangle((x,5,x+3,8),7)
 if i==21:d.rectangle((0,0,7,7),2);d.line((0,0,7,7),4)
 a=np.zeros(32768,dtype=np.uint8)
 a[::2]=np.tile(np.arange(256).reshape(16,16),(8,8)).ravel()
 a[1::2]=tiles(im).ravel()
 if i in [23,24,29,32]:
  grid=a[::2].reshape(128,128)
  grid[88:,:]=np.tile(np.arange(256).reshape(16,16)[::-1,::-1],(3,8))[:40]
  if i==32:
   # Reserve sixteen characters for a second world below the equator.
   grid[:88,:][grid[:88,:]>=240]-=16
   road=Image.new('L',(32,32),2);pen=ImageDraw.Draw(road)
   pen.rectangle((3,0,28,31),1)
   for x in [4,27]:
    pen.line((x,0,x,31),12);pen.line((x,0,x,12),5)
   pen.line((16,3,16,16),7)
   a[1::2][-1024:]=tiles(road).ravel()
   grid[88:,:]=np.tile(np.arange(240,256).reshape(4,4),(10,32))
  else:
   grid[88:,:]=np.tile(np.arange(256).reshape(16,16).T,(3,8))[:40]
 return a.tobytes()
def line(i,t,y):
 h=y-112;s=sin(t);c=cos(t);a=1;b=0;x=64;v=64+h
 if i in [7,19,20,21,22]:
  z=(4.4+2*s if i in [20,21] else .75+.44*sin(2*t))
  a=z*c;b=z*s;x-=h*b;v=64+h*a
  if i in [20,21]:x-=64;v-=64
 if i in [8,9,10]:
  u=y if i==8 else y%112*2 if i==9 else 224-abs(h)*1.8
  q=t+(pi if i==9 and h>0 else 0)
  z=115/(u+21);a=z;v=128-256*q/pi-95*z
  x+=30*sin(q+z*.7);b=.17*cos(q)
  if i==10 and h>0:x+=h*.115*sin(6*t+h*.32);v+=3*sin(h*.42+t*3)
 if i==11:
  u=max(-1,min(1,h/93));a=.55+.23*u*u;v=64+asin(u)*55+128*t/pi
  if abs(h)>93:a=0;x=1;v=31
 if i==12:
  j=(h+32*s)/48;v=128*abs(j%2-1);a=.61+.23*(v/128);x+=20*c+v*.22
 if i==13:
  q=t+2.6*exp(-h*h/1600)*sin(2*t);a=.77*cos(q);b=.77*sin(q);x-=h*b;v=64+h*a
 if i==14:
  j=y//16;a=.65*(-1)**j;x+=(-1)**j*t*128/pi;v=y+8*sin(t+j)
 if i==15:
  f=exp(-abs(h)/52);x+=57*f*sin(h*.25-5*t);v+=16*f*cos(h*.15-4*t);a=.8+.4*f*c
 if i==16:
  u=abs(h+22*s);a=.36+floor(u/17)*.19;v=64+h*a;x+=22*c;b=.1*sin(t+floor(u/17))
 if i==17:
  u=abs(h)+5;j=log2(u)+t/tau;a=32/u;v=128*(j%1);x+=32*s
 if i==18:
  q=t-h*.017;a=.75+.45*sin(q*3);x+=44*cos(q*2);v=h*.8+128*q/pi
 # Centre at (512,512), vertical screen coordinate biased by 128.
 return [round(a*256),round(x*256/(128+y)),round(b*256),round(v*256/(128+y))]
def secret(i,t,y):
 h=y-112;s=sin(t);c=cos(t);a=.75;b=0;x=64;v=64+h;w=128
 if i==23:
  q=t if y%2 else -t
  a=.69*c;b=.69*sin(q);x-=h*b;v=32+(64 if y%2 else 0)+h*a
 if i in [24,28,29]:
  u=abs(h) if i!=29 else abs(abs(h)-50)
  z=75/(u+12);a=z;v=80*z+128*t/tau
  if h<0:
   x+=25*s;b=.15*c;v=-v
  else:
   x+=25*cos(t+.5);b=-.13*s
   if i==28:x+=h*.16*sin(t*3+h*.38);v=-v+4*cos(h*.26-t*2)
  if i==29:x+=h*.48;v+=50*s
 if i==25:
  q=h*.035+t;w=int(7+80*abs(cos(q)));a=copysign(60/w,cos(q));v=h+128*t/tau;b=.3*s
 if i==26:
  r=22+16*s;g=1+1500/(h*h+r*r);q=g*.7
  a=g*cos(q);b=g*sin(q);x-=h*b;v=64+h*a+128*t/tau
 if i in [27,30]:
  r=82 if i==27 else 68+56*s;w=int(sqrt(max(0,r*r-h*h)))
  if i==27:
   a=50/max(1,w);v=64+39*asin(max(-1,min(1,h/r)));x+=128*t/tau
  else:
   w+=int(4*sin(h*.18+t*3)) if w else 0
   a=.6*c;b=.6*s;x-=h*b;v=64+h*a
 if i==31:
  q=(h+27*s)/62;a=.37+.9*abs(cos(q));v=64+97*sin(q);x+=128*t/tau;b=.17*c
 if i==32:
  f=t/tau*96
  if f<18:
   r=135-4*f;w=int(sqrt(max(0,r*r-h*h)));a=53/max(1,w);x+=f*4;v=64+39*asin(max(-1,min(1,h/r)))
  elif f<33:
   if h<(f-26)*15:a=.45;v=h+f*4;x+=f*3
   else:a=80/(abs(h)+15);v=a*70-f*6
  elif f<51:
   q=h*.023+f*.27;a=.7*cos(q);b=.7*sin(q);x-=h*b;v=64+h*a
  elif f<71:
   a=88/(abs(h)+15);v=70*a-f*7;x+=11*sin(h*.21+f) if h>0 else 0
   if abs(h+55-(f-60)*5)<10:a=.5;v=7
  elif f<86:
   r=(f-70)*12;w=int(sqrt(max(0,r*r-h*h)));a=.48;v=64+h*a;x+=f*2
  else:a=.6;v=h*.6+f*3
 w=max(0,min(128,w))
 if (i==23 and y%2) or (i in [24,29] and h<0):v=v%128+256
 if i==32 and f>=51:
  if f<71 and h>0:v=v%128+256
  if f>=71:
   a=25/(y+19);v=256+(a*67-5*f)%128;x=16+7*sin(f*.35)
 return [round(a*256),round(x*256/(128+y)),round(b*256),round(v*256/(128+y)),max(0,128-w),min(255,127+w)]
for k in range(26):
 blob=bytearray();i=k+7
 count=48 if i<23 else 32 if i<32 else 96
 for frame in range(count):
  rows=[(line if i<23 else secret)(i,tau*frame/count,y) for y in range(224)]
  if i>=23:
   windows=b''.join(bytes([240])+b''.join(bytes(r[4:]) for r in rows[n:n+112]) for n in [0,112])+bytes(1)
   idx=(i-23)*32+frame;put(120+idx//64,windows,idx%64*512)
  for j in [0,2]:
   table=b''.join(bytes([240])+b''.join(W(r[j])+W(r[j+1]) for r in rows[n:n+112]) for n in [0,112])+bytes(1)
   blob+=table.ljust(1024,b'\x00')
  if frame%16==15:put((32+3*k if i<23 else 96+2*(i-23))+frame//16,blob);blob=bytearray()
code=bytearray();labels={};fix=[]
def e(*a):code.extend(a)
def mark(n):labels[n]=32768+len(code)
def jump(n,op=0x4c):e(op);fix.append((len(code),n));e(0,0)
def branch(op,n):e(op,3);jump(n)
def lda(v):e(0xa9,v&255)
def sta(p):e(0x8d,p&255,p>>8)
def wr(p,v):lda(v);sta(p)
def pair(p,v):wr(p,v);wr(p,v>>8)
def wide(p,v):wr(p,v);wr(p+1,v>>8)
def dma(bank,offset,count,target,addr=None):
 if addr!=None:wide(0x2116,addr)
 wide(0x4300,target*256+int(addr!=None));wide(0x4302,32768+offset)
 wr(0x4304,bank);wide(0x4305,count);wr(0x420b,1)
e(0x78,0x18,0xfb,0xc2,0x10,0xa2,0xff,0x1f,0x9a,0xe2,0x20)
wr(0x4200,1);wr(0x420c,0);wr(0x2100,128)
for p in range(0x2101,0x2134):wr(p,0)
wr(0x2115,128);wr(0x2101,3)
wr(0x420d,1)
e(0x5c,*W(32768+len(code)+4),128)
for j in range(32):wr(j,0)
wide(0x1e00,0);wide(0x1e02,0)
wide(0x1e10,0)
if direct:wr(0,34)
elif not show:e(0x22,9,128,0xda)
if show:e(0x22,3,128,0xda,0xad,0x14,0x1e,0x85,0)
put(0,bytes([0x5c,6,128,0xda]),0x7f50);put(0,W(0xff50),0x7fea)
mark('load')
wr(0x420c,0);wr(0x2100,128)
for j in [1,2,3]:wr(j,0)
for i in range(N):
 e(0xa5,0,0xc9,i);branch(0xd0,'scene'+str(i))
# Extra OBJ strip and 32-step ephemerides
atlas=Image.new('L',(128,40));draw=ImageDraw.Draw(atlas)
draw.line((1,4,7,4),3);draw.line((4,1,4,7),3);draw.point((4,4),2)
draw.ellipse((10,2,14,6),2);draw.point((20,4),3)
draw.ellipse((24,0,39,15),3);draw.ellipse((25,1,36,12),4);draw.ellipse((28,4,31,7),2)
for j,line_text in enumerate(['NO SUPER FX','NO SA-1 / NO DSP','JUST MODE 7']):
 draw.text((64,16+8*j),line_text,font=font(11),anchor='mt',fill=2 if j<2 else 3)
for h in range(4):
 x=40+h*8
 draw.polygon([(x,2),(x+3,0),(x+2,3)],2+h%3)
 draw.polygon([(x+4,4),(x+7,3),(x+5,6)],4-h%3)
 draw.point((x+1,7),2)
put(30,b''.join(planar(a,4) for a in tiles(atlas)))
for system in range(7):
 for f in range(32):
  t=f*tau/32;stars=[];rng=random.Random(71)
  def dot(x,y,n,priority=3):
   if 0<=x<249 and 16<=y<199:stars.append(bytes([int(x),int(y),64+n,8+16*priority]))
  if system==6:
   for k in range(64):
    q=k*2.4+f*.094
    r=(1-(f/31)**.84)*(48+70*rng.random())
    x=r*cos(q)+124+17*sin(k*1.6)
    y=r*sin(q)*.73+108+10*cos(k*1.2)
    if f<30 and k<max(0,(32-f)*4):dot(x,y,5+k%4)
  if system==5:
   for j in range(28):
    dot(j*9,108+3*sin(j*.6+t),0 if j%5==0 else 1)
  if system==4:
   for j in range(3):
    for k in range(16):dot(64+k*8,78+24*j,32+16*j+k)
  if system in [0,2]:
   x=120+101*cos(t);y=104+36*sin(t)-21*cos(t)
   for j in range(2):
    for k in range(2):dot(x+k*8,y+j*8,3+k+16*j,3 if sin(t)>0 else 0)
  if system==0:
   for j in range(40):
    q=t/5+tau*j/40;dot(124+109*cos(q),108+27*sin(q)-22*cos(q),1 if j%4 else 0,3 if sin(q)>0 else 0)
  if system==1:
   for j in range(44):
    q=t+tau*j/44;r=71+56*sin(t);dot(124+r*cos(q),108+r*sin(q),j%3)
  for j in range(0 if system==6 else 64-len(stars)):
   dot((rng.randrange(248)-f*8)%248,18+rng.randrange(178),2 if j%7 else 0,0 if system!=3 else 3)
  put(126+system//4,b''.join(stars).ljust(256,b'\xea'),(system%4*32+f)*256)

# 5A22 software renderer. Lookup tables contain scalar functions, no poses.
def signed(x,n):return (x+n//2)%n-n//2
put(80,b''.join(W(round(signed(x,128)*127*cos(t*tau/128))) for t in range(128) for x in range(128)))
put(81,bytes(max(-62,min(62,round(signed(x,256)*125/(z+74))))&255 for z in range(128) for x in range(256)))
slopes=[round(signed(dx,256)*256/max(1,dy)) for dy in range(128) for dx in range(256)]
for k in range(2):put(82+k,bytes((s>>(8*k))&255 for s in slopes))
def words(addr,seq):put(84,b''.join(W(x) for x in seq),addr)
words(0,[(y//8)*256+2*(y%8) for y in range(96)])
words(256,[(x//8)*16 for x in range(128)])
words(512,[(255>>(x%8))*257 for x in range(128)])
words(768,[(255^(255>>(x%8)))*257 for x in range(128)])
put(84,bytes(32),1024)
# VRAM. Mode 0 BG1 is the dynamic screen, BG2 a separate instrument panel.
grid=bytearray(2048)
for j in range(192):
 p=2*((j//16+8)*32+8+j%16);grid[p:p+2]=W(8192+j+1+1024*(j//32))
put(30,grid,4096)
def dashboard(idx):
 panel=Image.new('L',(256,224));pen=ImageDraw.Draw(panel)
 rng=random.Random(3)
 for j in range(172):
  x,y=rng.randrange(256),rng.randrange(22,202)
  if not (63<x<192 and 63<y<160):pen.point((x,y),1)
 for x in range(-260,520,32):pen.line((128,115,x,199),1)
 for y in [133,138,145,155,168,185,199]:pen.line((0,y,255,y),1)
 for dx in [6,2]:
  pen.rectangle((64-dx,64-dx,191+dx,159+dx),0,outline=1 if dx==6 else 2)
 for x in (57,198):
  for y in (57,166):pen.rectangle((x-1,y-1,x+1,y+1),3)
 for x in (39,216):
  for j in range(15):
   y=69+j*6;pen.line((x,y,x+(7 if j%3==0 else 3)*(1 if x<128 else -1),y),2)
 pen.text((128,33),'P O L Y G O N   /   0 9',font=font(12),anchor='mt',fill=3)
 if idx==44:
  pen.rectangle((23,169,233,196),0)
  pen.text((128,171),'3.58 MHz   128K WRAM   64K VRAM',font=font(10),anchor='mt',fill=3)
  pen.text((128,184),'0 ENHANCEMENT CHIPS',font=font(10),anchor='mt',fill=2)
 else:
  pen.rectangle((65,172,191,188),0)
  pen.text((128,176),('G E O M E T R Y' if show else 'L R  /  DOLLY'),font=font(11),anchor='mt',fill=3)
 cache={};panelmap=bytearray(2048);gfx=bytearray()
 for j,a in enumerate(tiles(panel)):
  if a.tobytes() not in cache:cache[a.tobytes()]=len(cache);gfx+=planar(a,2)
  panelmap[j*2:j*2+2]=W(cache[a.tobytes()])
 assert len(gfx)<=8192
 at=6144+int(idx==44)*10240;put(30,panelmap+gfx,at)
 return at,len(gfx)
panels=[dashboard(0),None]
panels[1]=dashboard(44+0) 


# All rendering runs from FastROM bank D6. DB remains 00.
maincode,mainlabels,mainfix=code,labels,fix
code=bytearray();labels={};fix=[]
def imm(op,v):e(op,*W(v))
def longop(op,addr):e(op,*W(addr),addr>>16)
def call(n):jump(n,0x20)
def A16():e(0xc2,32)
def A8():e(0xe2,32)
def val(v):imm(0xa9,v)
def dp(p):e(0xa5,p)
def save(p):e(0x85,p)
def add(p):e(0x18,0x65,p)
def sub(p):e(0x38,0xe5,p)
def mask(v):imm(0x29,v)
def tbl(addr):longop(0xbf,addr)
# Fixed source DMA to WMDATA. No CPU bulk clears.
wide(0x2181,0x1000);wr(0x2183,0);wide(0x4300,0x8008)
wide(0x4302,0x8400);wr(0x4304,0xd4);wide(0x4305,3072);wr(0x420b,1)
# angles in $1a / $1b, cos index in high byte; sin = cos(theta-32).
A16()
for p,b in [(26,32),(27,36)]:
 dp(p);mask(127);e(0xeb);save(b);e(0x38);imm(0xe9,8192);mask(0x7f00);save(b+2)
A8()
for i in range(34,45):
 dp(0);e(0xc9,i);branch(0xd0,'draw'+str(i))
e(0x6b)
# Vertex input signed x,y,z at 40,42,44. Output interleaved bytes in DP.
mark('vertex')
def mul(coord,angle):
 dp(coord);mask(127);e(0x0a,0x05,angle,0xaa);tbl(0xd08000)
def rot(a,b,ca,sa,out1,out2):
 mul(a,ca);save(46);mul(b,sa);add(46);e(0x0a,0xeb);save(out1)
 mul(a,sa);save(46);mul(b,ca);sub(46);e(0x0a,0xeb);save(out2)
rot(40,44,32,34,48,50)
rot(42,50,36,38,52,54)
dp(54);mask(255);e(0x18);imm(0x69,52);add(29);mask(255);imm(0xc9,128);e(0x90,3);val(127);e(0xeb);save(56)
for j,p in enumerate([48,52]):
 dp(p);mask(255);e(0x05,56,0xaa);tbl(0xd18000);mask(255);e(0x18);imm(0x69,64-j*16);mask(255)
 if j:
  imm(0xc9,96);e(0x90,3);val(95)
 imm(0x99,96+j)
e(0x60)
# Signed doubled area, via six unsigned products. Positive means front-facing.
mark('area')
A8()
for k,(x,y) in enumerate([(0,3),(2,5),(4,1),(0,5),(2,1),(4,3)]):
 dp(58+x);sta(0x4202);dp(58+y);sta(0x4203)
 A16();e(0xea,0xea,0xea);imm(0xad,0x4216)
 if 0<k<3:add(64)
 if k>=3:
  e(0x49,255,255,0x38,0x65,64)
 save(64);A8()
A16();dp(64);e(0x60)
# Edge input packed x,y / x,y. Positive winding descends on the right.
mark('edge')
A8();dp(69);e(0xc5,67);branch(0xd0,'flat');branch(0x90,'ascending')
A16();dp(66);e(0xa6,68);save(68);e(0x86,66)
val(0);save(70);jump('slope')
mark('ascending');A16();val(256);save(70)
mark('slope')
A8();dp(69);e(0x38,0xe5,67);save(73);dp(68);e(0x38,0xe5,66);save(72)
e(0xa6,72);tbl(0xd28000);save(74);tbl(0xd38000);save(75)
A16();dp(67);mask(255);e(0x0a,0xc5,76,0xb0,2);save(76)
add(70);e(0xaa)
dp(69);mask(255);e(0x0a,0xc5,78,0x90,2);save(78)
add(70);save(80)
dp(66);mask(255);e(0xeb);imm(0x09,128)
# Jump into a suffix of an unrolled fixed point DDA.
save(82);e(0x9b) # actual length from dy
dp(73);mask(255);e(0x0a,0xaa);dp(82)
e(0x7c);fix.append((len(code),'stepvectors'));e(0,0)
mark('stepvectors')
for n in range(97):fix.append((len(code),'dda'+str(n)));e(0,0)
for n in range(96,0,-1):
 mark('dda'+str(n));imm(0x99,0x200);add(74);e(0xc8,0xc8)
mark('dda0');e(0x60)
mark('flat');A16();e(0x60)
# Packed endpoint index selects both masks and a straight-line STA kernel.
mark('fill');e(0xa4,76)
dp(94);e(0x4a);mask(0x5555);save(84);dp(94);e(0x0a);mask(0xaaaa);e(0x05,84,0x45,94);save(90)
mark('row');dp(94);e(0x45,90);save(94)
e(0xc4,78);branch(0x90,'filled')
imm(0xb9,0x200);mask(0x7f00);save(82)
imm(0xb9,0x301);mask(127);e(0x0a,0x05,82,0xaa)
tbl(0xd78000);save(82);tbl(0xd88000);save(84);tbl(0xd98000);save(86)
e(0xbb);tbl(0xd48000);e(0xaa);imm(0x6c,86)
mark('skiprow');e(0xc8,0xc8);jump('row')
mark('filled');e(0x60)
words(1280,[257*(128>>(x%8)) for x in range(128)])
mark('line')
for a in [66,68]:
 dp(a);mask(255);save(a+10)
 dp(a);e(0xeb);mask(255);save(a+14)
for p in [76,80]:
 dp(p+2);sub(p);e(0x10,4,0x49,255,255,0x1a);save(p+8)
dp(84);e(0xc5,88);branch(0x90,'horizontalLine')
for horizontal in (False,True):
 if horizontal:mark('horizontalLine')
 major=76 if horizontal else 80;minor=80 if horizontal else 76
 dp(major);e(0xc5,major+2);branch(0xb0,'noswap'+str(horizontal))
 for p in [major,minor]:
  dp(p);e(0xa6,p+2);save(p+2);e(0x86,p)
 mark('noswap'+str(horizontal))
 dp(major+2);sub(major);e(0xeb);save(82+8)
 dp(minor+2);sub(minor);mask(255);e(0x05,90,0xaa)
 A8();tbl(0xd28000);save(74);tbl(0xd38000);save(75);A16()
 dp(minor);e(0xeb);imm(0x09,128);save(72)
 mark('plot'+str(horizontal))
 dp(73);mask(127);e(0x0a);save(94)
 dp(major);e(0x0a);save(92)
 e(0xa6,94 if horizontal else 92);tbl(0xd48000);save(86)
 e(0xa6,92 if horizontal else 94);tbl(0xd48500);save(90);tbl(0xd48100);add(86);e(0xaa)
 dp(90);imm(0x1d,4096);imm(0x9d,4096)
 dp(72);add(74);save(72);e(0xe6,major);dp(major+2);e(0xc5,major);branch(0x90,'plot'+str(horizontal))
 e(0x60)
def partial(tile,p):
 addr=4096+tile*16
 imm(0xbd,addr);e(0x45,94,0x25,p);imm(0x5d,addr);imm(0x9d,addr)
for l in range(16):
 for r in range(l,16):
  mark(f'span{l}_{r}');partial(l,82)
  if l+1<r:
   dp(94)
   for tile in range(l+1,r):imm(0x9d,4096+16*tile)
  if l!=r:partial(r,84)
  jump('skiprow')
tables=[bytearray() for j in range(3)]
for x in range(128):
 for end in range(128):
  l=x//8;r=(end-1)//8
  left=255>>(x%8);right=(255<<(7-(end-1)%8))&255
  if l==r:left&=right
  entry=labels[f'span{l}_{r}' if x<end else 'skiprow']
  for table,value in zip(tables,[left*257,right*257,entry]):table.extend(W(value))
for j,t in enumerate(tables):put(87+j,t)
# Mesh compiler emits immediates and indexed faces, no transformed vertices.
def box(x,y,z,w,h,d):
 pts=[(x+i*w,y+j*h,z+k*d) for k in (-1,1) for j in (-1,1) for i in (-1,1)]
 return pts,[[0,1,3,2],[4,6,7,5],[0,2,6,4],[1,5,7,3],[0,4,5,1],[2,3,7,6]]
def gem(n,w,h,d,phase=0):
 pts=[(round(w*cos(j*tau/n+phase)),0,round(d*sin(j*tau/n+phase))) for j in range(n)]+[(0,-h,0),(0,h,0)]
 return pts,[[j,(j+1)%n,n+k] for j in range(n) for k in [0,1]]
def combine(*items):
 pts=[];faces=[]
 for p,f in items:
  faces.extend([[a+len(pts) for a in face] for face in f]);pts.extend(p)
 return pts,faces
def terrain():
 pts=[(x*14,round(8+11*sin(x*1.6+z*.7)+5*cos(z*3)),z*14) for z in range(-2,3) for x in range(-2,3)]
 return pts,[[a,a+1,a+6] if k else [a,a+6,a+5] for a in range(20) if a%5!=4 for k in range(2)]
def globe():
 pts=[(0,-40,0),(0,40,0)]
 for j in [-1,0,1]:
  for i in range(8):pts.append((round((40-12*abs(j))*cos(i*pi/4)),j*28,round((40-12*abs(j))*sin(i*pi/4))))
 faces=[]
 for i in range(8):
  a=2+i;b=2+(i+1)%8
  faces.extend([[0,a,b],[a,b,b+8,a+8],[a+8,b+8,b+16,a+16],[a+16,b+16,1]])
 return pts,faces
ship=([(0,0,44),(-40,4,-23),(0,-12,-15),(40,4,-23),(0,10,-18),(0,0,-32)],[[0,1,2],[0,2,3],[0,4,1],[0,3,4],[1,5,2],[2,5,3],[1,4,5],[3,5,4]])
meshes=[box(0,0,0,24,24,24),box(0,0,0,25,25,25),gem(6,28,44,28),
 gem(4,41,17,35,pi/4),globe(),combine(box(-24,7,0,8,23,9),box(23,13,0,9,17,9),box(0,-4,0,10,34,11)),
 terrain(),ship,ship,combine(box(0,-12,0,31,20,12),box(0,21,0,26,7,19)),gem(5,33,41,33)]
# Morph in object space. Projection, culling and rasterization remain live.
coords={}
def track(vals):
 key=bytes(int(round(v))&255 for v in vals)
 if key not in coords:
  coords[key]=0x800+len(coords)*64
  put(84,key,coords[key])
 return 0xd48000+coords[key]
for i,(pts,faces) in enumerate(meshes,34):
 if i==43:
  pts=pts+[(-27,-28,-13),(20,-28,-13),(20,4,-13),(-27,4,-13),
   (24,-25,-13),(28,-25,-13),(24,-20,-13),(28,-20,-13),
   (-15,13,-8),(15,13,-8),(-15,13,-4),(15,13,-4),
   (-23,21,-20),(-34,25,-22),(-42,14,-15),(-31,-1,0)]+[(0,0,0)]*8

 mark('draw'+str(i));A16()
 dp(1);mask(255)
 if i in [34,39]:imm(0xc9,63);e(0x90,3);val(63)
 if i in [37,38,40,43]:mask(63)
 save(240)
 for j,pt in enumerate(pts):
  for axis,(p,v) in enumerate(zip([40,42,44],pt)):
   vals=None
   if i==34:vals=[v*min(1,f/44) for f in range(64)]
   if i==37:
    vals=[v*(.14+.86*abs(sin(f*pi/64))) if axis==1 else v*(1-.27*abs(sin(f*pi/64))) for f in range(64)]
   if i==38:vals=[v*(1+.11*sin(tau*f/64+pt[1]*.12+axis)) for f in range(64)]
   if i==39 and axis==1:vals=[30+(v-30)*min(1,max(0,(f-8*(j//8))/42)) for f in range(64)]
   if i==40 and axis==1:vals=[round(6+9*sin(pt[0]*.107+pt[2]*.06+tau*f/64)+6*cos(pt[2]*.15+tau*f/32)) for f in range(64)]
   if i==43 and j>=32:
    x,y,z=[-1+2*((j>>k)&1) for k in range(3)]
    vals=[(-3+8*(x*cos(q)+z*sin(q)),-12+7*y+3*(z*cos(q)-x*sin(q)),-14)[axis] for q in (tau*f/64 for f in range(64))]
   if vals is not None:
    e(0xa6,240);tbl(track(vals));mask(255)
   else:val(v)
   save(p)
   if i==41:
    dp(1);mask(255);e(0x4a);imm(0xc9,20);e(0xb0,13)
    e(0x38);imm(0xe9,20)
    if (j+p//2)%2:e(0x49,255,255,0x1a)
    else:e(0xea,0xea,0xea,0xea)
    e(0x18,0x65,p,0x85,p)
  imm(0xa0,2*j);call('vertex')
 if i==43:
  jump('model43')
  mark('screen')
  for a,b in [(16,17),(17,18),(18,19),(19,16),(20,21),(22,23)]+[(32+j,32+(j^bit)) for j in range(8) for bit in (1,2,4) if not j&bit]:
   dp(96+2*a);save(66);dp(96+2*b);save(68);call('line')
  e(0x60)
  mark('model43')
 if i==34:
  for a,b in sorted({tuple(sorted((a,b))) for f in faces for a,b in zip(f,f[1:]+f[:1])}):
   dp(96+2*a);save(66);dp(96+2*b);save(68);call('line')
  A8();e(0x6b);continue
 ordered=i in (39,40,43)
 if ordered:
  # Group order follows the projected depth of each center, in eight yaw sectors.
  groups=[list(range(j,j+6)) for j in range(0,len(faces),6)] if i!=40 else [[j] for j in range(len(faces))]
  for sector in range(8):
   dp(26)
   e(0x18);imm(0x69,8);mask(112);imm(0xc9,sector*16);branch(0xd0,f'order{i}_{sector}')
  for sector in range(8):
   mark(f'order{i}_{sector}');q=sector*pi/4
   def distance(group):
    v=np.mean([pts[a] for k in group for a in faces[k]],axis=0)
    return v[2]*cos(q)-v[0]*sin(q)
   for g in sorted(groups,key=distance,reverse=True):call(f'group{i}_{g[0]}')
   A8();e(0x6b)
 for k,face in enumerate(faces):
  if ordered and (i==40 or k%6==0):mark(f'group{i}_{k}')
  face=list(face)
  xyz=np.array([pts[a] for a in face])
  center=xyz.mean(axis=0)
  if i==39:center-=np.array([(-24,7,0),(23,13,0),(0,-4,0)][k//6])
  if i==43:center-=np.array([(0,-12,0),(0,21,0)][k//6])
  if i==40:center=np.array([0,1,0])
  if np.dot(np.cross(xyz[1]-xyz[0],xyz[2]-xyz[0]),center)>0:face.reverse()
  tag=f'back{i}_{k}'
  for j,a in enumerate(face[:3]):dp(96+2*a);save(58+2*j)
  call('area');branch(0x10,tag);branch(0xd0,tag)
  val(192);save(76);val(0);save(78)
  for a,b in zip(face,face[1:]+face[:1]):
   dp(96+2*a);save(66);dp(96+2*b);save(68);call('edge')
  colors=[0x00ff,0xffff,0xff00,0x55aa,0xaaff,0xff55]
  if i in [38,44]:
   # Object-space normals go through the live yaw and pitch rotations.
   normal=np.cross(xyz[1]-xyz[0],xyz[2]-xyz[0]);normal=normal/np.linalg.norm(normal)
   if np.dot(normal,xyz.mean(axis=0))<0:normal=-normal
   for a,v in enumerate(normal):val(round(48*v));save(40+a*2)
   mul(40,34);save(46);mul(44,32);sub(46);e(0x0a,0xeb);save(50)
   mul(42,38);save(46);mul(50,36);sub(46);e(0x0a,0xeb);mask(127);e(0x0a,0xaa);tbl(0xd48600)
  else:val(colors[([0,0,2,2,1,1][k%6] if i in [34,35,39,43] else (k*5+k//3)%6)])
  save(94);call('fill')
  if i==43 and k==0:call('screen')
  if i==43 and k==10:
   for a,b in [(24,25),(26,27),(28,29),(29,30),(30,31)]:
    dp(96+2*a);save(66);dp(96+2*b);save(68);call('line')
  mark(tag)
  if ordered and (i==40 or k%6==5):e(0x60)
 A8();e(0x6b)
for p,n in fix:code[p:p+2]=W(labels[n])
words(1536,[[0xff,0x55aa,0xff00,0xff55,0xffff][max(0,min(4,(-signed(j,128))//10))] for j in range(128)])
assert len(coords)*64<=0x1800
print('Tracks',len(coords))
print('Renderer bytes',len(code));put(86,code)
code,labels,fix=maincode,mainlabels,mainfix

banks={}
for i in range(N):
 mark('scene'+str(i));m=min(i,7);pal=[ink[0]]*256
 if i>=34 and i!=42:
  data=texture(7,pal);maps=b'';base=0;mask=1;pal[:16]=ink
 elif i<7:
  data,maps,base,mask=standard(m,pal)
 else:data=texture(8 if i==42 else i,pal);maps=b'';base=0;mask=3 if i==22 else 1
 slot=banks.setdefault(bytes(data),len(banks)+1);assert slot<24
 put(slot,data);dma(slot,0,32768,0x18,0)
 cap,oam=captions(i);cap=(bytes(2048) if show else cap);pal[193:196]=[ink[0],ink[7],ink[11]]
 pal[196]=ink[4]
 if i>=34:
  pal[33:36]=[ink[8],ink[10],ink[7]]
  for row in range(6):
   for j,col in enumerate(([11,4,7],[4,11,6],[6,3,7],[10,5,12])[i%4]):
    pal[row*4+j+1]=tuple(min(255,round(c*(1.13-row*.077))) for c in ink[col])
 colors=b''.join(W((r>>3)+((g>>3)<<5)+((b>>3)<<10)) for r,g,b in pal)
 aux=cap+oam+colors
 bank=24+i//10 if i<40 else 23;off=i%10*3200;put(bank,aux,off)
 dma(bank,off,2048,0x18,0x6000)
 wide(0x2102,0);dma(bank,off+2048,544,4)
 wr(0x2121,0);dma(bank,off+2592,512,0x22)
 if maps:put(28+i//4,maps,i%4*8192);dma(28+i//4,i%4*8192,8192,0x18,0x4000)
 wr(0x2105,m);wide(0x210b,base);wr(0x212c,mask+16)
 wr(0x2133,64 if i==22 else 0);wr(0x2130,int(i==19))
 wr(0x211a,{20:128,21:192}.get(i,0))
 wr(0x2131,129 if i==27 else 0)
 wr(0x2132,224)
 if i==27:
  wide(0x4340,0x3200);wide(0x4342,0xe000);wr(0x4344,0xde)
 wr(5,(32+3*(i-7) if i<23 else 96+2*(i-23)) if 7<=i<33 else 0)
 wr(8,96 if 7<=i<23 else 128 if i<23 else 192 if i==32 else 64)
 wr(9,1 if i==32 else 3 if i>=23 else 2)
 wr(10,248+(i-23)//2 if 23<=i<33 else 0);wr(11,64*((i-23)%2) if i>=23 else 0)
 wr(0x2123,3 if i>=23 else 0);wr(0x212e,1 if i>=23 else 0)
 system={41:6,24:5,27:0,30:1,22:2,32:3,33:4,25:3}.get(i)
 wr(12,0 if system is None else 254+system//4)
 if system!=None:
  wr(13,128+32*(system%4));dma(30,0,2560,0x18,0x6400)
 if i==33:wr(0x212c,16)
 if i>=34:
  wr(0x212e,0);wr(0x2123,0);wr(0x2105,0);wr(0x212c,19);wr(0x210b,16)
  at,size=panels[int(i==44)]
  dma(30,4096,2048,0x18,0x4000);dma(30,at,2048,0x18,0x4400)
  dma(30,at+2048,size,0x18,0x1000);dma(84,1024,16,0x18,0)
  wr(26,0 if i==43 else 11);wr(27,20 if i==40 else (124 if i==43 else 9));wr(28,0);wr(29,12);wr(30,0);wr(31,0)
  wr(8,180 if i!=42 else 240);wr(9,1)
  if i==42:
   dma(30,0,2560,0x18,0x6400)
   wr(26,0);wr(27,6)
 jump('init')
mark('init')
for j in range(4):
 wr(0x2107+j,64+4*j);pair(0x210d+j*2,0);pair(0x210e+j*2,0)
pair(0x211f,512);pair(0x2120,512)
wide(0x4310,0x1b03);wide(0x4320,0x1d03)
mark('loop')
e(0xa5,0,0xc9,34);branch(0x90,'live')
mark('sync')
e(0xad,0x12,0x42,0x30,0xfb,0xad,0x12,0x42,0x10,0xfb)
wr(0x420c,0);wr(0x2100,15)
if show:
 e(0xad,0x10,0x1e,0xf0,6,0xad,0x1a,0x1e);sta(0x2100)
e(0xa5,0,0xc9,34);branch(0x90,'present')
e(0xa5,5);branch(0xf0,'affine')
for j in range(4):
 e(0xa5,1)
 if j==0:e(0x4a,0x4a)
 if j==1:e(0x4a)
 if j==2:e(0x49,255)
 sta(0x210d+j*2);wr(0x210d+j*2,0)
jump('keys')
mark('live')
e(0x22,0,128,0xd6)
e(0xa5,0,0xc9,42);branch(0xf0,'sync')
# CPU perspective projection of eight gates into an OAM staging buffer.
for j in range(8):
 e(0xa5,31,0x49,255,0x18,0x69,j*16,0x29,127,0x18,0x69,32,0x85,19)
 for axis in range(2):
  for side in range(2):
   wr(0x4204,0)
   e(0xa5,26+axis,0x29,15,0x4a)
   if side:e(0x49,7)
   e(0x18,0x69,(10 if axis==0 else 7)+int(2*sin(j+axis)));sta(0x4205)
   e(0xa5,19);sta(0x4206)
   e(*([0xea]*9),0xad,0x14,0x42)
   if side==0:e(0x49,255,0x1a)
   e(0x18,0x69,124-axis*16,0x85,20+axis*2+side)
 for k in range(4):
  at=0x600+16*j+4*k
  e(0xa5,20+k%2);sta(at);e(0xa5,22+k//2);sta(at+1)
  wr(at+2,65 if j%2 else 64);wr(at+3,8)
jump('sync')
mark('present')
dma(0x7e,0x1000-32768,3072,0x18,8)
e(0xe6,28,0xa5,0,0xc9,42);branch(0xf0,'read')
wide(0x2102,128);dma(0,0x600-32768,128,4);wide(0x2102,0);jump('read')
mark('affine')
pair(0x210d,384);pair(0x210e,640)
e(0xa5,1,0x4a,0x29,15,0x0a,0x0a,0x0a,0x09,128)
sta(0x4313);e(0x09,4);sta(0x4323)
wr(0x4312,0);wr(0x4322,0)
e(0xa5,1,*([0x4a]*5),0x18,0x65,5);e(0x09,128);sta(0x4314);sta(0x4324)
e(0xa5,10);branch(0xd0,'plain')
wide(0x4330,0x2601);wr(0x4332,0)
e(0xa5,1,0x29,254,0x18,0x65,11,0x29,127,0x09,128);sta(0x4333)
e(0xa5,1,0x0a,0xa5,10,0x69,0);sta(0x4334)
e(0xa5,0,0xc9,27,0xd0,7);wr(0x420c,30);e(0x80,5);wr(0x420c,14);jump('keys')
mark('plain')
wr(0x420c,6)
mark('keys')
e(0xa5,12);branch(0xd0,'read')
wide(0x2102,128);wide(0x4300,0x0400);wr(0x4302,0)
e(0xa5,1,0x4a,0x85,25,0xa5,0,0xc9,41);branch(0xf0,'particleIndex')
e(0xa5,25,0xc9,31,0x90,2,0xa9,31,0x85,25)
mark('particleIndex');e(0xa5,25,0x29,31,0x05,13);sta(0x4303)
e(0xa5,12);sta(0x4304);wide(0x4305,256);wr(0x420b,1)
wide(0x2102,0)
mark('read')
if show:
 e(0xad,0x10,0x1e);branch(0xd0,'manual')
 e(0xad,0x14,0x1e,0xc9,45);branch(0x90,'enterworld')
 e(0xc5,0);branch(0xf0,'switch')
 e(0xa5,0,0xc9,34);branch(0x90,'autolive');jump('tick')
 mark('autolive');jump('keepPitch')
 mark('switch');e(0x85,0);jump('load')
 mark('enterworld');e(0x22,0,128,0xda);wr(0,7);jump('load')
 mark('manual')
e(0xad,0x12,0x42,0x29,1,0xd0,0xf9,0xa5,4,0x49,255,0x2d,0x19,0x42,0x85,6,0xad,0x19,0x42,0x85,4)
def key(mask,label):
 e(0xa5,6,0x29,mask);branch(0xf0,label)
e(0xa5,0,0xc9,34);branch(0x90,'livekeys')
e(0xc9,23);branch(0xb0,'normal');e(0xc9,34);branch(0x90,'normal')
e(0xa5,4,0x29,96,0xc9,96);branch(0xd0,'nine')
mark('normal')
e(0xa5,4,0x29,160,0xc9,160);branch(0xd0,'unlock')
e(0xa5,0,0xc9,34);branch(0x90,'moviebuttons')
key(8,'fast');key(4,'slow');mark('moviebuttons');key(1,'next');key(2,'prev');key(16,'pause');key(32,'seven')
jump('tick')
mark('livekeys')
e(0xad,0x18,0x42,0x29,64);branch(0xd0,'no10')
e(0xa5,4,0x29,32);branch(0xd0,'no10')
e(0x22,0,128,0xda);wr(4,32);jump('load')
mark('no10')
key(1,'next');key(2,'prev');key(32,'seven');key(16,'pause')
for button,p,op in [(8,26,0xe6),(4,26,0xc6),(128,27,0xe6),(64,27,0xc6)]:
 e(0xa5,4,0x29,button,0xf0,4,op,p,op,p)
e(0xa5,0,0xc9,40);branch(0xf0,'keepPitch')
e(0xa5,27,0xc9,5,0xb0,2,0xa9,5,0xc9,30,0x90,2,0xa9,29,0x85,27)
mark('keepPitch')
# L/R dolly. Z offset is bounded, even while animation is held.
e(0xad,0x18,0x42,0x29,32,0xf0,2,0xe6,29,0xad,0x18,0x42,0x29,16,0xf0,2,0xc6,29)
e(0xa5,29,0xc9,255,0xd0,2,0x64,29,0xc9,33,0xd0,2,0xc6,29)
e(0xa5,7,0xd0,2,0xe6,31)
e(0xa5,7);branch(0xf0,'loop')
e(0xa5,4,0x29,204);branch(0xf0,'loop')
e(0xa5,0,0xc9,42);branch(0xd0,'advance');e(0xc9,40);branch(0xd0,'yawonly');e(0xc9,43);branch(0xd0,'television')
e(0xe6,26,0xa5,28,0x29,1,0xd0,2,0xe6,27)
jump('advance')
mark('television');e(0xa5,28,0x29,3);branch(0xf0,'advance');e(0xa5,1,0xc9,90,0x90,5,0xe6,26);jump('advance');e(0xc6,26);jump('advance')
mark('yawonly');e(0xe6,26);jump('advance')
mark('tick')
e(0xa5,7);branch(0xf0,'loop')
e(0xa5,0,0xc9,42);branch(0xd0,'advance');e(0xc9,34);branch(0x90,'delay');e(0xc9,32);branch(0xf0,'advance')
e(0xe6,14,0xa5,14,0x29,3);branch(0xf0,'loop')
jump('advance')
mark('delay');e(0xe6,16,0xa5,16,0xc9,12);branch(0xf0,'loop');wr(16,0)
mark('advance')
e(0xe6,1,0xa5,1,0xc5,8);branch(0xf0,'loop')
wr(1,0);e(0xe6,2,0xa5,2,0xc5,9);branch(0xf0,'loop')
if show:
 e(0xad,0x10,0x1e);branch(0xf0,'loop')
jump('next')
mark('fast');e(0xa5,1,0x18,0x69,8,0xc5,8);branch(0x90,'wrap');e(0x85,1);jump('loop')
mark('wrap');wr(1,0);jump('loop')
mark('slow');e(0xa5,1,0x38,0xe9,8);branch(0xb0,'wrap');e(0x85,1);jump('loop')
mark('unlock');e(0xa5,0,0xc9,23);branch(0x90,'loop');wr(0,23);jump('load')
mark('nine');wr(0,34);jump('load')
mark('next');e(0xe6,0,0xa5,0,0xc9,23);branch(0xd0,'reset');e(0xc9,34);branch(0xd0,'reset');e(0xc9,N);branch(0xf0,'load');mark('reset');wr(0,0);jump('load')
mark('prev');e(0xc6,0);branch(0x30,'load');wr(0,22);jump('load')
mark('seven');wr(0,7);jump('load')
mark('pause');e(0xa5,7,0x49,1,0x85,7);jump('loop')
for p,n in fix:code[p:p+2]=W(labels[n])
# Shared voxel volume: [z,y,x], low nibble for even x.
vol=np.zeros((32,32,32),np.uint8)
for y in range(32):
 for x in range(32):
  vol[:3,y,x]=5;vol[3:7,y,x]=1;vol[7:10,y,x]=2;vol[10,y,x]=14
  if (x-12)**2+(y-12)**2<32:vol[6:10,y,x]=0
  if (x-18)**2+(y-16)**2<20:vol[6:10,y,x]=0
  if 2<=x<=6 and 20<=y<=28:vol[11:14,y,x]=4
  if (x==7 and 18<=y<=30) or (x==1 and 19<=y<=29) or (x<8 and y in [19,29]):vol[11:15,y,x]=1
  if (x-24)**2+(y-23)**2<44:
   vol[10,y,x]=1
   if x%4!=0 and y%4!=0:
    h=13+((x//4*3+y//4*5)%7);vol[11:h,y,x]=15;vol[h,y,x]=6
  if ((x*39+y*7)%19)<6:vol[25+(x+y)%3,y,x]=8
for z in range(3,11):
 for y in range(2,11):
  for x in range(2,11):
   q=(x-6)**2+(y-6)**2+(z-7)**2
   if q<16:vol[z,y,x]=0 if q<8 else 11
for z in range(12,22):
 for y in range(2,13):
  for x in range(18,29):
   r=hypot(x-23,z-16)
   if r<1.5 or y in [5,9] and (2.3<r<4.5 or x==23 or z==16):vol[z,y,x]=6 if y==5 else 15
vol[7,12,16]=1;vol[7,12,17]=11;vol[7,12,18:21]=6
vol[7,12,13:16]=0
vol[11,15,13:17]=6;vol[12,15,13]=9;vol[11,16,16]=3;vol[11,17,16]=10
vol[12,17,15]=12;vol[11,18,14]=7
# 1 stone 2 strata 3 sand 4 water 5 lava 6 wood 7 ice 8 vapor
# 9 ember 10 bomb 11 crystal 12 seed 13 accent 14 turf 15 metal
flat=vol.ravel();put(91,(flat[::2]+16*flat[1::2]).tobytes())
base=list(map(rgb,'080d24 686084 b65c50 ffc762 237edf ff451a d08a54 87ffff a69cbb ff8924 f03868 34ffd2 8bfd63 ffffbb 59ad75 4269a4'.split()))
palette=base[:]
for mult in [.42,.72,1.3,1.7]:
 palette.extend([tuple(min(255,int(c*mult)) for c in col) for col in base])
put(91,b''.join(W((r>>3)+((g>>3)<<5)+((b>>3)<<10)) for r,g,b in palette),16384)
art=Image.new('L',(128,128));d=ImageDraw.Draw(art)
for k in range(1,16):
 for style in range(8):
  x=k*8;y=style*8
  d.rectangle((x,y,x+7,y+7),k)
  if style==0:
   d.polygon([(x,y+3),(x+3,y+5),(x+7,y+3),(x+7,y+7),(x+3,y+7),(x,y+6)],k+32)
   d.polygon([(x,y+2),(x+3,y),(x+7,y+2),(x+3,y+4)],k+48)
   d.line((x+4,y+5,x+4,y+7),k+16)
  elif style==1:
   d.rectangle((x,y,x+7,y+7),k+32);d.line((x,y,x+7,y),k+48);d.point((x+2,y+4),k+16)
  elif style==2:d.rectangle((x,y,x+7,y+7),k+16)
  elif style==3:d.rectangle((x,y,x+7,y+7),k+32)
  elif style==4:d.line((x,y,x+7,y),k+48)
  elif style==5:d.rectangle((x,y,x+7,y+7),k+48)
  elif style==6:d.rectangle((x,y,x+7,y+7),k+64)
  else:d.rectangle((x,y,x+7,y+7),outline=13)
for n in range(32,128):
 x=n%16*8;y=(8+n//16)*8;d.text((x,y),chr(n),font=font(10),anchor='lt',fill=13)
for j in range(3):
 x=8*j;d.rectangle((x,64,x+7,71),outline=13 if j==0 else 11)
 if j==0:d.point((x+4,68),13)
put(92,b''.join(planar(a,8) for a in tiles(art)))
# Isometric painter order. Relative cell offsets, projected tile indices.
iso=[]
for diag in range(-12,13):
 for dx in range(-7,8):
  dy=diag-dx
  if abs(dy)>7:continue
  iso.append((dx+dy*32,2*(16+dx-dy+(11+diag//2)*32)))
for turn in range(4):
 def orient(o):
  x=(o+16)%32-16;y=(o-x)//32
  return [o,32*x-y,-o,-32*x+y][turn]
 put(94,b''.join(W(orient(o))+W(p) for o,p in iso),20480+turn*1024)
# Shading ramp for Orrery, subtract equal fixed RGB from background only.
ramp=bytes([240])+bytes(224+min(12,round(12*((112-y)/84)**2)) for y in range(112))+bytes([240])+bytes(224+min(12,round(12*((y-112)/84)**2)) for y in range(112,224))+bytes([0])
put(94,ramp,24576)

# 4 cardinal frusta. Nearest wall via super-sampled column rays.
for direction,(fx,fy) in enumerate([(1,0),(0,1),(-1,0),(0,-1)]):
 table=bytearray()
 for u in range(32):
  for n in range(1,17):
   lateral=round((u-15.5)*n/20)
   table+=W(n*(fx+fy*32)+lateral*(fy-fx*32))
 put(93,table,2048+direction*1024)
put(93,b''.join(W(max(1,min(9,round(10/(1+n))))) for n in range(16)),6144)
# Photonic data
def pixel(r,g,b):
 return (int(max(0,min(7,r)))<<5)+(int(max(0,min(7,g)))<<2)+int(max(0,min(3,b)))
def pack(col):
 return W(sum(int(min(31,max(0,v))+.49)<<(5*j) for j,v in enumerate(col)))
normalpal=b''.join(pack(((j>>5)*4.4,(j//4%8)*4.4,(j%4)*10.3)) for j in range(256))
put(21,normalpal,0)
put(19,b''.join(planar(np.full((8,8),i,dtype=np.uint8),8) for i in range(256)))
glyph=Image.new('L',(128,64));pen=ImageDraw.Draw(glyph)
for n in range(32,128):pen.text((n%16*8,n//16*8),chr(n),font=font(10),anchor='lt',fill=255)
put(19,b''.join(planar(a,8) for a in tiles(glyph)),16384)
Y,X=np.mgrid[-64:64,-64:64];R=np.hypot(X,Y);angle=np.arctan2(Y,X)
seal=Image.new('L',(128,128));p=ImageDraw.Draw(seal)
p.text((64,43),'XI',font=font(52),anchor='mt',fill=12)
for j in range(11):
 q=tau*j/11
 p.line([(64+r*cos(q),64+r*sin(q)) for r in [41,54]],6,4)
for radius in (36,56,60):p.ellipse((64-radius,64-radius,64+radius,64+radius),outline=5,width=2)
from PIL import ImageFilter
for idx,z in enumerate([np.asarray(seal.filter(ImageFilter.GaussianBlur(1.5)))+.18*np.sin(X*.8+Y*.5)+.3*np.cos(R*.7),np.sqrt(np.maximum(0,55**2-R**2))+2*np.sin(5*angle+R*.16)]):
 ny,nx=np.gradient(z)
 normal=(np.clip(np.round(-nx*3.5),-7,7)+7)+15*(np.clip(np.round(-ny*3.5),-7,7)+7)+1
 normal[R>(61 if idx==0 else 55)]=0
 put(20,b''.join(planar(a,8) for a in tiles(Image.fromarray(normal.astype(np.uint8)))),idx*16384)
for k in range(64):
 q=tau*k/32;pal=bytearray()
 for n in range(256):
  x=((n-1)%15-7)/3.5;y=((n-1)//15-7)/3.5;z=1/sqrt(1+x*x+y*y);x*=z;y*=z
  diffuse=max(0,.91*(x*cos(q)+y*sin(q))+.4*z)
  if k<32:
   spec=max(0,.55*(x*cos(q)+y*sin(q))+.83*z)**18
   col=[1+24*diffuse+23*spec,1+19*diffuse+25*spec,3+13*diffuse+23*spec]
  else:
   h=cos(q)*2*x*z+sin(q)*2*y*z;v=2*z*z-1
   c=4+18*abs(v)+8*sin(h*9+v*4)+(12 if -.1<h<.12 else 0)
   col=[c*.85,c*.97,c+5]
  pal+=pack([0,0,0] if n==0 else [31,31,31] if n==255 else col)
 put(22,pal,512*k)
 if k>=32 and k%2==0:
  for j,tint in enumerate([(1.32,.89,.36),(1.28,.58,.38),(.64,1.02,1.28)]):
   block=bytearray()
   for n in range(256):
    v=int.from_bytes(pal[n*2:n*2+2],'little')
    block+=pack([((v>>(5*c))&31)*tint[c] for c in range(3)]) if n!=255 else W(32767)
   put(84,block,0x2000+j*8192+(k-32)*256)
# Baked light fields, indexed by time or operator.
for scene in [2,3,5,6]:
 for frame in range(16):
  f=tau*frame/16;data=bytearray()
  for y in range(20):
   for x in range(32):
    u=x-15.5;v=y-9.5;r=hypot(u,v)
    if scene==2:
     d=hypot(u-7*sin(f),v-1.3*cos(f));glow=exp(-abs(r-7)*.55)
     col=(.6+7*glow,.4+4*glow,1.4*glow)
     if r<7:col=(7,6,2)
     if d<6.4:col=(0,.3,.5)
    if scene==3:
     t=u+v*.35+3*sin(f);a=sin(t*.74+v*.55);b=sin(t*.74-v*.55)
     col=(4+3*a,2+2*b,2-a*b)
     if abs(a)<.21 or abs(b)<.21 or x%10==0:col=(0,0,0)
     if y>13:col=(2+2*a,1+b,1.5+b)
    if scene==5:
     c=(sin(.7*u+f+.25*v)+sin(v+2*f+sin(u*.55)))**6/16
     col=(c,3.5+c-v*.26,2+c-v*.12)
     if hypot(u-8*cos(f),v-3*sin(f))<2:col=(5,7,2)
    if scene==6:
     l=1.1+4*exp(-hypot(u-6*sin(f),v+9)/10)
     col=(l*1.35,l*1.25,l*.55)
     if u< -11+v*.25:col=(l*1.6,.7,.3)
     if u>11-v*.25:col=(.5,l*1.5,.6)
     if abs(u)<5 and y<2:col=(7,7,3)
     if y>=14 and abs(u-3)<10:col=(1,1,.5)
     if -9<u<-1 and 4<y<16:col=(5 if u<-6 else 3,3,1)
     if 2<u<10 and 10<y<18:col=(3,5 if y<13 else 3,2)
    data+=bytes([pixel(*col)])
  j=[2,3,5,6].index(scene)*16+frame
  if scene==2:
   # Two circular windows. Outside the luminous disc hide BG1.
   # Inside the occulting body clip the main screen to black.
   data=bytearray([47,0,255,255,0,255])
   for line in range(-63,64):
    a=round(sqrt(max(0,63**2-line**2)))
    h=line-6
    b=round(sqrt(max(0,55**2-h*h)))
    u=128+round(61*sin(f))
    data+=bytes([128-a,128+a,u-b if b else 255,u+b if b else 0])
   data+=bytes([49,0,255,255,0,0])
  put(94+j//32,data,j%32*640)
put(21,b''.join(W((j-64)**2) for j in range(128)),512)
put(21,b''.join(W(round(sqrt(j))) for j in range(256)),768)
put(21,b''.join(W(min(7,j//n)) for n in range(1,33) for j in range(256)),1280)

# Separate contributions for the interactive room. Each byte is a signed RGB332 delta.
for layer in range(6):
 plane=bytearray()
 for y in range(20):
  for x in range(32):
   u=x-15.5;v=y-9.5
   left=u< -11+v*.25;right=u>11-v*.25
   obj=(-9<u<-1 and 4<y<16) or (2<u<10 and 10<y<18)
   floor=y>13 and not obj
   delta=[-36 if not(left or right or obj or (y<2 and abs(u)<5)) else 0,
    72 if floor and (abs(u-3)<10) else 0,
    (32 if u<0 else 4) if not (left or right or obj) and 6<abs(u)<10 and y<14 else 0,
    -36 if floor and (y==19 or abs(u)>11) and abs(u-3)>=10 else 0,
    (32 if u<0 else 4) if y>17 and 2<abs(u)<8 else 0,
    4 if y>13 and abs(u-3)<10 and not obj else 0][layer]
   plane+=W(delta)
 put(95,plane,0x5000+layer*1280)
for f in range(10):
 a=Image.new('L',(32,20),1);d=ImageDraw.Draw(a)
 for r in range(17,9,-1):d.ellipse((16-r,13-r,16+r,13+r),[37,41,5,1][r%4])
 d.ellipse((7,4,25,21),1)
 d.polygon([(4,19),(10,15),(24,15),(29,19)],11)
 for j in range(6):
  x=9+(f+3*j)%13;d.line((x,16+j%3,x+2,16+j%3),27)
 d.polygon([(10,11),(13,7),(15,11),(12,14)],59)
 d.polygon([(13,7),(15,11),(12,14)],19)
 d.ellipse((18,6,26,14),33,outline=146)
 for j in range(8):
  q=j*pi/4+(f-1)*pi/16
  d.line((22,10,22+5*cos(q),10+5*sin(q)),251 if f>=4 else 109)
 d.point((22,10),255)
 if f:
  d.polygon([(9,0),(11,0),(14,11),(11,11)],249)
  d.line((10,0,12,10),255)
  if f>=2:
   for j,c in enumerate([224,28,15]):d.line((13,11,14+j*2,17),c)
  if f>=3:d.line((18,17,22,10),255)
  for j in range(8):d.point((8+(j*f)%6,(j*5+f)%10),255)
 put(94,a.tobytes(),25088+640*f)
# The Sublime. Hand-designed indexed skyline, animated objects on a second plane.
evening='0b102a 171d40 28335a 484470 885681 c8687b f08972 ffb073 ffda90 fff0ba 102138 17405b 30708a 54acac a3e1cf fff5e5'
morning='111e3c 214261 3b6380 5685a3 78a7bb 96c8cd b6e1d9 d8ecda ffda99 fffad8 122844 1c495c 378395 6cc2b1 fff2a1 ffffff'
def citypal(s):return b''.join(pack([c/8 for c in rgb(x)]) for x in s.split())
city=Image.new('L',(256,224));p=ImageDraw.Draw(city)
rng=random.Random(11)
for y in range(224):
 col=min(7,2+y//17) if y<129 else max(1,5-(y-129)//9)
 p.line((0,y,255,y),col)
for j in range(28):
 x=rng.randrange(256);y=rng.randrange(9,86);p.line((x,y,x+rng.randrange(7,50),y),min(8,3+y//17))
sky=city.copy()
p.ellipse((151,48,196,93),9)
for y in range(77,94,4):p.line((148,y,200,y),7)
roof=[]
for x in range(0,256,8):
 h=rng.randrange(86,118);roof.append(h);p.rectangle((x,h,x+7,128),4)
for j in range(260):
 x=rng.randrange(256);y=rng.randrange(130,185);p.line((x,y,x+rng.randrange(2,14),y),rng.choice([6,8]) if abs(x-171)<(y-117)*.57 else rng.choice([2,3,11,12]))
for x,w,h in [(0,24,49),(26,18,81),(46,16,64),(61,19,98),(83,19,75),(107,12,94),(213,16,69),(232,24,40),(200,12,91)]:
 p.rectangle((x,h,x+w,129),2);p.rectangle((x+w-5,h,x+w,129),3)
 p.line((x,h,x+w,h),8);p.line((x+4,h,x+4,h-9),2)
 for j in range(h+4,127,5):
  for a in range(x+2,x+w-5,4):p.rectangle((a,j,a+1,j+1),rng.choice([1,1,5,8,9]))
 p.rectangle((x,131,x+w,148),2)
 for _ in range(8):
  a=rng.randrange(x,x+w);y=rng.randrange(132,148);p.line((a,y,a+3,y),rng.choice([3,4,7]))
for x in [32,102,210]:
 p.rectangle((x-2,102,x+2,142),1)
for x in range(257):
 y=119-int(17*((x-156)/54)**2) if 102<=x<=210 else 112
 p.point((x,y),10)
 if x%6==0:p.line((x,y,x,121),10)
p.rectangle((0,121,255,124),10);p.line((0,121,255,121),8)
p.rectangle((0,180,255,223),0)
for y in [182,186,195,209]:p.line((0,y,255,y),1)
for x in range(0,256,16):
 p.line((x,164,x,180),10,2)
p.line((0,164,255,164),10,2)
for x in [23,228]:
 p.rectangle((x-1,123,x+1,183),0);p.ellipse((x-5,116,x+5,128),8);p.ellipse((x-3,117,x+3,125),9)
p.rectangle((93,168,160,179),1);p.rectangle((91,179,162,182),2);p.line((93,168,160,168),5);p.line((92,180,161,180),4)
for x in [96,154]:p.rectangle((x,182,x+3,190),10)
for x in [4,195]:
 p.line((x,177,x+33,177),13,2)
def person(p,x,y,scarf):
 p.ellipse((x-4,y-17,x+4,y-9),1,outline=5);p.polygon([(x-4,y-9),(x+3,y-9),(x+7,y+7),(x-6,y+7)],2,outline=scarf);p.line((x-3,y+5,x+3,y+5),1)
 p.line((x-4,y-7,x+4,y-7),scarf,2);p.line((x+3,y-6,x+6,y+1),scarf)
 p.line((x+1,y-17,x+4,y-14),8)
def tiledata(pic):
 cache={bytes(64):0};gfx=bytearray(32);layout=bytearray(2048)
 for j,a in enumerate(tiles(pic)):
  key=a.tobytes()
  if key not in cache:cache[key]=len(cache);gfx+=planar(a,4)
  layout[j*2:j*2+2]=W(cache[key])
 return gfx,layout
gfx,layout=tiledata(city);print('City',len(gfx)//32);assert len(gfx)<=30720
# Reuse skyline tiles for a setting disc. Keep the morning map untouched.
lookup={bytes(gfx[i:i+32]):i//32 for i in range(0,len(gfx),32)}
sunmaps=bytearray()
for phase in range(48):
 shift=round(phase*63/47)
 frame=sky.copy();brush=ImageDraw.Draw(frame)
 brush.ellipse((151,48+shift,196,93+shift),9)
 for yy in range(77,118,4):
  for xx in range(151,197):
   if frame.getpixel((xx,yy))==9:brush.point((xx,yy),7)
 for xx in range(144,200):
  h=roof[xx//8]
  frame.paste(city.crop((xx,h,xx+1,120)),(xx,h))
 for tile in tiles(frame.crop((144,48,200,120))):
  key=planar(tile,4)
  if key not in lookup:
   if len(gfx)==768*32:gfx+=bytes(64*32) # BG3 constellation
   lookup[key]=len(gfx)//32;gfx+=key
  sunmaps+=W(lookup[key])
 sunmaps+=bytes(2)
print('Sun tiles',len(gfx)//32,'roof',roof[18:25])
assert len(gfx)<=30720 and len(sunmaps)==6144
assert not any(rom[7*32768+0x4000:7*32768+0x6000])
put(7,sunmaps,0x4000)
put(31,layout+gfx)
# BG2 overlay. Glyph offset zero / actors from 128 / moving lamps at 400.
atlas2=Image.new('L',(128,64));g=ImageDraw.Draw(atlas2)
# Indexed tiles require binary coverage. Keep a six-row ascent plus two descender rows.
face=font(10)
for n in range(32,128):
 glyph=Image.new('L',(8,8))
 pen=ImageDraw.Draw(glyph);pen.fontmode='1'
 pen.text((1,6),chr(n),15,face,anchor='ls')
 atlas2.paste(glyph,(n%16*8,n//16*8))
assert set(atlas2.tobytes())=={0,15}
overlay=bytearray(b''.join(planar(a,4) for a in tiles(atlas2)))
for j in range(18):
 actor=Image.new('L',(24,32));pen=ImageDraw.Draw(actor)
 if j==17:
  pen.ellipse((4,19,19,26),6);pen.polygon([(4,24),(4,16),(9,20),(13,17),(12,24)],7);pen.point((7,21),0)
 else:
  person(pen,12,19,13 if j==16 else 7)
  if j<16:
   # Tilt an extruded silhouette through XW, with a slight phase lag per row.
   a=np.asarray(actor);b=np.zeros_like(a)
   for y,x in zip(*np.nonzero(a)):
    q=max(0,min(pi/2,(j-y*.075)*.125))
    for w in [-1,0,1]:
     xp=round(12+((x-12)*cos(q)-w*sin(q))*42/(42+(x-12)*sin(q)))
     if j<15:b[y,xp]=a[y,x] if w==0 else 9 if j>7 else 6
   actor=Image.fromarray(b)
 overlay+=b''.join(planar(a,4) for a in tiles(actor))
for j in range(12):
 a=Image.new('L',(8,8));d=ImageDraw.Draw(a)
 if j==0:d.rectangle((0,4,7,7),1);d.line((0,5,6,5),9)
 elif j<9:
  for x in range(8):d.point((x,(x*x+j)%8),14)
 else:d.line((1,4,6,4),15);d.line((4,1,4,6),15)
 overlay+=planar(np.asarray(a),4)
put(91,overlay,0x4200)
put(91,citypal(evening)+citypal(morning),0x7600)
twilight='040617 080b21 101737 232954 393267 663a72 864779 ad506b ff925e ffdb86 080b21 10204b 265c87 50b0cf 92e6ed ffeacf'
for k in range(64):
 mix=(1-cos(pi*k/63))/2
 put(91,b''.join(pack([(x*(1-mix)+y*mix)/8 for x,y in zip(rgb(a),rgb(b))]) for a,b in zip(evening.split(),twilight.split())),0x7640+32*k)
# A high-priority BG3 constellation, tiled once with animated plane bytes.
const=bytearray(2048)
for j in range(120):
 p=((2+j//12)*32+10+j%12)*2
 const[p:p+2]=W(8193+j)
put(95,const,0x7000)

# Exact 11-cube adjacency. One Givens turn per unordered pair of axes.
vertices=np.array([[1 if v>>i&1 else -1 for i in range(11)] for v in range(2048)],float)
edges=[(v,v^(1<<i),i) for v in range(2048) for i in range(11) if not v>>i&1]
assert len(edges)==11264
axes=[(i,j) for i in range(11) for j in range(i+1,11)]
# A fixed orthonormal camera with nonzero screen weight on every axis.
t=np.arange(11)*tau/11
camera=np.column_stack([np.cos(t)*sqrt(2/11),np.sin(t)*sqrt(2/11),np.ones(11)/sqrt(11)])
assert np.allclose(camera.T@camera,np.eye(3))
# Hold the graph fixed across every cue, including the test's initial pose.
# A central 4-cube and eleven paths from complementary antipodes.
selection=set()
for u,v,k in edges:
 if v<16:selection.add((u,v))
for j in range(11):
 u=(j*157+49)%2048
 for step in range(11):
  v=u^(1<<((j+step*3)%11));selection.add(tuple(sorted((u,v))));u=v
def project11(coords):
 view=coords@camera
 xy=view[:,:2]/(4.4+view[:,2:3]*.45)
 xy=xy*37/np.max(np.abs(xy))+[48,40]
 pic=Image.new('L',(96,80));pen=ImageDraw.Draw(pic)
 for u,v in sorted(selection):pen.line([tuple(xy[u]),tuple(xy[v])],1)
 return pic
rise=bytearray()
for dim in range(3,11):
 q=np.arange(dim)*2.39996
 basis=np.column_stack([np.cos(q),np.sin(q),np.cos(2*q)])
 xyz=vertices[:1<<dim,:dim]@basis
 uv=xyz[:,:2]/(10+xyz[:,2:]*.6)
 uv=uv*(23+dim*1.35)/np.max(np.abs(uv))+[48,40]
 card=Image.new('L',(96,80));g=ImageDraw.Draw(card)
 for u,v,axis in edges:
  if v<1<<dim and (dim<7 or u<16 or (v*13+u*7)%max(1,2**(dim-6)+1)==0):
   g.line([tuple(uv[u]),tuple(uv[v])],1)
 rise+=b''.join(np.packbits(a,axis=1).tobytes() for a in tiles(card))
Path('rise.dat').write_bytes(rise)
Path('string.dat').write_bytes(bytes(axis*2 for pair in axes for axis in pair))
previous=project11(vertices)
deltas=[]
for f,(i,j) in enumerate(axes):
 q=.37+.17*sin(f*.47)
 vertices[:,[i,j]]=vertices[:,[i,j]]@np.array([[cos(q),sin(q)],[-sin(q),cos(q)]])
 pic=project11(vertices)
 changed=int(np.count_nonzero(np.array(pic)!=np.array(previous)))
 assert changed>0
 deltas.append(f'{f},{i},{j},{changed}');previous=pic
 blob=b''.join(np.packbits(a,axis=1).tobytes() for a in tiles(pic))
 put(85 if f<34 else 93,blob,960*f if f<34 else 0x1900+(f-34)*960)
Path('rotation-audit.csv').write_text('cue,axis_i,axis_j,pixels_changed\n'+'\n'.join(deltas)+'\n')
print('Fixed edges',len(selection))
# SPC700 driver, loaded by the IPL. DSP BRR samples are native 32 kHz.
pitches=[round(4096*220*2**(j/11)/500) for j in range(11)]
def brr(sound):
 out=bytearray()
 for i in range(0,len(sound),16):
  block=sound[i:i+16]
  shift=max(0,min(12,ceil(log2(max(1,np.max(np.abs(block))/7)))))
  q=np.rint(block/(1<<shift)).clip(-8,7).astype(int)&15
  out.append(shift*16+(3 if i+16==len(sound) else 0))
  out.extend(bytes(((q[::2]<<4)+q[1::2]).astype(np.uint8)))
 return out
spc=bytearray()
def emit(*v):spc.extend(v)
def mov(dp,n):emit(0x8f,n&255,dp)
def dsp(reg,n):mov(0xf2,reg);mov(0xf3,n)
dsp(0x6c,0x20);dsp(0x5c,255);dsp(0x5d,8)
for addr,n in [(0x0c,75),(0x1c,75),(0x2c,28),(0x3c,28),(0x0d,61),(0x6d,0xd0),(0x7d,3),(0x4d,255),(0x0f,127)]:
 dsp(addr,n)
for j in range(1,8):dsp(j*16+15,0)
for i in range(8):
 for reg,n in [(0,45+i%3*10),(1,64-i%3*10),(4,0),(5,0x8b),(6,0xc7)]:
  dsp(i*16+reg,n)
dsp(0x6c,0);dsp(0x5c,0)
emit(0xe4,0xf4,0xc4,0);mov(0xf4,123)
loop=len(spc)
emit(0xe4,0xf4,0x64,0,0xf0,250,0xc4,0)
def back():emit(0xe4,0,0xc4,0xf4,0x5f,*W(0x200+loop))
for j in range(16):
 emit(0xe4,0xf7,0x68,j,0xd0,0);q=len(spc)-1
 slot=j%8
 dsp(0x5c,0);dsp(slot*16+4,(5 if slot in (0,4) else 6 if slot in (2,6) else 1) if j>=8 else slot%2)
 dsp(slot*16+5,0x8f if j>=8 else 0x8b)
 dsp(slot*16+6,0x8f if j>=8 else 0xc7)
 for k in [2,3]:
  mov(0xf2,slot*16+k);emit(0xe4,0xf3+k,0xc4,0xf3)
 dsp(0x4c,1<<slot);back()
 spc[q]=len(spc)-q-1
# KOF bitmap from the score, allowing separate string releases.
emit(0xe4,0xf7,0x68,253,0xd0,0);q=len(spc)-1
mov(0xf2,0x5c);emit(0xe4,0xf5,0xc4,0xf3);back();spc[q]=len(spc)-q-1
emit(0xe4,0xf7,0x68,254,0xd0,0);q=len(spc)-1
dsp(0x5c,255);back();spc[q]=len(spc)-q-1
for j in range(8):
 pitch=4096 if j<3 else pitches[j+3]
 dsp(j*16+4,2+j if j<3 else j%2)
 dsp(j*16+2,pitch);dsp(j*16+3,pitch>>8)
dsp(0x5c,0);dsp(0x4c,255);back()
print("driver",len(spc));assert len(spc)<1536
spc=spc.ljust(0x640,b'\0')
for j in range(7):
 loc=len(spc)+512;spc[1536+4*j:1540+4*j]=W(loc)*2
 if j<2:
  q=tau*np.arange(64)/64
  wave=15600*(np.sin(q)+.31*np.sin(q*2)+(.24 if j else .08)*np.sin(q*5)+.08*np.sin(q*9))
 else:
  n=6144;q=tau*np.arange(n)/n
  wave=sum(9300*np.sin(q*round(220*2**(k/11)*n/32000)) for k in (2*j-4,2*j-3))
 if j>=5:
  # One-shot bass drum and struck wire, with a silent loop block.
  t=np.arange(2048)/32000
  noise=np.random.default_rng(j).normal(size=len(t))
  if j==5:wave=24000*np.sin(tau*(53*t+1.8*(1-np.exp(-130*t))))*np.exp(-55*t)+1600*noise*np.exp(-280*t)
  else:wave=16000*sum(np.sin(tau*500*h*(1+.0004*h*h)*t)*np.exp(-(35+8*h)*t)/h for h in range(1,8))+2200*noise*np.exp(-250*t)
  wave[-16:]=0
  spc[1538+j*4:1540+j*4]=W(loc+1143)
 spc+=brr(wave)
print('APU',len(spc));assert len(spc)<0x3a00
put(21,spc,0x4600)
Path('score.inc').write_text('APULEN='+str(len(spc))+'\nscore:\n'+''.join(f' .word {pitches[i]},{pitches[j]} ; {i} {j}\n' for i,j in axes))
Path('pairs.csv').write_text('cue,axis_i,axis_j,pitch_i,pitch_j\n'+''.join(f'{n},{i},{j},{pitches[i]},{pitches[j]}\n' for n,(i,j) in enumerate(axes)))


# A tiny repeated lattice for the two perspective passages.
foam=Image.new('L',(128,64),1);brush=ImageDraw.Draw(foam)
for x in range(0,128,16):
 for y in range(0,64,16):
  brush.rectangle((x,y,x+15,y+15),outline=2)
  brush.rectangle((x+4,y+4,x+11,y+11),outline=3 if (x+y)%32 else 12)
  brush.point((x+7,y+7),9)
put(19,b''.join(a.tobytes() for a in tiles(foam)),24576)
put(92,np.tile(np.arange(128,dtype=np.uint8).reshape(8,16),(16,8)).tobytes(),16384)
# Twelve NTSC refreshes per score subdivision. Cuts and notes share the same row.
logo=Image.new('L',(256,224));pen=ImageDraw.Draw(logo)
for y,line,typeface,sz,color in [(59,'THE SUBLIME','georgia.ttf',22,15),(109,'Some Additional Modes','georgia.ttf',15,9),(168,'A Super Nintendo Demonstration','georgia.ttf',12,14)]:
 face=ImageFont.truetype(typeface,sz)
 pen.fontmode="1"
 pen.text((128,y),line,font=face,anchor='mm',fill=color)
letters,lettermap=tiledata(logo)
assert len(letters)<=8192 and len(code)<0x5400
put(0,lettermap+letters,0x5400)
extras=Image.new('L',(128,48));pp=ImageDraw.Draw(extras)
for i in range(4):
 x=i*16
 pp.rectangle((x,0,x+15,15),1)
 pp.line((x,0,x+15,0),7)
 pp.rectangle((x+1,2,x+14,12),6 if i%2==0 else 8)
 pp.line((x+7,1,x+7,14),2)
 if i<2:
  for k in [4,11]:
   pp.ellipse((x+k-1,5,x+k+1,7),1);pp.rectangle((x+k-2,8,x+k+2,12),1)
   if i:pp.line((x+k-2,10,x+k+2,7),10)
for i in range(4):
 x=64+8*i
 pp.ellipse((x+2,1,x+4,3),7)
 pp.line((x+3,4,x+3,6),14)
 pp.point((x+2+i%2,7),9);pp.point((x+4-i%2,7),9)
for i in range(4):
 x=96+i*8
 pp.rectangle((x+2,2,x+4,4),[3,6,8,9][i])
for j in range(4):
 x=j*24
 for k in range(6):
  u=x+4+3*k+(j+k)%2
  pp.line((u,20+k*2,u+2,20+k*2),[5,6,3,2][j])
for j in range(16):
 x=j*8
 pp.point((x+j%8,40+(j*3)%8),15)
Path('extraart.dat').write_bytes(b''.join(planar(a,4) for a in tiles(extras)))

cuts=[(254,16),(0,12),(1,12),(4,8),(6,8),(7,8),(8,12),(10,8),(11,8),(13,8),(16,8),(17,8),(20,8),(23,8),(24,8),(25,8),(26,8),(27,16),(28,8),(29,8),(30,8),(31,8),(32,44),
(34,8),(35,4),(36,4),(37,4),(38,4),(39,4),(40,4),(41,8),(42,8),(43,16),
(45,12),(46,8),(47,8),(48,8),(49,12),(50,16),(51,8),(52,12),(53,8),(55,8),(56,12),(57,8),(58,8),(59,8),(60,8),(61,8),(62,12),(63,16),(64,16)]
score=bytearray()
for cut,length in cuts:
 for n in range(length):
  k=len(score)//4;bar=k//16;step=k%16
  root=[0,-4,3,-2,0,5,-6,-1][bar%8]
  motifs=[[0,7,11,14,7,10,3,7,0,6,10,14,18,11,10,3],[3,10,14,18,11,6,3,0,-4,3,14,10,3,6,11,18],[0,-1,3,6,10,11,14,21,18,17,14,10,7,3,0,-4],[7,11,6,10,3,0,-1,6,0,14,18,21,17,14,7,6]]
  lead=motifs[(bar//2)%4][step]
  note=root+lead
  if step%4==0:note=root-11+(0 if step%8==0 else 7)
  elif step%4==2:note=root+[7,10,14,6][step//4]
  elif bar%3==2:note+=7
  if 34<=cut<45:note+=3 if step%4 else -3
  if 45<=cut<55:note-=4
  voiceid=k%8
  if (cut==254 and step%4) or (cut>=55 and step%2) or (cut<7 and step%2):voiceid=255
  pitch=round(1802*2**(note/11))
  if voiceid!=255 and 7<=cut<55:
   if step in (0,8) or (step==12 and bar%4==3):voiceid=8;pitch=3200 if step==0 else 3920
   elif step in (2,6,10,14):voiceid=10 if step%8==2 else 14;pitch*=2
   elif step%4==1:voiceid=3;pitch=round(901*2**(root/11))
   elif step%4==3:voiceid=13
  score+=bytes([cut])+W(pitch)+bytes([voiceid])
score+=bytes([65,0,0,255])*32
Path('play.dat').write_bytes(score)
wave=bytearray()
for f in range(32):
 wave+=bytes([127,0,0,0x80+35])+b''.join(W(round((1+f/6)*sin(y*.51+f*tau/32)+2*sin(y*.19-f*.4))%256) for y in range(35))+bytes([63,0,0,0])
Path('ripple.dat').write_bytes(wave)
print('Score rows',len(score)//4)

import subprocess
subprocess.run(['bin/ca65.exe','ten.s','-o','ten.o'],check=True)
subprocess.run(['bin/ld65.exe','-C','ten.cfg','ten.o','-o','ten.bin'],check=True)
put(90,Path('ten.bin').read_bytes())

put(0,code);put(0,(b'LIVE 9' if direct else b'THE SUBLIME').ljust(21)+bytes([48,0,12,0,1,0,0])+W(65535)+W(0),0x7fc0)
put(0,W(32768),0x7ffc);s=sum(rom)&65535;put(0,W(~s)+W(s),0x7fdc)
Path('Performance.sfc' if show else 'Live9.sfc' if direct else 'TheSublime.sfc').write_bytes(rom)




print(len(banks),len(code))
