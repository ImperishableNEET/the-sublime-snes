exec(open('verify.py').read().split('go(198);tap')[0].replace(",'TheSublime'",",'Performance'"))
openmovie('Performance',2)
seen=set()
order=[]
pics=[]
for i in range(12500):
 go()
 sceneid=mem(0x1e14)
 if sceneid==254 or order:
  if not order or order[-1]!=sceneid:order.append(sceneid)
 if sceneid not in seen:
  print(i,sceneid,flush=True);seen.add(sceneid)
 if i%225==120:pics.append(im.copy())
 if sceneid==65 and mem(176)==2:break
expected=list(dict.fromkeys(Path('play.dat').read_bytes()[::4]))
print(order,expected)
check(order==expected,'complete score sequence')
check(mem(176)==2,'automatic cut reaches declaration')
go(80)
for _ in range(3):tap(8);go(60)
check(mem(176)==3,'fold')
for i in range(6200):
 go()
 if i%250==20:pics.append(im.copy())
 if mem(176)==8:break
check(mem(176)==8,'morning')
go(1690)
closemovie()
sheet=Image.new('RGB',(1280,140*((len(pics)+7)//8)))
for j,pic in enumerate(pics):sheet.paste(pic.resize((160,140),0),(j%8*160,j//8*140))
sheet.save('../audit.png')
samples=np.frombuffer(b''.join(snd),'<i2').astype(float)
print('peak',abs(samples).max(),'clipped',sum(abs(samples)>=32767),'rms',np.sqrt((samples*samples).mean()))

