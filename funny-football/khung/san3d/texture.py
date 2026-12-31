# python3 texture.py old-trafford-dem-mua-ngang.png ra.png : phóng 4 lần, bỏ mưa trên trời, in chữ lên biển
import sys,cv2,numpy as np; sys.path.insert(0,'/mnt/project-files/mu-sunderland/sau-tran/lam-lai/may-khop')
from tach import phong
from PIL import Image,ImageDraw,ImageFont
im=cv2.imread(sys.argv[1])[...,::-1][:786].copy(); H,W=im.shape[:2]
sky=im[:150].astype(float); g=np.linspace(0,1,150)[:,None,None]*np.array([10,14,20])+np.array([7,11,24]); lum=sky.max(2)
thin=cv2.morphologyEx(lum.astype('u1'),cv2.MORPH_OPEN,np.ones((3,3)))
m=(lum<95)&(np.arange(150)[:,None]<128); sky[m]=np.broadcast_to(g,sky.shape)[m]; im[:150]=sky.clip(0,255)
o=phong(im[...,::-1])[...,::-1]; p=Image.fromarray(o); d=ImageDraw.Draw(p); y0,y1=749*4,784*4; d.rectangle([0,y0,W*4,y1],fill=(200,34,38)); d.line([0,y0,W*4,y0],fill=(25,20,24),width=10); d.line([0,y1-2,W*4,y1-2],fill=(25,20,24),width=12)
F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',s)
def tuyet(cx,cy,R):
    for a in range(6):
        c,q=np.cos(a*np.pi/3+np.pi/6),np.sin(a*np.pi/3+np.pi/6); d.line([cx,cy,cx+c*R,cy+q*R],fill=(250,246,238),width=6)
        for e,l in((.5,.34),(.78,.24)):
            for s in(-1,1): b=a*np.pi/3+np.pi/6+s*np.pi/3.2; d.line([cx+c*R*e,cy+q*R*e,cx+c*R*e+np.cos(b)*R*l,cy+q*R*e+np.sin(b)*R*l],fill=(250,246,238),width=5)
cy=(y0+y1)//2+2
for k in range(8):      # biển chúc mừng thật của Old Trafford 30/12/2026, ba dòng
    x=k*1024+632; d.text((x,cy-40),"Season's Greetings",font=F(36),fill=(250,246,238),anchor='mm'); d.text((x,cy-2),'from everyone at',font=F(22),fill=(250,246,238),anchor='mm'); d.text((x,cy+36),'Manchester United',font=F(36),fill=(250,246,238),anchor='mm'); tuyet(k*1024+120,cy,48)
p.save(sys.argv[2]); print(p.size)
