from suam import *
hs=lambda o:cv2.cvtColor(o.clip(0,255).astype(np.uint8),40)
# M9-C
o=doc('M9-C'); h=hs(o); trang=((h[...,1]<150)&(h[...,2]>150)&(h[...,0]>20)&(h[...,0]<60)).astype(np.uint8)
m=np.zeros((1920,1080),np.uint8); cv2.polylines(m,[np.int32([(-10,1076),(250,1170),(540,1046),(700,982),(900,900),(1090,828)])],False,1,34); cv2.polylines(m,[np.int32([(670,992),(850,992)])],False,1,30); m[905:1000,800:905]=0; 
xk=cv2.dilate(trang*m,np.ones((9,9))); m=cv2.GaussianBlur((xk*m).astype(np.float32),(0,0),1.2)[...,None]
q=o.copy()
nen=cv2.warpAffine(o,np.float32([[1,0,0],[0,1,-48]]),(1080,1920)); nen2=cv2.warpAffine(o,np.float32([[1,0,60],[0,1,40]]),(1080,1920)); w=np.zeros((1920,1080,1),np.float32); w[:,430:]=1; w=cv2.GaussianBlur(w,(0,0),20)[...,None]; nen=nen*(1-w)+nen2*w; o=o*(1-m)+nen*m
# vong cung truoc vong cam
g=hs(o); co=((g[...,0]>33)&(g[...,0]<50)&(g[...,1]>110)&(g[...,2]>95)).astype(np.uint8); co=cv2.erode(cv2.morphologyEx(co,cv2.MORPH_CLOSE,np.ones((5,5))),np.ones((3,3)))
v=np.zeros((1920,1080),np.uint8); ax=np.float32([780,-245]); ax/=np.linalg.norm(ax); n=np.float32([-ax[1],ax[0]])*1.; n=np.float32([.25,.97]); C=np.float32([575,628])
t=np.linspace(0,np.pi,60); P=np.float32([C+ax*np.cos(a)*285+n*np.sin(a)*300 for a in t]); cv2.polylines(v,[np.int32(P)],False,1,10,cv2.LINE_AA); v=cv2.GaussianBlur((v*co).astype(np.float32),(0,0),.9)[...,None]; rng=np.random.default_rng(3); v*=np.clip(.86+cv2.GaussianBlur(rng.normal(0,1,(1920,1080)).astype(np.float32),(0,0),2)[...,None]*1.6,.5,1); o=o*(1-v)+np.float32([208,228,214])*v
# so tren, ten duoi
P=da_giac([(575,1160),(722,1132),(738,1290),(615,1308)],1.); b=((o[...,0]>o[...,2]+30)|(o.min(2)>120)).astype(np.uint8); b=cv2.erode(cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((15,15))),np.ones((5,5))); P=P*cv2.GaussianBlur(b.astype(np.float32),(0,0),1)[...,None]; base=np.median(o[(P[...,0]>.5)&(o.min(2)<90)],0); lon=cv2.GaussianBlur(o,(0,0),1); o=o*(1-P)+base*P
o=chu(o,'77',657,1200,98,g=-9,cao=92); o=chu(o,'MALCOM',676,1276,112,g=-9); ghi('M9-C',bop(o,1.13,1000))
# M8-B
o=doc('M8-B'); o=phang(o,[(632,1405),(728,1405),(728,1455),(632,1455)]); o=phang(o,[(645,1472),(712,1472),(712,1532),(645,1532)])
o=chu(o,'TELLES',681,1432,84,(30,70,150)); o=chu(o,'15',679,1502,54,(30,70,150),cao=56)
h=hs(o); 
for (x0,y0,x1,y1) in ((590,1260,740,1385),(870,840,960,935),(650,590,740,660),(890,310,960,375)):   # toc nau -> den
    s=np.zeros((1920,1080),np.float32); s[y0:y1,x0:x1]=((h[y0:y1,x0:x1,0]<20)&(h[y0:y1,x0:x1,2]<125)); s=cv2.GaussianBlur(cv2.morphologyEx(s,cv2.MORPH_CLOSE,np.ones((3,3))),(0,0),.7)[...,None]; o=o*(1-s)+np.float32([.62,.56,.48])*o*s
s=np.zeros((1920,1080),np.float32); s[690:760,745:800]=cv2.inRange(h[690:760,745:800],(98,90,40),(130,256,256))>0; s=cv2.GaussianBlur(cv2.dilate(s,np.ones((3,3))),(0,0),.7)[...,None]; o=o*(1-s)+np.float32([40,190,235])*s
ghi('M8-B',o)
# M9-D: tay ao ngan
o=doc('M9-D')
for P in ([(262,508),(300,520),(274,600),(240,592)],[(414,520),(448,506),(474,588),(442,600)]):
    m=da_giac(P,.7); g=o.mean(2); x=((o.max(2)-o.min(2)<30)&(g<110)).astype(np.uint8); x=cv2.morphologyEx(x,cv2.MORPH_OPEN,np.ones((9,9))); D=cv2.distanceTransform(x,cv2.DIST_L2,5); a=(m[...,0]*(D>0)); vien=np.clip((D-2.2)/1.2,0,1); P2=np.float32(P); 
    k=np.where(np.arange(1080)[None]>np.interp(np.arange(1920),[P[0][1],P[2][1]],[(P[0][0]+P[1][0])/2,(P[2][0]+P[3][0])/2])[:,None],.84,1.)
    a=cv2.GaussianBlur(a,(0,0),.5)[...,None]; o=o*(1-a)+(np.float32([125,165,214])*(vien*k)[...,None]+18*(1-vien[...,None]))*a
o=phang(o,[(75,1545),(172,1545),(172,1568),(75,1568)]); o=chu(o,'AL GHANNAM',121,1553,86,(30,70,150)); ghi('M9-D',o)
o=cv2.imread('du/M10-A.png').astype(np.float32); h=hs(o)
g=np.zeros((1920,1080),np.float32); g[1775:1920,280:430]=1; g[1775:1920,690:880]=1; giay=((h[...,0]<40)&(h[...,1]<95)&(h[...,2]>95)).astype(np.uint8); giay=cv2.morphologyEx(giay,cv2.MORPH_CLOSE,np.ones((5,5))); g=cv2.GaussianBlur(g*giay,(0,0),.8)[...,None]; o=o*(1-g)+o*np.float32([.62,1.,.38])*g
b=da_giac([(926,308),(962,288),(1008,340),(975,372)],.8); da=((h[...,0]<22)&(h[...,1]>50)&(h[...,2]>70)).astype(np.uint8); b=b*cv2.GaussianBlur(cv2.morphologyEx(da,cv2.MORPH_CLOSE,np.ones((5,5))).astype(np.float32),(0,0),.8)[...,None]; o=o*(1-b)+np.clip(o.max(2,keepdims=True)*1.12,0,240)*b
for p,q in (((895,372),(944,412)),((930,338),(975,372))): pass
ghi('M10-A',o)
