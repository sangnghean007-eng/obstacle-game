# nen sach canh 1 (khong Ronaldo), rong them hai ben, tu cac khung cua clip; kem lop Ronaldo tung khung
import cv2,numpy as np
from cat7 import nguoi,rd
from ghep5 import sach,Rn
PL,PR=80,320; CW=1080+PL+PR; REF=112
ks=list(range(0,137,5)); M={}
sift=cv2.SIFT_create(2500); g=lambda k:cv2.cvtColor(rd(k),cv2.COLOR_BGR2GRAY)
def nm(k):
    if k not in M: M[k]=(nguoi(rd(k))*255).astype(np.uint8)
    return M[k]
def kp(k): return sift.detectAndCompute(g(k),255-cv2.dilate(nm(k),np.ones((25,25))))
K0,D0=kp(REF); H={}
def tinh(k):
    a,d=kp(k); m=[x for x,y in cv2.BFMatcher().knnMatch(d,D0,k=2) if x.distance<.75*y.distance]
    p=np.float32([a[x.queryIdx].pt for x in m]); q=np.float32([K0[x.trainIdx].pt for x in m]); A,i=cv2.estimateAffinePartial2D(p,q,ransacReprojThreshold=2.5); return A,int(i.sum())
I=[];A_=[]
for k in ks:
    A,n=tinh(k); H[k]=A; print(k,n,np.round(A,3).tolist()); B=A.copy(); B[0,2]+=PL; w=cv2.warpAffine(rd(k),B,(CW,1920),flags=cv2.INTER_LINEAR); a=cv2.warpAffine((255-cv2.dilate(nm(k),np.ones((21,21)))),B,(CW,1920)); a=cv2.erode(a,np.ones((5,5))); I.append(w); A_.append(a>250)
I=np.array(I); A_=np.array(A_); out=np.zeros((1920,CW,3),np.uint8); phu=A_.sum(0)
for y in range(0,1920,120):
    x=I[:,y:y+120].astype(np.float32); x[~A_[:,y:y+120]]=np.nan
    with np.errstate(all='ignore'): out[y:y+120]=np.nan_to_num(np.nanmedian(x,0)).astype(np.uint8)
np.savez_compressed('/tmp/v8/nenD.npz',n=out,p=phu.astype(np.uint8)); v=out.copy(); v[phu==0]=(200,60,200); cv2.imwrite('/tmp/v8/z.jpg',cv2.resize(v,None,fx=.5,fy=.5,interpolation=3))
