"""Puppets: any player of ROI with any movement of dongtac.py.   from kho import Roi, San, W, H"""
import os,sys; K=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from eng import Sp,draw,ss
import eng
from dongtac import MOVES
D=np.pi/180
def _l(c,i): return cv2.imread(K+f'/roi/{c}_{i}.png',-1)[...,[2,1,0,3]]
def _cap(a,c,r,below):
    Y,X=np.ogrid[:a.shape[0],:a.shape[1]]; k=((Y>=c[1]) if below else (Y<=c[1]))|((X-c[0])**2+(Y-c[1])**2<r*r); a=a.copy(); a[~k,3]=0; return a
def _hips(a): b=a.copy(); b[1490:,:,3]=0; return b
SHEET={'ronaldo-bdn-17':'P','lampard-anh-8':'S19','gerrard-anh-4':'S20','ronaldo-mu-7':'S21','rooney-mu-8':'S22','rooney-anh-9':'S23','pearce-fulham-19':'S38','brown-fulham':'S42'}; _C={}
def cast(who):
    """the nine cut pieces of one player; every sheet is drawn on the same layout, so the joints are the same"""
    if who not in _C:
        n=SHEET[who]; o0=np.array([(423,374),(970,608),(1949,881),(2359,1414),(2674,884),(3145,1417),(3524,904),(4027,1557),(4551,1557)]); l=lambda i:_l(n,i); d=lambda i,p:np.array(p,float)+o0[i]-np.load(K+f'/roi/{n}_{i}.npy')
        P=dict(head=(l(0),d(0,(129,486))),trunk=(_hips(l(1)),d(1,(420,1440))),RU=(_cap(l(2),(111,600),62,False),d(2,(211,167))),RF=(l(3),d(3,(97,114))),LU=(l(4),d(4,(134,164))),LF=(l(5),d(5,(95,103))),th=(l(6),d(6,(204,184))),RSh=(_cap(l(7),(150,880),55,False),d(7,(177,107))),RFt=(_cap(l(7),(150,880),55,True),d(7,(150,880))),LSh=(_cap(l(8),(150,880),55,False),d(8,(165,107))),LFt=(_cap(l(8),(150,880),55,True),d(8,(150,880))))
        if n in ('S19','S20','S23','S38','S42'):                                         # grey far sock is lost against the pale sheet: the near one, darker
            for a,b in (('LSh','RSh'),('LFt','RFt')): q=P[b][0].copy(); q[...,:3]=(q[...,:3]*.87).astype('u1'); P[a]=(q,P[b][1])
        f=P['th'][0].copy(); f[...,:3]=(f[...,:3]*.86).astype('u1'); P['thF']=(f,P['th'][1]); _C[who]={k:(Sp(a),p) for k,(a,p) in P.items()}
    return _C[who]
J=dict(neck=(430-420,150-1440),RS=(745-420,430-1440),LS=(95-420,415-1440),RH=(560-420,0),LH=(275-420,0)); J={k:np.array(v,float) for k,v in J.items()}
UP=np.array([-100,433.]),np.array([80,440.]); THI=np.array([-12.,640]); SHR,SHL=np.array([-27.,773]),np.array([-15.,773]); SOLE={'heel':np.array([-90.,215]),'toe':np.array([300.,215])}
def r2(v,a): a=-a*D; return np.array([v[0]*np.cos(a)-v[1]*np.sin(a),v[0]*np.sin(a)+v[1]*np.cos(a)])
def leg(P,k):
    """offsets from the hip centre, unscaled: hip, knee, ankle, heel, toe and the three angles"""
    h=r2(J[k+'H'],-P['lean']*(.35+.65*float(ss(28,75,abs(P['lean']))))); a=P[k+'H']; n=h+r2(THI,a); b=a-P[k+'K']; an=n+r2(SHR if k=='R' else SHL,b); c=b-P[k+'A']; return h,n,an,an+r2(SOLE['heel'],c),an+r2(SOLE['toe'],c),a,b,c
def low(P): return max(max(leg(P,k)[3][1],leg(P,k)[4][1]) for k in 'RL')     # how far the lowest sole is under the hips
def _put(F,k,q,a,s): sp,pv=SPR[0][k]; o=q-s*r2(pv,a); draw(F,sp,s,o[0],o[1],rot=-a*D)
SPR=[None]
def man(F,x,y,s,P,who='ronaldo-bdn-17'):
    """x,y = hip centre on the 1080x1920 screen, s = scale (0.30 -> about 950 px tall)"""
    SPR[0]=cast(who); o=np.array([x,y],float); g=-P['lean']; at=lambda v:o+s*v; tr=lambda k:r2(J[k],g)
    def arm(U,Fo,S,E,kS,off): a=g*.25+P[S]; q=at(tr(kS)); _put(F,Fo,q+s*r2(off,a),a+P[E],s); _put(F,U,q,a,s)
    def lg(k,th): h,n,an,_,_,a,b,c=leg(P,k); _put(F,k+'Sh',at(n),b,s); _put(F,k+'Ft',at(an),c,s); _put(F,th,at(h),a,s)
    arm('LU','LF','LS','LE','LS',UP[1]); lg('L','thF'); lg('R','th'); _put(F,'trunk',o,g,s); _put(F,'head',at(tr('neck')),g*.7-P['head']*.6,s); arm('RU','RF','RS','RE','RS',UP[0])
