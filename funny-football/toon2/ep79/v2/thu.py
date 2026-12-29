import cv2,numpy as np
from roi import Roi
a=cv2.imread('e2.png'); B=np.load('boxes.npy')
def sach(c):
    'gột nét chì lem: làm phẳng mảng màu, giữ nét mực'
    g=c.copy()
    for _ in range(3): g=cv2.bilateralFilter(g,7,38,5)
    f=g.astype('f4'); b=cv2.GaussianBlur(f,(0,0),2.2); f=f+.55*(f-b); l=f.min(2); q=f.max(2,keepdims=True); return np.clip(np.where(q<95,f*.55,f*1.02),0,255).astype('u1')
def cat(i):
    x,y,w,h,_=B[i]; x-=8;y-=8;w+=16;h+=16; x=max(x,0);y=max(y,0); c=sach(a[y:y+h,x:x+w])
    m=(c.min(2)<205).astype('u1'); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype('u1')
    bg=1-m; n,l,st,_=cv2.connectedComponentsWithStats(bg); 
    for k in range(1,n):
        if st[k,4]<400: m[l==k]=1
    return c,cv2.erode(m,np.ones((3,3)))*255
# khớp theo ô lưới (thêm 8)
def j(**k): return {a:(b[0]+8,b[1]+8) for a,b in k.items()}
BN=dict(than=('hong','co',95,None),dau=('co','dinh',62,'than'),tayTt=('vaiT','khT',36,'than'),tayTd=('khT','tayT',34,'tayTt'),tayPt=('vaiP','khP',36,'than'),tayPd=('khP','tayP',32,'tayPt'),dT=('hT','gT',56,'than'),oT=('gT','cT',38,'dT'),bT=('cT','mT',42,'oT'),dP=('hP','gP',56,'than'),oP=('gP','cP',38,'dP'),bP=('cP','mP',42,'oP'))
# dáng 4: chân P = chân sút (dựng đứng), chân T = chân gập
R4=Roi(*cat(3),j(hong=(400,455),co=(185,400),dinh=(150,300),vaiT=(170,440),khT=(125,530),tayT=(35,640),vaiP=(250,400),khP=(280,410),tayP=(400,345),hP=(420,420),gP=(475,250),cP=(545,100),mP=(560,20),hT=(430,455),gT=(605,385),cT=(625,540),mT=(670,600)),BN,['tayPt','tayPd','dP','oP','bP','dT','oT','bT','than','dau','tayTt','tayTd'])

R1=Roi(*cat(0),j(hong=(262,345),co=(262,130),dinh=(262,10),vaiT=(185,150),khT=(125,245),tayT=(20,350),vaiP=(345,150),khP=(405,240),tayP=(525,320),hT=(215,350),gT=(155,440),cT=(175,590),mT=(110,630),hP=(320,350),gP=(405,415),cP=(415,570),mP=(470,610)),BN,['dT','oT','bT','dP','oP','bP','tayTt','tayTd','tayPt','tayPd','than','dau'])
_c,_m=cat(1); _c=_c.copy(); _f=_c.astype(int); _b=(_f[...,0]>120)&(_f[...,2]<90)&(np.mgrid[0:_c.shape[0],0:_c.shape[1]][1]>140)&(np.mgrid[0:_c.shape[0],0:_c.shape[1]][0]<215); _b=cv2.dilate(_b.astype('u1'),np.ones((5,5)))>0; _c[_b]=(48,214,246)
R2=Roi(_c,_m,j(hong=(200,360),co=(80,165),dinh=(40,75),vaiT=(130,175),khT=(205,140),tayT=(290,20),vaiP=(115,140),khP=(150,105),tayP=(200,35),hT=(215,360),gT=(205,490),cT=(95,625),mT=(95,690),hP=(225,325),gP=(375,240),cP=(390,410),mP=(460,440)),BN,['tayPt','tayPd','dT','oT','bT','than','dP','oP','bP','dau','tayTt','tayTd'])
R6=Roi(*cat(5),j(hong=(330,250),co=(120,130),dinh=(130,10),vaiT=(60,190),khT=(30,310),tayT=(150,310),vaiP=(250,130),khP=(300,170),tayP=(370,190),hP=(400,230),gP=(530,150),cP=(700,270),mP=(740,300),hT=(400,280),gT=(490,290),cT=(680,310),mT=(740,320)),BN,['tayPt','tayPd','dT','oT','bT','dP','oP','bP','than','dau','tayTt','tayTd'])
