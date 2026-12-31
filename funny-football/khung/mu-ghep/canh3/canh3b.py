"""Cảnh 3b bản 3 (1,7 giây): Maguire nằm sấp thấy từ đầu tới hông, một tay ôm cổ, một tay đập cỏ; im bặt hé mắt nhìn trọng tài đứng sau; kêu to và đập tiếp."""
import sys,os; L='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/'; sys.path[:0]=['/tmp/c3','/tmp/cd']; 
import cv2,numpy as np,subprocess; import xuong as X_
from ghep import Canh,muot
C='/tmp/c3/'; FPS=24; GIAY=1.7; HOR,CAO=1029,.25; Z=1.5
def nhan(f,s=1.): a=cv2.imread(C+f,-1).astype('f4'); a[...,:3]*=a[...,3:]/255; return a
THAN,TP,TT,MEU,HE=[nhan(f) for f in ('s_than.png','s_tp.png','s_tt.png','s_meu.png','s_he.png')]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','13.2','-t','1.9','-i',L+'phan-1/phac-phan-1-ban-2.mp4','-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,'f4'); E=np.array([np.sqrt((x[i:i+1000]**2).mean()) for i in range(0,len(x)-1000,1000)]); E=np.convolve(np.pad(E,1,'edge'),[.25,.5,.25],'valid')/.26
to=lambda t: float(np.interp(t*24,np.arange(len(E)),E)); HE0,HE1=.60,1.08
from canh3a import tps
CO_=np.float32([(80,330),(480,50),(810,330),(820,550),(730,700),(190,470),(540,470),(330,660),(690,880),(120,650),(60,60),(900,60),(950,900)]); MI=np.float32([(380,735),(265,840),(495,820),(380,865),(330,1040),(560,1000),(225,950),(300,440),(385,440)]); DI=np.float32([(0,-14),(-6,10),(10,8),(0,58),(0,46),(4,26),(-2,30),(0,-16),(0,-16)]); P0=np.r_[CO_,MI]
def mieng(t):
    if t<HE0: return -.35+1.05*to(t) if t<HE0-.09 else (-.8 if t<HE0-.045 else -1.35)
    if t<HE1: return 0.
    return -.9 if t<HE1+.03 else -.2+1.35*to(t)*(1 if t>HE1+.07 else .8)
def dan(O,im,M):
    s=np.sqrt(abs(np.linalg.det(M[:,:2]))); im=cv2.GaussianBlur(im,(0,0),.33/s) if s<.75 else im; p=cv2.warpAffine(im,np.float32(M),(1080,1920),flags=1); O[:]=O*(1-p[...,3:]/255)+p[...,:3]
# khung người: toạ độ x_sap -> thế giới (nền 1080x1920)
SC=1.10; OX,OY=26-40*SC,1618-790*SC
def gx(p,t,n): return np.array((OX+p[0]*SC,OY+p[1]*SC+n))
def Mx(cam): return cam[2],np.array((540-cam[0]*cam[2],960-cam[1]*cam[2]))
def thuong(cam,n,tr=0.):                                                      # lớp thân, không xoay
    z,d=Mx(cam); s=SC/Z*z; return np.float32([[s,0,OX*z+d[0]],[0,s*(1-tr),(OY+n)*z+d[1]+790*SC*z*tr]])
