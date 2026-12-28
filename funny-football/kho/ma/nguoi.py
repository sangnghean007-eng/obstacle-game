"""People who move like people. Every man runs on the recorded steps of a DIFFERENT real person (CMU motion capture, free for commercial use),
with his own height, pace and habits; his foot stays exactly where it touched the grass.
  A = Nguoi('rooney-mu-8', [('chay',2.8),('10_03',.2,2.2,1.2)], x0=0.)      A.at(t) -> pose, metres;  A.draw(F,cam,t)
A piece of the plan is ('chay', seconds) = his own run, or (take, from, to, rate) = that stretch of a take, to = None: to its end."""
import os,cv2,numpy as np; from eng import draw,ss; import roi
from khau import khau,To,bend,kiem_khop,vuc,VOC; from roi import r2,J,UP,THI,SHR,SHL,shadow
K=os.path.dirname(os.path.abspath(__file__)); TAKE=np.load(K+'/chay-that.npz'); FPS=60
AN=['trunk','head','RT','RS','RF','LT','LS','LF','RU','RO','LU','LO','tw','ptw','y','v','CR','CL']; IX={k:i for i,k in enumerate(AN)}
U=3428/1.80; LEG=1413/U                                                         # drawing units in a metre: from sole to crown a puppet is 3428 units, and that is 1.80 m (LEG = hip to ankle)
# who runs like whom. takes: his real runner; nhip: tempo; the rest exaggerates what is typical of him
KIEU={'rooney-mu-8':dict(cao=1.76,takes=('16_46','16_45'),nhip=1.24,nga=7,dau=9,tay=1.10,dui=1.0,ngang=1.05),            # stocky: low, leaning in, tight pumping elbows, long time on the ground
      'ronaldo-mu-7':dict(cao=1.85,takes=('104_48','104_37'),nhip=1.34,nga=-5,dau=-7,tay=1.05,dui=1.12,ngang=.98),         # upright, chest out, high knees, mostly in the air
      'pearce-fulham-19':dict(cao=1.91,takes=('35_24','35_22','35_26'),nhip=1.27,nga=4,dau=2,tay=.85,dui=1.0,ngang=1.05),   # 1.91 m, 32 years old: slow heavy strides, low knees
      'brown-fulham':dict(cao=1.80,takes=('09_06','09_03'),nhip=1.36,nga=2,dau=0,tay=1.,dui=1.,ngang=1.)}
KIEU['rooney-fulham-2006']=dict(KIEU['rooney-mu-8']); KIEU['ronaldo-fulham-2006']=dict(KIEU['ronaldo-mu-7'],mo=.62,tay=1.25)            # match photos: Ronaldo runs with his arms spread wide
KIEU['queudrue-fulham-4']=dict(cao=1.82,takes=('127_06','127_04'),nhip=1.30,nga=0,dau=0,tay=.95,dui=1.,ngang=1.)
for a_ in KIEU: KIEU[a_]['cao']=VOC[a_.split('-')[0]]['cao']
KIEU['christanval-fulham-5']=dict(cao=1.85,takes=('35_24','35_22'),nhip=1.3,nga=1,dau=0,tay=.95,dui=1.05,ngang=1.); KIEU['saha-fulham-2006']=dict(KIEU['ronaldo-mu-7'],nga=3,dau=0); KIEU['scholes-fulham-2006']=dict(KIEU['rooney-mu-8'],nga=4)
KIEU['rooney-anh-9']=KIEU['rooney-mu-8']; KIEU['ronaldo-bdn-17']=KIEU['ronaldo-mu-7']
def _res(M,rate):
    n=int(len(M)/rate); i=np.arange(n)*rate; a=np.minimum(i.astype(int),len(M)-2); f=np.minimum(i-a,1)[:,None]; R=M[a]*(1-f)+M[a+1]*f; R[:,IX['v']]*=rate; return R
