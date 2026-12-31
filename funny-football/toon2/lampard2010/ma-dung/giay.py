import cv2,numpy as np; from khop import KH
a=cv2.imread('roi/L2_4.png',-1); 
import subprocess
a=cv2.imread('s/L2_4.png',-1).astype(np.float32); b=cv2.imread('s/L3_1.png',-1).astype(np.float32)
if a.shape[1]<600:
    a=cv2.copyMakeBorder(a,0,0,0,70,cv2.BORDER_CONSTANT)
A0,T0=map(np.array,(KH['L3_1']['aG'],KH['L3_1']['tG'])); A1=np.array(KH['L2_4']['aG'],float); 
# hướng giày: theo góc cẳng chân chênh nhau
g=lambda n:np.arctan2(*(np.array(KH[n]['aG'],float)-KH[n]['kG'])[::-1]); r=g('L2_4')-g('L3_1'); f=467/506; R=f*np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]]); 
dark=lambda c:(c[...,2]<100)&(c[...,3]>100)
y,x=np.mgrid[0:b.shape[0],0:b.shape[1]]; dg=np.array(KH['L3_1']['aG'],float)-KH['L3_1']['kG']; dg/=np.hypot(*dg); u=(x-A0[0])*dg[0]+(y-A0[1])*dg[1]
v=dark(b)&(u>-30)&(np.hypot(x-A0[0],y-A0[1])<150); n,l,st,_=cv2.connectedComponentsWithStats(v.astype(np.uint8)); v=l==1+np.argmax(st[1:,4]); v=cv2.morphologyEx(v.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); v=cv2.dilate(v,np.ones((3,3),np.uint8)); B=b.copy(); B[...,3]*=v
M=np.c_[R,A1-R@A0-10*np.array([np.cos(g("L2_4")),np.sin(g("L2_4"))])].astype(np.float32); B[...,:3]*=B[...,3:]/255; W=cv2.warpAffine(B,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_AREA)
y,x=np.mgrid[0:a.shape[0],0:a.shape[1]]; dg=np.array(KH['L2_4']['aG'],float)-KH['L2_4']['kG']; dg/=np.hypot(*dg); u=(x-A1[0])*dg[0]+(y-A1[1])*dg[1]; cu=dark(a)&(u>-12)&(np.hypot(x-A1[0],y-A1[1])<150); cu=cv2.dilate(cu.astype(np.uint8),np.ones((3,3),np.uint8))>0
red=(a[...,2]>150)
a[cu&~red]=0; al=a[...,3:]/255; w=W[...,3:]/255; o=a[...,3:]/255*(1-w)+w; c=(a[...,:3]*al*(1-w)+W[...,:3])/np.maximum(o,1e-3); cv2.imwrite('s/L2_4.png',np.dstack([c,o*255]).clip(0,255).astype(np.uint8))
q=np.dstack([c,o*255]); cv2.imwrite('y.jpg',(q[...,:3]*o+np.array((70,150,110))*(1-o))[450:].clip(0,255).astype(np.uint8))
