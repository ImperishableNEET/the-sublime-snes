from pathlib import Path
import subprocess as sp,struct,hashlib,json
exec(Path('extra.py').read_text().split('sheet=')[0].replace('RotarySeven','TheSublime'))
d.retro_get_memory_data.restype=p
base=d.retro_get_memory_data(2)
def mem(a):return C.c_uint16.from_address(base+a).value
def cell(a):
 return (C.c_ubyte.from_address(base+65536+a//2).value>>(a%2*4))&15
def stage():return mem(0)&255
def check(b,msg):
 assert b,(msg,stage(),mem(32),mem(96),mem(176))
 print('PASS',msg,flush=True)
snd=[]
cb('audio_sample_batch',C.c_size_t,p,C.c_size_t)(lambda data,n:snd.append(C.string_at(data,n*4)) or n)
a=(C.c_double*6)()
d.retro_get_system_av_info(C.byref(a))
fps,sr=a[3],a[4]
print('AV',fps,sr)
movie=None;frame=0
def openmovie(name,skip):
 global movie,frame,factor,clip
 factor=skip;frame=0;clip=name;snd.clear()
 movie=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','512x448','-r',str(fps/skip),'-i','-','-an','-vcodec','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',name+'.mp4'],stdin=sp.PIPE)
def closemovie():
 global movie
 movie.stdin.close();assert movie.wait()==0;movie=None
 Path('track.pcm').write_bytes(b''.join(snd))
 sp.run(['ffmpeg','-loglevel','error','-y','-i',clip+'.mp4','-f','s16le','-ar',str(round(sr)),'-ac','2','-i','track.pcm','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','../outputs/'+clip+'.mp4'],check=True)
def go(n=1,k=-1):
 global key,frame
 key=k
 for _ in range(n):
  d.retro_run()
  if movie:
   if frame%factor==0:movie.stdin.write(im.tobytes())
   frame+=1
def tap(k):
 go(5,k);go(6)
def save(name):im.save(name+'.png')
go(198);tap(98);check(stage()==7,'9 chord outside 8 does not unlock')
tap(99);check(stage()==23,'8');tap(98);check(stage()==34,'9')
if 'bench' in sys.argv:
 tap(7);tap(3);go(8);obs=im.tobytes();go(12);check(obs==im.tobytes(),'hold')
 go(9,4);go(3);check(obs!=im.tobytes(),'live yaw');obs=im.tobytes()
 go(7,0);go(3);check(obs!=im.tobytes(),'live pitch')
 go(9,10);check(mem(29)>12,"live dolly");tap(3);tap(6)
 openmovie('Live9',1)
 table=[];pictures=[]
 for i in range(34,45):
  n=0;cnt=0;prev=None
  while stage()==i:
   go();n+=1
   x=mem(28)&255
   if x!=prev:cnt+=1;prev=x
   if n==17:pictures.append(im.copy())
   assert n<1000
  table.append([i,n,cnt,round(fps*cnt/n,1)])
  print('rate',table[-1],flush=True)
 closemovie()
 sheet=Image.new('RGB',(1024,672))
 for j,pic in enumerate(pictures):sheet.paste(pic.resize((256,224),0),(j%4*256,j//4*224))
 sheet.save('../outputs/Live9.png')
 Path('metrics.json').write_text(json.dumps(table))
 check(stage()==0,'Mode 9 wrap')
 sys.exit()
tap(97);check(mem(32)==0 and mem(7680)==0xcafe,'10')
if 'world' in sys.argv:
 openmovie('MatterAndLight',2)
 for i in range(10):
  check(mem(32)==i,'Mode 10 chapter '+str(i+1))
  go(85)
  if i==7:
   a=mem(38);check(cell(a)==1,'wall in front')
   tap(9);tap(9);check(mem(34)==0,'iso')
   tap(0);check(cell(a)==0,'isometric dig')
   go(30);tap(9);go(25);check(mem(34)==1 and cell(a)==0,'same opening in walk')
   go(1,4);go(6);check(mem(36)==a,'walk into opening')
   tap(9);go(35);check(mem(34)==2 and cell(a)==0,'same void in slice')
   tap(8);check(cell(mem(38))==1,'place')
  if i==9:go(355)
  else:tap(3)
 tap(96)
 for i in range(10):
  check(mem(96)==i,'Mode 11 chapter '+str(i+1))
  if i==0:go(25);tap(8);go(75,7)
  if i==4:tap(8);go(30);tap(4)
  if i==7:
   go(50);print('rays tests reflected',mem(110),mem(112),mem(114))
   check(mem(114)>0,'secondary rays')
   tap(7);check(mem(116)==1,'camera')
  go(780 if i==8 else 115)
  if i==8:check(mem(106)==32,'32 spp')
  if i==9:tap(0);go(295)
  else:tap(3)
 closemovie();tap(2);check(mem(32)==9,'11 exit');tap(2);check(stage()==34,'10 exit');tap(2);check(stage()==7,'9 exit')
 sys.exit()
tap(96)
for i in range(9):tap(3)
check(mem(96)==9,'Let there be light')
tap(0);go(15)

