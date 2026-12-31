"""Jointed Ronaldo seen from behind (he faces right / into the picture). All angles in DEGREES, + = the limb swings FORWARD (to the right of the screen).
lean: whole trunk; head: extra turn; RS/LS shoulder, RE/LE elbow bend (+ = fist comes forward/up); RH/LH hip, RK/LK knee bend (+ = heel goes back), RA/LA ankle (+ = toes point down)."""
from eng import *
D=np.pi/180
def _l(c,i): return cv2.imread(f'cut/{c}_{i}.png',-1)[...,[2,1,0,3]]
def _cap(a,c,r,below):
    Y,X=np.ogrid[:a.shape[0],:a.shape[1]]; k=((Y>=c[1]) if below else (Y<=c[1]))|((X-c[0])**2+(Y-c[1])**2<r*r); a=a.copy(); a[~k,3]=0; return a
def _hips(a): b=a.copy(); b[1490:,:,3]=0; return b
SHEET=dict(ron='P',lam='S19',ger='S20',ron7='S21',roo8='S22',roo9='S23',ful='S38',bro='S42'); _C={}
# bare thigh, knee, calf and leg of the shorts in cm, height in m (match photos; the drawing has 15.3, 11.9, 12.6, 22 at 1.80 m)
FLESH=dict(ron=(19.9,13.7,13.4,25.,1.85),roo9=(21.7,15.,15.1,26.5,1.76),lam=(20.8,14.2,14.2,26.,1.84),ger=(20.2,13.9,13.8,25.5,1.83))
def widen(a,pv,ys,ks,bone):
    """the piece gets thicker round its own bone, never longer"""
    from scipy.interpolate import PchipInterpolator as Pc
    h,w=a.shape[:2]; r=np.arange(h)-pv[1]; k=Pc(ys,ks)(np.clip(r,ys[0],ys[-1])); m=int(max(0,max(ks)-1)*w)+4; X=np.arange(w+2*m)-m-pv[0]; c=bone*np.clip(r,0,None)
    U=((X[None]-c[:,None])/k[:,None]+c[:,None]+pv[0]).astype('f4'); V=np.repeat(np.arange(h)[:,None],w+2*m,1).astype('f4'); f=a[...,3:]/255.; b=cv2.remap(np.dstack([a[...,:3]*f,a[...,3]]).astype('f4'),U,V,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    q=b[...,3:]; b[...,:3]=np.where(q>0,b[...,:3]*255/np.maximum(q,1),0); return np.clip(b+.5,0,255).astype('u1'),np.array([pv[0]+m,pv[1]],float)
def flesh(P,who):
    if who not in FLESH: return
    bap,goi,chan,ong,cao=FLESH[who]; e=1/(cao/1.80); w=lambda cm,now:cm/now*e; kn=w(goi,11.9)
    P['th']=widen(*P['th'],[-180,-20,380,470,560,640,760],[1.,w(ong,22.),w(ong,20.2),w(bap,15.3),w(.45*bap+.55*goi,13.),kn,kn],-12/640)
    for k,b in(('RSh',-27),('LSh',-15)): P[k]=widen(*P[k],[-110,60,250,420,640,720,800],[kn,kn,w(chan,12.6),w(chan,12.4),1+.5*(w(chan,12.6)-1),1.,1.],b/773)
def cast(who):
    """the nine cut pieces of one player; every sheet is drawn on the same layout, so the joints are the same"""
    if who not in _C:
        n=SHEET[who]; o0=np.array([(423,374),(970,608),(1949,881),(2359,1414),(2674,884),(3145,1417),(3524,904),(4027,1557),(4551,1557)]); l=lambda i:_l(n,i); d=lambda i,p:np.array(p,float)+o0[i]-np.load(f'cut/{n}_{i}.npy')
        P=dict(head=(l(0),d(0,(129,486))),trunk=(_hips(l(1)),d(1,(420,1440))),RU=(_cap(l(2),(111,600),62,False),d(2,(211,167))),RF=(l(3),d(3,(97,114))),LU=(l(4),d(4,(134,164))),LF=(l(5),d(5,(95,103))),th=(l(6),d(6,(204,184))),RSh=(_cap(l(7),(150,880),55,False),d(7,(177,107))),RFt=(_cap(l(7),(150,880),55,True),d(7,(150,880))),LSh=(_cap(l(8),(150,880),55,False),d(8,(165,107))),LFt=(_cap(l(8),(150,880),55,True),d(8,(150,880))))
        if n in ('S19','S20','S23','S38','S42'):                                         # grey far sock is lost against the pale sheet: the near one, darker
            for a,b in (('LSh','RSh'),('LFt','RFt')): q=P[b][0].copy(); q[...,:3]=(q[...,:3]*.87).astype('u1'); P[a]=(q,P[b][1])
        flesh(P,who)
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
def man(F,x,y,s,P,who='ron'):
    """x,y = hip centre on the 1080x1920 screen, s = scale (0.30 -> about 950 px tall)"""
    SPR[0]=cast(who); o=np.array([x,y],float); g=-P['lean']; at=lambda v:o+s*v; tr=lambda k:r2(J[k],g)
    def arm(U,Fo,S,E,kS,off): a=g*.25+P[S]; q=at(tr(kS)); _put(F,Fo,q+s*r2(off,a),a+P[E],s); _put(F,U,q,a,s)
    def lg(k,th): h,n,an,_,_,a,b,c=leg(P,k); _put(F,k+'Sh',at(n),b,s); _put(F,k+'Ft',at(an),c,s); _put(F,th,at(h),a,s)
    arm('LU','LF','LS','LE','LS',UP[1]); lg('L','thF'); lg('R','th'); _put(F,'trunk',o,g,s); _put(F,'head',at(tr('neck')),g*.7-P['head']*.6,s); arm('RU','RF','RS','RE','RS',UP[0])
REST=dict(lean=0,head=0,RS=0,RE=0,LS=0,LE=0,RH=0,RK=0,RA=0,LH=0,LK=0,LA=0)
if __name__=='__main__':
    Q=[REST,dict(REST,lean=10,RS=-50,RE=70,LS=45,LE=80,RH=45,RK=60,LH=-25,LK=20,LA=20),dict(REST,lean=-6,RS=-30,RE=30,LS=80,LE=10,RH=-40,RK=80,RA=25,LH=15,LK=12),dict(REST,lean=12,RS=-60,RE=20,LS=40,LE=20,RH=80,RK=5,RA=30,LH=-10,LK=5)]
    F=np.full((1920,1080,3),(120,180,110),'u1')
    for i,P in enumerate(Q): s=.21; man(F,260+540*(i%2),(870 if i<2 else 1780)-low(P)*s,s,P)
    cv2.imwrite('t.jpg',cv2.resize(F,None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA)[...,::-1])
