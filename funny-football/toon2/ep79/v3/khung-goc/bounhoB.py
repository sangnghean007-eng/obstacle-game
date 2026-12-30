# Bounou nhin truoc cho canh cao: nua trai K6-5 (da duyet) soi guong + ong chan to nho A; -> bnho.png RGBA
import cv2,numpy as np
from nhoA import chuanh,dat
c=cv2.imread('goc/K6-5.png'); A=cv2.resize(c[440:940,230:560],None,fx=2,fy=2,interpolation=4).astype(np.float32)
P=lambda l:np.int32(np.array(l)*8)
def mat(l,s=(1000,660)):
    m=np.zeros(s,np.float32); cv2.fillPoly(m,[P(l)],1.,cv2.LINE_AA,3); return m
dau=mat([(388,248),(372,206),(361,196),(360,168),(365,150),(364,120),(378,92),(405,81),(440,79),(470,90),(486,110),(488,165),(488,195),(474,208),(462,250),(440,285),(420,288)])
than=mat([(424,215),(378,212),(332,218),(300,240),(272,290),(236,365),(228,384),(188,445),(163,478),(156,520),(138,552),(137,590),(155,617),(178,621),(189,600),(187,555),(196,543),(212,566),(225,560),(222,540),(203,508),(203,478),(238,430),(274,380),(302,362),(323,402),(300,480),(268,512),(232,582),(240,596),(203,640),(190,665),(176,706),(243,722),(262,690),(298,650),(330,667),(346,645),(362,610),(424,590)])
def don(m):
    h=cv2.cvtColor(A.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); H,S,V=[h[...,i].astype(int) for i in range(3)]
    x=((V>95)&((S<70)|((H>28)&(H<130)))).astype(np.uint8); yy,xx=np.mgrid[0:A.shape[0],0:A.shape[1]]; x&=1-((xx>395)&(yy>215)&(yy<580)).astype(np.uint8); x[565:690]&=((H>30)&(H<130))[565:690].astype(np.uint8); inn=(m>.5).astype(np.uint8); out=1-inn
    for _ in range(26):
        g=cv2.dilate(out,np.ones((3,3)))&x&inn
        if not g.any(): break
        out|=g; inn&=1-g
    inn=cv2.erode(inn,np.ones((3,3))); return cv2.GaussianBlur(inn.astype(np.float32),(0,0),.7)
g_=than.copy(); than=don(than); than[470:625,130:232]=g_[470:625,130:232]*(cv2.cvtColor(A.astype(np.uint8),cv2.COLOR_BGR2HSV)[470:625,130:232,0]<200); dau=don(dau)
W=660; ax=424
o=np.zeros((1010,860,4),np.float32); X0=60
def phu(img,m,dx,dy):
    h,w=m.shape; ys=slice(max(0,dy),min(1010,dy+h)); xs=slice(max(0,dx),min(860,dx+w)); a=m[ys.start-dy:ys.stop-dy,xs.start-dx:xs.stop-dx,None]; b=img[ys.start-dy:ys.stop-dy,xs.start-dx:xs.stop-dx]
    d=o[ys,xs]; d[...,:3]=d[...,:3]*(1-a)+b*a; d[...,3:]=d[...,3:]*(1-a)+a
# ong chan
N=cv2.resize(cv2.imread('/tmp/w/nhoA.png'),None,fx=2,fy=2,interpolation=4).astype(np.float32); B=N[860:1160,1050:1200]
nen=(np.abs(B-np.float32([225,226,226])).max(2)<30).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(nen); fg=np.ones(nen.shape,np.float32)
for i in range(1,n):
    if st[i,4]>400: fg[l==i]=0
fg=cv2.GaussianBlur(cv2.erode(fg,np.ones((3,3))),(0,0),.7)
h=cv2.cvtColor(B.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); yy=np.mgrid[0:300,0:150][0]; do=((h[...,1]>90)&(yy>215)).astype(np.float32); do=cv2.GaussianBlur(do,(0,0),1.)[...,None]; k=(B.max(2)/235)[...,None]; B=B*(1-do)+np.float32([196,222,228])*k.clip(.2,1.05)*do
top=((h[...,1]<110)&(B.max(2)>70)&(yy<215)); B[cv2.dilate(top.astype(np.uint8),np.ones((3,3)))>0]=(36,32,32)
fg*=(yy>50); 
def nua():
    phu(B,fg,X0+97,668); phu(A,than,X0,0)
nua(); L=o.copy(); G=np.zeros_like(o); G[:,:]=L[:, ::-1]; dx=int(2*(X0+ax)-860)  # truc
G=np.roll(G,dx+1,1); xx=np.mgrid[0:1010,0:860][1]; t=np.clip((xx-(X0+ax)+1)/2,0,1)[...,None]
o=L*(1-t)+G*t
# xoa dau in cu tren nguc, in lai
rgb=o[...,:3]; 
for (x0,y0,x1,y1) in ((335,325,378,352),(340,378,508,448),(400,300,448,318),(255,528,300,552),(548,528,600,552),(470,325,514,352)):
    m=np.zeros((1010,860),np.float32); m[y0:y1,X0+x0:X0+x1]=1; m=cv2.GaussianBlur(m,(0,0),2)[...,None]; rgb[:]=rgb*(1-m)+np.float32([38,36,36])*m
phu(A,dau,X0,0); rgb=o[...,:3].copy(); al=o[...,3:].copy(); rgb/=np.maximum(1,1) 
dat(rgb,chuanh('SAVVY',60,(238,238,238)),(X0+424)/2,402/2,158)
# huy hieu H, puma don gian
q=A[312:360,466:502]; m=(q.min(2)>120).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),.7)[...,None]; d=rgb[312:360,X0+466:X0+502]; d[:]=d*(1-m)+q*m
q=A[325:355,334:378]; m=(q.min(2)>110).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),.7)[...,None]; d=rgb[325:355,X0+334:X0+378]; d[:]=d*(1-m)+q*m
cv2.rectangle(rgb,(X0+407,303),(X0+436,313),(40,34,200),-1)
o=np.dstack([rgb,al*255]).clip(0,255).astype(np.uint8); 
a=o[...,3]; k=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))).astype(np.float32)/255; b=a.astype(np.float32)[...,None]/255; o=np.dstack([o[...,:3]*b+np.float32([20,18,18])*(1-b),k*255]).clip(0,255).astype(np.uint8); cv2.imwrite('bnho.png',o)
g=np.float32([80,140,80]); a=o[...,3:]/255.; b=cv2.imread('/tmp/w/nhoB.png'); z=(o[...,:3]*a+g*(1-a)).astype(np.uint8); cv2.imwrite('z.jpg',np.hstack([cv2.resize(z,(545,640),interpolation=3),b]))