def tay2(im,p0,p1,O,cam,n,rong=34):                                           # uốn một cánh tay hai khúc: p0 ba khớp gốc (x_sap), p1 ba khớp đích
    z,d=Mx(cam); h,w=im.shape[:2]; G=12; ys,xs=np.mgrid[0:h+G:G,0:w+G:G].astype('f4'); P=np.stack([xs,ys],-1)/Z; p0,p1=np.array(p0,float),np.array(p1,float); V=[]; D=[]
    for i in (0,1):
        a,b=p0[i],p0[i+1]; e=b-a; q=np.clip(((P-a)@e)/(e@e),0,1); D.append(np.hypot(*np.moveaxis(P-a-q[...,None]*e,-1,0))/rong); f=p1[i+1]-p1[i]; g=np.arctan2(f[1],f[0])-np.arctan2(e[1],e[0]); l=np.hypot(*f)/np.hypot(*e); u=e/np.hypot(*e); M=np.eye(2)+(l-1)*np.outer(u,u); R=np.array([[np.cos(g),-np.sin(g)],[np.sin(g),np.cos(g)]])@M; V.append((P-a)@R.T+p1[i])
    D=np.stack(D,-1); W=np.exp(-3.5*(D-D.min(-1,keepdims=True))); W/=W.sum(-1,keepdims=True); Q=(W[...,:1]*V[0]+W[...,1:]*V[1]); Q=((Q*SC+(OX,OY+n))*z+d).astype('f4'); gh,gw=xs.shape; I=np.arange(gh*gw).reshape(gh,gw); a_,b_,c_,d_=[q.ravel() for q in(I[:-1,:-1],I[:-1,1:],I[1:,:-1],I[1:,1:])]; T=np.r_[np.c_[a_,b_,c_],np.c_[b_,d_,c_]]; al=cv2.dilate((im[...,3]>2).astype('u1'),np.ones((25,25),'u1')); on=al[np.clip(ys,0,h-1).astype(int),np.clip(xs,0,w-1).astype(int)].ravel()>0; T=T[on[T].any(1)]; T=T[np.argsort(W.reshape(-1,2)[T][...,1].mean(1),kind='stable')]
    m=X_.rast(Q.reshape(-1,2),np.stack([xs,ys],-1).reshape(-1,2),T,1920,1080); s=SC/Z*z; p=cv2.remap(cv2.GaussianBlur(im,(0,0),max(.01,.3/s)),m[...,0],m[...,1],1,borderMode=cv2.BORDER_CONSTANT); O[:]=O*(1-p[...,3:]/255)+p[...,:3]
def xoay(p,c,g): r=np.deg2rad(g); d=np.array(p,float)-c; return c+np.array((d[0]*np.cos(r)-d[1]*np.sin(r),d[0]*np.sin(r)+d[1]*np.cos(r)))
DAP=[.10,.31,.50,1.25,1.42,1.60]                                                # các lần tay đập xuống cỏ
def nang(t):                                                                   # 0: tay chạm cỏ, 1: giơ cao nhất
    if HE0-.05<=t<HE1: return .62*float(muot(t,HE0-.06,HE0+.03))
    c=[d for d in DAP if d>t]; q=[d for d in DAP if d<=t]; a=q[-1] if q else -.10; b=c[0] if c else 9.
    if t<HE0 and b>HE0: b=9.
    if t>=HE1 and (not q or q[-1]<HE1): return .62+.38*float(muot(t,HE1,1.15))-float(np.clip((t-1.17)/.08,0,1))**2
    if b>5: return .0
    u=(t-a)/(b-a); return float(np.sin(np.pi*min(1,u*.83))**.8 if u<.6 else max(0,np.sin(np.pi*.5)*(1-((u-.6)/.4)**2)))
va=lambda t: sum(np.exp(-(t-d)*22)*np.cos((t-d)*70) for d in DAP if t>=d)       # rung sau mỗi cú đập
def dau(O,t,cam,n):
    he=HE0<=t<HE1; im=HE if he else MEU; k=0 if he else 1; g=k*(3.*np.sin(t*25)+2.*va(t))+(-7*float(muot(t,HE0,HE0+.12)) if he else 0)-4*float(muot(t,HE1,HE1+.08))*(t>=HE1); z,d=Mx(cam); s=.36*SC*z; h,w=im.shape[:2]
    U,V=np.meshgrid(np.arange(0,1088,8),np.arange(400,1608,8)); c=gx((455,395),t,n)*z+d; r=np.deg2rad(-g); X,Y=U-c[0],V-c[1]; x_=(X*np.cos(r)-Y*np.sin(r))/s+(455-243.4)/.36; y_=(X*np.sin(r)+Y*np.cos(r))/s+(395-56)/.36; q=np.c_[x_.ravel(),y_.ravel()]; m=tps(P0+np.r_[np.zeros((len(CO_),2)),DI*mieng(t)],P0)(q)
    if he: li=12*float(muot(t,.68,.76))-26*float(muot(t,.84,.90))+14*float(muot(t,.98,1.03)); w_=np.exp(-((m[:,0]-245)/34)**2-((m[:,1]-522)/26)**2); m[:,0]-=li*w_
    m=m.reshape(U.shape+(2,)).astype('f4'); u,v=np.meshgrid(np.arange(1080)/8,np.arange(1200)/8); M=cv2.remap(m,u.astype('f4'),v.astype('f4'),1); p=cv2.remap(cv2.GaussianBlur(im,(0,0),.30/s),M[...,0],M[...,1],1,borderMode=cv2.BORDER_CONSTANT); R=O[400:1600]; R[:]=R*(1-p[...,3:]/255)+p[...,:3]
