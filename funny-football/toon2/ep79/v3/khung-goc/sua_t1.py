# sua clip t1: in KAFD, huy hieu len ao so 19; gang Ospina xanh; giay dong mau. ghi t1s/
import cv2,numpy as np,os
os.makedirs('t1s',exist_ok=True); W,H=1080,1920; rd=lambda j:cv2.imread(f't1/{j:03d}.jpg'); wr=lambda j,o:cv2.imwrite(f't1s/{j:03d}.jpg',o.clip(0,255).astype(np.uint8),[1,97])
hsv=lambda o:cv2.cvtColor(o,cv2.COLOR_BGR2HSV); G=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
_Y,_X=np.mgrid[0:H,0:W].astype(np.float32)
# --- M1-B: in theo moc (khung, KAFD x,y,goc,rong,nen, huy hieu x,y,goc,cao)
ART={n:cv2.imread(n,-1).astype(np.float32) for n in ('kafd.png','huy-hieu.png')}
MOC=np.float32([[92,628,742,-34,205,.40,645,622,-34,.55],[96,688,705,-31,212,.58,690,583,-31,.7],[100,722,668,-27,220,.78,722,532,-27,.85],[104,742,665,-21,224,.92,752,532,-20,.95],[110,738,704,3,228,1.,782,578,5,1.],[116,736,672,2,232,1.,795,546,3,1.],[125,770,690,1,234,1.,838,566,2,1.]])
BADGE=np.float32([[92,487,782],[96,497,715],[100,520,647],[104,540,595],[110,548,575],[116,540,570],[125,578,552]])
nt=lambda K,j:[np.interp(j,K[:,0],K[:,i]) for i in range(1,K.shape[1])]
def dan1(f,n,cx,cy,g,w,ny,vx,V):
    a=ART[n]; h_,w_=a.shape[:2]; k=w/w_; c,s=np.cos(np.radians(g))*k,np.sin(np.radians(g))*k; M=np.float32([[c,-s*ny,0],[s,c*ny,0]]); M[:,2]=[cx-(M[0,0]*w_/2+M[0,1]*h_/2),cy-(M[1,0]*w_/2+M[1,1]*h_/2)]
    b=a.copy(); b[...,:3]*=b[...,3:]/255; b=cv2.GaussianBlur(b,(0,0),.45/k); q=cv2.warpAffine(b,M,(W,H)); al=q[...,3:]/255*vx*.95; return f*(1-al)+q[...,:3]*vx*.95*V
def m1b(j):
    o=rd(j); h=hsv(o); vx=((h[...,0]>16)&(h[...,0]<34)&(h[...,1]>110)&(h[...,2]>80)); vx=G(cv2.morphologyEx(vx.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))),1.); V=(cv2.GaussianBlur(o,(0,0),2).max(2,keepdims=True)/225.).clip(.5,1.05)
    bx,by=nt(BADGE,j); vg=np.zeros((H,W),np.uint8); cv2.ellipse(vg,(int(bx),int(by)),(34,50),0,0,360,1,-1); m=((h[...,0]>92)&(h[...,0]<135)&(h[...,1]>45)|(h[...,0]>34)&(h[...,0]<=92)&(h[...,1]>40)|(h[...,1]<95)&(h[...,2]>60))&(vg>0); m=cv2.dilate(m.astype(np.uint8),np.ones((7,7)))
    if j>=110: m[:, int(bx)+31:]=0
    f=cv2.inpaint(o,m,4,cv2.INPAINT_TELEA).astype(np.float32); kx,ky,kg,kw,kn,hx,hy,hg,hn=nt(MOC,j)
    f=dan1(f,'kafd.png',kx,ky,kg,kw,kn,vx,V); return dan1(f,'huy-hieu.png',hx,hy,hg,62*(.8+.2*hn),hn,vx,V)
