import ctypes as C, numpy as np,sys
from PIL import Image
d=C.CDLL('./snes9x_libretro.dll')
u=C.c_uint;p=C.c_void_p
callbacks=[]
def cb(n,r,*a):
 def bind(f):
  c=C.CFUNCTYPE(r,*a)(f);callbacks.append(c);getattr(d,'retro_set_'+n)(c)
 return bind
@cb('environment',C.c_bool,u,p)
def env(n,data):
 if n==10:return True
 return False
@cb('video_refresh',None,p,u,u,C.c_size_t)
def video(data,w,h,pitch):
 global im
 if not data:return
 a=np.frombuffer(C.string_at(data,pitch*h),'<u2').reshape(h,-1)[:,:w]
 im=Image.fromarray(np.stack([a>>8&248,a>>3&252,a<<3&248],2).astype('uint8')).resize((512,448),0)
cb('audio_sample',None,C.c_short,C.c_short)(lambda *a:None)
cb('audio_sample_batch',C.c_size_t,p,C.c_size_t)(lambda p,n:n)
cb('input_poll',None)(lambda:None)
key=-1
cb('input_state',C.c_short,u,u,u,u)(lambda port,dev,index,id:int(port==0 and (id==key or key==96 and id in (10,11,2) or key==97 and id in (9,2) or key==98 and id in (1,2) or key==99 and id in (0,2))))
d.retro_init()
class Game(C.Structure):_fields_=[('path',C.c_char_p),('data',C.c_char_p),('size',C.c_size_t),('meta',C.c_char_p)]
data=open('RotarySeven.sfc','rb').read()
g=Game(b'RotarySeven.sfc',data,len(data),None)
assert d.retro_load_game(C.byref(g))
sheet=Image.new('RGB',(1024,1344))
for j in range(12):
 for f in range(205 if len(sys.argv)>1 else 33):
  key=99 if j==1 and f==0 else 7 if j and f==0 else -1
  d.retro_run()
  if len(sys.argv)>1 and f>=13 and f%2:sys.stdout.buffer.write(im.tobytes())
 sheet.paste(im.resize((256,224),0),(j%4*256,j//4*224))
sheet.save('sheet.png')




