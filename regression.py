exec(open('verify.py').read().split('go(198);tap')[0])
go(198)
for i in range(34):
 if i==23:tap(99)
 check(stage()==i,'scene '+str(i))
 n=0
 while stage()==i:
  go();n+=1;assert n<900
 if i==22:check(stage()==0,'main wrap')
check(stage()==0,'8 wrap')
for name in ['Live9.sfc','TheSublime.sfc']:
 data=Path(name).read_bytes()
 check(len(data)==4194304 and sum(data)%65536==int.from_bytes(data[32734:32736],'little'),name+' checksum')
