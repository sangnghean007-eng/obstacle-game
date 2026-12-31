# giay cua Neves: lay M10-D, doi vai vang thanh xanh Al-Hilal, thu mon du bi ao xanh la dam
import cv2,numpy as np
o=cv2.imread('goc/M10-D.png'); h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); H,W=o.shape[:2]
m=((h[...,0]>14)&(h[...,0]<36)&(h[...,1]>95)&(h[...,2]>70)); m[:, W*45//100:]=0; m[:H*30//100]=0
m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))); n,l,s,_=cv2.connectedComponentsWithStats(m)
k=np.zeros_like(m)
for i in range(1,n):
    if s[i,4]>2500: k[l==i]=1
k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9))); g=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.2)[...,None]
v=h[...,2:3].astype(np.float32)/255.; q=o.astype(np.float32); q=q*(1-g)+np.float32([182,84,40])*(v*1.12)**1.35*g
d=(o.max(2)<78); d[:int(H*.25)]=0; d[int(H*.42):]=0; d[:,:int(W*.42)]=0; d[:,int(W*.61):]=0; d=cv2.GaussianBlur(cv2.dilate(d.astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),2)[...,None]*.8
q=q*(1-d)+(q*np.float32([.8,1.35,.8])+np.float32([10,34,6]))*d
cv2.imwrite('goc/M10-Dx.png',q.clip(0,255).astype(np.uint8))
