import cv2,numpy as np
g=(1+5**.5)/2
V=np.array([(0,s,t*g) for s in(1,-1) for t in(1,-1)]+[(s,t*g,0) for s in(1,-1) for t in(1,-1)]+[(t*g,0,s) for s in(1,-1) for t in(1,-1)],float); V/=np.linalg.norm(V[0])
Fc=np.array([a+b+c for i,a in enumerate(V) for j,b in enumerate(V[:i]) for c in V[:j] if a@b>.4 and b@c>.4 and a@c>.4]); Fc/=np.linalg.norm(Fc,axis=1)[:,None]
C=np.vstack([V,Fc*.977*1.0]); OFF=np.r_[np.full(12,-.025),np.full(20,0.)]
def rot(ax,th):
    ax=np.array(ax,float); ax/=np.linalg.norm(ax); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+np.sin(th)*K+(1-np.cos(th))*K@K
def bong(r,R,lx=(-.45,-.6,.65)):
    """ảnh bóng RGBA bán kính r (điểm ảnh); R: ma trận xoay; đường khâu và ô vẽ theo mặt cầu thật"""
    U=2 if r<200 else 1; n=int(r*U)+4; y,x=np.mgrid[-n:n+1,-n:n+1].astype('f4')/(r*U); q=x*x+y*y; z=np.sqrt(np.clip(1-q,0,1)); N=np.stack([x,y,z],-1); L=N@R
    d=L@V.T; h=L@(Fc/np.linalg.norm(Fc,axis=1)[:,None]).T; D=np.concatenate([d-.0165,h],-1); s=np.sort(D,-1); k=D.argmax(-1); e=s[...,-1]-s[...,-2]
    col=np.full(x.shape+(3,),(250,247,244),'f4'); p=k<12; dv=d.max(-1); col[p]=(170,92,18); col[p&(dv>.975)]=(232,176,70)
    ring=(~p)&(dv>.905)&(dv<.918); col[ring]=(215,150,60)
    w=.012*max(1,60/r)**.5; col[e<w]=(28,20,14)
    l=np.array(lx); l=l/np.linalg.norm(l); sh=N@l; col*=np.where(sh>.12,1,np.where(sh>-.35,.80,.60))[...,None]; col[(N@np.array([-.42,-.62,.66]))>.985]=255
    rim=(q>(1-max(3.2,r*.022)/r)**2); col[rim]=(16,12,10); a=np.clip((1-np.sqrt(q))*r*U+.5,0,1)
    o=np.dstack([col*a[...,None],a]).astype('f4'); return cv2.resize(o,None,fx=1/U,fy=1/U,interpolation=cv2.INTER_AREA) if U>1 else o
def dat(F,x,y,r,R,A=None,sq=None):
    """đặt bóng lên khung; sq=(góc, dẹt)"""
    b=bong(r,R); n=b.shape[0]/2; M=np.float32([[1,0,x-n],[0,1,y-n]])
    if sq: 
        c,s=np.cos(sq[0]),np.sin(sq[0]); Q=np.array([[c,-s],[s,c]]); S=Q@np.diag([sq[1],1/sq[1]**.5])@Q.T; M=np.float32(np.c_[S,np.array([x,y])-S@[n,n]])
    q=cv2.warpAffine(b,M,(F.shape[1],F.shape[0]),flags=1); F[:]=F*(1-q[...,3:])+q[...,:3]; return F
if __name__=='__main__':
    F=np.full((700,1500,3),(90,140,60),'f4'); dat(F,300,330,280,rot((1,2,.3),.5)); dat(F,800,330,90,rot((1,2,.3),1.5)); dat(F,1000,330,36,rot((1,0,.3),1.9)); dat(F,1250,330,150,rot((1,.4,.3),2.5),sq=(.0,.8)); cv2.imwrite('/tmp/a.jpg',F.astype('u1'))
