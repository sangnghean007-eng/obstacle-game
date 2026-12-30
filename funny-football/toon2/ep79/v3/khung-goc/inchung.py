# in chu, huy hieu, bong len tam bon cot cua Gemini; toa do theo anh xem rong 1600
import cv2,numpy as np
from nhoA import Q
from nhoB import chuanh
import nhoB
KF,HH,NK,AR,KC=[Q[k] for k in ('kafd','huy-hieu','nike','aroya','kings-cup')]; B=(30,70,150); W=(240,240,240)
k5=cv2.imread('goc/K6-5.png')
def trang(x,y,w,h):
    c=cv2.resize(k5[y-h//2:y+h//2,x-w//2:x+w//2],None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC).astype(np.float32); c=cv2.GaussianBlur(c,(0,0),2.5); a=((c.min(2)-105)/70).clip(0,1); return np.dstack([np.full(c.shape,238,np.float32),a*255])
_a=cv2.resize(k5[440:940,230:560],None,fx=2,fy=2,interpolation=4)[312:360,466:502].astype(np.float32); _a=cv2.resize(_a,None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC); H=np.dstack([np.full(_a.shape,240,np.float32),((cv2.GaussianBlur(_a,(0,0),1.5).min(2)-100)/70).clip(0,1)*255]); PM=trang(408,611,30,22)
_b=cv2.imread('/mnt/project-files/al-hilal/v8/bong_goc.png')[52:402,28:378].astype(np.float32); _m=np.zeros((350,350),np.float32); cv2.circle(_m,(175,175),173,255,-1,cv2.LINE_AA); BG=np.dstack([_b,_m])
MAU={'vang':((18,120,110),(34,256,256)),'xanh':((98,90,50),(128,256,256)),'luc':((60,60,25),(95,256,256))}
class Tam:
    def __init__(s,f):
        s.o=cv2.imread(f).astype(np.float32); s.G=s.o.copy(); s.K=s.o.shape[1]/1600
        s.h=cv2.cvtColor(s.G.astype(np.uint8),cv2.COLOR_BGR2HSV)
    def mat(s,mk):
        if mk=='den': m=s.G.max(2)<95
        else: m=cv2.inRange(s.h,MAU[mk][0],MAU[mk][1])>0
        return cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7))).astype(np.float32),(0,0),.8)
    def dat(s,a,x,y,w,g=0,mk=None,alp=.95,nen=1.,cat=None):
        # g>0: xoay theo chieu kim dong ho; nen: ep chieu cao; cat: mat na giu lai phia truoc
        K=s.K;x*=K;y*=K;w*=K; sc=w/a.shape[1]; a=a.astype(np.float32).copy(); a[...,:3]*=a[...,3:]/255
        if sc<.8: a=cv2.GaussianBlur(a,(0,0),.42/sc)
        M=cv2.getRotationMatrix2D((0,0),-g,1)@np.float32([[sc,0,-sc*a.shape[1]/2],[0,sc*nen,-sc*nen*a.shape[0]/2],[0,0,1]]); M[:,2]+=[x,y]
        r=cv2.warpAffine(a,M,(s.o.shape[1],s.o.shape[0]),flags=cv2.INTER_LINEAR); al=r[...,3:]/255*alp; sh=1
        if mk: al=al*s.mat(mk)[...,None]; ref={'vang':245,'xanh':190,'luc':105,'den':60}[mk]; sh=np.clip(cv2.GaussianBlur(s.G.max(2),(0,0),3)/ref,.6,1.04)[...,None]
        if cat is not None: al=al*(1-cat[...,None])
        c=r[...,:3]/np.maximum(r[...,3:]/255,1e-3); s.o=s.o*(1-al)+c*sh*al
    def vung(s,x0,y0,x1,y1):
        K=s.K; return slice(int(y0*K),int(y1*K)),slice(int(x0*K),int(x1*K))
    def tay(s,v,lo,hi,mau,ref=205):
        """doi mau diem HSV trong khoang, giu sang toi"""
        m=(cv2.inRange(s.h[v],lo,hi)>0).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]; k=s.G[v].max(2,keepdims=True)/ref; s.o[v]=s.o[v]*(1-m)+np.float32(mau)*k*m
    def xuat(s,cot,ten,xem=500):
        R=[];o=s.o.clip(0,255).astype(np.uint8); K=s.K
        for (a,b,t),n in zip(cot,ten):
            w=b-a; h=w*16/9; c=o[int(t*K):int((t+h)*K),int(a*K):int(b*K)]; c=cv2.resize(c,(1080,1920),interpolation=cv2.INTER_LANCZOS4); c=np.clip(c+.35*(c.astype(np.float32)-cv2.GaussianBlur(c,(0,0),2)),0,255).astype(np.uint8); cv2.imwrite(f'goc/{n}.png',c); R.append(cv2.resize(c,(xem,xem*16//9),interpolation=3))
        cv2.imwrite('z.jpg',np.hstack(R))