for j in range(90,126): wr(j,m1b(j))
# --- mau giay, gang
def to(o,m,mau,ref=200.,mu=1.): m=G(m,.9); v=(o.max(2,keepdims=True)/ref)**mu; return o*(1-m)+(np.float32(mau)*v).clip(0,255)*m
def lon(m,lo,hi=9e9,dk=None):
    n,l,s,c=cv2.connectedComponentsWithStats(m.astype(np.uint8)); k=np.zeros_like(m,np.uint8)
    for i in range(1,n):
        if lo<=s[i,4]<=hi and (dk is None or dk(s[i],l==i)): k[l==i]=1
    return k
def gangcao(o,h,P):      # gang trang nho o goc cao -> xanh, theo hop
    for x,y in P:
        x0,x1,y0,y1=int(max(0,x-38)),int(x+38),int(y-48),int(y+48); m=np.zeros((H,W),np.uint8); m[y0:y1,x0:x1]=((h[y0:y1,x0:x1,1]<48)&(h[y0:y1,x0:x1,2]>128)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((4,4))); o=to(o,lon(m,60),(178,88,62),225.,1.2)
    return o
def bac(o,h,vung):       # giay do / ngoc -> trang xam
    m=np.zeros((H,W),np.uint8); y0,y1,x0,x1=vung; q=h[y0:y1,x0:x1]; m[y0:y1,x0:x1]=((q[...,0]<9)|(q[...,0]>168)|((q[...,0]>80)&(q[...,0]<100)))&(q[...,1]>105)&(q[...,2]>70); m=lon(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))),120); return to(o,m,(205,212,218),215.,.9)
T1=np.float32([[217,88,820,350,797],[230,118,832,384,797],[243,145,840,403,797],[250,155,845,412,797]]); T2=np.float32([[341,52,915,345,880],[348,90,945,395,895],[355,130,985,425,935],[361,165,1010,435,965]])
for j in range(217,251):
    o=rd(j); h=hsv(o); a,b,c,d=nt(T1,j); wr(j,gangcao(bac(o.astype(np.float32),h,(700,1300,500,1080)),h,((a,b),(c,d))))
for j in range(341,362):
    o=rd(j); h=hsv(o); a,b,c,d=nt(T2,j); f=o.astype(np.float32); m=((h[...,0]>80)&(h[...,0]<100)&(h[...,1]>110)&(h[...,2]>105)&(_Y>1100)).astype(np.uint8); m=lon(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))),120); wr(j,gangcao(to(f,m,(205,212,218),215.,.9),h,((a,b),(c,d))))
for j in range(265,301): o=rd(j); h=hsv(o); f=bac(o.astype(np.float32),h,(1000,1500,0,300)); wr(j,bac(f,h,(1000,1210,300,430)) if j<275 else f)
GL=np.float32([[303,382,606,770,703],[307,395,588,822,703],[311,355,592,900,703],[314,360,630,960,900],[317,345,640,1000,960]])
for j in range(303,325):
    o=rd(j); h=hsv(o); f=o.astype(np.float32); a,b,c,d=nt(GL,j)
    if j<=316:
        for x,y,rx in ((a,b,70),(c,d,72)) if j<308 else ((a,b,70),):
            m=np.zeros((H,W),np.uint8); y0,y1,x0,x1=int(y-66),int(y+62),int(max(0,x-rx)),int(x+rx); m[y0:y1,x0:x1]=(h[y0:y1,x0:x1,2]>118)&(h[y0:y1,x0:x1,1]<85)&((h[y0:y1,x0:x1,0]<60)|(h[y0:y1,x0:x1,1]<25)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); n,l,st,ce=cv2.connectedComponentsWithStats(m)
            if n>1: f=to(f,l==1+np.argmax(st[1:,4]),(176,84,62),225.,1.4)
    m=np.zeros((H,W),np.uint8); m[850:1500,:620]=((h[850:1500,:620,0]<9)|(h[850:1500,:620,0]>168))&(h[850:1500,:620,1]>85)&(h[850:1500,:620,2]<240); m=lon(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))),500); wr(j,to(f,m,(52,54,62),150.))
