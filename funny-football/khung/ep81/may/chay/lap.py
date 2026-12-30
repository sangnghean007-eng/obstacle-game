# lap.py <files>: closes thin tears (background showing through a leg) and paints them from the skin or cloth around
import cv2,numpy as np,sys
R=[]
for f in sys.argv[1:]:
    im=cv2.imread(f,-1); h=im.shape[0]; a=(im[...,3]>140).astype('u1')
    k=max(9,int(h*.022))|1; cl=cv2.morphologyEx(cv2.copyMakeBorder(a,k,k,k,k,0),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(k,k)))[k:-k,k:-k]
    d=(cl&~a&1).astype('u1'); d[:int(h*.5)]=0; n,L,S,_=cv2.connectedComponentsWithStats(d,connectivity=8); m=np.zeros_like(a)
    for i in range(1,n):
        c=(L==i).astype('u1'); ring=cv2.dilate(c,np.ones((3,3),'u1'))&~c&1
        if S[i,4]>=6 and (ring&a).sum()/ring.sum()>.72: m|=c
    if m.sum()==0: continue
    M=cv2.dilate(m,np.ones((7,7),'u1'))|(cv2.dilate(m,np.ones((37,37),'u1'))&cv2.dilate((im[...,:3].max(2)<125).astype('u1'),np.ones((5,5),'u1'))); M&=(a|m)&1; Z=(im[...,3]<250)&(m==0); src=im[...,:3].copy(); rgb=cv2.inpaint(im[...,:3],M,7,cv2.INPAINT_TELEA); o=im.copy(); o[...,:3][M>0]=rgb[M>0]; o[...,3][m>0]=255
    R.append((int(m.sum()),f,im,o)); cv2.imwrite(f,o,[cv2.IMWRITE_WEBP_QUALITY,95])
R.sort(key=lambda r:-r[0]); print(len(R),[(r[0],r[1].split('/')[-1]) for r in R[:24]])
T=[]
for s,f,b,o in R[:20]:
    def g(x):
        A=x[...,3:]/255.; y=(x[...,:3]*A+np.array([60,120,60])*(1-A)).astype('u1'); y=y[int(len(y)*.5):]; return cv2.resize(y,(240,240*y.shape[0]//y.shape[1]))[:260]
    t=np.zeros((260,480,3),'u1')
    for q,x in enumerate((b,o)): y=g(x); t[:y.shape[0],240*q:240*q+240]=y
    cv2.putText(t,f.split('/')[-1],(4,16),0,.5,(0,255,255),1); T.append(t)
while len(T)%4: T.append(np.zeros((260,480,3),'u1'))
if T: cv2.imwrite('/tmp/l.jpg',np.vstack([np.hstack(T[k:k+4]) for k in range(0,len(T),4)]))