W_=np.array([.5,.2,1,1,.3,1,1,.3,.4,.3,.4,.3])
def _dist(a,b): return np.sqrt((((a[None,:12]-b[:,:12])*W_)**2).mean(1))
def _join(A,B,n):
    """last n frames of A and first n of B become one"""
    n=min(n,len(A),len(B)); w=np.linspace(0,1,n+2)[1:-1,None]; w=w*w*(3-2*w); return np.vstack([A[:-n],A[-n:]*(1-w)+B[:n]*w,B[n:]])
# a flat-out sprint, from measured men (not from the walkers and joggers of the recordings):
#  soccer players at top speed 8.3-9.3 m/s: 4.5-4.7 steps a second of 1.86-1.98 m, 0.104-0.117 s on the grass, 0.107 s in the air (PMC12047830)
#  thigh +33 at landing, -29 at push-off, +70 at the top of the swing; knee 152 at landing, 155 at push-off, folded to 32 in the swing (79 sprinters, PMC7739839)
#  arms, trunk and ankle: read off the one real sprint start of the recordings (78_12)
TOC={'rooney':dict(hz=4.70,v=8.1,lean=24,dui=66,gap=146,tay=(-101,46,66,90),dau=6),'ronaldo':dict(hz=4.45,v=9.1,lean=16,dui=72,gap=150,tay=(-98,50,58,72),dau=-2),
     'brown':dict(hz=4.45,v=8.0,lean=27,dui=58,gap=128,tay=(-88,58,84,104),dau=9),'pearce':dict(hz=4.20,v=7.9,lean=18,dui=58,gap=128,tay=(-92,38,64,78),dau=3),'christanval':dict(hz=4.30,v=8.4,lean=14,dui=68,gap=138,tay=(-80,40,74,92),dau=0),'saha':dict(hz=4.80,v=8.6,lean=22,dui=60,gap=122,tay=(-120,75,60,76),dau=5),'scholes':dict(hz=4.60,v=7.6,lean=19,dui=56,gap=118,tay=(-78,48,90,108),dau=7),'queudrue':dict(hz=4.95,v=8.3,lean=20,dui=52,gap=110,tay=(-62,66,112,120),dau=2)}
