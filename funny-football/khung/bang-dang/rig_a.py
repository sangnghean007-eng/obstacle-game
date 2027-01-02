# Dang goc chu A (thoang moi khop) -> ghep mat goc, in ao, tach tay thanh lop, cu dong bang code.
import cv2,numpy as np,time
t0=time.time(); D='/mnt/project-files/kho/bang-dang/'; G='/mnt/project-files/kho/ronaldo-mat-goc/'
to=cv2.resize(cv2.imread(D+'gemini-chu-a.jpg'),(900,1600),interpolation=cv2.INTER_AREA)
def nen(im,mau,tol):
    b=cv2.copyMakeBorder(im,1,1,1,1,cv2.BORDER_CONSTANT,value=mau); m=np.zeros((b.shape[0]+2,b.shape[1]+2),np.uint8)
    cv2.floodFill(b,m,(0,0),0,(tol,)*3,(tol,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4)
    return 255-m[2:-2,2:-2]
bg=np.median(to[:40,:40].reshape(-1,3),0); A=nen(to,tuple(map(float,bg)),16)
A[(np.abs(to.astype(int)-bg).max(2)<10)]=0
A=cv2.GaussianBlur(cv2.erode(A,np.ones((3,3))),(3,3),0); c=np.dstack([to,A])
# --- mat goc nhin thang
h=cv2.imread(G+'nhin-thang-chuan.png'); ha=nen(h,(255,255,255),12); k=3720/600
P=[(x-533,y) for x,y in [(660,0),(910,0),(910,212),(868,222),(852,268),(818,298),(785,308),(752,298),(730,262),(708,225),(660,212)]]
q=np.zeros(ha.shape,np.uint8); cv2.fillPoly(q,[np.int32(np.array(P)*k)],255); h=np.dstack([h,np.minimum(ha,q)])
top,chin=np.array((450,100.)),np.array((450,298.)); H=198; ht,hc=np.array((252,32))*k,np.array((252,305))*k
def da(x,a):
    v=cv2.cvtColor(x,cv2.COLOR_BGR2HSV); return (v[:,:,0]>=3)&(v[:,:,0]<=19)&(v[:,:,1]>55)&(v[:,:,1]<215)&(v[:,:,2]>110)&(a>128)
L0=cv2.cvtColor(to,cv2.COLOR_BGR2LAB).astype(float); Lh=cv2.cvtColor(h[:,:,:3],cv2.COLOR_BGR2LAB).astype(float)
m0=da(to,A); d=np.median(Lh[da(h[:,:,:3],h[:,:,3])],0)-np.median(L0[m0],0)
c[:,:,:3]=cv2.cvtColor(np.uint8(np.clip(L0+d*cv2.GaussianBlur(m0.astype(np.float32),(0,0),1)[:,:,None],0,255)),cv2.COLOR_LAB2BGR)
e=np.zeros(A.shape,np.uint8); cv2.ellipse(e,(450,182),(92,104),0,0,360,255,-1); e[285:]=0; c[e>0,3]=0
co=np.median(c[318:336,430:470,:3].reshape(-1,3),0)
nk=np.int32([(408,225),(492,225),(497,300),(500,322),(450,345),(400,322),(399,285),(400,255)])
hole=np.zeros(A.shape,np.uint8); cv2.fillPoly(hole,[nk],255); hole=(hole>0)&(c[:,:,3]<250); c[hole,:3]=co; c[hole,3]=255
for x_ in (399,):
    l_=np.zeros(A.shape,np.uint8); cv2.line(l_,(x_+1,255),(x_+1,318),255,3,cv2.LINE_AA); c[(l_>0)&hole,:3]=(22,20,28)
s=H*1.04/np.linalg.norm(hc-ht); hm=(ht+hc)/2; dm=(top+chin)/2
w=cv2.warpAffine(cv2.GaussianBlur(h,(0,0),.4/s),np.float32([[s,0,dm[0]-s*hm[0]],[0,s,dm[1]-s*hm[1]]]),(900,1600))
def de(o,w):
    a=w[:,:,3:]/255.; b=o[:,:,3:]/255.; na=a+b*(1-a)
    return np.dstack([np.uint8((w[:,:,:3]*a+o[:,:,:3]*b*(1-a))/np.maximum(na,1e-6)),np.uint8(na[:,:,0]*255)])
c=de(c,w)
# --- in ao
hsv=cv2.cvtColor(c[:,:,:3],cv2.COLOR_BGR2HSV); vang=((hsv[:,:,0]>=18)&(hsv[:,:,0]<=36)&(hsv[:,:,1]>110)&(c[:,:,3]>200)).astype(np.float32)
def dan(f,x,y,rong):
    p=cv2.imread(G+'toan-than/in-ao/'+f,-1); p=cv2.resize(p,(rong,max(1,int(p.shape[0]*rong/p.shape[1]))),interpolation=cv2.INTER_AREA)
    y0,x0=y-p.shape[0]//2,x-rong//2; r=c[y0:y0+p.shape[0],x0:x0+rong]; a=p[:,:,3:]/255.*vang[y0:y0+p.shape[0],x0:x0+rong][:,:,None]
    sh=np.clip(cv2.cvtColor(r[:,:,:3],cv2.COLOR_BGR2GRAY)/195.,.35,1.05)[:,:,None]; r[:,:,:3]=np.uint8(np.clip(r[:,:,:3]*(1-a)+p[:,:,:3]*sh*a,0,255))
for a in (('kafd.png',450,500,150),('aroya.png',450,456,62),('huy-hieu.png',512,440,40),('nike.png',386,446,34),('so-7.png',340,940,26)): dan(*a)
m=np.zeros(A.shape,np.uint8); cv2.fillPoly(m,[np.int32([(585,505),(690,480),(690,530),(590,560)])],255)
hem=(m>0)&(vang>0); v=c[:,:,2].astype(float)/245
# bang doi truong o sat gau tay ao trai
band=np.zeros(A.shape,np.uint8); cv2.line(band,(586,530),(674,496),255,24); band=(band>0)&(vang>0)
c[band,:3]=np.clip(np.array((170,70,25))*v[band][:,None],0,255)
# --- tach tay
PT=np.array([(322,352),(324,420),(322,500),(319,545),(319,700),(300,755),(182,795),(165,905),(52,905),(52,775),(110,755),(135,735),(195,590),(225,505),(250,415),(270,370),(295,352)])
def mk(P):
    m=np.zeros(A.shape,np.uint8); cv2.fillPoly(m,[np.int32(P)],255); return m
def lat(P): return np.c_[900-P[:,0],P[:,1]]
mt=mk(PT); mp=mk(lat(PT))
cat=c.copy(); cat[(mt>0)|(mp>0),3]=0
mau=np.median(c[400:450,340:380,:3].reshape(-1,3),0)
than=np.zeros_like(c)
for x,dau_ in ((322,1),(578,-1)):   # khop vai tron nam duoi lop than
    ctr=(x+dau_*16,394)
a_=cat[:,:,3:]/255.; b_=than[:,:,3:]/255.; na=a_+b_*(1-a_)
than=np.dstack([np.uint8((cat[:,:,:3]*a_+than[:,:,:3]*b_*(1-a_))/np.maximum(na,1e-6)),np.uint8(na[:,:,0]*255)])
n,lb,st,_=cv2.connectedComponentsWithStats((than[:,:,3]>20).astype(np.uint8))
than[(st[lb,cv2.CC_STAT_AREA]<2000)&(lb>0),3]=0; than[than[:,:,3]<60,3]=0; tr_=than[640:800,:,:]; tr_[:,:305,3]=0; tr_[:,595:,3]=0
for x,dau_ in ((321,1),(579,-1)):
    q_=np.int32([(x+dau_*22,345),(x-dau_*17,354),(x-dau_*6,394),(x+dau_*34,390)])
    m_=np.zeros(A.shape,np.uint8); cv2.fillPoly(m_,[q_],255); h_=(m_>0)&(than[:,:,3]<250); than[h_,:3]=mau; than[h_,3]=255
    cv2.line(than,(x,412),(x,548),(22,20,28,255),4,cv2.LINE_AA)
    m_=np.zeros(A.shape,np.uint8); cv2.fillPoly(m_,[np.int32([(x,398),(x+dau_*14,398),(x+dau_*14,548),(x,548)])],255)
    h_=(m_>0)&(than[:,:,3]<250); than[h_,:3]=mau; than[h_,3]=255
tayT=c.copy(); tayT[:,:,3]=np.minimum(c[:,:,3],mt); tayP=c.copy(); tayP[:,:,3]=np.minimum(c[:,:,3],mp)
def rot(o,deg):
    a=np.radians(deg);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);M=np.eye(3);M[:2,:2]=R;M[:2,2]=np.array(o,float)-R@o;return M
