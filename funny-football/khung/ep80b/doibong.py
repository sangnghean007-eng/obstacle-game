# doibong.py: chạy MỘT lần sau khung.py; may-thumon-1 cần bóng trắng dán trước
import numpy as np,cv2,subprocess
from PIL import Image
from bongmau import *
J={'may-thumon-1':(1,[(320,377,50)]),'may-thumon-2':(1,[(385,222,38)]),'may-thumon-3':(1,[(306,378,106)]),
 'may-thumon-4':(1,[(64,808,65),(14.3,611.5,37.3,0),(4,533,20),(62,551,27),(444,565,29),(468,651,44),(384,736,54),(452,800,73)]),
 'may-hull-1':(0,[(339,180,25)]),'may-hull-2':(0,[(344,156,47)])}
R=[]
for n,(w,L) in J.items():
    a=np.asarray(Image.open(f'mau/{n}.jpg')).astype(np.float32); g=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32); P=[tinh(g,x*1.5,y*1.5,r*1.5,*(d or [9])) for x,y,r,*d in L]; print(n,[tuple(round(float(v)) for v in p) for p in P])
    for i,p in enumerate(P): a=ve(a,*p,w,i*1.9+.5,tren=[P[7]] if n[-1]=='4' and i==6 else ())
    o=np.clip(a,0,255).astype(np.uint8); Image.fromarray(o).save(f'mau/{n}.jpg',quality=95); R.append(cv2.resize(o,(400,711),interpolation=cv2.INTER_AREA))
Image.fromarray(np.hstack(R)).save('/tmp/x.jpg')
