"""va3.py: Lammens' own drawing (RW_4: right build, face, legs) holds the one sheet; sheet, gloves and forearms from our free drawing SU_3 -> m/LK_1.png"""
import cv2,numpy as np
M='/home/user/obstacle-game/funny-football/khung/ep81/m/'; r=cv2.imread(M+'RW_4.png',-1); s=cv2.imread('/tmp/SU_3.png',-1); H,W=s.shape[:2]; yy,xx=np.mgrid[:H,:W]; q=2.385
h=cv2.cvtColor(s[...,:3],cv2.COLOR_BGR2HSV); br=(h[...,1]<75)&(h[...,2]>95)&(s[...,3]>200)&(yy>150*q)&(yy<424*q)&(xx-517*0>=0)
n,L,S,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(br.astype('u1'),cv2.MORPH_CLOSE,np.ones((7,7))),connectivity=4); keep=np.isin(L,[i for i in range(1,n) if S[i,4]>4000]); keep=cv2.morphologyEx(keep.astype('u1'),cv2.MORPH_CLOSE,np.ones((15,15)))
x0=236*q-(0); X=xx/q  # the sheet of the drawing starts at x=0 = display 236-? (measured from its own left edge)
org=(h[...,1]>140)&(h[...,0]<22)&(yy>195*q)&(yy<285*q)&((xx<W*.24)|(xx>W*.79)); org=cv2.morphologyEx(org.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5)))
m=cv2.dilate((keep|org).astype('u1'),np.ones((7,7))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9))); m&=(s[...,3]>120).astype('u1')
o=s.astype('f4').copy(); o[...,3]=s[...,3]*cv2.GaussianBlur(m.astype('f4'),(0,0),1.0)
# same finish as the other drawings: fine paper grain and hatching instead of flat colour
rng=np.random.RandomState(2); g=cv2.GaussianBlur(rng.randn(H,W).astype('f4'),(0,0),1.1)*9; ht=cv2.warpAffine(rng.randn(H*2,W*2).astype('f4'),np.eye(2,3,dtype='f4'),(W*2,H*2)); ht=cv2.filter2D(ht,-1,np.eye(21,dtype='f4')[::-1]/21)[:H,:W]*14; sh=(o[...,:3].mean(2)<215)
o[...,:3]=(o[...,:3]+g[...,None]*.8+(ht*sh)[...,None]).clip(0,255)
b=r.astype('f4').copy(); y2,x2=np.mgrid[:r.shape[0],:r.shape[1]]
c=(x2>184*2.81)&(y2>372*2.81)&(y2<445*2.81); hr=cv2.cvtColor(r[...,:3],cv2.COLOR_BGR2HSV); cl=c&~((x2<187*2.81)&(hr[...,1]>120)); b[...,3][cl&((hr[...,1]<90)|(x2>192*2.81))]=0
b[...,3][(y2>250*2.81)&(y2<400*2.81)&((x2<74*2.81)|(x2>196*2.81))]=0
oo=(org>0)&(h[...,1]>120); o[...,1]=np.where(oo,o[...,1]*.70,o[...,1]); o[...,0]=np.where(oo,o[...,0]*.4,o[...,0])
P=140; cv=np.zeros((r.shape[0]+20,r.shape[1]+2*P,4),'f4'); cv[10:10+r.shape[0],P:P+r.shape[1]]=b
k=1.13; ys,xs=np.where(m>0); cx=(xs.min()+xs.max())/2; T=np.float32([[k,0,P+137*2.81-k*cx],[0,k,10+172*2.81-k*(178*q)]])
pm=lambda a:np.dstack([a[...,:3]*a[...,3:]/255,a[...,3]]); u=cv2.warpAffine(pm(o),T,(cv.shape[1],cv.shape[0]),flags=cv2.INTER_AREA); d=pm(cv)
sd=cv2.GaussianBlur(u[...,3],(0,0),14)/255*.35; sd=np.roll(sd,14,0)[...,None]; d[...,:3]*=1-sd
z=u+d*(1-u[...,3:]/255); z[...,:3]/=np.maximum(z[...,3:]/255,1e-3); z=z.clip(0,255).astype('u1'); cv2.imwrite(M+'LK_1.png',z); print(z.shape)
A=z[...,3:]/255.; y=(z[...,:3]*A+np.array([60,120,60])*(1-A)).astype('u1'); cv2.imwrite('/tmp/u.jpg',np.hstack([cv2.resize(y,(416,920),interpolation=3),y[260:1180]]))
