# the painted stadium in Brazil colours (ep74) -> Chelsea blue with white
import cv2,numpy as np
a=cv2.imread('../ep74/tilt/film/m/night.jpg'); h,w=a.shape[:2]; H,S,V=[x.astype(np.float32) for x in cv2.split(cv2.cvtColor(a,cv2.COLOR_BGR2HSV))]
Y=np.arange(h)[:,None]*np.ones((1,w)); st=(Y<1392)
yel=(np.clip((H-17)/4,0,1)*np.clip((37-H)/4,0,1)*np.clip((S-90)/50,0,1)*st).astype(np.float32); grn=(np.clip((H-37)/5,0,1)*np.clip((85-H)/5,0,1)*np.clip((S-70)/50,0,1)*(Y<1296)).astype(np.float32)
r=cv2.resize(np.random.default_rng(3).random((h//26+1,w//20+1)).astype(np.float32),(w,h),interpolation=0); flat=(cv2.boxFilter(yel,-1,(31,31))>.8)|(cv2.boxFilter(grn,-1,(31,31))>.8); flat=cv2.dilate(flat.astype(np.uint8),np.ones((41,41)))>0; r=np.where(flat,0,r)[...,None]; v=(V/255)[...,None]
C=lambda b,g,q:v*np.float32([b,g,q])
blu=np.where(r>.88,C(228,228,226),np.where(r>.74,C(150,66,18),C(215,80,20))); wh=np.where(r>.5,C(200,120,50),C(255,252,248)*1.25)
f=a.astype(np.float32); f=f*(1-yel[...,None])+blu*yel[...,None]; f=f*(1-grn[...,None])+wh*grn[...,None]; f=f.clip(0,255).astype(np.uint8)
cv2.imwrite('film/m/night.jpg',f,[1,93]); cv2.imwrite('/tmp/w/night2.jpg',cv2.resize(f[500:1500,0:2000],(1200,600),interpolation=3))
# the lower stand is seen very close: soften the paint blocks there
n=cv2.imread('film/m/night.jpg'); n[500:1420,1300:2540]=cv2.GaussianBlur(n,(0,0),1.3)[500:1420,1300:2540]; cv2.imwrite('film/m/night.jpg',n,[1,92])
