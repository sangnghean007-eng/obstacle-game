# Bounou nhin tu sau (Z-Image bou1): toc den, ha thap chan, in chu lung -> goc/bn8.png (RGBA 1080x1920)
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
B=cv2.imread('/tmp/w/bou1.png'); K=3; h0,w0=B.shape[:2]; o=cv2.resize(B,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4)
nen=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); m=((o.min(2)<222)).astype(np.uint8)
# nen lien thong tu mep
ff=np.zeros((o.shape[0]+2,o.shape[1]+2),np.uint8); t=(m*255).copy(); cv2.floodFill(t,ff,(5,5),128); cv2.floodFill(t,ff,(328*K,760*K),128); m=(t!=128).astype(np.uint8); m[:, :]=m
b=int(818*K); sh=np.zeros_like(m); sh[b:]=1; den=(o.max(2)<40).astype(np.uint8)     # bo bong elip den duoi chan
giay=((o.max(2)>70)&(m>0)&(np.abs(np.arange(o.shape[1])/K-326)>146)[None]).astype(np.uint8); giay[:int(780*K)]=0; giay=cv2.morphologyEx(cv2.dilate(giay,np.ones((9,9))),cv2.MORPH_CLOSE,np.ones((25,25))); m[(sh>0)&(giay==0)]=0
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8)
_l=(np.arange(o.shape[0])[:,None]<int(158*K))&(o.min(2)>215)&(m>0); o[cv2.dilate(_l.astype(np.uint8),np.ones((7,7)))>0]=(70,92,140); o=o.astype(np.float32)
# toc den
hs=cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); toc=((hs[...,2]<135)).astype(np.uint8); toc[int(158*K):]=0; toc[int(120*K):,int(362*K):]=0; f=cv2.GaussianBlur(cv2.morphologyEx(toc,cv2.MORPH_CLOSE,np.ones((5,5))).astype(np.float32),(0,0),1.5)[...,None]; g=o.mean(2,keepdims=True); o=o*(1-f)+(g*.80*np.array([1.04,.98,.98]))*f
def dat(a,cx,cy,w,goc=0,mau=246):
    global o; h_,w_=a.shape; s=w*K/w_; M=cv2.getRotationMatrix2D((w_/2,h_/2),goc,s); M[0,2]+=cx*K-w_/2; M[1,2]+=cy*K-h_/2; q=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),max(.01,.4/s)),M,(o.shape[1],o.shape[0]))
    lum=cv2.GaussianBlur(o.max(2),(0,0),4*K); v=np.clip(.93+(lum-30)/160,.93,1.05); Y,X=np.mgrid[0:o.shape[0],0:o.shape[1]]; q=q[...,None]*.97; o=o*(1-q)+(mau*v)[...,None]*q
def chu(s,font,co,w,h):
    i=Image.new('L',(w,h)); ImageDraw.Draw(i).text((w//2,h//2),s,font=ImageFont.truetype(font,co),fill=255,anchor='mm'); return np.array(i).astype(np.float32)/255
G=cv2.imread('goc/K6-7.png'); r=G[1210:1440,150:370]; z=r.min(2); nl,lb,st,ce=cv2.connectedComponentsWithStats(((z>90)&((r.max(2).astype(int)-z)<30)).astype(np.uint8)); so=np.isin(lb,[j for j in range(1,nl) if st[j,4]>900]); so=np.clip((z.astype(np.float32)-60)/130,0,1)*cv2.dilate(so.astype(np.uint8),np.ones((5,5)))
# go nghieng so: xoay ve thang
M=cv2.getRotationMatrix2D((110,115),12,2.4); M[0,2]+=290-110; M[1,2]+=290-115; so=cv2.warpAffine(cv2.resize(so,None,fx=1,fy=1),M,(580,580),flags=cv2.INTER_CUBIC); so=np.clip((cv2.GaussianBlur(so,(0,0),2)-.35)/.3,0,1); ys,xs=np.where(so>.5); so=so[ys.min()-4:ys.max()+4,xs.min()-4:xs.max()+4]
AR='\u0628\u0646\u0643 \u0627\u0644\u0631\u064A\u0627\u0636'; ar=chu(AR,'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',150,900,260); _y,_x=np.where(ar>.3); ar=ar[_y.min()-6:_y.max()+6,_x.min()-6:_x.max()+6]
dat(ar,328,226,112); dat(so,328,298,104); dat(chu('BOUNOU','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',100,520,140),328,374,122)
# ha chan: nen chieu doc tu that lung
H0=o.shape[0]; yo=np.arange(H0,dtype=np.float32)/K; c=.74
def goc_(y): return np.where(y<455,y,455+(y-455)/c)
S=.90; W,H=1080,1920; X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); yy=(Y-1000)/S; mx=((X-(-30))/S*K).astype(np.float32); my=(goc_(yy)*K).astype(np.float32)
q=cv2.remap(cv2.GaussianBlur(o,(0,0),1.1),mx,my,cv2.INTER_AREA if 0 else cv2.INTER_LINEAR); a=cv2.remap(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6),mx,my,cv2.INTER_LINEAR); a=np.clip((a-.45)/.45,0,1); cv2.imwrite('goc/bn8.png',np.dstack([q.clip(0,255),a*255]).astype(np.uint8)); ys,xs=np.where(a>.5); print(xs.min(),xs.max(),ys.min(),ys.max())
z=q*a[...,None]+np.array([60,140,110])*(1-a[...,None]); cv2.imwrite('z1.jpg',cv2.resize(z.clip(0,255).astype(np.uint8)[1020:1720,20:560],None,fx=1.4,fy=1.4))
