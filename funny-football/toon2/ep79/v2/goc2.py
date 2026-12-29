# góc 2: sau lưng số 19, bước tới, ngồi xuống đặt bóng, Bounou nhún trước mặt
from chung import *
from bong import dat,rot
S=cv2.imread('P2.png'); a=cv2.imread('e3.png'); bx=np.load('box19.npy'); n_,lb=cv2.connectedComponents(cv2.imread('m19.png',0)); 
def spr(k):
    # nhãn theo thứ tự cũ
    i,x,y,w,h=bx[k]; p=6; c=a[y-p:y+h+p,x-p:x+w+p].copy(); 
    n,l,st,_=cv2.connectedComponentsWithStats((cv2.imread('m19.png',0)[y-p:y+h+p,x-p:x+w+p]>0).astype('u1')); m=(l==1+np.argmax(st[1:,4])).astype('u1')
    f=c.astype(int); m[(f[...,2]>95)&(f[...,1]<75)&(f[...,0]>50)&(f[...,0]-f[...,1]>22)]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)))
    e=cv2.erode(m,np.ones((3,3))); c[(e==0)]=(16,12,14); return c.astype('f4'),cv2.GaussianBlur(m.astype('f4'),(0,0),.7)
S1,S2,S3,S4=[spr(k) for k in range(4)]
def put(F,c,m,s,X,Y,ax,ay,fx=None,fy=None,sh=None):
    """đặt hình (c,m) tỉ lệ s, điểm (ax,ay) của hình vào (X,Y); fx,fy: nắn toạ độ nguồn"""
    u=(xx-X)/s; v=(yy-Y)/s+ay; 
    if sh is not None: u=u-sh(v)
    u=u+ax; 
    if fx: u,v=fx(u,v),fy(u,v)
    q=cv2.remap(m,u.astype('f4'),v.astype('f4'),1,borderMode=0,borderValue=0); d=cv2.remap(c,u.astype('f4'),v.astype('f4'),1); return over(F,d,q),q
