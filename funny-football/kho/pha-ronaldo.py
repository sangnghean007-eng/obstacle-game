"""MU 5-1 Fulham, 20 Aug 2006, 19th minute, everybody at full speed on a pitch with true measures.   python3 pha-ronaldo.py out.mp4 | out.jpg frame ...
1  Rooney sprints down the left touchline, Brown after him, one shorter step and a long cross.
2  Pitch-side camera with a long lens: Ronaldo bursts in from outside the picture, past two men running back; it bounces once, right foot, roof of the net.
From reports and photos: bo-khung/duyet/fulham-2006/ho-so.md. A guess: who chases Rooney, who is near Ronaldo, what the keeper does, all distances between men."""
import sys,os,importlib.util; K=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[K,K+'/ma']
import numpy as np,cv2,subprocess; from multiprocessing import Pool
def mod(f): q=importlib.util.spec_from_file_location(f.replace('-','_'),f'{K}/{f}.py'); m=importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
Z_=mod('tran-fulham'); B1=mod('bung-toc'); from roi import shadow; from nguoi import Nguoi,kiem; from eng import ss; from thu_mon import chuoi
FPS=60; W,H=1080,1920; COV=.1; once,ez,mix,word=Z_.once,Z_.ez,Z_.mix,Z_.word; WH,YE=(255,255,255),(255,222,40); RB=.12
smooth=lambda v,n:np.convolve(np.pad(v,n,'reflect',reflect_type='odd'),np.hanning(2*n+1)/np.hanning(2*n+1).sum(),'valid')
# ---------- 1: the touchline (picture maker of bung-toc.py, camera a little further off)
roo=Nguoi('rooney-fulham-2006',[('toc',2.6,dict(toc=[(0,8.0),(1.05,8.0),(1.35,6.4),(1.6,5.6),(2.6,3.2)],sut=1.50))],x0=0.,seed=1); KR=roo.sut_; CUT=KR+.42
bro=Nguoi('brown-fulham',[('toc',2.6,dict(toc=[(0,8.2),(1.45,8.2),(2.0,5.5),(2.6,4)],pha=.3))],x0=-2.35,seed=5)
B1.FO,B1.HZ,B1.HC=3350.,860,1.35; t_=np.arange(0,2.6,1/120); rx=np.array([float(roo._i(roo.x,t)) for t in t_]); c_=smooth(rx+np.interp(t_,[0,.5,1.0,1.4,KR+.1,CUT],[.45,.55,.05,.0,.25,.9]),30); B1.cam=lambda t:float(np.interp(t,t_,c_)); B1.DB=12.4
S_=sorted(roo.steps('R')+roo.steps('L')); T1=[a for a in S_ if a<KR-.33][::-1][::3][::-1]; kx=roo.toe('R',KR)[0]+.06; X1=[float(roo._i(roo.x,a))+.48 for a in T1]; T1=[T1[0]-.64]+T1+[KR]; X1=[X1[0]-5.2]+X1+[kx]
def A(t):
    F=B1.back(t); at=lambda d:B1.scr(t,d); P=B1.PP; bro.draw(F,at(B1.DR+.55),t,P(B1.DR+.55)); B1.turf(F,t,bro,B1.DR+.55); roo.draw(F,at(B1.DR),t,P(B1.DR)); B1.turf(F,t,roo,B1.DR)
    if t<KR: i=int(np.clip(np.searchsorted(T1,t,side='right')-1,0,len(T1)-2)); q=(t-T1[i])/(T1[i+1]-T1[i]); X=mix(X1[i],X1[i+1],1-(1-q)**1.6); h=RB; d=B1.DR-.05
    else: u=t-KR; X,h,d=kx+15*u,RB+10.5*u-4.9*u*u,B1.DR-.05-9*u                      # over the area, towards the camera's side
    if d>1.5:
        x,y=at(d)(X,h); r=RB*P(d)
        if h<1.2: shadow(F,x,at(d)(X,0)[1]+3,r*3.2/(1+h),.36)
        Z_.putball(F,x,y,r,X/RB*.5 if t<KR else 13*t)
    return F
