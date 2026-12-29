# sân nhìn ngang: nền sạch + Bounou tách riêng; Koulibaly và đồng đội khớp nối
import cv2,numpy as np,os
from roi import Roi
a=cv2.imread('e4.png')[:,:1014]
P=np.int32([(280,612),(300,606),(322,622),(330,670),(310,690),(318,760),(345,800),(330,822),(300,800),(300,840),(262,910),(290,935),(280,945),(225,940),(225,925),(250,850),(200,840),(160,900),(140,935),(160,955),(150,972),(105,955),(110,930),(160,830),(155,745),(195,670),(262,650)])
x0,y0=70,585; K=a[y0:990,x0:370].copy(); g=np.zeros(K.shape[:2],'u1'); cv2.fillPoly(g,[P-[x0,y0]],3); k=cv2.getStructuringElement(2,(11,11)); g=np.where(cv2.erode(g,k)>0,1,np.where(cv2.dilate(g,k)>0,np.where(g>0,3,2),0)).astype('u1')
g[:, :][(K.min(2)>200)&(np.mgrid[0:K.shape[0],0:K.shape[1]][1]+x0<226)&(np.mgrid[0:K.shape[0],0:K.shape[1]][1]+x0>205)&(np.mgrid[0:K.shape[0],0:K.shape[1]][0]+y0<700)]=0
cv2.grabCut(K,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); m=((g==1)|(g==3)).astype('u1'); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype('u1')
_y,_x=np.mgrid[0:K.shape[0],0:K.shape[1]]; _y=_y+y0; _x=_x+x0; m[(K.min(2)>150)&(((_x>198)&(_x<230)&((_y<755)|((_y>838)&(_y<915))))|((_x>152)&(_y>905)&(_x<200)))]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(5,5))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype('u1'); hm=m.copy(); m=cv2.erode(m,np.ones((3,3)))
KIMG,KM=K,cv2.GaussianBlur(m.astype('f4'),(0,0),.7)
hole=np.zeros(a.shape[:2],'u1'); hole[y0:990,x0:370]=cv2.dilate(hm,np.ones((17,17)))
B=a.copy(); r=a[:,:].copy()
sh=np.zeros_like(a); sh[:,:700]=a[:,300:1000]; net=a.copy()
for x in range(98,214): net[585:960,x]=a[585:960,44+(x-98)%50]
src=np.where((np.mgrid[0:a.shape[0],0:a.shape[1]][1]<214)[...,None]&(np.mgrid[0:a.shape[0],0:a.shape[1]][0]<960)[...,None],net,sh)
_h2=cv2.dilate(hole,np.ones((9,9))); B[_h2>0]=src[_h2>0]
Q=B.copy(); cv2.fillPoly(Q,[np.int32([(203,470),(223,470),(223,942),(203,942)])],(238,238,236),16); cv2.line(Q,(203,470),(203,942),(120,110,100),1,16); cv2.line(Q,(223,470),(223,942),(120,110,100),1,16)
cv2.fillPoly(Q,[np.int32([(150,985),(172,985),(420,812),(408,812)])],(238,242,240),16); B=a.copy(); h=cv2.GaussianBlur((hole*255).astype('u1'),(11,11),0)[...,None]/255.; B=(B*(1-h)+Q*h).astype('u1')
s=1920/1535; NEN=cv2.resize(B,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); KI=cv2.resize(KIMG,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); KA=cv2.resize(KM,None,fx=s,fy=s); KX,KY=x0*s,y0*s
def nap(n):
    c=cv2.imread(n+'.png'); m=cv2.imread(n+'m.png',0); f=c.astype(int); m[(f[...,2]>85)&(f[...,1]<70)&(f[...,0]>45)&(f[...,0]-f[...,1]>20)&(f[...,2]-f[...,0]>10)]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); e=cv2.erode(m,np.ones((5,5))); c[e==0]=(16,12,14); return c,m
c,m=nap('ku'); w=c.shape[1]; p=c[272:392,178:292].copy(); c=c[:,::-1].copy(); m=m[:,::-1].copy(); c[272:392,w-292:w-178]=p
J=lambda **k:{q:(w-v[0],v[1]) for q,v in k.items()}
bn=lambda k:dict(than=('hong','co',175*k,None),dau=('co','dinh',108*k,'than'),tayTt=('vaiT','khT',62*k,'than'),tayTd=('khT','tayT',58*k,'tayTt'),tayPt=('vaiP','khP',62*k,'than'),tayPd=('khP','tayP',62*k,'tayPt'),dT=('hT','gT',100*k,'than'),oT=('gT','cT',74*k,'dT'),bT=('cT','mT',84*k,'oT'),dP=('hP','gP',100*k,'than'),oP=('gP','cP',74*k,'dP'),bP=('cP','mP',84*k,'oP'))
KOU=Roi(c,m,J(hong=(330,540),co=(180,205),dinh=(180,30),vaiT=(60,260),khT=(75,455),tayT=(280,490),vaiP=(330,190),khP=(485,185),tayP=(285,80),hT=(250,600),gT=(300,790),cT=(95,1110),mT=(120,1200),hP=(430,590),gP=(565,760),cP=(460,1095),mP=(580,1185)),bn(1),['dT','oT','bT','dP','oP','bP','than','dau','tayTt','tayTd','tayPt','tayPd'])
c,m=nap('dd'); w=c.shape[1]; J=lambda **k:k
DD=Roi(c,m,J(hong=(420,610),co=(555,215),dinh=(610,40),vaiT=(400,270),khT=(330,370),tayT=(40,440),vaiP=(680,300),khP=(710,430),tayP=(700,650),hT=(290,660),gT=(180,800),cT=(145,1110),mT=(60,1200),hP=(440,680),gP=(440,860),cP=(620,1110),mP=(580,1210)),bn(1),['tayPt','tayPd','dP','oP','bP','dT','oT','bT','than','dau','tayTt','tayTd'])
if __name__=='__main__':
    F=NEN[:,:1080].astype('f4').copy(); A=np.zeros(F.shape[:2],'f4'); T=lambda R,s,x,y:np.array([[s,0,x-s*R.J['hong'][0]],[0,s,y-s*R.J['hong'][1]]])
    out=[F.copy()]
    for r1,r2 in (({},{}),(dict(than=6,dau=-14,tayPt=60,tayPd=60,tayTt=-20,tayTd=-30,dP=8,oP=-8),dict(tayTt=70,tayTd=70,tayPt=-60,tayPd=-120,dau=20))):
        F=NEN[:,:1080].astype('f4').copy(); KOU.ve(F,A,T(KOU,.6,820,1200),r1); DD.ve(F,A,T(DD,.6,350,1200),r2); out.append(F)
    cv2.imwrite('/tmp/a.jpg',np.clip(np.hstack(out)[::2,::2],0,255).astype('u1'))