# nền sạch: bỏ thủ môn và bóng, lưới hai bên đối xứng
B=S.copy(); K0=S[660:1110,330:750].copy()
sl=S[660:1110,110:330]; sr=S[660:1110,750:950]; B[660:1110,330:540]=S[660:1110,110:320]; B[660:1110,540:750]=S[660:1110,760:970]
w=np.clip((np.arange(500,580)-500)/80.,0,1)[None,:,None]; B[660:1110,500:580]=(S[660:1110,280:360]*(1-w)+S[660:1110,720:800]*w).astype('u1') if 0 else B[660:1110,500:580]
D=cv2.absdiff(S,B).max(2); g=np.full((450,420),2,'u1'); g[:]=0
P=np.int32([(520,684),(560,684),(576,740),(640,770),(690,850),(735,880),(730,935),(690,925),(655,870),(625,850),(660,950),(665,1040),(700,1080),(690,1098),(630,1090),(600,1000),(570,915),(510,915),(485,1000),(450,1090),(385,1098),(380,1080),(415,1040),(420,950),(455,850),(425,870),(395,930),(350,935),(340,880),(390,850),(440,770),(505,740)])-[330,660]
g[:]=0; cv2.fillPoly(g,[P],3); k=cv2.getStructuringElement(2,(15,15)); g=np.where(cv2.erode(g,k)>0,1,np.where(cv2.dilate(g,k)>0,np.where(g>0,3,2),0)).astype('u1')
_=cv2.grabCut(K0,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); KM=((g==1)|(g==3)).astype('u1'); KM=cv2.morphologyEx(KM,cv2.MORPH_OPEN,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(KM); KM=(l==1+np.argmax(st[1:,4])).astype('f4'); KM=cv2.GaussianBlur(KM,(0,0),.8)
# phù hiệu nhỏ trên ngực: khiên xanh trắng
K0=K0.copy(); cy,cx=812-660,572-330; cv2.ellipse(K0,(cx,cy),(9,11),0,0,360,(235,235,235),-1,16); cv2.ellipse(K0,(cx,cy),(6,8),0,0,360,(190,90,20),-1,16)
B[1395:1625,430:655]=S[1395:1625,130:355]; B[1578:1608]=B[1546:1576]; cv2.ellipse(B,(540,1592),(120,26),0,0,360,(235,240,240),-1,16)
BL=(495<yy)&(yy<550)
def scene(t):
    m=np.where((yy>345)&(yy<545),2.5*np.sin(xx/11.+t*9)*np.abs(np.sin(xx/43.+t*6+yy/31.)),0); F=warp(B,xx,yy+m).astype('f4')
    # Bounou: nhún, đổi chân, tay mở
    y0,x0=660,330; gy,gx=np.mgrid[560:1130,250:830].astype('f4'); sw=np.sin(2*np.pi*1.15*t); hop=16*abs(np.sin(2*np.pi*1.15*t+.4)); u=gx-x0-20*sw; v=gy-y0; low=ss(300,425,v); v=v+hop*(1-.35*low)-10*(1-low)
    arm=ss(55,120,np.abs(u-210))*(1-ss(290,330,v)); v=v+arm*(16*np.sin(2*np.pi*1.15*t+1.2)); u=210+(u-210)/(1+.10*np.sin(2*np.pi*1.15*t+.4)*low)
    shd=np.zeros((570,580),'f4'); cv2.ellipse(shd,(int(290+20*sw),530),(170,12),0,0,360,1,-1); F[560:1130,250:830]*=(1-.35*cv2.GaussianBlur(shd,(0,0),5))[...,None]
    q=cv2.remap(KM,u.astype('f4'),v.astype('f4'),1,borderMode=0); d=cv2.remap(K0,u.astype('f4'),v.astype('f4'),1); F[560:1130,250:830]=over(F[560:1130,250:830],d,q); return F
def shadow(F,X,Y,s,w=230):
    q=np.zeros((H,W),'f4'); cv2.ellipse(q,(int(X),int(Y)),(int(w*s),int(34*s)),0,0,360,1,-1); return F*(1-.42*cv2.GaussianBlur(q,(0,0),7))[...,None]
def tay(k,p,mir):
    """nắn tay và chân theo nhịp: p 0..1 trong một bước"""
    e=np.sin(np.pi*p); lf=1.2-.2*e; rt=.85+.15*e
    def fy(u,v):
        L=(1-ss(88,112,u)) if not mir else (1-ss(108,122,u)); R=ss(335,352,u) if not mir else ss(365,382,u); A,C=(lf,rt) if not mir else (rt,lf); up=v<745
        vv=np.where(v>300,300+(v-300)/(1+(A-1)*L+(C-1)*R),v); return np.where(up|((L+R)>.5),vv,v)
    return fy
def di(F,t,ph,s,X,Y):
    """dáng đi nhìn từ sau; ph tăng 1 mỗi bước"""
    i=int(np.floor(ph)); p=ph-i; mir=i%2==1; e=np.sin(np.pi*p); sg=-1 if mir else 1
    # chân: S1 nhấc chân trái, lật gương khi nhấc chân phải; giữ điểm giữa hông = 225
    c,m=S1; sway=14*sg*e; lift=1.075-.17*e; Yb=Y-9*s*e
    ml=m.copy(); ml[:640]=0; ml[640:,360:]=0; 
    def fx(u,v): return u if not mir else 2*232-u
    def fy(u,v): z=(fx(u,v)<205) ; return np.where(z&(v>850),850+(v-850)/lift,v)
    F,_=put(F,c,ml,s,X+sway*s*.6,Yb,232,1275,fx,fy)
    c,m=(S2 if mir else S1); mu=m.copy(); mu[655:,110:360]=0; mu[655:,:]*= (np.arange(m.shape[1])<95)|(np.arange(m.shape[1])>372) if mir else (np.arange(m.shape[1])>352)
    if mir: mu[560:,380:]=0
    ax=260 if mir else 232; rl=.022*sg*e; f=tay(None,p,mir); r=rl
    F,_=put(F,c,mu,s,X+sway*s,Yb-(3*e)*s,ax,1275,lambda u,v:ax+(u-ax)*np.cos(r)+(v-640)*np.sin(r)*1.0,lambda u,v:f(ax+(u-ax),v-(u-ax)*np.sin(r)))
    return F
def ngoi(F,t,s,X,Y,k,hd,hand,br):
    """ngồi: k=1 còn cao, 0 đã ngồi; hd ngẩng đầu; hand: tay đặt bóng"""
    c,m=S3; h=m.shape[0]; ax=289; st=1+.42*k
    # chân
    ml=m.copy(); ml[:330]=0; ml[500:,135:400]=0
    F,_=put(F,c,ml,s,X,Y,ax,h-8,lambda u,v:ax+(u-ax)*(1+.32*k),lambda u,v:h-8+(v-h+8)/st)
    dy=-(h-420)*(st-1)*s
    mh=m*0; mh[495:,135:400]=m[495:,135:400]
    F,_=put(F,c,mh,s,X,Y+dy+hand[1]*s,ax,h-8,lambda u,v:u-hand[0]*np.sign(u-ax)*ss(520,640,v),lambda u,v:v)
    mt=m.copy(); mt[440:]=0; mt[330:,:112]=0; mt[330:,468:]=0; q=ss(100,150,np.arange(m.shape[1]))*0; 
    F,_=put(F,c,mt*0+np.where(np.mgrid[0:h,0:m.shape[1]][0]<96,m,0),s,X,Y+dy-hd*s,ax,h-8)
    mt[:84]=0; F,_=put(F,c,mt,s,X,Y+dy,ax,h-8,lambda u,v:ax+(u-ax)/(1+.02*br),lambda u,v:np.where(v<420,420+(v-420)/(1+.03*br),v))
    return F
T2=2.4; Xc,Yc=540,1640
def ten(c,cx,y,size):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.fromarray(np.clip(c,0,255).astype('u1')); d=ImageDraw.Draw(im); f=ImageFont.truetype('/tmp/kho/ma/bangers.ttf',size); w=d.textlength('ALHASSAN',font=f); d.text((cx-w/2,y),'ALHASSAN',font=f,fill=(84,38,6)); return np.asarray(im).astype('f4')
for _s,_c in ((S1,232),(S2,256),(S4,306)): _s[0][205:262,_c-9:_c+9]=_s[0][232,_c+28]; _s[0][:]=ten(_s[0],_c,206,48)
_h=S3[0]; _h[78:104,281:297]=_h[92,330]; _h[:]=ten(_h,289,74,30)
def frame(t):
    F=scene(t); tw=.86; s=1.28-.40*ss(-.25,tw+.12,t); Y=Yc+230*(s-.88)/.40*.85; X=Xc+0*t
    ts=1.24
    if t<ts+.12:
        F=shadow(F,X,Y,s); F=dat(F,540,Yc-62,64,rot((1,2,.3),.5))
    k=ss(tw,tw+.14,t)
    if t<tw: F=di(F,t,.25+t/.40,s,X,Y)
    elif t<ts+.10:   # hạ người
        c,m=S4; q=ss(ts-.02,ts+.14,t); br=np.sin(np.pi*np.clip((t-tw)/.4,0,1)); hh=m.shape[0]; F,_=put(F,c,m,s,X,Y,300,hh-8,lambda u,v:300+(u-300)/(1+.10*q+.03*br*(v<600)),lambda u,v:np.where(v>hh-8-640/(1+.0),hh-8+(v-hh+8)/(1-.36*q),v-0) if 0 else hh-8+(v-hh+8)/(1-.27*q+.012*br))
    else:
        z=t-ts-.10; kk=.55*np.exp(-z/.07)*np.cos(z*9); bd=ss(.12,.34,z); bx_=540; by=Yc-62; F=shadow(F,X,Y,s,300)
        spin=.9*ss(.32,.62,z)+.5*ss(.7,.9,z); tap=12*np.sin(np.pi*np.clip((z-.34)/.3,0,1))
        F=dat(F,bx_,by,64,rot((.15,1,.1),spin)@rot((1,2,.3),.5))
        F=ngoi(F,t,s,X,Y,kk,26*ss(.66,.85,z),(-6+18*ss(.60,.72,z),-70*(1-ss(.0,.26,z))+tap-34*ss(.72,.95,z)),.5+.5*np.sin(z*5))
    zc=1.0+.05*ss(0,T2,t); M=np.float32([[zc,0,(1-zc)*540],[0,zc,(1-zc)*1200]]); return np.clip(cv2.warpAffine(F,M,(W,H),flags=1,borderMode=1),0,255).astype('u1')
if __name__=='__main__': cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(frame(float(v)),None,fx=.3,fy=.3,interpolation=3) for v in sys.argv[1:]]))
