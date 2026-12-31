"""duong bay cua bong ve bang code tren khung clip. K: [(khung, x, y, r, goc)] toa do khung goc"""
import cv2,numpy as np
_b=cv2.imread('bong_cot.png',-1); ys,xs=np.where(_b[...,3]>128); _b=_b[ys.min():ys.max()+1,xs.min():xs.max()+1]; _b=cv2.resize(_b,(400,400),interpolation=cv2.INTER_AREA).astype(np.float32); _b[...,:3]*=_b[...,3:]/255
def ve(o,x,y,r,g=0,nhoe=(0,0),dep=0):
    """dep: ep dep khi cham (0..0.3) theo truc ngang"""
    b=cv2.GaussianBlur(_b,(0,0),max(.01,.42*200/r-.3)) if r<170 else _b; M=cv2.getRotationMatrix2D((200,200),g,1); b=cv2.warpAffine(b,M,(400,400)); sx,sy=r/200*(1-dep),r/200*(1+dep*.5); n=max(1,int(np.hypot(*nhoe)/7)); A=np.zeros((*o.shape[:2],4),np.float32)
    for i in range(n):
        u=(i/(n-1)-1) if n>1 else 0; A+=cv2.warpAffine(b,np.float32([[sx,0,x+nhoe[0]*u-200*sx],[0,sy,y+nhoe[1]*u-200*sy]]),(o.shape[1],o.shape[0]),flags=cv2.INTER_LINEAR)
    A/=n; return o*(1-A[...,3:]/255)+A[...,:3]
def toe(o,x,y,r0,r1,n=11,seed=1,lech=0,cung=6.283):
    g=np.random.default_rng(seed); o=o.astype(np.uint8).copy()
    for j in range(n):
        t=lech+cung*j/n+g.uniform(-.12,.12); q=r1*g.uniform(.65,1.); P=np.int32([[x+np.cos(t)*q,y+np.sin(t)*q],[x+np.cos(t-.1)*r0,y+np.sin(t-.1)*r0],[x+np.cos(t+.1)*r0,y+np.sin(t+.1)*r0]]); cv2.fillPoly(o,[P],(250,252,255),cv2.LINE_AA); cv2.polylines(o,[P],True,(14,10,10),4,cv2.LINE_AA)
    return o.astype(np.float32)
def bay(K,cham=(),mo=.55,truoc=None):
    """cham: [(khung, x, y, r0, r1)] toe trang 3 khung; truoc(k,n)->mat na vat dung truoc bong"""
    a=np.float32(K)
    def f(o,k,n):
        o=o.astype(np.float32)
        for h,x,y,r0,r1 in cham:
            if h<=k<h+4: u=(k-h)/3; o=toe(o,x,y,r0*(1+.5*u),r1*(.7+.5*u),seed=int(h))
        if a[0,0]<=k<=a[-1,0]:
            p=[np.interp(k,a[:,0],a[:,i]) for i in range(1,5)]; q=[np.interp(max(a[0,0],k-1),a[:,0],a[:,i]) for i in (1,2)]; g=o; dep=.16 if any(h<=k<h+2 for h,*_ in cham) else 0
            o=ve(o,p[0],p[1],p[2],p[3],((p[0]-q[0])*mo,(p[1]-q[1])*mo),dep)
            if truoc is not None: m=truoc(k,n); o=o*(1-m)+g*m
        return o.clip(0,255).astype(np.uint8)
    return f
def noi(*F):
    def f(o,k,n):
        for g in F: o=g(o,k,n)
        return o
    return f
def sam(x0,y0,x1,y1,k=(.62,.64,.68)):      # da sam hon cho Al-Nemer o clip cu
    def f(o,kk,n):
        h=cv2.cvtColor(o,40); m=np.zeros(o.shape[:2],np.float32); m[y0:y1,x0:x1]=((h[y0:y1,x0:x1,0]<18)&(h[y0:y1,x0:x1,1]>60)&(h[y0:y1,x0:x1,2]>90)); m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))),(0,0),1.)[...,None]; return (o*(1-m)+o*np.float32(k)*m).clip(0,255).astype(np.uint8)
    return f