def buoc_toc(who,sec,seed=0,pha=0.,toc=None,sut=None,**kw):
    """frames of a sprint for this man; pha = where in the stride he starts (0 = right foot lands);
    toc = [(second, m/s)]: his speed, he shortens and slows his steps with it;  sut = second at which his right boot strikes a ball (moved to the nearest good moment, see buoc_toc.sut)"""
    from scipy.interpolate import CubicSpline
    c=dict(TOC[who.split('-')[0]],**kw); n=int(sec*FPS); t=np.arange(n)/FPS; S_=KIEU[who]['cao']/1.80; v=np.full(n,c['v'],float)
    if toc: v=np.interp(t,*zip(*toc)); k=np.hanning(15); v=np.convolve(np.pad(v,7,'edge'),k/k.sum(),'valid')
    a=np.clip(v/c['v'],.16,1.05); LV=[.16,.35,.6,1.]; W_L=np.stack([np.interp(a,LV,np.eye(4)[i]) for i in range(4)],1)
    f=c['hz']/2*np.interp(a,LV,[.40,.58,.76,1.])*(1+.012*np.sin(2*np.pi*t/1.1+seed)); ph=pha+np.concatenate([[0],np.cumsum(f)[:-1]])/FPS; ctl=[.60,.36,.29,.105*c['hz']/2]; ct=W_L@np.array(ctl); amp=np.interp(a,LV,[.38,.66,.85,1.])        # part of the stride a foot is on the grass: 60 % at a walk, 25 % at a sprint
    def cyc(P):
        x=np.array([p for p,_ in P]); y=np.array([w for _,w in P],float); F=CubicSpline(np.append(x,1+x[0]),np.append(y,y[0]),bc_type='periodic'); return lambda q:F(np.mod(q-x[0],1)+x[0])
    TT_,KK_=[],[]
    for l,e in zip(LV,ctl):
        m=[.62,.72,.86,1.][LV.index(l)]; g=c['gap']*[.42,.62,.82,1.][LV.index(l)]; r=lambda x:e+(x-ct1)*(1-e)/(1-ct1); ct1=.24                                                     # the swing keys are given for a sprint, r() moves them behind a longer stance
        TT_.append(cyc([(0,33*m),(e*.5,4*m),(e,-28.7*m),(r(ct1+.07),-31*m),(r(.42),-13*m),(r(.5),5*m),(r(.60),38*m),(r(.72),c['dui']*m),(r(.80),(c['dui']-4)*m),(r(.90),46*m)]))
        KK_.append(cyc([(0,28*m),(e*.5,37*m),(e,25*m),(r(ct1+.08),50*m),(r(.42),.8*g),(r(.50),g),(r(.58),g*.92),(r(.72),.6*g),(r(.84),38*m),(r(.93),22*m)]))
    T_=lambda q:sum(W_L[:,i]*TT_[i](q) for i in range(4)); K_=lambda q:sum(W_L[:,i]*KK_[i](q) for i in range(4))
    U_=lambda q:.5*(c['tay'][0]+c['tay'][1])*amp+.5*(c['tay'][1]-c['tay'][0])*amp*np.cos(2*np.pi*(q-.76)); E_=lambda q:(.5*(c['tay'][2]+c['tay'][3])-.5*(c['tay'][2]-c['tay'][3])*np.cos(2*np.pi*(q-.76)))*(.45+.55*amp)
    M=np.zeros((n,len(TAKE['m78_12'][0])),'f4')
    for q,o in (('R',0.),('L',.5)):
        p=ph+o; th=T_(p); sh=th-K_(p); M[:,IX[q+'T']]=th; M[:,IX[q+'S']]=sh; u=np.mod(p,1); x=u/ct; on=np.interp(x,[0,.35,.7,1],[4,5,26,56])*np.where(x>.5,.6+.4*amp,1); w=ss(0,.05,u-ct)*(1-ss(.93,1.,u)); M[:,IX[q+'F']]=np.where(u<ct,on,w*(-sh-3)+(1-w)*np.where(u<.8,56*(.6+.4*amp),4)); M[:,IX['C'+q]]=u<ct
        M[:,IX[('L' if q=='R' else 'R')+'U']]=U_(p); M[:,IX[('L' if q=='R' else 'R')+'O']]=U_(p)+E_(p)
    ra=IX; M[:,ra['trunk']]=c['lean']*(.12+.88*np.clip(a,0,1)**1.3)+3.*amp*np.cos(4*np.pi*(ph-.1)); M[:,ra['head']]=c['dau']*amp+7*amp*np.cos(4*np.pi*(ph-.19)); M[:,ra['tw']]=15*amp*np.cos(2*np.pi*(ph-.26)); M[:,ra['ptw']]=-8*amp*np.cos(2*np.pi*(ph-.26)); M[:,ra['y']]=-.026/LEG*amp*np.cos(4*np.pi*(ph-ct/2)); M[:,ra['v']]=v/(LEG*S_); buoc_toc.ph=ph; buoc_toc.sut=None
    if sut is not None:                                                                               # he strikes while the left foot stands
        L=np.where(np.diff((np.mod(ph+.5,1)<ct).astype(int))==1)[0]/FPS+.075; tk=buoc_toc.sut=float(L[np.abs(L-sut).argmin()]); d=t-tk; w=ss(-.30,-.20,d)*(1-ss(.30,.46,d))
        def key(nm,K): K=CubicSpline(*zip(*K))(np.clip(d,K[0][0],K[-1][0])); M[:,ra[nm]]=M[:,ra[nm]]*(1-w)+K*w; return K
        T=key('RT',[(-.30,-24),(-.20,-36),(-.12,-33),(-.05,2),(0,27),(.06,50),(.14,70),(.24,58),(.46,20)]); K=CubicSpline([-.30,-.20,-.12,-.05,0,.06,.14,.24,.46],[60,84,116,84,24,3,6,34,60])(np.clip(d,-.3,.46)); M[:,ra['RS']]=M[:,ra['RS']]*(1-w)+(T-np.maximum(K,2))*w; M[:,ra['CR']]*=(w<.3)
        M[:,ra['RF']]=M[:,ra['RF']]*(1-w)+w*np.interp(d,[-.2,-.1,0,.1,.3],[80,70,34,8,-8])
        for nm,K in (('LU',[(-.30,-20),(-.16,-52),(-.04,40),(.06,84),(.16,78),(.30,40),(.46,0)]),('LO',[(-.30,20),(-.16,-20),(-.04,58),(.06,104),(.16,112),(.30,92),(.46,70)]),('RU',[(-.30,20),(-.14,58),(0,-10),(.08,-66),(.18,-84),(.32,-46),(.46,0)]),('RO',[(-.30,80),(-.14,96),(0,20),(.08,-40),(.18,-58),(.32,6),(.46,60)]),('trunk',[(-.30,16),(-.14,9),(0,15),(.08,19),(.18,24),(.46,14)]),('tw',[(-.30,8),(-.14,-15),(0,2),(.10,15),(.24,12),(.46,0)]),('head',[(-.30,8),(-.1,20),(.06,18),(.2,2),(.46,0)])): key(nm,K)
    return M