PAD=420; S=16
def uon(lop,trong,Ms):
    'trong(V)->(n,k) trong so; Ms: k ma tran'
    V=np.array([(x,y) for y in range(0,1601,S) for x in range(0,901,S)],float); nx=len(range(0,901,S))
    W=trong(V); Q=np.einsum('vb,bij,vj->vi',W,np.stack(Ms),np.c_[V,np.ones(len(V))])[:,:2]+PAD
    return V,Q,nx
def ve_lop(C,lop,V,Q,nx):
    for j in range(1600//S):
        for i in range(nx-1):
            p=j*nx+i
            for t in ((p,p+1,p+nx),(p+1,p+nx+1,p+nx)):
                s=np.float32(V[list(t)]);d=np.float32(Q[list(t)]);sx,sy=int(s[:,0].min()),int(s[:,1].min())
                pa=lop[sy:sy+S+1,sx:sx+S+1]
                if pa.size==0 or not pa[:,:,3].any(): continue
                x,y,wd,ht_=cv2.boundingRect(d)
                wp=cv2.warpAffine(pa,cv2.getAffineTransform(s-np.float32([sx,sy]),d-np.float32([x,y])),(wd,ht_),borderMode=cv2.BORDER_REFLECT)
                mm=np.zeros((ht_,wd),np.uint8);cv2.fillConvexPoly(mm,np.int32(np.round(d-[x,y])),255)
                roi=C[y:y+ht_,x:x+wd]
                if roi.shape[:2]!=mm.shape: continue
                mm=mm>0; a=wp[:,:,3]/255.; on=mm&(a>0.02)
                ra=roi[:,:,3]/255.; na=a+ra*(1-a)
                col=(wp[:,:,:3]*a[:,:,None]+roi[:,:,:3]*(ra*(1-a))[:,:,None])/np.maximum(na,1e-6)[:,:,None]
                roi[on,:3]=col[on]; roi[on,3]=np.uint8(na[on]*255)
def muot(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def ve(tay=0,khuyu=0,chan=0,dau=0):
    C=np.zeros((1600+2*PAD,900+2*PAD,4),np.uint8)
    hip=np.array((450,840.)); cT,cP=np.array((390,860.)),np.array((510,860.))
    def tw(V):  # than, dau, chan trai, chan phai
        wd=muot((325-V[:,1])/40); wc=muot((V[:,1]-850)/120); l=muot((450-V[:,0])/30+.5)
        return np.stack([(1-wd)*(1-wc),wd,wc*l,wc*(1-l)],1)
    ve_lop(C,than,*uon(than,tw,[np.eye(3),rot(np.array((450,300.)),dau),rot(cT,chan),rot(cP,-chan)]))
    for lop,dau_,vai_,khu in ((tayT,1,np.array((318,405.)),np.array((228,590.))),(tayP,-1,np.array((582,405.)),np.array((672,590.)))):
        tr=khu-vai_; tr=tr/np.linalg.norm(tr)
        def w_(V,khu=khu,tr=tr):
            u=muot((V-khu)@tr/60+.5); return np.stack([1-u,u],1)
        M1=rot(vai_,tay*dau_); M2=M1@rot(khu,khuyu*dau_)
        ve_lop(C,lop,*uon(lop,w_,[M1,M2]))
    o=C[:,:,:3]*(C[:,:,3:]/255.)+255*(1-C[:,:,3:]/255.)
    return np.uint8(o)
if __name__=='__main__':
    cv2.imwrite('/tmp/bd/goc.png',c)
    R=[]
    for lab,kw in (('goc',{}),('ha tay',dict(tay=-16)),('dang ngang',dict(tay=45)),('gio cao',dict(tay=120,khuyu=20)),('gap khuyu',dict(tay=30,khuyu=80)),('dang chan',dict(chan=12,tay=10))):
        t=time.time(); f=ve(**kw)[120:2200,60:1680]; f=cv2.resize(f,(486,624)); cv2.putText(f,lab,(8,28),0,.8,(0,0,0),2,cv2.LINE_AA); R.append(f)
    cv2.imwrite(D+'chu-a-cu-dong.jpg',np.vstack([np.hstack(R[:3]),np.hstack(R[3:])]))
    print('xong',round(time.time()-t0,1),'s')
