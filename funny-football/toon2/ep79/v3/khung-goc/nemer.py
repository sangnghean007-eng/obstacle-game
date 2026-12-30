# goc cao cu sut cua Al-Nemer: lat cu sut M10-B, in lai so 30, da sang hon
import cv2,numpy as np,os,shutil,sys
from PIL import Image,ImageDraw,ImageFont
import glob
F=[l for l in open('m10b.py').read().split('\n')]
fp=sys.argv[1]
def chu(t,h):
    f=ImageFont.truetype(fp,200); b=f.getbbox(t); im=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8)); ImageDraw.Draw(im).text((4-b[0],4-b[1]),t,font=f,fill=255); a=np.array(im); return cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=3).astype(np.float32)/255
shutil.rmtree('nm',ignore_errors=True); os.makedirs('nm'); prev=None
for n in range(8,40):
    o=cv2.imread(f't4/{134+n:03d}.jpg')[:,::-1].copy(); h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV)
    y=((h[...,0]>18)&(h[...,0]<30)&(h[...,1]>140)&(h[...,2]>130)).astype(np.uint8); y[:700]=0; y[1330:]=0; c,_=cv2.findContours(cv2.morphologyEx(y,cv2.MORPH_CLOSE,np.ones((35,35))),cv2.RETR_EXTERNAL,2); c=max(c,key=cv2.contourArea); X,Y,Wd,Hd=cv2.boundingRect(c); s=np.zeros(y.shape,np.uint8); cv2.drawContours(s,[c],-1,1,-1); s=cv2.erode(s,np.ones((17,17)))
    b=((h[...,0]>95)&(h[...,0]<130)&(h[...,1]>60)&(h[...,2]>25)&(s>0)).astype(np.uint8); n_,l,st,ct=cv2.connectedComponentsWithStats(cv2.dilate(b,np.ones((3,13)))); 
    I=max(range(1,n_),key=lambda i:st[i,4]*(st[i,3]>40)); cur=np.array([st[I,0]+st[I,2]/2,st[I,1]+st[I,3]/2]); prev=cur if prev is None else prev*.3+cur*.7; q=(prev[0]+12,prev[1]-97,prev[0],prev[1],-.045)
    zz=np.zeros_like(b); zz[int(q[1])-34:int(q[1])+34,int(q[0])-86:int(q[0])+86]=1; b=np.maximum(b,((h[...,2]<175)&(zz>0)).astype(np.uint8))
    w=cv2.dilate(b,np.ones((11,11))); x0,x1,y0,y1=X,X+Wd,Y,Y+Hd; o[y0:y1,x0:x1]=cv2.inpaint(o[y0:y1,x0:x1],w[y0:y1,x0:x1],5,cv2.INPAINT_TELEA)
    for t,hh,cx,cy in (('ALNEMER',27,q[0],q[1]),('30',72,q[2],q[3])):
        a=chu(t,hh); hh,ww=a.shape; M=cv2.getRotationMatrix2D((ww/2,hh/2),-np.degrees(np.arctan(q[4])),1); M[:,2]+=[cx-ww/2,cy-hh/2]; a=cv2.warpAffine(a,M,(1080,1920))[...,None]; o=(o*(1-a*.93)+np.array([140,60,22])*a*.93).astype(np.uint8)
    v=o[250:470,380:660].copy(); hv=v.max(2); tm=(hv<62).astype(np.uint8); tm=cv2.morphologyEx(tm,cv2.MORPH_CLOSE,np.ones((21,21))); tm[:40]=0; tm[150:]=0; lt=((hv>105)&(cv2.erode(tm,np.ones((13,13)))>0)&(v.max(2).astype(int)-v.min(2)<60)).astype(np.uint8); ld=cv2.dilate(lt,np.ones((7,17))); n_,l,st,ct=cv2.connectedComponentsWithStats(ld); yy,xx=np.nonzero(tm); cx0=np.median(xx) if len(xx) else 0; J=[i for i in range(1,n_) if st[i,4]>250]; ps=np.zeros((0,2)); 
    if J: j=min(J,key=lambda i:abs(ct[i][0]-cx0)-st[i,4]/40); ps=np.argwhere((lt>0)&(l==j))
    if len(ps)>60:
        y0_,x0_=np.percentile(ps,3,axis=0).astype(int)-5; y1_,x1_=np.percentile(ps,97,axis=0).astype(int)+6; v[y0_:y1_,x0_:x1_]=v[y0_:y1_,x0_:x1_][:,::-1].copy(); o[250:470,380:660]=v
    # da sang hon
    h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); k=((h[...,0]<17)&(h[...,1]>75)&(h[...,2]>45)&(h[...,2]<225)); k[:680]=0; k[1300:1340]&=True; d=np.zeros_like(k); d[Y-140:Y+Hd+560,max(0,X-260):X+Wd+260]=1; k=(k&(d>0)).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3))); n_,l,st,_=cv2.connectedComponentsWithStats(k); g=np.zeros_like(k)
    for i in range(1,n_):
        if st[i,4]>900: g[l==i]=1
    g[1560:]=0; g=cv2.GaussianBlur(g.astype(np.float32),(0,0),1.2)[...,None]; f=o.astype(np.float32); f=np.clip(f*np.array([1.55,1.42,1.28])+np.array([14,14,10]),0,255); o=(o*(1-g)+f*g).astype(np.uint8)
    cv2.imwrite(f'nm/{n-8:03d}.jpg',o,[1,97])
r=[cv2.resize(cv2.imread(f'nm/{n:03d}.jpg')[150:1800],(300,458)) for n in (0,4,8,12,18,30)]; cv2.imwrite('b.png',np.vstack([np.hstack(r)])); cv2.imwrite('b2.png',cv2.imread('nm/010.jpg')[150:1350])