class Nguoi:
    def __init__(s,who,plan,x0=0.,seed=0,start=0,arm=None,nhip=None,dau=None,lung=None,sut=1.,nhin=None):
        s.dau_=dau; s.lung=lung; s.sut=sut; s.nhin=nhin; s.who=who; k=s.k=dict(KIEU[who],**({'nhip':nhip} if nhip else {})); g=np.random.default_rng(seed+7); s.S=k['cao']/1.80; M=None; X=9                # X = frames of a cross-fade
        for p in plan:
            if p[0]=='toc':                                                                              # ('toc', seconds, {changes}): flat out
                m=buoc_toc(who,p[1],seed,**(p[2] if len(p)>2 else {})); s.toc=True; s.phs=buoc_toc.ph; s.sut_=buoc_toc.sut; M=m if M is None else _join(M,m,X)
            elif p[0]=='phim': m=np.load(p[1])['M']; s.toc=True; M=m if M is None else _join(M,m,X)      # ('phim', file): the movement of a real man on video (dokhop/)
            elif p[0]=='chay':
                need=int(p[1]*FPS); clips=[_res(TAKE['m'+t],k['nhip']) for t in k['takes']]; got=0; last=-1
                while got<need:
                    if M is None: j=0; B=clips[0][start:]; 
                    else:
                        best=None
                        for j,c in enumerate(clips):                                                   # leave the take where the next one fits best
                            lim=max(2,len(c)-int(.62*FPS)); 
                            for e in range(0,min(16,len(M)-X-2)):
                                d=_dist(M[len(M)-1-e-X//2],c[:lim])+(3 if j==last else 0); i=int(d.argmin())
                                if best is None or d[i]<best[0]: best=(d[i],j,i,e)
                        _,j,i,e=best; M=M[:len(M)-e]; got-=e; B=clips[j][max(0,i-X//2):]
                    m=B.copy(); f=1+.05*g.standard_normal(); m[:,IX['v']]*=1+.02*g.standard_normal(); n0=0 if M is None else len(M); M=m if M is None else _join(M,m,X); got+=len(M)-n0; last=j
                M=M[:len(M)-(got-need)] if got>need else M
            else:
                t,a,b,r=p; c=TAKE['m'+t]; w=a=='khop'                                                    # (take,'khop',seconds,tempo): from the moment of the take that follows best
                if w: c=_res(c,r); i=int(_dist(M[-1-X//2],c[:max(1,len(c)-int(b*60)-X)]).argmin()); c=c[max(0,i-X//2):][:int(b*60)+X]
                else: c=_res(c[int(a*60):int(b*60) if b else None],r)
                if w: M=_join(M,c,X)
                elif M is not None:
                    d=np.array([_dist(M[-1-X//2],c[:14])[i] for i in range(14)]); c=c[max(0,int(d.argmin())-X//2):]; s.mark=len(M); M=_join(M,c,12)
                else: M=c
                if t[:2] in('10','11'): s.kick0=len(M)-len(c)
        s.M=M.copy(); n=s.n=len(M); s.end=(n-1)/FPS; t=np.arange(n)/FPS; T={a:M[:,i].astype(float) for a,i in IX.items()}; run=np.clip(T['v']/3.5,0,1)
        slow=lambda per,am:am*(np.sin(2*np.pi*t/per+g.uniform(0,6))+.6*np.sin(2*np.pi*t/(per*.61)+g.uniform(0,6)))   # nobody repeats a stride exactly
        z_=0. if getattr(s,'toc',0) else 1.; T['trunk']+=k['nga']*run*z_+slow(1.9,1.2); T['head']=T['head']*.55+k['dau']*run*z_+slow(1.4,1.6)
        for q in 'RL':
            m=np.convolve(np.pad(T[q+'T'],30,'edge'),np.ones(61)/61,'valid'); T[q+'T']=m+(T[q+'T']-m)*(1+(k['dui']-1)*run*z_)
            for a in 'UO': m=np.convolve(np.pad(T[q+a],30,'edge'),np.ones(61)/61,'valid'); T[q+a]=m+(T[q+a]-m)*((k['tay'] if z_ else 1.)*(1+slow(1.7,.05)))
        if getattr(s,'kick0',None) is not None and s.kick0<n-8 :                    # a cross is hit harder than the recorded kick: a longer swing of the free leg and arms
            i=s.kick0+int(np.gradient(T['RS'])[s.kick0:].argmax()); w=np.exp(-(((t-i/FPS)/.26)**4)); 
            for a,m in (('RT',.45),('RS',.55),('LU',.6),('RU',.4)): T[a]=T[a]+(T[a]-T[a][i]*(a[1] in 'TS'))*m*w*s.sut
        if 'mo' in k and z_: 
            for q in 'RL': T[q+'O']=T[q+'U']+(T[q+'O']-T[q+'U'])*(1-(1-k['mo'])*run)                     # elbows more open while he runs
        if s.lung: T['trunk']+=np.interp(t,*zip(*s.lung))
        if s.dau_: T['head']+=np.interp(t,*zip(*s.dau_))
        for q,L in ([arm] if arm and isinstance(arm[0],str) else arm or []):                          # [(second, weight, upper arm, forearm)]: an arm he raises himself
            ts=[a[0] for a in L]; w=np.interp(t,ts,[a[1] for a in L]); w=w*w*(3-2*w)
            for a,j in (('U',2),('O',3)): T[q+a]=T[q+a]*(1-w)+(np.interp(t,ts,[b[j] for b in L])+4*np.sin(9*t))*w
        # --- where the hips go, then the feet are nailed down
        G=vuc(who); J,THI,SHR,SHL=G.J,G.THI,G.SHR,G.SHL                                                # his own bones
        L=1413.; x=np.concatenate([[0],np.cumsum((T['v'][1:]+T['v'][:-1])/2/FPS)])*L; y=T['y']*L; C={'R':T['CR']>.5,'L':T['CL']>.5}; hip={q:np.array([r2(J[q+'H'],-l*.35) for l in T['trunk']]) for q in 'RL'}
        for q in 'RL':                                                                                # pelvis turns with the stride
            hip[q][:,0]+=(1 if q=='R' else -1)*160*np.sin(np.radians(T['ptw']))
        TOE=np.array([230.,215.]); ft={q:-np.clip(T[q+'F'],-12,80) for q in 'RL'}
        rot=lambda v,a:np.stack([v[0]*np.cos(np.radians(a))+v[1]*np.sin(np.radians(a)),-v[0]*np.sin(np.radians(a))+v[1]*np.cos(np.radians(a))],1)
        def fk(q): an=hip[q]+rot(THI,T[q+'T'])+rot(SHR if q=='R' else SHL,T[q+'S']); return an
        for q in 'RL': rel=np.clip(T[q+'S']-ft[q],-15,55); ft[q]=T[q+'S']-rel                         # an ankle has a limit
        AN_={q:fk(q) for q in 'RL'}; sole={q:np.maximum(AN_[q][:,1]+rot(TOE,ft[q])[:,1],AN_[q][:,1]+rot((-90.,215.),ft[q])[:,1]) for q in 'RL'}
        c=[(y-sole[q])[C[q]] for q in 'RL']; c=np.concatenate(c); y=y-np.median(c)                     # y = height of the hips over the grass
        need=np.zeros(n); 
        for q in 'RL': need=np.maximum(need,np.where(C[q],y-sole[q],-1e3)); 
        ph={}
        TW={}
        for q in 'RL':                                                                                # one point of grass for each step
            toe=np.stack([x,-y],1)+AN_[q]+rot(TOE,ft[q]); tgt=toe.copy(); wt=np.zeros(n); i=0; off=np.zeros((n,2)); known=np.zeros(n,bool)
            while i<n:
                if C[q][i]:
                    j=i
                    while j<n and C[q][j]: j+=1
                    if j-i<3: C[q][i:j]=False
                    else: px=np.median(toe[i:j,0]); off[i:j,0]=px-toe[i:j,0]; off[i:j,1]=0-toe[i:j,1]; known[i:j]=True
                    i=j
                else: i+=1
            I=np.where(known)[0]
            if len(I):
                for d in (0,1): o=np.interp(np.arange(n),I,off[I,d]); gap=np.min(np.abs(np.arange(n)[:,None]-I[None]),1); off[:,d]=np.where(known,off[:,d],o*np.exp(-(gap/7.)**2))
            TW[q]=toe+off; TW[q][:,1]=np.minimum(TW[q][:,1],0)                                         # never under the grass
        l1,l2=np.hypot(*THI),np.hypot(*SHR); s1,s2=np.degrees(np.arctan2(-THI[0],THI[1])),np.degrees(np.arctan2(-SHR[0],SHR[1])); 
        for _ in range(3):                                                                            # a leg cannot reach further than it is long: the hips come down
            ex=np.zeros(n)
            for q in 'RL':
                a=TW[q]-rot(TOE,ft[q]); h=np.stack([x,-y],1)+hip[q]; dx=a[:,0]-h[:,0]; r=.992*(l1+l2); vy=np.sqrt(np.maximum(r*r-np.minimum(abs(dx),r*.97)**2,0)); ex=np.maximum(ex,np.where(C[q],vy*0+np.maximum(0,(a[:,1]-h[:,1])-vy),0))
            ker=np.hanning(13); y=y-np.maximum(ex*.3,np.convolve(np.pad(ex,6,'edge'),ker/ker.sum(),'valid'))
        s.slip=0.
        for q in 'RL':
            a=TW[q]-rot(TOE,ft[q]); h=np.stack([x,-y],1)+hip[q]; d=a-h; r=np.clip(np.hypot(d[:,0],d[:,1]),260,.9985*(l1+l2)); dirr=np.degrees(np.arctan2(d[:,0],d[:,1]))
            A1=np.degrees(np.arccos(np.clip((l1*l1+r*r-l2*l2)/(2*l1*r),-1,1))); A2=np.degrees(np.arccos(np.clip((l2*l2+r*r-l1*l1)/(2*l2*r),-1,1))); T[q+'T']=dirr+A1+s1; T[q+'S']=dirr-A2+s2; T[q+'A']=ft[q]
            z=np.stack([x,-y],1)+fk(q)+rot(TOE,ft[q]); e=np.abs(np.diff(z[:,0]))[C[q][1:]&C[q][:-1]]; s.slip=max(s.slip,np.percentile(e,95) if len(e) else 0); T[q+'z']=z
        T['ph']=s.phs[:n] if len(plan)==1 and hasattr(s,'phs') else np.concatenate([[0],np.cumsum(np.full(n-1,TOC.get(who.split('-')[0],{'hz':4.5})['hz']/2/FPS))]); T['wR'],T['wL']=[np.gradient(T[q+'T'])*FPS for q in 'RL']; s.C=C; s.T=T; s.x=x*s.S/U+x0; s.y=y*s.S/U; s.t=t
    def _i(s,v,t): return np.interp(np.clip(t,0,s.end),s.t,v)
    def steps(s,q='R'): c=s.C[q]; return [i/FPS for i in range(1,s.n) if c[i] and not c[i-1]]
    def toe(s,q,t): z=s.T[q+'z']; return s._i(z[:,0],t)*s.S/U+(s.x[0]-0),-s._i(z[:,1],t)*s.S/U           # metres: along, up
    def draw(s,F,at,t,ppm,sh=True):
        """at(x metres, height metres) -> screen; ppm = pixels in a metre where he runs"""
        T={k:float(s._i(v,t)) for k,v in s.T.items() if v.ndim==1}; X=float(s._i(s.x,t)); Y=float(s._i(s.y,t)); z=ppm*s.S/U; o=np.array(at(X,Y),float); g_=at(X,0)
        if sh: lift=max(0,Y-1.02*s.S); shadow(F,g_[0]+10,g_[1]+5,z*(1150-400*min(1,lift*4)),.42)
        G=vuc(s.who); J,THI,SHR,SHL=G.J,G.THI,G.SHR,G.SHL; P=khau(s.who); k=s.k; g=-T['trunk']; tw=np.radians(T['tw']); to=getattr(s,'toc',0); wx=k['ngang']*(.965+.075*T['tw']/15 if to else 1-.10*abs(np.sin(tw))); L=To(F,o[0],o[1],z)
        def put(n,q,a,sx=1.,pose=None): sp,pv=P[n]; w=q-z*r2((pv[0]*sx,pv[1]),a); L.put(sp,z,w[0],w[1],rot=-np.radians(a),pose=pose,sx=sx)
        sh_=lambda q:o+z*r2((J[q+'S'][0]*wx+(-140*float(ss(0,-14,T['tw'])) if to and q=='R' else 0)+(150 if q=='R' else -150)*np.sin(tw)*.8,J[q+'S'][1]+(18 if q=='R' else -18)*np.sin(tw*2)),g)
        def arm(U_,O_,q): a=T[q+'U']; e=float(np.clip(T[q+'O']-a,8,138)); p=sh_(q); put(O_,p+z*r2(UP[0] if q=='R' else UP[1],a),a+e); put(U_,p,a); return p
        def lg(q,th):
            h=o+z*(r2(J[q+'H'],-T['trunk']*.35)+np.array([(1 if q=='R' else -1)*160*np.sin(np.radians(T['ptw'])),0])); n=h+z*r2(THI,T[q+'T']); pv=P[q+'Sh'][1]; an=pv+(SHR if q=='R' else SHL); put(q+'Sh',n,T[q+'S'],pose=bend(pv,an,T[q+'A']-T[q+'S'])); put(th,h,T[q+'T'],pose=(lambda A,B:(-np.clip(T['w'+q]*.055,-34,34)*np.exp(-((B/G.kd-400)/150.)**2)*(1+.4*np.sign(T['w'+q])*np.tanh((A-204)/120.)),0*B)) if to else None); return h
        fl=14*np.sin(2*np.pi*2.9*t+sum(map(ord,s.who))%7); hem=lambda A,B:(ss(-420,0,B)*fl,0*B)                 # the shirt tail
        
        if to:                                                                                        # at a sprint the back turns (narrow while the near elbow is behind), the shirt fills with wind, its tail and the shorts drag behind
            ph=T['ph']*2*np.pi; px_,py_=P['trunk'][1]; fl=26*np.sin(2*ph-1.1)+7*np.sin(5.3*ph)
            def hem(A,B): B=B/G.kt; kx=wx+(1-wx)*ss(720,1180,B); u=A-px_; tail=ss(560,1090,B)*(1-ss(1125,1240,B)); rear=1-ss(-330,60,u); return u*(1-1/kx)+fl*tail-(34+16*np.sin(3.1*ph+B/170.))*rear*tail,-20*np.sin(2*ph-.6)*tail
            tx=1.
        else: tx=wx
        arm('LU','LF','L'); lg('L','thF'); L.part(); h=lg('R','th'); L.join(h,120 if G.b else 235,mau=bool(G.b)); 
        if s.nhin:                                                                                    # nhin(t) -> (turn: 1 looks ahead .. 0 back of the head .. -1 looks back, degrees down)
            v,d=s.nhin(t); b_=abs(v)<.45; put('gay' if b_ else 'head',o+z*r2(J['neck'],g),-np.sign(v)*d if not b_ else 0,(1. if b_ else .72+.28*(abs(v)-.45)/.55)*(1 if v>=0 else -1))
        else:
            mo=int(np.clip(round(5*(.74+.26*np.sin(T['ph']*2*np.pi*.5))),1,5)) if to and 'mo1' in P else 0; put(f'mo{mo}' if mo else 'head',o+z*r2(J['neck'],g)+(z*np.array([0,16*np.cos(4*np.pi*T['ph']-1.9)]) if to else 0),-T['head']*.9)
        put('trunk',o,g,tx,hem); L.part(); h=arm('RU','RF','R'); L.join(h,215 if not to else 215-85*float(ss(3,-9,T['tw'])))
        if 'ten' in P:
            if not to: put('ten',o,g,tx,hem)
            else:                                                                                     # where the sleeve melts into the back the letters go on over it; under the drawn edge of the arm they are hidden
                B=L.L; L.L=np.zeros_like(B); put('ten',o,g,tx,hem); N=L.L; L.L=B; c=P['trunk'][0].m[2]; q=c[c.shape[0]//2-20:c.shape[0]//2+60,20:60].reshape(-1,4); q=q[q[:,3]>250][:,:3]; f=np.median(q,0) if len(q) else np.array([200,30,38])
                yx=np.where(N[...,3]>0)
                if len(yx[0]):
                    y0,y1,x0,x1=yx[0].min(),yx[0].max()+1,yx[1].min(),yx[1].max()+1; b=B[y0:y1,x0:x1]; n=N[y0:y1,x0:x1]; Y_,X_=np.ogrid[y0:y1,x0:x1]; d=np.hypot(X_+L.x0-h[0],Y_+L.y0-h[1])/z; r=215-85*float(ss(3,-9,T['tw'])); ok=(np.abs(b[...,:3].astype(int)-f).sum(-1)<120)&(d<r*1.25*float(ss(-62,-44,T['RU'])))
                    ok=cv2.GaussianBlur(cv2.morphologyEx(ok.astype('u1'),cv2.MORPH_OPEN,np.ones((3,3),'u1')).astype('f4'),(3,3),0)[...,None]; b[:]=np.clip(n*ok+b*(1-ok*n[...,3:]/255.),0,255).astype('u1')                                                          # the name on the back stays readable where the sleeve melts in
        L.ink()
def giong_nhau(L,t0=0,t1=None):
    """how alike two men move, the best match over half a second earlier or later: a copied movement gives 1.00, also when the copies start at different moments"""
    R=[]; K_=['RT','RS','LT','LS','RU','RO','LU','LO']; te=min([l.end for l in L]+([t1] if t1 else [])); tt=np.arange(t0,te,1/30); n=len(tt); Z=[np.stack([l._i(l.T[k],tt) for k in K_],1) for l in L]
    def c(a,b): a=a-a.mean(0); b=b-b.mean(0); return float(1-((a-b)**2).mean()/((a**2).mean()+(b**2).mean()))                       # size of the swing counts too
    for i in range(len(L)):
        for j in range(i): R.append((L[j].who,L[i].who,round(max(c(Z[j][max(0,d):n+min(0,d)],Z[i][max(0,-d):n-max(0,d)]) for d in range(-18,19)),2)))
    return R
def kiem(L,t0=0,t1=None,most=.96,mm=20,seam=3.5):
    """before drawing a scene: stop if two men move alike, if a joint line shows, or if a foot slides on the grass (mm in one frame)"""
    e=[f'{a} va {b}: cu dong giong nhau {c}' for a,b,c in giong_nhau(L,t0,t1) if c>most]+[f'{l.who}: ban chan truot {l.slip*l.S/U*1000:.0f} mm moi khung' for l in L if l.slip*l.S/U*1000>mm]
    for w in {l.who for l in L}: e+=[f'{w}: lo duong noi o {k} ({v})' for k,v in kiem_khop(w).items() if v>seam]
    if e: raise SystemExit('KHONG DUNG CANH: '+'; '.join(e))
    print('ca nhan: dat;',', '.join(f'{a[:6]}/{b[:6]} {c}' for a,b,c in giong_nhau(L,t0,t1)))