# ---------- 2: the far post, a pitch in metres: x along (0 = goal line, he runs towards it), y across (30.3 and 37.7 = the posts, 68 = Rooney's touchline)
KV0=KR+1.72                                                                    # a cross of some 38 m needs about 1.7 s
T0=CUT-.25; ron=Nguoi('ronaldo-fulham-2006',[('toc',4.4,dict(toc=[(0,8.8),(KV0-T0-.25,8.8),(KV0-T0,7.4),(KV0-T0+.32,4.3),(KV0-T0+.65,2.3),(KV0-T0+1.0,1.6),(4.4,1.5)],sut=KV0-T0))],x0=0,seed=35,arm=[('R',[(0,0,-20,0),(KV0-T0+.44,0,40,60),(KV0-T0+.74,1,128,150),(9,1,136,160)]),('L',[(0,0,20,40),(KV0-T0+.40,0,40,60),(KV0-T0+.70,1,118,146),(9,1,124,150)])]); KV=ron.sut_+T0; NET=KV+.27; END=KV+1.45
pea=Nguoi('pearce-fulham-19',[('toc',4.4,dict(toc=[(0,5.6),(.8,7.0),(KV-T0+.1,6.6),(KV-T0+.7,3.),(KV-T0+1.4,1.5),(4.4,1.3)],pha=.2))],x0=0,seed=71,arm=[(q,[(0,0,20,60),(KV0-T0+.62,0,30,70),(KV0-T0+.98,1,a,b),(9,1,a+4,b+3)]) for q,a,b in(('R',96,208),('L',48,150))],lung=[(0,0),(KV0-T0+.6,0),(KV0-T0+1.1,9),(9,10)]); que=Nguoi('queudrue-fulham-4',[('toc',4.4,dict(toc=[(0,6.2),(.7,7.6),(KV-T0+.1,7.),(KV-T0+.6,3.),(KV-T0+1.3,1.7),(4.4,1.6)],pha=.65))],x0=0,seed=9)
# Saha is onside at the cross: Christanval, his marker, is goal-side of him. Further in: the rest of the attack (all three started this match; where they were at this goal is not known). Christanval and Scholes run on the steps of real men, dokhop/that/
sys.path.append(K+'/dokhop'); from that import that
sah=Nguoi('saha-fulham-2006',[('toc',4.4,dict(toc=[(0,8.3),(3.0-T0,8.3),(3.45-T0,5.2),(3.9-T0,2.4),(4.4-T0,1.1),(4.4,1.)],pha=.45))],x0=0,seed=21,arm=[('R',[(0,0,20,50),(KV0-T0+.30,0,30,60),(KV0-T0+.66,1,150,166),(9,1,155,170)])])
chr_=Nguoi('christanval-fulham-5',[that('duoi-ve-1',1.12),('toc',3.2,dict(toc=[(0,7.),(.4,3.),(.8,1.1),(3.2,.7)],pha=.1))],x0=0,seed=33); sch=Nguoi('scholes-fulham-2006',[that('xin-bong'),('toc',2.0,dict(toc=[(0,5.),(.6,2.6),(2.,1.5)],pha=.3))],x0=0,seed=44)
sx=-5.6; pl=lambda m,xe,ta:xe-float(m._i(m.x,ta-T0)); RX=sx-(ron.toe('R',KV-T0)[0]); PX=pl(pea,-6.9,KV); QX=pl(que,-8.3,KV)
SHX=pl(sah,-4.1,KV); CHX=pl(chr_,-1.4,KV); SCX=pl(sch,-17.9,CUT+.22); XA=[(sch,SCX,lambda x:41.5),(chr_,CHX,lambda x:44.0),(sah,SHX,lambda x:43.2)]
RY=lambda x:mix(27.6,29.4,ss(-17,-6,x))-1.3*ss(-4.6,-1.6,x); PY=lambda x:mix(31.6,33.2,ss(-16,-3,x)); QY=lambda x:mix(30.0,31.0,ss(-18,-4,x))
CX,CY,HC=-12.2,3.,2.0
tt=np.arange(T0-.3,END+.4,1/120); xr=np.array([RX+float(ron._i(ron.x,t-T0)) for t in tt]); xp=np.array([PX+float(pea._i(pea.x,t-T0)) for t in tt])
tx=np.interp(tt,[CUT,KV-.75,KV-.2,KV+.25,END],[0,.35,.62,1,1]); ax=smooth(xp*(1-tx)+tx*np.interp(tt,[KV-.75,KV-.2,KV+.0,KV+.08,KV+.21,KV+.34,END],[-9.7,-6.3,-5.4,-4.8,-2.6,-1.6,-1.45])+np.interp(tt,[CUT,KV-.5],[.35,0]),30); ay=np.interp(tt,[CUT,KV,END],[30.,30.,32.]); psi=smooth(np.arctan2(ax-CX,ay-CY),20); fo=smooth(np.interp(tt,[CUT,KV-.62,KV-.22,KV+.03,KV+.23,END],[9400,9600,14300,14300,7100,8300]),16)
class Cam:
    def __init__(s,t):
        s.p=float(np.interp(t,tt,psi)); s.f=float(np.interp(t,tt,fo)); s.c,s.n=np.cos(s.p),np.sin(s.p); s.hz=1490-HC*s.f/26.5         # the lens tilts so that the feet stay in place when it zooms
    def __call__(s,x,y,h):
        dx,dy=x-CX,y-CY; z=np.maximum(dx*s.n+dy*s.c,.3); u=dx*s.c-dy*s.n; return 540+s.f*u/z,s.hz+s.f*(HC-h)/z,s.f/z
