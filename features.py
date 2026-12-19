exec(open('verify.py').read().split('go(198);tap')[0])
go(198);tap(99);tap(98);tap(97)
for i in range(5):tap(3)
a=7+24*32+12*1024
def cells():return [[cell(x+32*y+1024*z) for x in range(5,12)] for y in [24] for z in (11,12,13)]
go(30);print(cells());check(cell(a)==1 and cell(a+1)==0,'sealed reservoir')
tap(0);go(60);print(cells())
check(any(cell(a+x-1024)==4 or cell(a+x)==4 for x in range(1,5)),'water crosses breach')
tap(96);tap(3)
sheet=Image.new('RGB',(1024,896))
def snap(i):
 sheet.paste(im.resize((256,224),0),(i%4*256,i//4*224))
for j in range(4):
 snap(j);tap(8)
for i in range(2,10):
 tap(3);go(25);snap(2+i)
 if i==4:tap(8);go(10);check(mem(0x13fc)==255 and mem(0x1600)==63,"receiver recombined RGB")
 if i==5:tap(8);go(8,11)
 if i==6:
  for keyid in [11,10,9,8,1,0]:tap(keyid)
  check(mem(200)==3,'six separate switches')
 if i==9:tap(0);go(40);snap(12)
tap(3);go(125);snap(13);tap(3);go(90);snap(14);tap(3);go(40);snap(15)
sheet.save('../a.png')

