import cv2,numpy as np
from roi import Roi
def lay(i):
    c=cv2.imread(f'n{i}.png'); m=cv2.imread(f'n{i}m.png',0); f=c.astype(int); g=(f[...,2]>95)&(f[...,1]<70)&(f[...,0]>50)&(f[...,0]-f[...,1]>25)&(f[...,2]-f[...,0]>20)
    y,x=np.mgrid[0:c.shape[0],0:c.shape[1]]
    if i==1:
        m[g|((x>255)&(y>85)&(y<150)&(f.min(2)>190)&(x<300))|((x>225)&(x<300)&(y<115)&(f.min(2)>150))]=0
        cv2.fillPoly(c,[np.int32([(192,154),(217,151),(230,197),(202,209)])],(40,212,248),16); cv2.line(c,(217,152),(229,196),(84,38,16),6,16)
    if i==3: m[(y>200)&(y<300)&(x>555)&(x<630)]=255; q=((y>222)&(y<282)&(x>566)&(x<624)).astype('u1'); c=cv2.inpaint(c,q,7,cv2.INPAINT_TELEA); m[g]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=((l==1+np.argmax(st[1:,4]))*255).astype('u1'); m=((cv2.GaussianBlur(m,(0,0),3.2)>140)*255).astype('u1')
    e=cv2.erode(m,np.ones((3,3))); c[(e==0)]=(16,12,14); f=c.astype(int); z=(cv2.erode(m,np.ones((13,13)))==0)&(f[...,2]>f[...,1]+45)&(f[...,0]>f[...,1]+8); c[z]=(16,12,14); return c,m
def bn(k): return dict(than=('hong','co',112*k,None),dau=('co','dinh',74*k,'than'),tayTt=('vaiT','khT',42*k,'than'),tayTd=('khT','tayT',40*k,'tayTt'),tayPt=('vaiP','khP',42*k,'than'),tayPd=('khP','tayP',38*k,'tayPt'),dT=('hT','gT',66*k,'than'),oT=('gT','cT',46*k,'dT'),bT=('cT','mT',50*k,'oT'),dP=('hP','gP',66*k,'than'),oP=('gP','cP',46*k,'dP'),bP=('cP','mP',50*k,'oP'))
J=lambda **k:k
R1=Roi(*lay(0),J(hong=(345,405),co=(335,150),dinh=(335,10),vaiT=(235,185),khT=(170,300),tayT=(30,430),vaiP=(435,185),khP=(510,290),tayP=(670,390),hT=(285,420),gT=(205,530),cT=(210,700),mT=(130,755),hP=(410,420),gP=(520,510),cP=(535,685),mP=(620,720)),bn(1),['dT','oT','bT','dP','oP','bP','tayTt','tayTd','tayPt','tayPd','than','dau'],man=dict(than=[[(236,166),(302,128),(302,192),(250,192)],[(376,128),(444,162),(430,192),(376,192)]],dau=[(262,0),(425,0),(425,118),(380,121),(376,131),(302,131),(298,112),(255,100)])); R1.k=.85
R2=Roi(*lay(1),J(hong=(240,420),co=(100,185),dinh=(60,70),vaiT=(160,190),khT=(260,160),tayT=(375,20),vaiP=(140,165),khP=(190,130),tayP=(265,40),hT=(250,430),gT=(250,570),cT=(105,720),mT=(110,800),hP=(280,370),gP=(465,265),cP=(500,460),mP=(595,510)),bn(1),['tayPt','tayPd','dT','oT','bT','than','dP','oP','bP','dau','tayTt','tayTd'],man=dict(dau=[(0,40),(112,42),(152,112),(148,139),(131,147),(126,158),(66,184),(0,170)])); R2.k=.84
R4=Roi(*lay(2),J(hong=(550,455),co=(255,345),dinh=(210,225),vaiT=(235,400),khT=(175,520),tayT=(35,680),vaiP=(390,370),khP=(470,350),tayP=(545,310),hP=(590,390),gP=(665,215),cP=(745,55),mP=(750,10),hT=(600,470),gT=(850,370),cT=(890,580),mT=(970,660)),bn(1.15),['tayPt','tayPd','dP','oP','bP','dT','oT','bT','than','dau','tayTt','tayTd'],man=dict(dau=[(165,195),(312,195),(352,312),(340,318),(319,322),(314,331),(242,353),(225,340),(165,312)])); R4.k=.735
R6=Roi(*lay(3),J(hong=(460,330),co=(195,170),dinh=(190,15),vaiT=(95,250),khT=(40,400),tayT=(230,400),vaiP=(360,190),khP=(430,240),tayP=(510,245),hP=(560,290),gP=(750,215),cP=(970,340),mP=(1060,350),hT=(560,390),gT=(700,380),cT=(960,390),mT=(1100,390)),bn(1.15),['tayPt','tayPd','dT','oT','bT','dP','oP','bP','than','dau','tayTt','tayTd'],man=dict(dau=[(110,0),(242,0),(278,85),(264,137),(238,145),(226,151),(154,161),(110,112)])); R6.k=.745
