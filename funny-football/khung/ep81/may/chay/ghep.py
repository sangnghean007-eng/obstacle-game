import cv2,numpy as np
from pose import pose
R=[]; BGC=np.array([139,146,2.])
for s,g in(('NA','VIa'),('NB','VIb')):
    a=cv2.imread(f'/tmp/{s}.png',-1).astype('f4'); A=a[...,3:]/255; a=(a[...,:3]*A+BGC*(1-A)).astype('u1'); a=cv2.resize(a,(1920,1080),interpolation=3); G=cv2.resize(cv2.imread(f'/tmp/g_{g}.png'),(1920,1080)); print(s)
    for j in range(4):
        # panel of the guide: 480 wide
        B=np.abs(G[:,480*j:480*(j+1)].astype(int)-G[3,3]).sum(2)>60; ys,xs=np.where(B); B2=np.abs(a.astype(int)-BGC.astype(int)).sum(2)>60; n,l,st,c=cv2.connectedComponentsWithStats(B2.astype('u1')); I=sorted([i for i in range(1,n) if st[i,4]>9000],key=lambda i:st[i,0])[j]; x,y,w,h,_=st[I]; print(j,'guide',xs.min()+480*j,xs.max()+480*j,ys.min(),ys.max(),'new',x,x+w,y,y+h)
    R+=[G[200:900],a[200:900]]
cv2.imwrite('/tmp/u.jpg',np.vstack(R))