def maguire(O,t,cam):
    n=3.*np.sin(t*25)*(0 if HE0<=t<HE1 else 1)-10*abs(va(t))*.6; h=nang(t); thuong_=thuong(cam,n,0.); dan(O,THAN,thuong_); dau(O,t,cam,n)
    # tay ôm cổ: khuỷu tì cỏ, cẳng tay gập lên cổ (0..0,2 giây rời cỏ)
    k=float(muot(t,-.05,.17)); el=np.array((262,652.)); g0=np.arctan2(712-600,150-275); g1=np.deg2rad(-60+3*np.sin(t*25)); g1-=2*np.pi if g1>g0 else 0; g=g0+(g1+2*np.pi-g0 if g1+2*np.pi-g0<np.pi*1.6 else g1-g0)*k; l=168+50*k; e1=np.array((275,600.))*(1-k)+el*k
    tay2(TT,[(335,545),(275,600),(150,712)],[(318,548),e1,e1+l*np.array((np.cos(g),np.sin(g)))],O,cam,n)
    co_truoc(O,t,cam,True)
    a=np.array((720,508.)); b=np.array((752,612.)); c=np.array((520,735.)); b2=xoay(b,a,16*h); c2=xoay(b2+(c-b),b2,27*h); tay2(TP,[a,b,c],[a,b2,c2],O,cam,n*(1-.6*(h<.1)))
# --- người phía sau
K_R3=dict(N=(598,576),D=(606,376),sX=(322,612),eX=(106,576),wX=(142,288),gX=(195,155),sG=(792,630),eG=(1036,620),wG=(983,332),gG=(947,199),hX=(372,1284),hG=(637,1284),kX=(359,1638),kG=(704,1638),aX=(359,2036),aG=(757,2058),tX=(239,2169),tG=(784,2249))
K_TT=dict(N=(199,185),D=(206,78),sX=(149,256),eX=(235,299),wX=(363,309),gX=(434,303),sG=(280,263),eG=(306,363),wG=(370,470),gG=(398,527),hX=(142,555),hG=(228,555),kX=(142,712),aX=(50,890),tX=(78,968),kG=(235,719),aG=(270,926),tG=(356,976))
import tachdo; R3=tachdo.tachr(X_.Tranh(C+'x_r3.png',K_R3,2230/1.8,cung=6)); TR=X_.Tranh(C+'tt_than.png',K_TT,1010/1.85,G=3,bk={2:.12,3:.001,4:.001}); TAY=nhan('tt_tay.png')
def dat(O,T,th,cam,X,sm,neo,day=.10):
    pm=sm*cam[2]; Q=X_.dungxuong(T.goc(),(0,0),pm,th); x,y=(X-cam[0])*cam[2]+540,(HOR+CAO*sm-cam[1])*cam[2]+960; a=(Q['aX']+Q['aG'])/2 if neo=='2' else Q[neo]; d=np.array((x,y-day*pm))-a
    z=np.zeros((960,540),np.float32); cv2.ellipse(z,(int(x/2),int(y/2)),(int(.5*pm/2),int(.04*pm/2)),0,0,360,1.,-1); m=cv2.resize(cv2.GaussianBlur(z,(0,0),4),(1080,1920))[...,None]*.45; O[:]=O*(1-m)+O*np.array((.3,.36,.28),np.float32)*m
    Q={k:v+d for k,v in Q.items()}; X_.ve(O,T,Q,pm); return Q
def trongtai(O,t,cam):
    Q=dat(O,TR,dict(D=(6+3*np.sin(t*3),1.),N=(3+1.*np.sin(t*4),1.),eG=(5*np.sin(t*5),1.)),cam,128+16*t,330,'aG',.115); f=330*cam[2]/TR.pm; g=58+6*np.sin(t*4)-16*float(muot(t,1.2,1.6)); r=np.deg2rad(g); p=Q['sX']+(np.array((192,286.))-K_TT['sX'])*f; M=np.float32([[np.cos(r)*f,-np.sin(r)*f,0],[np.sin(r)*f,np.cos(r)*f,0]]); M[:,2]=p-M[:,:2]@np.float32((192,286)); dan(O,TAY,M)
