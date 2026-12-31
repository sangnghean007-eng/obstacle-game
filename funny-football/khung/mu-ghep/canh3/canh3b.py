"""Cảnh 3b (1,7 giây): Maguire má áp cỏ khóc, hé một mắt dò trọng tài, khóc to hơn. python3 canh3b.py anh 0 .5 | i/n"""
import sys,os; L='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/'; sys.path[:0]=['/tmp/c3','/tmp/cd',L+'nen']; os.environ['KHAN']=L+'nen/khan-gia/khan-lo.png'; os.environ['BIEN']='0'
from ghep import *; import subprocess
from san3 import San
from canh3a import tps
C='/tmp/c3/'; FPS=24; GIAY=1.7; HOR,CAO=1029,.25; Q=1.5
def tranh(f): a=cv2.imread(C+f+'.png',-1)[:,::-1].astype(np.float32); return np.dstack([a[...,:3]*a[...,3:]/255,a[...,3]])
MEU,HE=tranh('meu2'),tranh('he2'); LE=700; WM,WH=MEU.shape[1]-2*LE,HE.shape[1]-2*LE   # tranh đã nối dài vai (vai3b.py)
CO_=np.float32([(80,330),(480,50),(810,330),(820,550),(730,700),(190,470),(540,470),(330,660),(150,1100),(850,1000),(450,1320),(40,1200),(1040,1110),(500,1480),(120,650),(690,880)])
MI=np.float32([(380,735),(265,840),(495,820),(380,865),(330,1040),(560,1000),(225,950),(300,440),(385,440)]); DI=np.float32([(0,-14),(-6,10),(10,8),(0,58),(0,46),(4,26),(-2,30),(0,-16),(0,-16)])
P0=np.r_[CO_,MI]
# độ to tiếng từng khung để há miệng theo
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','13.2','-t','1.9','-i',L+'phan-1/phac-phan-1-ban-2.mp4','-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,'f4'); E=np.array([np.sqrt((x[i:i+1000]**2).mean()) for i in range(0,len(x)-1000,1000)]); E=np.convolve(np.pad(E,1,'edge'),[.25,.5,.25],'valid')/.26
to=lambda t: float(np.interp(t*24,np.arange(len(E)),E))
HE0,HE1=.60,1.08
LAN=.24                                                                     # đầu cảnh: đang nằm sấp ngẩng mặt (nối từ 3a) rồi lăn má xuống cỏ
def mieng(t):
    if t<HE0: return -.35+1.05*to(t) if t<HE0-.09 else (-.8 if t<HE0-.045 else -1.35)
    if t<HE1: return 0.
    return -.9 if t<HE1+.03 else -.2+1.35*to(t)*(1 if t>HE1+.07 else .8)
def lan(t): return float(np.clip(t/LAN,0,1))**1.8
def goc(t):
    k=1-float(muot(t,HE0-.06,HE0+.05))+float(muot(t,HE1-.02,HE1+.08)); u=t-LAN; nay=-6*np.exp(-u*11)*np.cos(u*34) if u>0 else 0
    return -18-48*lan(t)+nay+k*lan(t)*(3.2*np.sin(t*27)+1.5*np.sin(t*41))+(1-k)*7*float(muot(t,HE0,HE0+.18))
S_=.76; TAM=np.float32([500,620]); DAT=np.float32([452,1275])
def mat_(O,t,cam):
    he=HE0<=t<HE1; im,W=(HE,WH) if he else (MEU,WM); o=mieng(t); f=tps(P0+np.r_[np.zeros((len(CO_),2)),DI*o],P0); g=np.deg2rad(goc(t)); cx,cy,z=cam
    U,V=np.meshgrid(np.arange(0,1088,8),np.arange(500,1928,8)); X=(U-540)/z+cx-DAT[0]; X=X-60*(1-lan(t)); Y=(V-960)/z+cy-DAT[1]+150*(1-lan(t))-(0 if he else 9*np.sin(t*27)*.5); c,n=np.cos(-g),np.sin(-g); x_,y_=(X*c-Y*n)/S_,(X*n+Y*c)/S_
    q=np.c_[(x_+WM-TAM[0]*1).ravel(),(y_+TAM[1]).ravel()]; q[:,0]=WM-q[:,0]                      # toạ độ chưa lật
    m=f(q); m[:,0]+=-3 if he else 0
    if he:                                                                                        # tròng mắt liếc: nhìn lên, đảo qua lại
        li=16*float(muot(t,.68,.76))-30*float(muot(t,.84,.90))+14*float(muot(t,.98,1.03)); w=np.exp(-((m[:,0]-245)/34)**2-((m[:,1]-522)/26)**2); m[:,0]-=li*w
    m[:,0]=W-m[:,0]+LE; m=m.reshape(U.shape+(2,)).astype('f4'); u,v=np.meshgrid(np.arange(1080)/8,np.arange(1420)/8); M=cv2.remap(m,u.astype('f4'),v.astype('f4'),1)
    p=cv2.remap(cv2.GaussianBlur(im,(0,0),.45),M[...,0],M[...,1],1,borderMode=cv2.BORDER_CONSTANT); R=O[500:1920]; a=p[...,3:]/255; R[:]=R*(1-a)+p[...,:3]
