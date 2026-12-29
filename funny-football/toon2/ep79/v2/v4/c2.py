import cv2,numpy as np
from bi import tach
M=cv2.imread('/tmp/v3/M1.png'); K=cv2.imread('KL.png')
def go(I,bs,n):
    a=np.zeros(I.shape[:2],'f4')
    for b in bs: a=np.maximum(a,tach(I,b)) 
    cv2.imwrite(n,(a*255).astype('u1')); return a
a=go(M,[(480,640,1440,2140)],'a_trio.png'); b=go(M,[(0,1160,300,1540)],'a_19.png'); c=go(K,[(200,40,1430,2140)],'a_K.png'); d=go(K,[(0,1280,460,2060)],'a_B.png')
g=np.array([200,0,200])
def ov(I,a): return cv2.resize((I*a[...,None]+g*(1-a[...,None])).astype('u1'),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA)
cv2.imwrite('o.jpg',np.hstack([ov(M,np.maximum(a,b)),ov(K,np.maximum(c,d))]))
