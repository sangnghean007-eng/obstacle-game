"""Cảnh 4g (0,9 giây): khán đài hai phe. Bên MU nhổm lên rồi xẹp xuống chết lặng, máy quật sang bên khách đang nhảy. python3 canh4g.py anh 0 .5 | i/n"""
import sys,os; import cv2,numpy as np; import xuong as X_
L='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/'; C='/tmp/c3/'; FPS=24; GIAY=.9; W,H=2760,1920; SS=1
muot=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def doc(i): return cv2.imread(L+f'nhan-vat/roi/khan-gia_{i}.png',-1)
def nhan(a): a=a.astype(np.float32); return np.dstack([a[...,:3]*a[...,3:]/255,a[...,3]])
def doimau(a,i,kieu):                                                       # hàng sau: đổi màu áo khoác, tóc cho khỏi trùng người
    h=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2HSV).astype(int); Hh,S,V=[h[...,j] for j in range(3)]; Y=np.mgrid[0:a.shape[0],0:a.shape[1]][0]/a.shape[0]
    ao=((Hh>30)&(Hh<135)&(S>25))|((S<70)&(V<100)&(Y>.2)); ao&=~((Hh<14)&(S>150)); m=cv2.GaussianBlur(ao.astype('f4'),(0,0),1.)[...,None]; v=(V/255.)[...,None]*1.25; mau=np.array(kieu,float); b=a.copy(); b[...,:3]=(a[...,:3]*(1-m)+np.minimum(255,v*mau+6)*m); return b
def toi(a,k,nen=(38,28,34)): b=a.copy().astype('f4'); b[...,:3]=b[...,:3]*k+np.array(nen)*(1-k); return b
def dan(O,im,M):                                                             # M: ảnh -> khung
    h,w=im.shape[:2]; P=(M[:,:2]@np.array([[0,w,0,w],[0,0,h,h]])+M[:,2:]); x0,y0=np.maximum(0,np.floor(P.min(1)-2)).astype(int); x1,y1=np.ceil(P.max(1)+2).astype(int); x1,y1=min(1080,x1),min(1920,y1)
    if x1<=x0+2 or y1<=y0+2: return
    N=M.copy(); N[:,2]-=(x0,y0); s=np.sqrt(abs(np.linalg.det(M[:,:2]))); im=cv2.GaussianBlur(im,(0,0),.33/s) if s<.75 else im; p=cv2.warpAffine(im,np.float32(N),(x1-x0,y1-y0),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_LINEAR).clip(0,255); R=O[y0:y1,x0:x1]; R[:]=R*(1-p[...,3:]/255)+p[...,:3]
def the(x,y,s,g,neo,cam,ex=1.,ey=1.,lat=False):                             # neo trên ảnh đặt vào (x,y) thế giới
    cx,cy,z=cam; r=np.deg2rad(g); A=np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])@np.diag([s*ex*(-1 if lat else 1),s*ey])*z; p=np.array(((x-cx)*z+540,(y-cy)*z+960)); return np.c_[A,p-A@np.array(neo,float)]
# --- người: (tranh, x, y đáy, cỡ, lật, phe, pha)
k4=953/661.; K4={k:((x-936)*k4,y*k4) for k,(x,y) in dict(N=(1127,190),D=(1127,90),sX=(1032,210),eX=(966,188),wX=(1000,75),gX=(1018,35),sG=(1222,210),eG=(1290,185),wG=(1250,75),gG=(1232,35),hX=(1085,480),hG=(1170,480),kX=(1062,590),kG=(1192,590),aX=(1050,640),aG=(1205,640),tX=(1045,655),tG=(1210,655)).items()}
T4=X_.tach_tay(X_.Tranh(L+'nhan-vat/roi/khan-gia_4.png',K4,500.,cung=6),(1072-936)*k4,(1186-936)*k4,155*k4); G4=T4.goc()
T4b=X_.Tranh.__new__(X_.Tranh); T4b.__dict__=dict(T4.__dict__); T4b.im=nhan(toi(T4.im,.62)); q=toi(np.dstack([T4.im[...,:3]/np.maximum(T4.im[...,3:]/255,.01),T4.im[...,3]]),.62); T4b.im=nhan(q)
r_=np.random.default_rng(8); I={i:nhan(doc(i)) for i in range(1,7)}
MAUAO=[(120,92,60),(70,74,120),(96,110,92),(150,140,128),(66,60,58),(60,96,132)]
def sau(i,j,k): return nhan(toi(doimau(doc(i),i,MAUAO[j%6]),k))
HANG=[]
for h_,(yd,co,toi_,dx,x0) in enumerate(((1040,.60,.42,250,60),(1290,.80,.62,330,-90))):
    for phe,ds,xa,xb in (('do',(3,1,2),0,1240),('khach',(5,6,4),1580,W+100)):
        x=xa+x0%200; j=0
        while x<xb-60: i=ds[(j+h_)%3]; HANG.append((sau(i,j*2+h_*3+(phe=='do'),toi_),i,x+r_.uniform(-25,25),yd+r_.uniform(-18,18),co*r_.uniform(.95,1.05),bool((j+h_)%2),phe,r_.uniform(0,6.28))); x+=dx; j+=1
