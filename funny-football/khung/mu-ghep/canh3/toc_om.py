"""tóc hình úp mặt (x_om) cho giống hình mặt mở mắt: thấp hơn, gợn xoăn nhỏ đều"""
import cv2,numpy as np
from scipy.ndimage import gaussian_filter1d as gf
a=cv2.imread('x_om_goc.png',-1).astype(np.float32); al=a[...,3]>128; H,W=al.shape
top=np.array([np.argmax(al[:400,x]) if al[:400,x].any() else 999 for x in range(W)]); xs=np.where(top<130)[0]; x0,x1=xs.min(),xs.max(); print(x0,x1,top[x0],top[x1])
x=np.arange(x0,x1+1); y=gf(top[x0:x1+1].astype(float),16,mode='nearest'); m=np.clip(np.minimum(x-x0,x1-x)/60.,0,1); m=m*m*(3-2*m); y=y*m+top[x0:x1+1]*(1-m)+16*m
s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))]; y2=y-5.5*np.abs(np.sin(np.pi*s/23))*m
for f,(d,c) in enumerate(((0,None),)):
    Y=np.arange(H)[:,None]; mk=np.zeros((H,W),bool); mk[:,x0:x1+1]=Y<y2[None]; a[mk]=0
L=np.int32(np.c_[x,y2+4]*16)
hop=np.r_[np.c_[x,y2+3],np.c_[x,y+17-4*np.abs(np.sin(np.pi*s/31))][::-1]]; z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[np.int32(hop*16)],255,cv2.LINE_AA,4); w=(z/255.*np.r_[np.zeros(x0),m,np.zeros(W-x1-1)][None])[...,None]*(a[...,3:]>200); a[...,:3]=a[...,:3]*(1-w)+np.array((40,46,60))*w
o=a.astype(np.uint8).copy(); cv2.polylines(o,[L],False,(10,10,12,255),9,cv2.LINE_AA,4); cv2.imwrite('x_om.png',o)