LINES=[(0,0,0,68),(-5.5,24.84,-5.5,43.16),(-5.5,24.84,0,24.84),(-5.5,43.16,0,43.16),(-16.5,13.84,-16.5,54.16),(-16.5,13.84,0,13.84),(-16.5,54.16,0,54.16),(-105,68,0,68)]
def ground(C):
    F=np.zeros((H,W,3),'u1'); u=(np.arange(W,dtype='f4')-540)/C.f; rx,ry=C.c*u+C.n,-C.n*u+C.c                     # the ray of each column
    ds=(74.-CY)/ry; de=np.where(rx>1e-3,(6.5-CX)/np.maximum(rx,1e-3),1e9); end=de<ds; d=np.minimum(ds,de); L=np.where(end,(68-(CY+ry*d)),CX+rx*d+3)  # far boards or the boards behind the goal; L = metres along them
    A=once('g1',B1.grass); n=A.shape[0]; y0=max(0,int(C.hz+HC*C.f/80)); Y=np.arange(y0,H,dtype='f4')+.5; z=HC*C.f/(Y-C.hz); X=CX+z[:,None]*rx[None]; Q=CY+z[:,None]*ry[None]; sc=n/11
    g=cv2.remap(A,np.mod(X*sc,n).astype('f4'),np.mod(Q*sc*.9,n).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); st=np.where((np.mod(X,11)<5.5)[...,None],np.uint8([126,172,62]),np.uint8([110,155,50])); w=np.clip((C.f/z-95)/70,0,1)[:,None,None]; F[y0:]=(g*w+st*(1-w)).astype('u1')
    for x1,y1,x2,y2 in LINES:                                                                     # painted lines, 12 cm
        q=np.linspace(0,1,160); a=np.array([x1,y1])+(np.array([x2,y2])-[x1,y1])*q[:,None]; v=np.array([y1-y2,x2-x1])/np.hypot(x2-x1,y2-y1)*.06; dz=(a[:,0]-CX)*C.n+(a[:,1]-CY)*C.c; a=a[dz>4]
        if len(a)>1: p=[np.stack(C(b[:,0],b[:,1],0)[:2],1) for b in(a+v,a-v)]; cv2.fillPoly(F,[np.int32(np.clip(np.vstack([p[0],p[1][::-1]]),-9e3,9e3)*16)],(240,244,236),cv2.LINE_AA,4)
    S,N,bd=once('cr',B1.crowd),None,once('bd',B1.boards); h,wS=S.shape[:2]; pm=C.f/d; yb=C.hz+HC*pm; yt=C.hz+(HC-.95)*pm; yy=np.arange(0,int(yb.max())+2,dtype='f4')[:,None]; hm=HC-(yy-C.hz)/pm[None]        # hm = height in metres on the wall
    pS=100.; row=h-32*3-(hm-1.1)*pS*1.; col=np.mod(L*pS+4000,wS)[None]; t=C.t
    def fl(): r=np.random.default_rng(4); return [(lambda a:np.hstack([a,a[:,::-1]])[:,:wS])(q) for q in [cv2.resize(r.uniform(-1,1,(int(h/50),int(wS/100))).astype('f4'),(wS//2+1,h),interpolation=cv2.INTER_CUBIC) for _ in range(3)]]
    f=once('fl',fl); ri=np.clip(row,0,h-1).astype(int); ci=np.broadcast_to(col,row.shape).astype(int)%wS; k=ez(NET,NET+.25,t); dy=(f[0][ri,ci]*np.sin(6.2*t)+f[1][ri,ci]*np.sin(8.3*t+1)+.7*f[2][ri,ci]*np.sin(4.7*t+2))*7-k*(9*abs(np.sin(8*t))+7*f[1][ri,ci]*np.sin(11*t))*np.clip((hm-3.)/2,0,1)
    c=cv2.remap(S,np.broadcast_to(col,row.shape).astype('f4'),np.clip(row-dy,0,h-1).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    bh,bw=bd.shape[:2]; pb=bh/.95; bcol=np.broadcast_to(np.mod(L*pb,bw)[None],row.shape).astype('f4'); brow=(.95-hm)*pb; b=cv2.remap(bd,bcol,np.clip(brow,0,bh-1).astype('f4'),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR); m=(hm<=.95)[...,None]; c=np.where(m,b,np.where((hm<1.25)[...,None],np.uint8([58,60,66]),c)); keep=(yy<yb[None])[...,None]; q=F[:len(yy)]; q[:]=np.where(keep,c,q); return F
def goal(F,C,t,part):
    """posts, bar and net as they stand in space; the net gives where the ball hits it. part 0: net and far post, 1: near post and bar"""
    k=float(np.exp(-3.2*(t-NET))*np.sin(min(np.pi/2,(t-NET)/.05))*np.cos(max(0,t-NET-.05)*12)) if t>NET else 0.
    def pt(x,y,h,k=k):
        x,y,h=np.broadcast_arrays(np.asarray(x,float),y,h); g=np.exp(-((x-HIT[0])**2+(y-HIT[1])**2+(h-HIT[2])**2)/.85)*k*.95; return np.stack(C(x+g*.75,y+g*.2,h+g*.55)[:2],-1)
    def ln(P,c,w): cv2.polylines(F,[np.int32(np.clip(P,-9e3,9e3)*16)],False,c,max(1,int(round(w))),cv2.LINE_AA,4)
    y0,y1,Hb=30.34,37.66,2.44; s=np.linspace(0,1,14); z=C(0,34,1)[2]
    if part==0:
        N=(226,232,236); top=lambda x:Hb-.0*x; pro=lambda q:(np.where(q<.42,q/.42*1.1,1.1+(q-.42)/.58*.7),np.where(q<.42,Hb-.02,Hb*(1-(q-.42)/.58)))   # roof 1.1 m deep, then down to the ground 1.8 m behind the line
        for y in np.arange(y0,y1+.01,.244): X,Hh=pro(np.linspace(0,1,22)); ln(pt(X,y,Hh),N,1.6)
        for q in np.linspace(0,1,17): X,Hh=pro(np.array(q)); ln(pt(float(X),np.linspace(y0,y1,24),float(Hh)),N,1.6)
        for y in(y0,y1):
            for x in np.arange(.15,1.8,.24): top_=Hb if x<1.1 else Hb*(1-(x-1.1)/.7); ln(pt(x,y,np.linspace(0,top_,8)),N,1.4)
            for h in np.arange(.24,Hb,.244): x_=1.1+.7*(1-h/Hb); ln(pt(np.linspace(0,x_,8),y,h),N,1.4)
    def bar(P,w=.12):
        p=pt(*P,0.); 
        for c,r in(((17,15,19),w*z+7),((250,250,250),w*z)): ln(p,c,r)
    if part==0: bar((0,y1,np.linspace(0,Hb,3)))
    else: bar((0,np.linspace(y0,y1,5),Hb)); bar((0,y0,np.linspace(0,Hb,3)))
BX=RX+ron.toe('R',KV-T0)[0]+.10; hk=max(RB,ron.toe('R',KV-T0)[1]+.14); BY=float(RY(RX+float(ron._i(ron.x,KV-T0))))-.02; HIT=np.array([.70,34.5,2.36]); TB=KV-.11
K3=np.array([kx-rx[0]-26.,65.,.3]); K3[0]=-19.
def fly(t):
    if t<TB: q=(t-KR)/(TB-KR); T=TB-KR; return np.array([mix(K3[0],BX+.26,q),mix(K3[1],BY+.55,q),RB+4.9*T*T*q*(1-q)])
    if t<KV: q=(t-TB)/(KV-TB); return np.array([mix(BX+.26,BX,q),mix(BY+.55,BY,q),mix(RB,hk,q)])
    if t<NET: q=(t-KV)/(NET-KV); P=np.array([BX,BY,hk]); return P+(HIT-P)*q+np.array([0,0,.10*np.sin(np.pi*q)])
    w=t-NET; g=.5*9.8*w*w*.8; h=HIT[2]-g; h=h if h>RB else RB+.22*abs(np.sin(6*(w-.7)))*np.exp(-3*(w-.7)); return np.array([HIT[0]+.35*np.sin(min(w*14,np.pi/2))*np.exp(-4*w)+.85*ez(.03,.55,w),HIT[1]+.25*ez(.1,1.,w)+1.8*ez(.5,1.05,w),h])
def eyes(m,x0,yf,turn):
    def f(c):
        t=c+T0; b=np.array(fly(max(t,CUT))); hx=x0+float(m._i(m.x,c)); hy=float(yf(hx)); d=np.hypot(b[0]-hx,b[1]-hy); return float(np.interp(t,*zip(*turn))),float(np.clip(np.degrees(np.arctan2(1.65-b[2],max(d,1.))),-30,28))
    m.nhin=f
eyes(pea,PX,PY,[(CUT,-1),(KV-.55,-1),(KV-.32,1),(END,1)]); eyes(que,QX,QY,[(CUT,0),(KV-.60,0),(KV-.35,1),(END,1)])
for q,k in((SHX,sah),(CHX,chr_),(SCX,sch)): eyes(k,q,next(y for m,_,y in XA if m is k),[(CUT,1),(END,1)])
def man(F,C,m,x0,yf,t):
    X=lambda a:x0+a; y=float(yf(x0+float(m._i(m.x,t-T0)))); xc=float(m._i(m.x,t-T0)); u0,_,p=C(X(xc),y,0); m.draw(F,lambda a,h:np.array([C(X(a),y,h)[0],C(X(xc),y,h)[1]]),t-T0,p)
NH=1420.                                                                      # his drawing from sole to crown
def niemi(F,C,t):
    p=chuoi(KP,t); x,y,z=C(-.35,33.3,0); s=z*1.90/NH; up=max(0,-p['py'])/300; shadow(F,x+p['px']*s*(1+.12*p.get('san',0)),y+3,(900+420*p.get('san',0))*s*(1-.4*min(1,up)),.36+.12*p.get('san',0)); once('nk',Z_.niemi_rig).draw(F,x,y,s,p)
dt=KV-Z_.KV; KP=[(a+dt,d) for a,d in Z_.KP if a<Z_.KV+.40]+[(KV+.46,dict(san=1,px=430,py=150,b=92,t=0,h=-20,w=1,v=1,UL=104,FL=10,UR=-140,FR=-10,TL=-38,SL=14,TR=50,SR=-40)),(KV+.62,dict(px=462,b=90,t=-3,h=-24,UL=84,FL=26,UR=-138,FR=-14,TL=-48,SL=40,TR=52,SR=-44)),
 (KV+.84,dict(px=470,b=88,t=-20,h=-12,UL=24,FL=10,UR=-80,FR=-50,TL=-54,SL=66,TR=52,SR=-30)),(KV+1.06,dict(px=468,b=88,t=-36,h=8,UL=-24,FL=-16,UR=-34,FR=-68,TL=-48,SL=78,TR=54,SR=-48)),(KV+1.28,dict(px=462,b=87,t=-42,h=26,UL=-34,FL=0,UR=-26,FR=-72,TL=-36,SL=70,TR=54,SR=-42)),(KV+1.6,dict(px=456,b=86,t=-45,h=32,UL=-28,TL=-42,SL=76))]
def B(t):
    C=Cam(t); C.t=t; F=ground(C); b=fly(t); [man(F,C,*q,t) for q in XA]; goal(F,C,t,0); x,y,p=C(*b); inn=t>KV+.12
    def ball():
        gx,gy,_=C(b[0],b[1],0)
        if b[2]<1.6: shadow(F,gx,gy+2,RB*p*3,.36)
        Z_.putball(F,x,y,max(7,RB*p),15*min(t,NET)+4*max(0,t-NET))
    if inn: ball()
    niemi(F,C,t); goal(F,C,t,1)
    if t<TB-.45: ball()
    man(F,C,pea,PX,PY,t); man(F,C,que,QX,QY,t); man(F,C,ron,RX,RY,t)
    if not inn and t>=TB-.45: ball()
    return F
WORDS=[(.05,KR-.2,'ROONEY, FLAT OUT',118,WH),(KR-.05,CUT-.03,'HE CROSSES IT!',132,WH),(CUT+.12,KV-.06,"WHO'S GOT RONALDO?",102,YE),(NET+.02,END,'GOAL!',300,YE)]
if os.environ.get('KHONG_CHU'): WORDS=[]                                                                # for a film with its own captions
def film(i):
    t=i/FPS-COV
    if t<-1e-6: F=B(KV); word(F,9,"WHO'S GOT",150,WH,180); word(F,9,'RONALDO?',190,YE,345); return F.tobytes()
    t=max(0,t); F=A(t) if t<CUT else B(t)
    for a,b,s,z,c in WORDS:
        if a<=t<b: word(F,t,s,z,c,250,a)
    return F.tobytes()
if __name__=='__main__':
    from khau import khau; [khau(l.who) for l in (roo,bro,pea,que,ron,sah,chr_,sch)]
    cv2.setNumThreads(1); kiem([roo,bro],0,CUT,mm=27); kiem([pea,que,ron,sah,chr_,sch],CUT-T0,KV-T0,mm=27); n=int((END+COV)*FPS); print('cross %.2f cut %.2f strike %.2f net %.2f end %.2f'%(KR,CUT,KV,NET,END))
    for m,a,b in((roo,0,1.),(bro,0,1.4),(ron,CUT-T0,KV-T0-.2),(pea,CUT-T0,KV-T0),(que,CUT-T0,KV-T0),(sah,CUT-T0,KV-T0),(chr_,CUT-T0,KV-T0),(sch,CUT-T0,KV-T0)): print(m.who,'%.1f m/s'%((m._i(m.x,b)-m._i(m.x,a))/(b-a)),'%.1f buoc/giay'%(sum(a<=x<b for x in m.steps('R')+m.steps('L'))/(b-a)))
    print('cu sut %.0f km/h'%(np.linalg.norm(HIT-[BX,BY,hk])/(NET-KV)*3.6))
    if sys.argv[1].endswith('.jpg'):
        with Pool(4) as p: S=[cv2.resize(np.frombuffer(b,'u1').reshape(H,W,3),(300,533),interpolation=cv2.INTER_AREA) for b in p.map(film,map(int,sys.argv[2:]),chunksize=1)]
        k=min(8,len(S)); S+=[S[0]*0]*(-len(S)%k); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(S[i:i+k]) for i in range(0,len(S),k)])[...,::-1]); sys.exit()
    w=K+'/tieng/pha-ronaldo.wav'; q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',*(['-i',w,'-shortest'] if os.path.exists(w) else []),'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',sys.argv[1]],stdin=-1)
    with Pool(4) as p:
        for b in p.imap(film,range(n),chunksize=6): q.stdin.write(b)
    q.stdin.close(); q.wait()
