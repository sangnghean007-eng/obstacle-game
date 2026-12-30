# goc cao ban 2 (57 khung): nguoi ve thang vao khung hinh o do net cao; may lia nhanh roi day sat Ronaldo
import cv2,numpy as np,sys,os,pickle
from cao import khoa
import cao
from cao import lay,chuoi,vebong,WW,HH,lon
from canhcao import px,CHO
from scipy.interpolate import PchipInterpolator as P
N=57; JC=11; R=2
A={c[0]:c for c in CHO}; S=lambda k:A[k][3]*4.7; P0=lambda k:px(*A[k][1:3])
Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
G=lambda n:cv2.imread(f'h13/{Rn(int(n))+1:03d}.png').astype(np.float32)
def may(j):
    K=[0,8,18,26,33,42,56]; return [float(P(K,v)(j)) for v in ([3140,3130,2900,2330,1800,1530,1452],[1010,1005,950,880,830,800,800],[1.20,1.22,1.28,1.36,1.55,1.95,2.30])]
def lay13(n,box):
    x0,y0,x1,y1=box; c=khoa(G(n))[y0:y1,x0:x1]; c[...,3]*=lon(c[...,3],1); ys,xs=np.where(c[...,3]>120); return c,(xs.min(),ys.min(),xs.max(),ys.max())
def day(ns,box,cao_,ham=None,giua=True):
    """nhu chuoi nhung tu clip moi; cao gap doi"""
    C=[lay13(n,box) for n in ns]; H=np.median([b[3]-b[1] for _,b in C]); s=cao_*R/H
    cx=np.array([(c[...,3].sum(0)*np.arange(c.shape[1])).sum()/c[...,3].sum() for c,_ in C]); cx=np.convolve(np.pad(cx,6,'edge'),np.ones(13)/13,'valid') if giua else np.full(len(C),cx.mean())
    d=np.array([b[3] for _,b in C],float); K=len(d); da=np.array([d[max(0,i-7):i+8].max() for i in range(K)]); da=np.convolve(np.pad(da,4,'edge'),np.ones(9)/9,'valid'); O=[]
    for i,(c,b) in enumerate(C):
        if ham: c=ham(c,i)
        p=c.copy(); p[...,:3]*=p[...,3:]/255; p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); O.append((p.astype(np.float32),cx[i]*s,da[i]*s,(b[3]-b[1])*s/R))
    return O
def giaytoi(c,i):
    # giay nguoi toc xoan: mau toi co dinh
    v=c[...,:3]; h=cv2.cvtColor(v.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); ys=np.where((c[...,3]>120).any(1))[0]; m=((h[...,0]>19)&(h[...,0]<95)&(h[...,1]>45)&(c[...,3]>60)).astype(np.uint8); m[:int(ys.min()+.72*(ys.max()-ys.min()))]=0
    m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))).astype(np.float32),(0,0),.8)[...,None]; g=v.max(2,keepdims=True); c[...,:3]=v*(1-m)+np.float32([52,46,44])*(g/170).clip(.25,1.3)*m; return c
def bong(o,cx,cy,w):
    p=int(w*1.3)+24; x0,y0=max(0,int(cx)-p),max(0,int(cy)-90); x1,y1=min(1080,int(cx)+p),min(1920,int(cy)+90)
    if x1-x0<4 or y1-y0<4: return
    z=o[y0:y1,x0:x1]; m=np.zeros(z.shape[:2],np.float32)
    for dx,dy,a in ((-.42,.02,.30),(.42,-.03,.30),(0,0,.35)):
        t=np.zeros(z.shape[:2],np.float32); cv2.ellipse(t,(int((cx+dx*w-x0)*8),int((cy+dy*w-y0)*8)),(int(w*.62*8),int(w*.12*8)),0,0,360,1.,-1,cv2.LINE_AA,3); m=1-(1-m)*(1-a*cv2.GaussianBlur(t,(0,0),7))
    z*=1-m[...,None]*np.float32([.55,.62,.6])
def dan(o,t,X,Y,z):
    p,x,y,h=t; k=z/R; w_,h_=p.shape[1]*k,p.shape[0]*k; x0,y0=X-x*k,Y-y*k; a,b=int(np.floor(x0)),int(np.floor(y0)); W,H=int(w_)+3,int(h_)+3
    c0,c1,r0,r1=max(0,a),min(1080,a+W),max(0,b),min(1920,b+H)
    if c1<=c0 or r1<=r0: return
    q=cv2.warpAffine(p,np.float32([[k,0,x0-c0],[0,k,y0-r0]]),(c1-c0,r1-r0),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR); o[r0:r1,c0:c1]=o[r0:r1,c0:c1]*(1-q[...,3:]/255)+q[...,:3]
