# khung sau khung thanh (K6-7): tranh Z-Image + san cua K6-2, bong trung cot, cot rung, luoi truoc ong kinh
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; k=1.875
f=cv2.resize(cv2.imread('/tmp/w/sau2.png'),(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(f,(0,0),2); f=np.clip(f*1.7-b*.7,0,255).astype(np.uint8)
P=lambda l:np.array([[x*k,y*k] for x,y in l],np.int32)
g=f.copy()
# bo vach cheo ben phai, noi dai vach goal
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[P([(483,880),(560,808),(580,800),(580,845),(505,893),(484,900)])],1)
sr=np.roll(g,(int(-95*k)),0); mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]; g=(g*(1-mm)+sr*mm).astype(np.uint8)
cv2.fillPoly(g,[P([(481,899),(580,912),(580,923),(481,909)])],(238,242,242),cv2.LINE_AA)
# bo vach thua giua vach 5,5 m va 16,5 m: chep co ngay duoi
xx=np.arange(W); yl=(593+ (616-593)*(xx/W))*k
Y_=np.arange(H)[:,None]; d_=Y_-yl[None]; mv=np.clip(1-(np.abs(d_)-11)/4,0,1); ke0=np.zeros((H,W),np.uint8); cv2.fillPoly(ke0,[P([(440,100),(484,100),(484,912),(440,912)]),P([(136,588),(196,588),(200,640),(136,640)])],1); mv=(mv*(1-ke0))[...,None]; g=(g*(1-mv)+np.roll(g,-34,0)*mv).astype(np.uint8)
cv2.fillPoly(g,[P([(200,493),(244,491),(244,509),(200,511)])],(238,240,242)); cv2.line(g,tuple(P([(200,511.5)])[0]),tuple(P([(244,509.5)])[0]),(20,24,20),3,cv2.LINE_AA)
# co cung mau voi K6-2
hh=cv2.cvtColor(g,cv2.COLOR_BGR2HSV).astype(np.float32); co=((hh[...,0]>32)&(hh[...,0]<75)&(hh[...,1]>70)); mc=cv2.GaussianBlur(co.astype(np.float32),(0,0),1.2)[...,None]; h2=hh.copy(); h2[...,0]=h2[...,0]*.35+41*.65; h2[...,1]*=.86; h2[...,2]*=.74; g=(g*(1-mc)+cv2.cvtColor(h2.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)*mc).astype(np.uint8)
# nen: san K6-2 (chanlop n: da xoa nguoi, mo)
n=np.load('/tmp/v8/chanlop.npz')['n']; M=np.float32([[1,0,0],[0,1,-588]])            # mep bang o ~1560 -> 970
import sys
y=int(478*k); src=n[620:620+850]; nen=cv2.resize(src,(W,y)) 
ke=np.zeros((H,W),np.uint8); cv2.fillPoly(ke,[P([(0,118),(470,86),(481,92),(481,912),(445,912),(445,124),(0,157)])],1)
for x,yy,r in ((347,482,11),(422,482,13),(545,480,14)): cv2.ellipse(ke,(int(x*k),int(yy*k)),(int(r*.72*k),int(r*k)),0,0,360,1,-1)
tr=np.zeros((H,W),np.float32); tr[:y]=1; tr[y:y+6]=np.linspace(1,0,6)[:,None]; tr=tr*(1-cv2.GaussianBlur(ke.astype(np.float32),(0,0),1)); full=np.vstack([nen,np.repeat(nen[-1:],H-y,0)])
g=(g*(1-tr[...,None])+full*tr[...,None]).astype(np.uint8)
# so 37 ha xuong cho du cho in ten; bo vet trang sot quanh dau va canh cot
R_=(slice(1215,1420),slice(150,360)); v=g[R_].astype(np.float32); lum=v.min(2); m37=np.clip((lum-60)/120,0,1); _,lb,st,_=cv2.connectedComponentsWithStats((lum>90).astype(np.uint8)); giu=np.isin(lb,[q for q in range(1,len(st)) if st[q,4]>900]).astype(np.uint8); m37*=cv2.dilate(giu,np.ones((5,5)))
_d=cv2.dilate(giu,np.ones((9,9)))[...,None]; v=v*(1-_d)+np.array([1,1,1])*_d; m2=np.roll(m37,24,0); m2[:24]=0; g[R_]=(v*(1-m2[...,None])+244*m2[...,None]).astype(np.uint8)
for y0,y1,x0,x1 in ((1112,1142,244,276),(1112,1142,352,378),(1138,1160,815,834)):
    q=g[y0:y1,x0:x1]; mm=cv2.dilate(((q.min(2)>150)).astype(np.uint8),np.ones((7,7))); up=g[y0-34:y1-34,x0:x1]; q[mm>0]=up[mm>0]
# ten tren lung
i=Image.new('L',(700,160)); d=ImageDraw.Draw(i); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',110); d.text((350,80),'BOUNOU',font=F,fill=255,anchor='mm'); t=np.array(i).astype(np.float32)/255; s=88/520
M=cv2.getRotationMatrix2D((350,80),-13,s); M[0,2]+=266-350; M[1,2]+=1229-80; a=cv2.warpAffine(cv2.GaussianBlur(t,(0,0),.4/s),M,(W,H))[...,None]*.95; g=(g*(1-a)+240*a).astype(np.uint8)
cv2.imwrite('/tmp/v8/goc/K6-7.png',g); cv2.imwrite('/tmp/v8/z.jpg',cv2.resize(g,(648,1152),interpolation=cv2.INTER_AREA))
