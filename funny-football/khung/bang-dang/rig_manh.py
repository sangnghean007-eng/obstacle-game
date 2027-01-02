# Ghep tu manh roi (than lien suon, tay kem ong tay ao) -> khong phai cat ong tay khoi than.
import cv2,numpy as np
D='/mnt/project-files/kho/bang-dang/'; G='/mnt/project-files/kho/ronaldo-mat-goc/'
to=cv2.imread(D+'manh-roi.jpg')
bg=np.median(to[:60,:60].reshape(-1,3),0)
def nen(im,mau,tol):
    b=cv2.copyMakeBorder(im,1,1,1,1,cv2.BORDER_CONSTANT,value=mau); m=np.zeros((b.shape[0]+2,b.shape[1]+2),np.uint8)
    cv2.floodFill(b,m,(0,0),0,(tol,)*3,(tol,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4)
    return 255-m[2:-2,2:-2]
A=nen(to,tuple(map(float,bg)),18); A[np.abs(to.astype(int)-bg).max(2)<10]=0
A=cv2.GaussianBlur(cv2.erode(A,np.ones((3,3))),(3,3),0)
n,lb,st,cen=cv2.connectedComponentsWithStats((A>40).astype(np.uint8))
ids=sorted(sorted(range(1,n),key=lambda i:-st[i,4])[:5],key=lambda i:cen[i][0])
assert len(ids)==5
def manh(i):
    m=cv2.dilate((lb==i).astype(np.uint8),np.ones((5,5)))>0
    return np.dstack([to,np.where(m,A,0).astype(np.uint8)])
fL,uL,than,uR,fR=[manh(i) for i in ids]
# --- mat da duyet
h=cv2.imread(G+'nhin-thang-chuan.png'); ha=nen(h,(255,255,255),12); k=3720/600
P=[(x-533,y) for x,y in [(660,0),(910,0),(910,212),(868,222),(852,268),(818,298),(785,308),(752,298),(730,262),(708,225),(660,212)]]
q=np.zeros(ha.shape,np.uint8); cv2.fillPoly(q,[np.int32(np.array(P)*k)],255); h=np.dstack([h,np.minimum(ha,q)])
X=int(round(cen[ids[2]][0])); X=1344
def da(x,a):
    v=cv2.cvtColor(x,cv2.COLOR_BGR2HSV); return (v[:,:,0]>=3)&(v[:,:,0]<=19)&(v[:,:,1]>55)&(v[:,:,1]<215)&(v[:,:,2]>110)&(a>128)
Lh=cv2.cvtColor(h[:,:,:3],cv2.COLOR_BGR2LAB).astype(float); mh=np.median(Lh[da(h[:,:,:3],h[:,:,3])],0)
def nhuom(c):   # da than cho cung mau voi mat
    L=cv2.cvtColor(c[:,:,:3],cv2.COLOR_BGR2LAB).astype(float); m=da(c[:,:,:3],c[:,:,3])
    d=mh-np.median(L[m],0); c[:,:,:3]=cv2.cvtColor(np.uint8(np.clip(L+d*cv2.GaussianBlur(m.astype(np.float32),(0,0),1)[:,:,None],0,255)),cv2.COLOR_LAB2BGR)
for c_ in (fL,uL,than,uR,fR): nhuom(c_)
for u_ in (uL,uR):   # vien kin quanh ong tay (Gemini bo ho canh trong)
    ct,_h=cv2.findContours((u_[:,:,3]>128).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(u_,ct,-1,(22,20,28,255),5,cv2.LINE_AA)
co=np.median(than[300:320,1325:1363,:3].reshape(-1,3),0)
e=np.zeros(A.shape,np.uint8); cv2.ellipse(e,(X,176),(92,104),0,0,360,255,-1); e[270:]=0; than[e>0,3]=0
nk=np.int32([(X-40,225),(X+40,225),(X+47,262),(X+46,300),(X,330),(X-45,300),(X-43,266)])
hole=np.zeros(A.shape,np.uint8); cv2.fillPoly(hole,[nk],255); hole=(hole>0)&(than[:,:,3]<250); than[hole,:3]=co; than[hole,3]=255
top,chin=np.array((X,92.)),np.array((X,290.)); ht,hc=np.array((252,32))*k,np.array((252,305))*k
s=198*1.04/np.linalg.norm(hc-ht); hm=(ht+hc)/2; dm=(top+chin)/2
w=cv2.warpAffine(cv2.GaussianBlur(h,(0,0),.4/s),np.float32([[s,0,dm[0]-s*hm[0]],[0,s,dm[1]-s*hm[1]]]),(A.shape[1],A.shape[0]))
def de(o,w):
    a=w[:,:,3:]/255.; b=o[:,:,3:]/255.; na=a+b*(1-a)
    return np.dstack([np.uint8((w[:,:,:3]*a+o[:,:,:3]*b*(1-a))/np.maximum(na,1e-6)),np.uint8(na[:,:,0]*255)])
than=de(than,w)
# --- khop
W,Hh=2000,1900; off=np.array((1000-1344,300))
def R(o,deg):
    a=np.radians(deg);r=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);M=np.eye(3);M[:2,:2]=r;M[:2,2]=np.array(o,float)-r@o;return M
def T(v): M=np.eye(3);M[:2,2]=v;return M
KX,KY=.72,.63   # manh tay Gemini ve to hon that ~1,6 lan: co ve dung so do nguoi that
def S(): M=np.eye(3);M[0,0]=KX;M[1,1]=KY;return M
def dat(C,lop,M):
    w=cv2.warpAffine(cv2.GaussianBlur(lop,(0,0),.5),M[:2],(W,Hh),flags=cv2.INTER_LINEAR)
    C[:]=de(C,w)
BEN=((uL,fL,np.array((862,398.)),np.array((810,815.)),np.array((534,598.)),np.array((1232,400.)),1),
     (uR,fR,np.array((1826,398.)),np.array((1878,815.)),np.array((2156,598.)),np.array((1456,400.)),-1))
# khuyu: cat bang hai manh o truc khop, chinh be ngang cho bang nhau, lot mot khop tron o duoi
def hang(p,y): x=np.where(p[y,:,3]>128)[0]; return x.min(),x.max()
KHOP=[]
for u,f,vai,khuU,khuF,vaiT,d in BEN:
    yu,yf=int(khuU[1])-12,int(khuF[1])+22
    a,b=hang(u,yu); c_,e_=hang(f,yf)
    khuU[:]=((a+b)/2,yu); khuF[:]=((c_+e_)/2,yf)
    mau_=np.median(u[yu-30:yu-6,(a+b)//2-15:(a+b)//2+15,:3].reshape(-1,3),0)
    u[yu+40:,:,3]=0; f[:yf-40,:,3]=0
    KHOP.append(((b-a)*KX/2, (b-a)/(e_-c_), mau_))
def lop(l,M): C=np.zeros((Hh,W,4),np.uint8); dat(C,l,M); return C
def toi(c): return (cv2.cvtColor(c[:,:,:3],cv2.COLOR_BGR2GRAY)<95)&(c[:,:,3]>80)
def muot(x): x=np.clip(x,0,1); return x*x*(3-2*x)
# moi tay thanh MOT hinh lien (noi mo o khuyu), roi uon bang luoi: khong con hai manh xoay chong len nhau
TAY=[]
for (u,f,vai,khuU,khuF,vaiT,d),(rk,tl,mk) in zip(BEN,KHOP):
    Mu=T(off)@T(vaiT)@S()@T(-vai); khu=(Mu@np.r_[khuU,1])[:2]
    W_=np.eye(3); W_[0,0]=KX*tl; W_[1,1]=KY
    U=lop(u,Mu); F=lop(f,T(khu)@W_@T(-khuF))
    v0=(T(off)@np.r_[vaiT,1])[:2]; tr=(khu-v0)/np.linalg.norm(khu-v0)
    yy,xx=np.mgrid[:Hh,:W]; dx=(xx-khu[0])*tr[0]+(yy-khu[1])*tr[1]
    w=muot(dx/36+.5)
    aU=U[:,:,3]/255.*(1-muot((dx-14)/10)); aF=F[:,:,3]/255.*muot((dx+24)/10)
    wu=aU*(1-w); wf=aF*w; sw=wu+wf
    col=(U[:,:,:3]*wu[:,:,None]+F[:,:,:3]*wf[:,:,None])/np.maximum(sw,1e-6)[:,:,None]
    al=np.clip(aU*(dx<=0)+aF*(dx>0)+ (1-np.abs(np.clip(dx/18,-1,1)))*np.minimum(aU,aF),0,1)
    one=(sw<1e-6)&(al>0); col[one]=np.where((dx<=0)[one][:,None],U[:,:,:3][one],F[:,:,:3][one])
    TAY.append((np.dstack([np.uint8(col),np.uint8(al*255)]),v0,khu,tr,d))
S_=14
def uon(img,v0,khu,tr,goc_vai,goc_khuyu):
    ys,xs=np.where(img[:,:,3]>0); x0,x1,y0,y1=xs.min()-S_,xs.max()+S_,ys.min()-S_,ys.max()+S_
    gx=np.arange(x0,x1+S_,S_); gy=np.arange(y0,y1+S_,S_); nx=len(gx)
    V=np.array([(x,y) for y in gy for x in gx],float)
    M1=R(v0,goc_vai); M2=M1@R(khu,goc_khuyu)
    h=np.c_[V,np.ones(len(V))]; u=muot(((V-khu)@tr)/90+.5)[:,None]
    Q=(h@M1.T)[:,:2]*(1-u)+(h@M2.T)[:,:2]*u
    C=np.zeros((Hh,W,4),np.uint8)
    for j in range(len(gy)-1):
        for i in range(nx-1):
            p=j*nx+i
            for t in ((p,p+1,p+nx),(p+1,p+nx+1,p+nx)):
                s_=np.float32(V[list(t)]); q=np.float32(Q[list(t)]); sx,sy=int(s_[:,0].min()),int(s_[:,1].min())
                pa=img[sy:sy+S_+1,sx:sx+S_+1]
                if pa.size==0 or not pa[:,:,3].any(): continue
                x,y,wd,ht_=cv2.boundingRect(q)
                if x<0 or y<0 or x+wd>W or y+ht_>Hh: continue
                wp=cv2.warpAffine(pa,cv2.getAffineTransform(s_-np.float32([sx,sy]),q-np.float32([x,y])),(wd,ht_),borderMode=cv2.BORDER_REFLECT)
                mm=np.zeros((ht_,wd),np.uint8); cv2.fillConvexPoly(mm,np.int32(np.round(q-[x,y])),255)
                roi=C[y:y+ht_,x:x+wd]; on=(mm>0)&(wp[:,:,3]>roi[:,:,3]); roi[on]=wp[on]
    return C
def ve(tay=30,khuyu=0):
    C=np.zeros((Hh,W,4),np.uint8); T_=lop(than,T(off)); tayao=np.zeros((Hh,W),bool); vaiAo=[]
    for img,v0,khu,tr,d in TAY:
        A_=uon(img,v0,khu,tr,tay*d,khuyu*d); C=de(C,A_)
        tayao|=cv2.erode((A_[:,:,3]>200).astype(np.uint8),np.ones((9,9)))>0
        vaiAo.append((v0,d))
    O=de(C,T_)
    # vai: trong dai vien suon than, cho nao ong tay che ben duoi thi lay luon diem anh ong tay
    dai=(T_[:,:,3]>0)&~(cv2.erode((T_[:,:,3]>200).astype(np.uint8),np.ones((17,17)))>0)
    yy,xx=np.ogrid[:Hh,:W]
    for v,d in vaiAo:
        vung=(yy>v[1]-80)&(yy<v[1]+95)&((xx-v[0])*d<40)
        m=dai&tayao&vung; O[m]=C[m]
    o=O[:,:,:3]*(O[:,:,3:]/255.)+255*(1-O[:,:,3:]/255.)
    return np.uint8(o)
POSE=(('xuoi tay',dict(tay=0)),('chu A',dict(tay=35)),('dang ngang',dict(tay=80)),('gio cao',dict(tay=150,khuyu=15)),('gap khuyu',dict(tay=45,khuyu=95)),('chao',dict(tay=100,khuyu=60)))
def bang():
    Rr=[]
    for lab,kw in POSE:
        f=cv2.resize(ve(**kw),(600,570)); cv2.putText(f,lab,(8,28),0,.8,(0,0,0),2,cv2.LINE_AA); Rr.append(f)
    cv2.imwrite(D+'manh-cu-dong.jpg',np.vstack([np.hstack(Rr[:3]),np.hstack(Rr[3:])]))
def nach(ten):   # phong to hai nach o moi tu the
    Rr=[]
    for lab,kw in POSE:
        f=ve(**kw); L=f[560:900,760:980]; Rp=f[560:900,1032:1252]
        t=cv2.resize(np.hstack([L,np.zeros((340,8,3),np.uint8),Rp]),None,fx=1.5,fy=1.5); cv2.putText(t,lab,(6,22),0,.7,(0,0,0),2); Rr.append(t)
    cv2.imwrite(ten,np.vstack([np.hstack(Rr[:3]),np.hstack(Rr[3:])]))
if __name__=='__main__':
    bang(); nach('/tmp/bd/nach.jpg'); print('xong')