r_=np.random.default_rng(4); LA=sorted([(r_.uniform(-40,1120),r_.uniform(0,1),r_.uniform(70,150),r_.uniform(-.5,.5),r_.uniform(0,6.28),r_.integers(4)) for _ in range(1500)],key=lambda b:b[1])
MAU=((58,122,78),(66,146,100),(78,166,126),(92,184,148))
def co_truoc(O,t,cam):                                                        # cỏ sát máy che mép dưới
    SS=2; z=O.clip(0,255).astype(np.uint8); z=cv2.resize(z[1240:],(1080*SS,680*SS),interpolation=1); rung=float(np.exp(-((t-1.14)/.09)**2))
    for x,d,h,n,ph,c in LA:
        y=1470+d*540; h=h*(.75+d*.9); w=5+7*d; dx=n*h+7*np.sin(t*3+ph)+12*rung*np.sin(t*50+ph); a=np.array([(x-w,y),(x-w*.5+dx*.35,y-h*.55),(x+dx,y-h),(x+w*.6+dx*.35,y-h*.55),(x+w,y)]); a=((a-(cam[0],cam[1]))*cam[2]*(1+.12*d)+(540,960)-(0,1240))*SS; cv2.fillPoly(z,[np.int32(a*8)],MAU[c],cv2.LINE_AA,3)
    O[1240:]=cv2.resize(z,(1080,680),interpolation=cv2.INTER_AREA)
import xuong as XG_
KR=dict(N=(598,576),D=(606,376),sX=(261,642),eX=(106,576),wX=(142,288),gX=(195,155),sG=(859,642),eG=(1036,620),wG=(983,332),gG=(947,199),hX=(372,1284),hG=(637,1284),kX=(359,1638),kG=(704,1638),aX=(359,2036),aG=(757,2058),tX=(239,2169),tG=(784,2249))
def rein(O,t,cam):
    T=RT; X,sm=858,262; pm=sm*cam[2]; x,y=(X-cam[0])*cam[2]+540,(HOR+CAO*sm-cam[1])*cam[2]+960; w=np.sin(t*15); th=dict(D=(9*np.sin(t*13),1.),eX=(5*w,1.),wX=(17*w,1.),gX=(12*np.sin(t*15-.7),1.),eG=(-5*w,1.),wG=(-17*w,1.),gG=(-12*np.sin(t*15-.7),1.),N=(1.6*np.sin(t*6),1.))
    z=np.zeros((960,540),np.float32); cv2.ellipse(z,(int(x/2),int(y/2)),(int(.55*pm/2),int(.045*pm/2)),0,0,360,1.,-1); m=cv2.resize(cv2.GaussianBlur(z,(0,0),4),(1080,1920))[...,None]*.45; O[:]=O*(1-m)+O*np.array((.3,.36,.28),np.float32)*m
    Q=XG_.dungxuong(T.goc(),(0,0),pm,th); d=np.array((x+.05*pm,y-.10*pm))-(Q['aX']+Q['aG'])/2; XG_.ve(O,T,{a:b+d for a,b in Q.items()},pm)
RT=XG_.tach_tay(XG_.Tranh(C+'x_r3.png',KR,2230/1.80,cung=6),310,870,500)
PL=C+'nen3b.png'; S=San((0,9,.25),(3,2,.45),40,W=int(1080*Q),H=int(1920*Q),ss=1)
if not os.path.exists(PL): cv2.imwrite(PL,S.ve()[...,::-1])
N=cv2.imread(PL).astype('f4'); N=cv2.GaussianBlur(N,(0,0),2.2)                                          # nền mờ nhẹ vì máy sát mặt
def camera(t): z=1.02+.10*float(muot(t,-.2,1.8))+.035*float(muot(t,HE1,HE1+.08)); return (540-22*(z-1)*4,960+60*(z-1),z)
def F(t):
    cam=camera(t); O=Canh(N,HOR,CAO).nenkhung(cam); rein(O,t,cam)
    z=np.zeros((960,540),np.float32); cv2.ellipse(z,(230,752),(330,52),0,0,360,1.,-1); m=cv2.GaussianBlur(z,(0,0),16); m=cv2.resize(m,(1080,1920))[...,None]*.5; O[:]=O*(1-m)+O*np.array((.3,.36,.28),np.float32)*m
    mat_(O,t,cam); B=Canh(N,HOR,CAO).nenkhung(cam); yy=np.arange(1920)[:,None,None]; al=np.clip((yy-(960+(1478-cam[1])*cam[2]))/60,0,1).astype('f4'); O[:]=O*(1-al)+B*al; co_truoc(O,t,cam); return O.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='anh': cv2.imwrite('z.jpg',np.hstack([cv2.resize(F(float(x)),None,fx=.6,fy=.6,interpolation=3) for x in sys.argv[2:]]))
    else:
        i,n=map(int,sys.argv[1].split('/')); os.makedirs('f3b',exist_ok=True)
        for k in range(i,round(GIAY*FPS),n): cv2.imwrite(f'f3b/{k:04d}.png',F(k/FPS))
