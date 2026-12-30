"""nen.py: the men running behind (small, soft): the run bodies with other faces cut from their own drawings, no captain's band -> m/run/N<k>_<nn>.webp"""
import dau; from dau import *
from pose import pose
from PIL import Image
_b=dau.band
def _nb(im,i=0):
    A=im[...,3:].copy(); c=cv2.cvtColor((im[...,:3]).clip(0,255).astype('u1'),cv2.COLOR_BGR2HSV); q=_b(im.copy(),i); d=(np.abs(q-im).max(2)>14).astype('u1'); d=cv2.dilate(d,np.ones((5,5)))[...,None].astype('f4'); d=cv2.GaussianBlur(d,(0,0),1.5)[...,None] if d.ndim==2 else d; sh=(q[...,:3].mean(2,keepdims=True)*0+.9); return np.dstack([im[...,:3]*(1-d)+np.array([40,24,196.])*sh*d*A/255,A])
dau.band=_nb
def head(n,H=200):
    a=cv2.imread(f'{M}{n}.png',-1).astype('f4'); a=cv2.resize(a,None,fx=1100/a.shape[0],fy=1100/a.shape[0],interpolation=cv2.INTER_AREA); b=(a[...,:3]*(a[...,3:]/255)+np.array([139,146,2.])*(1-a[...,3:]/255)).astype('u1'); p=pose(cv2.copyMakeBorder(b,60,60,160,160,cv2.BORDER_CONSTANT,value=(139,146,2)))[:23,:2]-[160,60]
    nk=(p[5]+p[6])/2; c=(p[0]+(p[3]+p[4])/2)/2; yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; A=a[...,3]*((yy<nk[1]+4)&(np.hypot(xx-c[0],yy-c[1])<165)); f=a[...,:3]; red=(f[...,2]-f[...,1]>95)&(yy>c[1]+45); A[red]=0; pk=(f[...,2]>200)&(f[...,0]>130)&(f[...,1]<150); A[pk]=0
    n_,l,st,_=cv2.connectedComponentsWithStats((A>60).astype('u1')); i=1+st[1:,4].argmax(); A*=cv2.dilate((l==i).astype('u1'),np.ones((3,3))); y,x=np.where(A>60); top=y.min(); k=H/((nk[1]-top)*.86); out=np.dstack([f*(A[...,None]/255),A]); print(n,nk,top,k); return out,(nk[0],nk[1]-2),k*2
L=dict(N1=('VB','GBM_1'),N2=('VB','GCU_1'),N3=('VB','GTI_1'),N4=('VI','GSD_1'),N5=('VI','SM_1')); R={}; J={}; S=[]
for tag,(t,n) in L.items():
    if t not in R: R[t]=Runner(t)
    m=R[t]; m.sp[9]=head(n)
    for j in range(34):
        f=m.full(j/34*2*D,h=9)[20:,200:1336]; f=cv2.resize(f,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA); f=cv2.GaussianBlur(f,(0,0),.8); A=f[...,3:]/255; g=np.dstack([f[...,:3]/np.maximum(A,1e-3),f[...,3:]]).clip(0,255).astype('u1'); Image.fromarray(g[...,[2,1,0,3]]).save(f'{M}run/{tag}_{j:02d}.webp',quality=88)
        if j in(3,20): S.append(flat(f))
cv2.imwrite('/tmp/u.jpg',np.hstack(S))
