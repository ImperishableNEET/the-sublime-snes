exec(open('verify.py').read())
stay='stay' in sys.argv
if not stay:openmovie('TheSublime',2)
tap(3)
go(38)
check(mem(7682)==0xadc1,'SPC700 IPL upload')
def until(addr,value,n=4000):
 for j in range(n):
  if mem(addr)==value:return j
  go()
 raise RuntimeError((addr,value,mem(addr)))
if stay:tap(3);tap(3)
else:
 print('Evening',until(176,1))
 print('Presences',until(176,2))
check(mem(176)==2,'Declaration')
go(55)
if stay:tap(0)
else:
 for j in range(3):
  tap(8);go(62)
  check(mem(182)==j+1,'Declaration '+str(j+1))
check(mem(180)==int(stay),'fork')
until(176,4)
if stay:
 tap(3)
else:
 print('Aftermath',until(176,5))
until(176,5)
go(80);save('planeA');go(76);save('planeB')
if stay:
 go(244);go(1,3)
else:
 poses=[];table=[];old=mem(186)&255
 for _ in range(1600):
  go()
  if (mem(186)&255)!=old:
   if len(table)>=55:break
   old=mem(186)&255
   table.append([frame,mem(184),old,len(snd)])
  if mem(178)==8 and mem(184)==len(poses):
   poses.append(np.array(im)[::2,::2,0]>100)
  if mem(184)==55:break
 expected=[]
 for f in range(55):
  at=85*32768+f*960 if f<34 else 93*32768+0x1900+(f-34)*960
  expected.append(np.unpackbits(np.frombuffer(data[at:at+960],dtype=np.uint8)).reshape(10,12,8,8).transpose(0,2,1,3).reshape(80,96))
 print("pose check",len(poses),[sum(np.count_nonzero(p[y:y+80,80:176]!=q) for p,q in zip(poses,expected)) for y in [70,71,72,73]])
 check(len(poses)==55 and all(np.array_equal(p[71:151,80:176],q) for p,q in zip(poses,expected)),"55 exact projected rasters")
 print('Cues' ,table[:3],table[-3:])
 check([v[1] for v in table]==list(range(55)),'55 sequential cue IDs')
 check(all(b[0]-a[0]==24 for a,b in zip(table,table[1:])),'24 frame spacing')
 check(all((b[2]-a[2])%256==2 for a,b in zip(table,table[1:])),'2 APU events per cue')
 Path('cue_frames.json').write_text(json.dumps(table))
colors=set()
for j in range(370):
 go()
 if mem(184)<128:
  ar=np.asarray(im)[::16,::16,:].reshape(-1,3).astype(int)>>3
  colors.update((ar[:,0]*1024+ar[:,1]*32+ar[:,2]).tolist())
 if mem(184)==128:break
print('palette observed',len(colors))
go(148)
start=len(snd)
go(245)
chord=np.frombuffer(b''.join(snd[start:]),'<i2').reshape(-1,2).mean(1)
spec=np.abs(np.fft.rfft(chord*np.hanning(len(chord))))
freq=np.fft.rfftfreq(len(chord),1/sr)
for i in range(11):
 f=220*2**(i/11)
 ix=np.nonzero(abs(freq-f)<4)[0]
 k=ix[np.argmax(spec[ix])]
 print('string',i,'peak',round(freq[k],2),'dB',round(20*np.log10((spec[k]+1)/max(spec)),2))
go(22);until(176,8);go(145);go(15,7);go(20,6)
go(450);save('morning')
go(1060);save('quiet')
print('quiet peak',np.max(np.abs(np.frombuffer(b''.join(snd[-70:]),'<i2'))))
if not stay:go(202);closemovie()
tap(2);go(20);check(mem(32)==0,'morning exit')
tap(96)
for i in range(10):tap(3)
go(50);check(mem(176)==0 and mem(178)<100,'warm replay')