def rein(O,t,cam): w=np.sin(t*15); dat(O,R3,dict(D=(9*np.sin(t*13),1.),eX=(5*w,1.),wX=(17*w,1.),gX=(12*np.sin(t*15-.7),1.),eG=(-5*w,1.),wG=(-17*w,1.),gG=(-12*np.sin(t*15-.7),1.),N=(1.6*np.sin(t*6),1.)),cam,850,300,'2')
r_=np.random.default_rng(4); LA=sorted([(r_.uniform(-40,1120),r_.uniform(0,1),r_.uniform(50,95),r_.uniform(-.5,.5),r_.uniform(0,6.28),r_.integers(4)) for _ in range(900)],key=lambda b:b[1]); LB=sorted([(r_.uniform(-40,1120),r_.uniform(0,1),r_.uniform(45,85),r_.uniform(-.5,.5),r_.uniform(0,6.28),r_.integers(4)) for _ in range(330)],key=lambda b:b[1]); MAU=((58,122,78),(66,146,100),(78,166,126),(92,184,148)); BAN=[(r_.uniform(-150,150),r_.uniform(.5,1),r_.uniform(9,20),r_.uniform(0,6.28),r_.uniform(-9,9),r_.integers(4)) for _ in range(26)]
def co_truoc(O,t,cam,sau=False):
    SS=2; z=cv2.resize(O.clip(0,255).astype(np.uint8)[1340:],(1080*SS,580*SS),interpolation=1); rung=sum(np.exp(-(t-d)*16) for d in DAP if t>=d)
    M=lambda p:((np.array(p,float)-(cam[0],cam[1]))*cam[2]+(540,960)-(0,1340))*SS
    for x,d,h,n,ph,c in (LB if sau else LA):
        y=(1505+d*95) if sau else 1592+d*430; w=4.5+6*d; gan=np.exp(-((x-545)/170)**2); dx=n*h+6*np.sin(t*3+ph)+14*rung*gan*np.sin(t*50+ph); a=M([(x-w,y),(x-w*.5+dx*.35,y-h*.55),(x+dx,y-h),(x+w*.6+dx*.35,y-h*.55),(x+w,y)]); cv2.fillPoly(z,[np.int32(a*8)],MAU[c],cv2.LINE_AA,3)
    for d in ([] if sau else DAP):
        u=t-d
        if 0<u<.33:
            for vx,k,l,ph,om,c in BAN: q=M([(545+vx*.5+vx*4.2*u,1590-k*1150*u+2900*u*u)])[0]; e=np.array((np.cos(ph+om*u*3),np.sin(ph+om*u*3)))*l*SS; f=np.array((-e[1],e[0]))*.28; cv2.fillPoly(z,[np.int32(np.array([q-e,q+f,q+e,q-f])*8)],MAU[c],cv2.LINE_AA,3)
    O[1340:]=cv2.resize(z,(1080,580),interpolation=cv2.INTER_AREA)
N=cv2.imread(C+'nen3b.png').astype('f4'); N=cv2.GaussianBlur(N,(0,0),1.6)
def camera(t): z=1.02+.05*float(muot(t,-.2,1.8))+.03*float(muot(t,HE1,HE1+.08)); return 540-10*(z-1)*4,1000+40*(z-1)+5*va(t),z
def F(t):
    cam=camera(t); O=Canh(N,HOR,CAO).nenkhung(cam); trongtai(O,t,cam); rein(O,t,cam)
    z=np.zeros((960,540),np.float32); cv2.ellipse(z,(310,745),(340,28),0,0,360,1.,-1); m=cv2.resize(cv2.GaussianBlur(z,(0,0),14),(1080,1920))[...,None]*.5; O[:]=O*(1-m)+O*np.array((.3,.36,.28),np.float32)*m
    maguire(O,t,cam); co_truoc(O,t,cam); return O.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='anh': cv2.imwrite('z.jpg',np.hstack([cv2.resize(F(float(x)),None,fx=.45,fy=.45,interpolation=3) for x in sys.argv[2:]]))
    else:
        i,n=map(int,sys.argv[1].split('/')); os.makedirs('f3b',exist_ok=True)
        for k in range(i,round(GIAY*FPS),n): cv2.imwrite(f'f3b/{k:04d}.png',F(k/FPS))
