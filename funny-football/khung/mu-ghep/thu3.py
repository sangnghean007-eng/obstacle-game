import os
from ghep import *
D=os.path.dirname(os.path.abspath(__file__))+'/nguoi/'
from mat4e import *
def xiu(t): return float(muot(t,.95,1.55))                                     # 0 trân trân -> 1 xịu
def giat(t): return .55*nhay(t,.62,.05,.04,.09)+1.*nhay(t,1.78,.06,.09,.13)
def nuot(t): return float(np.exp(-((t-2.22)/.10)**2))
def lb(t): B0.t=t; x=xiu(t); return dict(dau=-1.2+3.4*x+.5*np.sin(t*1.6),vai=.003+.052*float(muot(t,.95,1.22))-.014*float(muot(t,1.22,1.5)),dua=.55*np.sin(t*2.2-.3)-.9*x,ham=0)
class Bruno(Nguoi):
    def ve_mat(s,mi):
        t=s.t; a=s.a.copy(); e=1.34-.64*xiu(t)-.03*np.sin(t*3); g=giat(t)
        mat_bruno(a,BT,max(.16,e-.62*g)); mat_bruno(a,BP,max(.3,e-.2*g)); return a
    def them(s,t,dx,dy):
        x=xiu(t); g=giat(t); X,Y=s.X,s.Y; w=lambda cx,cy,rx,ry: np.exp(-((X-cx)/rx)**2-((Y-cy)/ry)**2); N=nuot(t)
        dy+=(-17*(1-x)+9*x)*w(240,298,42,24)+(-17*(1-x)-10*x)*w(300,288,30,24)                    # mày trái: đuôi, đầu
        dy+=(-17*(1-x)-10*x)*w(362,288,34,24)+(-15*(1-x)+13*x)*w(450,308,48,28)+5*g*w(290,292,60,22) # mày phải
        dy+=(16*x-3*(1-x))*(w(296,508,26,16)+w(392,512,28,16))-5*x*w(342,506,26,14)                 # khóe miệng xịu
        ha=float(muot(t,1.0,1.25)); lac=(7+15*ha)*np.sin((t-1.0)*5.2)*(1-.25*muot(t,1.8,2.7)); d=np.clip((Y-820)/950,0,1)**1.3                 # hai tay buông thõng, đung đưa
        dx+=lac*d*(1-muot(X,165,235))*(1-muot(Y,1980,2100))+.8*lac*d*muot(X,655,725)*(1-muot(Y,1980,2100)); dy+=20*ha*d*((1-muot(X,165,235))+muot(X,655,725))*(1-muot(Y,1980,2100))
        gio=.6+.4*np.sin(t*2.1); dx+=gio*7*np.sin(t*8+Y*.02+X*.008)*(1-muot(Y,70,230)); dy+=gio*3*np.sin(t*9+X*.03)*(1-muot(Y,60,200))          # tóc
        g_=np.exp(-((Y-1610)/75)**2)*muot(X,190,260)*(1-muot(X,600,670)); dx+=gio*7*np.sin(t*7.5+X*.012)*g_; dy+=gio*7*np.sin(t*7.5+X*.018+1)*g_      # gấu áo
        dy+=-9*N*w(350,560,150,70)-14*N*w(370,650,70,34)                                           # nuốt nước bọt
B0=Bruno(D+'bruno3.png',(450,2775),2700,1.85,lb,tho=(700,1500,.012,1.7),dua=(450,2760,2500,2720),dau=dict(tam=(440,650),hop=(200,-60,620,600),mep=80),bong=(.42,.085),de=[(225,2735,170),(680,2795,90)])
import sys; sys.path.append('/mnt/project-files/mu-sunderland/sau-tran/lam-lai/bong'); from bong import bong as ve_bong
class Roefs(Nguoi):                                                         # than + bóng lăn + tay trên vỗ bóng
    def __init__(s,*a,**k): super().__init__(*a,**k); s.tay=s.pre(cv2.imread(D+'r_tay.png',-1)); s.than=s.pre(cv2.imread(D+'r_than.png',-1)); s.im=s.pre(cv2.imread(D+'r_than_im.png',-1)); s.mb=cv2.imread(D+'r_mb.png',0).astype(np.float32)[...,None]/255
    def pre(s,a): a=a.astype(np.float32); return np.dstack([a[...,:3]*a[...,3:]/255,a[...,3:]])
    def ve_mat(s,mi):
        t=s.t; r=188; x0,y0=479,492; ki,mo,rong=khau(t); a=(s.im if ki else s.than).copy(); mieng_roefs(a,mo,rong) if ki else None; q=float(muot(t,.95,1.25))*np.sin((t-1.1)*4.6)
        b=ve_bong(2*r,(.55+.10*q,.5+.22*q,.15),vien=.036).astype(np.float32)[...,[2,1,0,3]]; m=s.mb[y0:y0+2*r,x0:x0+2*r]*b[...,3:]/255; p=a[y0:y0+2*r,x0:x0+2*r]; p[:]=p*(1-m)+np.dstack([b[...,:3],np.full(b.shape[:2],255,np.float32)])*m
        g=cv2.warpAffine(s.tay,cv2.getRotationMatrix2D((900,735),-22*vo(t),1),(s.w,s.h),flags=cv2.INTER_LINEAR); return a*(1-g[...,3:]/255)+g
def vo(t):                                                                  # nhấc tay rồi vỗ xuống
    v=0
    for l in (1.12,1.40,1.98,2.26): d=t-l; v=max(v,float(muot(d,0,.15)*(1-muot(d,.17,.25))))
    return v
def lr(t): R.t=t; n=1-float(muot(t,.95,1.25)); return dict(dua=7.5*np.sin((t-.95)*3.6)*(1-n)+n*(2.6*np.sin(t*6.5)),dau=4.2*np.sin((t-1.1)*4.6)*(1-n)+n*(-6+2.5*np.sin(t*10)),mi=(0,0))     # n: đang nói, ngẩng mặt về phía Bruno
R=Roefs(D+'roefs3.png',(640,1660),1569,1.,lr,dua=(260,1450,820,1430),dau=dict(tam=(400,560),hop=(260,-60,720,560),mep=70),bong=(.5,.1),de=[(270,1500,230),(860,1805,190),(1220,1705,190)])
