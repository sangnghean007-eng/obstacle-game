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
_b=cv2.imread('/tmp/v8/bong_sach.png',-1).astype(np.float32)   # bong Oceaunz, cung kieu voi canh moc bong
_ys,_xs=np.where(_b[...,3]>128); _c=_b[_ys.min():_ys.max()+1,_xs.min():_xs.max()+1]; _c=cv2.resize(_c,(480,480),interpolation=cv2.INTER_CUBIC).clip(0,255); _c[...,:3]=(_c[...,:3]+.7*(_c[...,:3]-cv2.GaussianBlur(_c[...,:3],(0,0),3))).clip(0,255)
_m=np.zeros((500,500),np.float32); cv2.circle(_m,(250,250),238,255,-1,cv2.LINE_AA); _v=np.zeros((500,500),np.float32); cv2.circle(_v,(250,250),233,1.,11,cv2.LINE_AA); BG=np.zeros((500,500,4),np.float32); BG[...,:3]=235; BG[10:490,10:490,:3]=_c[...,:3]*(_c[...,3:]/255)+30*(1-_c[...,3:]/255); BG[...,:3]=BG[...,:3]*(1-_v[...,None])+14*_v[...,None]; BG[...,3]=_m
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
    def tocsam(s,P,ref=190):
        h_=s.h.copy(); p=np.zeros(s.h.shape[:2],np.uint8); cv2.fillPoly(p,[np.int32(np.float32(P)*s.K)],1); s.h[p==0]=0; x=[q[0] for q in P]; y=[q[1] for q in P]
        s.tay(s.vung(min(x)-4,min(y)-4,max(x)+4,max(y)+4),(5,60,45),(30,256,256),(34,38,52),ref); s.h=h_
    def datay(s,x0,y0,x1,y1):
        v=np.zeros(s.h.shape[:2],np.uint8); q=s.vung(x0,y0,x1,y1); m=((s.h[...,0]<19)&(s.h[...,1]>70)&(s.h[...,2]>60)).astype(np.uint8); v[q]=m[q]; v=cv2.morphologyEx(v,cv2.MORPH_CLOSE,np.ones((9,9))); v=cv2.morphologyEx(v,cv2.MORPH_OPEN,np.ones((5,5))); return cv2.GaussianBlur(cv2.dilate(v,np.ones((7,7))).astype(np.float32),(0,0),.8)
    def gang(s,P):
        p=np.zeros(s.h.shape[:2],np.uint8); cv2.fillPoly(p,[np.int32(np.float32(P)*s.K)],1); g=s.o.mean(2); m=p*((s.o.max(2)-s.o.min(2))<26).astype(np.uint8)*(g<140); m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))).astype(np.float32),(0,0),.8)[...,None]; k=np.clip((g-34)/38,0.08,1.12)[...,None]; s.o=s.o*(1-m)+np.float32([188,212,222])*k*m
    def da(s,P,gau):
        g=cv2.GaussianBlur(s.G.mean(2),(0,0),.7); xam=((s.G.max(2)-s.G.min(2))<34)&(g<115); p=np.zeros(s.h.shape[:2],np.uint8); cv2.fillPoly(p,[np.int32(np.float32(P)*s.K)],1)
        x=cv2.morphologyEx(xam.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))); x=cv2.morphologyEx(x,cv2.MORPH_CLOSE,np.ones((9,9))); D=cv2.distanceTransform(x,cv2.DIST_L2,5); toi=(g<26).astype(np.uint8); dam=cv2.dilate(cv2.morphologyEx(toi,cv2.MORPH_OPEN,np.ones((6,6))),np.ones((3,3)))
        sang=np.float32([112,152,204])*np.clip(.86+(g-34)/90,.86,1.1)[...,None]; bongm=cv2.GaussianBlur((dam>0).astype(np.float32),(0,0),1.2)[...,None]; mau=sang*(1-bongm)+np.float32([78,112,164])*bongm
        net=((toi>0)&(dam==0))|(D<4.2); net=cv2.GaussianBlur((net&(g<40)).astype(np.float32),(0,0),.7)[...,None]; mau=mau*(1-net)+14*net
        m=cv2.GaussianBlur((p*x).astype(np.float32),(0,0),.7)[...,None]; s.o=s.o*(1-m)+mau*m
        l=np.zeros(s.h.shape[:2],np.uint8); cv2.polylines(l,[np.int32(np.float32(gau)*s.K)],False,1,5,cv2.LINE_AA); l=cv2.GaussianBlur((l*x).astype(np.float32),(0,0),.6)[...,None]; s.o=s.o*(1-l)+12*l

    def danho(s,P):
        p=np.zeros(s.h.shape[:2],np.uint8); cv2.fillPoly(p,[np.int32(np.float32(P)*s.K)],1); g=s.G.mean(2); m=cv2.GaussianBlur((p*((s.G.max(2)-s.G.min(2))<34)*(g<100)*(g>22)).astype(np.float32),(0,0),.7)[...,None]; s.o=s.o*(1-m)+np.float32([112,152,204])*np.clip(.8+(g-30)/120,.7,1.05)[...,None]*m
    def co(s,x,y,r,w=6,ry=None):
        """co ao trang: vai xanh sat da co, trong elip (x,y,r)"""
        p=np.zeros(s.h.shape[:2],np.uint8); cv2.ellipse(p,(int(x*s.K),int(y*s.K)),(int(r*s.K),int((ry or r)*s.K)),0,0,360,1,-1)
        da=((s.h[...,0]<19)&(s.h[...,1]>60)&(s.h[...,2]>60)).astype(np.uint8)*p; da=cv2.morphologyEx(da,cv2.MORPH_OPEN,np.ones((5,5))); D=cv2.distanceTransform(1-da,cv2.DIST_L2,5)
        m=(cv2.inRange(s.h,(98,80,60),(128,256,256))>0)&(p>0)&(D<w*s.K); m=cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))).astype(np.float32),(0,0),.8)[...,None]; k=np.clip(s.G.max(2,keepdims=True)/150,.8,1.03); s.o=s.o*(1-m)+238*k*m
        v=((D>(w-1.1)*s.K)&(D<w*s.K)&(cv2.inRange(s.h,(98,80,60),(128,256,256))>0)&(p>0)); v=cv2.GaussianBlur(v.astype(np.float32),(0,0),.6)[...,None]*.8; s.o=s.o*(1-v)+22*v
    def jahez(s,x,y,w,g=0,cat=None):
        t=np.zeros((60,150,4),np.float32); t[...,:3]=(38,30,200); t[...,3]=255; a=chuanh('jahez',44,(245,245,245)); a=cv2.resize(a.astype(np.float32),(118,int(118*a.shape[0]/a.shape[1]))); y0=(60-a.shape[0])//2; q=t[max(0,y0):max(0,y0)+min(60,a.shape[0]),16:134]; a=a[:q.shape[0]]; al=a[...,3:]/255; q[...,:3]=q[...,:3]*(1-al)+a[...,:3]*al; t=cv2.copyMakeBorder(t,4,4,4,4,cv2.BORDER_CONSTANT,value=(38,30,200,0)); s.dat(t,x,y,w,g,'xanh',cat=cat)