REST=dict(lean=0,head=0,RS=0,RE=0,LS=0,LE=0,RH=0,RK=0,RA=0,LH=0,LK=0,LA=0)
def mchip(ts, ys, t):
    n=len(ts); t=float(np.clip(t,ts[0],ts[-1])); h=np.diff(ts); d=np.diff(ys)/h; m=np.zeros(n); m[0],m[-1]=d[0],d[-1]
    for i in range(1,n-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    k=max(0,min(n-2,int(np.searchsorted(ts,t,side='right'))-1)); hk=h[k]; u=(t-ts[k])/hk; u2,u3=u*u,u*u*u
    return float((2*u3-3*u2+1)*ys[k]+(u3-2*u2+u)*hk*m[k]+(-2*u3+3*u2)*ys[k+1]+(u3-u2)*hk*m[k+1])
class Actor:
    """keys [(t, {angles})], scale and ground [(t, value)], stand [(t0,t1,'L' or 'R')] = foot that surely stands still, at (t, x, foot, 3 heel / 4 toe) = the one point that must be hit"""
    def __init__(s,keys,scale,ground,stand,at,end,sig=.03):
        s.kt=np.array([k[0] for k in keys],float); s.K={c:np.array([float(k[1].get(c,REST[c])) for k in keys]) for c in REST}; s.S,s.G=[tuple(map(np.array,zip(*q))) for q in (scale,ground)]; s.end=end
        s.tg=np.linspace(0,end,int(end*240)+1); P=[s.pose(t) for t in s.tg]; S=np.array([mchip(*s.S,t) for t in s.tg]); D=np.zeros(len(P)); Y=np.zeros(len(P))
        for i in range(len(P)):
            f=next((k for u,v,k in stand if u<=s.tg[i]<=v),None); Y[i]=max(leg(P[i],f)[3][1],leg(P[i],f)[4][1]) if f else low(P[i])
        for i in range(1,len(P)):
            a={k:leg(P[i-1],k) for k in 'LR'}; b={k:leg(P[i],k) for k in 'LR'}; f=next((k for u,v,k in stand if u<=s.tg[i]<=v),None)
            if f: j=3 if a[f][3][1]>=a[f][4][1] else 4
            else: f=max('LR',key=lambda k:max(a[k][3][1],a[k][4][1])); j=3 if a[f][3][1]>=a[f][4][1] else 4
            D[i]=-S[i]*(b[f][j][0]-a[f][j][0])
        q=np.exp(-.5*(np.arange(-22,23)/(sig*240))**2); D=np.convolve(D,q/q.sum(),'same'); s.y=np.convolve(np.pad(Y,22,'edge'),q/q.sum(),'valid'); s.x=np.cumsum(D); i=int(round(at[0]*240)); s.x+=at[1]-S[i]*leg(P[i],at[2])[at[3]][0]-s.x[i]
    def pose(s,t): return {c:max(0,v) if c in ('RK','LK') else v for c,v in ((c,mchip(s.kt,s.K[c],t)) for c in REST)}
    def __call__(s,t):
        t=float(np.clip(t,0,s.end)); P=s.pose(t); z=mchip(*s.S,t); return float(np.interp(t,s.tg,s.x)),mchip(*s.G,t)-z*float(np.interp(t,s.tg,s.y)),z,P

C_="lean head RS LS RE LE RH LH RK LK RA LA".split()
class Roi:
    """Roi('rooney-mu-8','chay',scale=.3,ground=1700,x=540): call it with (F, t) to draw him at second t of the movement.
    x = screen place of the foot at the movement's key moment (boot on the ball for the kicks); scale and ground may be [(t, value), ...]; still=True keeps him in the middle (the camera runs along); q<1 narrows the stride for a man running into the picture."""
    def __init__(s,who,move,scale=.3,ground=1700,x=540,still=False,q=1.):
        s.who=who; s.move=move; T,st,at,_=MOVES[move]; s.end=T[-1][0]; f=lambda v:v if isinstance(v,list) else [(0,v),(s.end,v)]; ks=[]
        for k in T: d=dict(zip(C_,k[1:])); d['RH']*=q; d['LH']*=q; ks.append((k[0],d))
        s.key=at[0]; s.A=Actor(ks,f(scale),f(ground),st,(at[0],x,at[1],at[2]),s.end); s.still=still; s.x=x
    def __call__(s,F,t,dx=0,sh=True):
        c=float(np.clip(t,0,s.end)); x,y,z,P=s.A(c); g=mchip(*s.A.G,c); fly=0.
        if s.move=='nga-ve': k=z/.31; f_=np.interp(c,[1.05,1.2,1.38,1.55,1.72,1.84,2.4],[-low(P)*z,-315*k,-295*k,-210*k,-78*k,-70*k,-70*k]); u=ss(1.02,1.16,c); y=(1-u)*y+u*(g+f_)
        x=s.x if s.still else x
        if sh: shadow(F,x+dx,g+6,z*(1000 if s.move!='nga-ve' or c<1.1 else 1700))
        man(F,x+dx,y,z,P,s.who); return x+dx,y,z,P
def shadow(F,x,y,w,a=.42):
    x,y,w,h=int(x),int(y),int(w/2),max(4,int(w*.055)); x0,x1,y0,y1=max(0,x-w),min(F.shape[1],x+w),max(0,y-h),min(F.shape[0],y+h)
    if x1<=x0 or y1<=y0: return
    X,Y=np.ogrid[y0:y1,x0:x1][1],np.ogrid[y0:y1,x0:x1][0]; m=np.clip(1.15-np.sqrt(((X-x)/w)**2+((Y-y)/h)**2),0,1)*a; F[y0:y1,x0:x1]=(F[y0:y1,x0:x1]*(1-m[...,None])).astype('u1')