TRUOC=[(I[1],1,265,1745,1.17,False,'do',0.),(I[2],2,690,1740,1.17,False,'do',1.3),(I[3],3,1075,1750,1.13,False,'do',2.),(None,4,1760,1750,1.16,False,'khach',.4),(I[5],5,2190,1760,1.13,False,'khach',2.2),(I[6],6,2560,1770,1.10,False,'khach',3.9)]
# --- nền: khán giả xa, lối đi có tay vịn ngăn hai phe, tường trước
def nen_():
    N=cv2.imread(C+'nen3c.png'); p=N[1000:1600,150:1330]; p=cv2.resize(p,(W//2+40,700),interpolation=cv2.INTER_CUBIC); q=np.hstack([p,p[:,::-1]])[:,:W]; q=cv2.resize(np.vstack([q,q[::-1]]),(W,1400)); q=cv2.GaussianBlur(q,(0,0),2.2).astype('f4')*.62; O=np.zeros((H,W,3),'f4'); O[:]=(34,26,32); O[:1400]=q
    P=lambda x,y:(int(x*8),int(y*8))
    xl=lambda y:1300-(y-500)*.045; xr=lambda y:1470+(y-500)*.085                       # lối đi loe dần xuống
    Z=O.clip(0,255).astype('u1'); cv2.fillPoly(Z,[np.int32([P(xl(0),0),P(xr(0),0),P(xr(H),H),P(xl(H),H)])],(74,70,72),cv2.LINE_AA,3)
    y=0.; b=34.
    while y<H:
        cv2.fillPoly(Z,[np.int32([P(xl(y),y),P(xr(y),y),P(xr(y+b*.42),y+b*.42),P(xl(y+b*.42),y+b*.42)])],(98,94,96),cv2.LINE_AA,3); cv2.line(Z,P(xl(y+b*.42),y+b*.42),P(xr(y+b*.42),y+b*.42),(40,190,226),max(3,int(b*.1)),cv2.LINE_AA,3); cv2.line(Z,P(xl(y+b*.42),y+b*.42+b*.09),P(xr(y+b*.42),y+b*.42+b*.09),(26,22,24),3,cv2.LINE_AA,3); y+=b; b*=1.055
    return Z.astype('f4')
NEN=nen_()
def rao():                                                                    # tay vịn hai bên lối đi + tường trước, có alpha
    Z=np.zeros((H,W,4),np.uint8); P=lambda x,y:(int(x*8),int(y*8))
    def ong(a,b,d,m=(206,208,212)): cv2.line(Z,P(*a),P(*b),(20,18,20,255),d+10,cv2.LINE_AA,3); cv2.line(Z,P(*a),P(*b),m+(255,),d,cv2.LINE_AA,3)
    for x0,k,dx in ((1300,-.045,-26),(1470,.085,30)):
        f=lambda y:x0+(y-500)*k+dx
        for y in (560,800,1080,1400): ong((f(y),y),(f(y),y-150-y*.09),9+y//200)
        ong((f(560),360),(f(1560),1240),13)
    y0=1560; cv2.rectangle(Z,(0,y0),(W,H),(38,34,196,255),-1); cv2.rectangle(Z,(0,y0),(W,y0+26),(232,232,236,255),-1); [cv2.line(Z,(0,y),(W,y),(20,18,20,255),7) for y in (y0,y0+28)]; cv2.rectangle(Z,(0,y0+230),(W,H),(30,26,150,255),-1); cv2.line(Z,(0,y0+230),(W,y0+230),(20,18,20,255),6)
    for x in range(120,W,460): cv2.line(Z,(x,y0+30),(x,H),(26,22,130,255),5)
    return nhan(Z)
RAO=rao()
XEP=.21                                                                       # giây 26,9 của phim: bên đỏ xẹp xuống
def nhom(t,ph): return (62+22*np.sin(t*19+ph))*(1-muot(t,XEP,XEP+.10))*(.8+.2*np.sin(ph))-16*np.exp(-((t-XEP-.12)/.05)**2)
def nhay(t,ph,A): u=(t*2.5+ph/6.28)%1; a=4*u*(1-u); return A*a,1-.05*(a<.12)*(1-a/.12)
def khan5(im,t):                                                               # khăn giơ cao lượn sóng
    h,w=im.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4')); k=np.clip((h*.20-Y)/(h*.05),0,1)*np.clip((X-w*.12)/40,0,1)*np.clip((w*.88-X)/40,0,1); return cv2.remap(im,X,(Y+k*15*np.sin(X/w*9-t*26)).astype('f4'),1)
def mat(im,i,t): return im
def nguoi(O,n,t,cam,lon):
    im,i,x,y,s,lat,phe,ph=n
    if phe=='do':
        up=nhom(t,ph)*(1 if lon else .6); k=float(muot(t,XEP,XEP+.12)); g=(1.2*np.sin(t*11+ph)*(1-k)+(1.6 if i==1 else -1.4)*k)*(-1 if lat else 1); h,w=im.shape[:2]; dan(O,im,the(x,y-up,s,g,(w/2,h),cam,1+.012*k,1-.022*k,lat)); return
    a,sq=nhay(t+.0,ph,105 if lon else 60); g=3.2*np.sin(t*15+ph)
    if i==4:
        T=T4 if lon else T4b; pm=500*s*cam[2]; w=np.sin(t*31+ph); th=dict(D=(6*np.sin(t*16+ph),1.),eX=(9*w,1.),wX=(16*w,1.),eG=(-9*w,1.),wG=(-16*w,1.),N=(g*.7,1.)); Q=X_.dungxuong(G4,(0,0),pm,th); p=np.array(((x-cam[0])*cam[2]+540,(y-a-cam[1])*cam[2]+960)); d=p-(Q['aX']+Q['aG'])/2; X_.ve(O,T,{k:v+d for k,v in Q.items()},pm); return
    if im is None: return
    if i==5: im=khan5(im,t+ph)
    h,w=im.shape[:2]; dan(O,im,the(x,y-a,s,g*(1.5 if i==6 else 1),(w/2,h),cam,2-sq,sq,lat))
def camera(t): k=float(muot(t,.36,.60)); k=k+.03*np.sin(np.clip((t-.60)/.18,0,1)*np.pi); return 560+18*t+(2150-560)*k,975-12*t-25*k,1.0+.03*t+.02*k
def F1(t):
    cam=camera(t); O=np.zeros((1920,1080,3),'f4'); M=np.float32([[cam[2],0,540-cam[0]*cam[2]],[0,cam[2],960-cam[1]*cam[2]]]); O[:]=cv2.warpAffine(NEN,M,(1080,1920),flags=1,borderMode=cv2.BORDER_REPLICATE)
    vis=lambda n:abs(n[2]-cam[0])<900
    for h_ in (0,1):
        for n in [n for n in HANG if (n[3]>1160)==bool(h_) and vis(n)]: nguoi(O,n,t,cam,False)
    for n in TRUOC:
        if vis(n): nguoi(O,n,t,cam,True)
    r=cv2.warpAffine(RAO,M,(1080,1920),flags=1,borderMode=cv2.BORDER_REPLICATE); O[:]=O*(1-r[...,3:]/255)+r[...,:3]
    return O
def F(t):
    v=abs(camera(t+.01)[0]-camera(t-.01)[0])/.02/24                             # vệt máy quật: trung bình vài lát trong nửa khung, đúng như máy quay thật
    n=1 if v<60 else 19; return (sum(F1(t+(k-(n-1)/2)/n*.45/24) for k in range(n))/n).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='anh': cv2.imwrite('z.jpg',np.hstack([cv2.resize(F(float(x)),None,fx=.4,fy=.4,interpolation=3) for x in sys.argv[2:]]))
    else:
        i,n=map(int,sys.argv[1].split('/')); os.makedirs('f4g',exist_ok=True)
        for k in range(i,round(GIAY*FPS),n): cv2.imwrite(f'f4g/{k:04d}.png',F(k/FPS))
