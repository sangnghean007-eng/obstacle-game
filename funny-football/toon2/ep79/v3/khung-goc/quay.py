# may quay ngang canh cao: khung nhin, bong bay (toa do toan canh)
import cv2,numpy as np
from canhcao import px
A=np.array(px(724,401)); Bz=np.array(px(318,196))   # chan Otavio -> tren dau Ronaldo
def bongvt(t):
    """t 0..1: bong bay vong cung"""
    x=A[0]+(Bz[0]-A[0])*t; y=A[1]+(Bz[1]-A[1])*t-4*330*t*(1-t); return x,y
def khung(cx,cy,z):
    w=1080/z; h=1920/z; x0=np.clip(cx-w/2,0,2820-w); y0=np.clip(cy-h/2,0,1920-h); return x0,y0,w,h
CAM=[(0,2230,1000,1.22),(.30,2080,960,1.18),(.75,1100,900,1.16),(1.,620,820,1.32)]
def cam(t):
    k=[c[0] for c in CAM]; from scipy.interpolate import PchipInterpolator as P
    return [float(P(k,[c[i] for c in CAM])(t)) for i in (1,2,3)]
q=cv2.imread('/tmp/v8/bong_sach.png',-1)
def vebong(o,x,y,r,g=0):
    s=2*r/q.shape[0]; M=cv2.getRotationMatrix2D((q.shape[1]/2,q.shape[0]/2),g,s); M[:,2]+=[x-q.shape[1]/2,y-q.shape[0]/2]; a=q.astype(np.float32); a[...,:3]*=a[...,3:]/255; b=cv2.GaussianBlur(a,(0,0),max(.1,.35/s)); w=cv2.warpAffine(b,M,(o.shape[1],o.shape[0])); al=w[...,3:]/255; o[:]=o*(1-al)+w[...,:3]
if __name__=='__main__':
    T=cv2.imread('toancanh.png').astype(np.float32); L=[]
    for t in (0,.35,.65,1.):
        o=T.copy(); x,y=bongvt(t); vebong(o,x,y,20,t*400); x0,y0,w,h=khung(*cam(t)); M=np.float32([[1080/w,0,-x0*1080/w],[0,1080/w,-y0*1080/w]]); L.append(cv2.warpAffine(o,M,(1080,1920),flags=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8)); print(t,x,y,x0,y0,w)
        if t==0: cv2.imwrite('toancanh-bong.png',o.clip(0,255).astype(np.uint8))
    S=np.hstack([np.hstack([l,np.full((1920,24,3),255,np.uint8)]) for l in L])[:, :-24]; cv2.imwrite('K6-9-may-quay.jpg',cv2.resize(S,None,fx=.6,fy=.6,interpolation=3),[1,93]); cv2.imwrite('z.jpg',cv2.resize(S,None,fx=.45,fy=.45,interpolation=3))
