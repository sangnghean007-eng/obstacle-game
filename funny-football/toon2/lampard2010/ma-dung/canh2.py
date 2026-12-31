"""c2b và c2c làm lại 31/12 theo chuyển động đo: cú sút shotA (kho/khop-chay/acts80.js), chạy Fast_Run, lùi Run_Backward_3 (kho/khung-xuong). Nhịp lấy từ băng trận: sút -> xà 1,09 giây; xà -> chạm đất 0,28; chạm đất -> tay Neuer hơn 1 giây."""
from may10 import *; import do24; from khop10 import T
C1=lambda n,them,lat=False: C_1(n,them,lat)
from do24 import Ng,gan as lai,khoi,ngang
import khungdung,canhlib
G9=9.8
def nem(t,a,b,T): return tuple(a[i]+(b[i]-a[i])*t/T for i in(0,1))+(a[2]+(b[2]-a[2]+G9/2*T*T)/T*t-G9/2*t*t,)      # ném từ a tới b trong T giây, đúng trọng lực
def chayn(ten,az,pha=0.,R='G',lat=False,do='Fast_Run',tay=.6,k=30.,m=1.,bu=None,ngan=(.72,1.12),gapg=None):
    TT=T(ten,lat=lat) if lat else T(ten); return Ng(TT,lai(TT,khoi(do,lambda t:t*k+pha,az,True),R,m,tay=tay,bu=bu,ngan=ngan,gapg=gapg))
def chaytoi(O,s,cam,t,ten,az,A,B,t0,t1,R='X',lat=False,pha=0.,tay=.5,bu=None,cuoi=None):
    """chạy từ A tới B rồi hãm: nhịp chân tính theo quãng đường đã đi (Fast_Run: 17 khung = 3,7 m), đứng lại thì thôi bước"""
    L=np.hypot(B[0]-A[0],B[1]-A[1]); T_=t1-t0; g=lambda q:(lambda u:u if u<.6 else .6+.8*((u-.6)-(u-.6)**2/.8/1.0*1.0) if 0 else 1-(1-u)**1.6)(np.clip((q-t0)/T_,0,1)); u=g(t); v=(g(t+.02)-g(t-.02))/.04*L; m=float(np.clip(v/3.2,0,1)); m=m*m*(3-2*m)
    TT=T(ten,lat=lat) if lat else T(ten); C=Ng(TT,lai(TT,khoi('Fast_Run',lambda q:pha+u*L/3.7*17,az,True),R,m,tay=tay,bu=bu)); dat(O,s,cam,C,t,A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u); return m
def vetbay(O,s,cam,f,u,dai=.22,al=.62):
    q=[rakhung(s.p(f(max(0,u-dai*i/6))),cam) for i in range(7)]
    m=np.zeros((H,W),np.float32)
    for i in range(5,-1,-1): cv2.line(m,(int(q[i][0]),int(q[i][1])),(int(q[i+1][0]),int(q[i+1][1])),al*(1-i/6),max(2,int(q[i][2]*.13*(1-i/9))),cv2.LINE_AA)
    m=cv2.GaussianBlur(m,(0,0),3)[...,None]; O[:]=O*(1-m)+255*m
SUT,CHAM=.98,.42; BO=(-.42,20.3,.17); XA=(.45,.05,2.40); BAY=1.65-SUT+CHAM
bong2=lambda u:nem(u,BO,XA,BAY)                                                 # u: giây kể từ lúc chạm chân
def c2b(t):
    s=San_('2b',(.75,26.6,.8),(-.3,6,1.75),46); tc=SUT; r=rung(t,tc,12); Z=lambda t:(540,KH(t,[(0,960),(tc,985),(1.45,800)]),KH(t,[(0,1.),(tc,1.12),(1.65,1.0)])); cam=cam_(s,*Z(t)); cam0=cam_(s,*Z(tc)); cam=(cam[0]+r[0],cam[1]+r[1],cam[2]); O=nen(s,t,cam,1.6)
    n0=muot(t,tc-.2,tc+.35); dat(O,s,cam,chayn('neu5_2',0,0,'X',do='Run_Backward_3',tay=.35,k=30*(1-.0*n0)),t,.05,KH(t,[(0,6.2),(1.65,2.6)],'t'))
    dat(O,s,cam,chayn('duc_1',335,5,'X',tay=.55),t,-3.5+1.2*t,11.2+3.2*t)
    # hậu vệ lao tới chắn: chạy rồi soạc chân
    k=muot(t,tc-.22,tc+.02); g=lambda q:{'kX':-38*k,'aX':-30*k,'tX':-20*k,'kG':10*k,'aG':24*k,'eG':-22*k,'eX':18*k,'N':8*k,'D':4*k,'sG':8*k,'sX':8*k}; dat(O,s,cam,chayn('duc_1b',345,11,'G',lat=True,tay=.5,m=1-.75*k,bu=g),t,2.75-.95*KH(t,[(0,0),(tc,1.),(1.65,1.15)],'t'),KH(t,[(0,12.8),(tc,17.4),(1.3,18.0),(1.65,18.1)],'t'))
    if t<tc:
        a,b=.40,.13; v=np.sqrt(2*G9*.36); B_=(KH(t,[(0,-1.25),(a,-.80),(tc,BO[0])],'t'),KH(t,[(0,17.2),(a,19.5),(tc,BO[1])],'t'),b+(1.15*(1-(t/a)**2) if t<a else 0)) if t<a else (KH(t,[(a,-.80),(tc,BO[0])],'t'),KH(t,[(a,19.5),(tc,BO[1])],'t'),b+v*(t-a)-G9/2*(t-a)**2 if t-a<2*v/G9 else b+.02)
    else: B_=bong2(t-tc); vetbay(O,s,cam,bong2,t-tc); bongx(O,s,cam,B_,(-t*14,t*5,0))
    TT=T('lam3_1'); f=lai(TT,ngang('shotA',lambda q:95+(q-tc)*60,1,.85),'G',tay=.4,ngan=(.8,1.1),bu=lambda q:{**{j:v*muot(q,tc-.16,tc)*(1-muot(q,tc+.22,tc+.45)) for j,v in(('N',-13),('D',-4),('sG',-13),('sX',-13))},'kG':-10*muot(q,tc+.02,tc+.12)*(1-muot(q,tc+.3,tc+.6))*-1,'aG':14*muot(q,tc+.02,tc+.12)*(1-muot(q,tc+.3,tc+.6))}); C=Ng(TT,f); y1=20.55
    if not hasattr(c2b,'x'):
        A=np.zeros((H,W,3),np.float32); Q=dat(A,s,cam0,C,tc,.1,y1); b=rakhung(s.p(BO),cam0); e=(rakhung(s.p((.2,y1,0)),cam0)[0]-rakhung(s.p((.1,y1,0)),cam0)[0])/.1; mu=Q['aG']*.35+Q['tG']*.65; c2b.x=.1+(b[0]+b[2]*.10-mu[0])/e; print('2b dời',round(c2b.x-.1,2),'cao chân-bóng (m)',round((mu[1]-b[1])/b[2],2),flush=True)
    x1=c2b.x; x=x1+KH(t,[(0,.62),(tc-.17,.05),(tc,0),(1.65,-.18)],'t'); y=KH(t,[(0,22.3),(tc-.17,y1+.10),(tc,y1),(1.65,y1-.75)],'t')
    # hậu vệ bám sát sườn Lampard, chạy cùng nhịp quãng đường, tay chắn
    yk=lambda q:KH(q,[(0,22.5),(tc-.1,21.05),(1.65,20.3)],'t'); mk=float(np.clip((yk(t)-yk(t+.05))/.05/2.2,.35,1)); kem=lambda q:{'eG':14,'wG':34,'gG':34,'N':4,'D':-6,'sG':4,'sX':4}
    if t<tc: bongx(O,s,cam,B_,(-t*8,t*3,0))
    dat(O,s,cam,chayn('duc_0',180,3+0*t,'G',tay=.45,k=27.,m=mk*.75,bu=kem,ngan=(.86,1.1),gapg=58.),t,x1+KH(t,[(0,1.42),(tc,.98),(1.65,.80)],'t'),yk(t)-.35)
    M=do24.acts('shotA'); i=int(np.clip(95+(t-tc)*60,0,len(M)-1)); nh=.05*(max(M[i,16],M[i,17])<.4)*(t<tc-.2); dat(O,s,cam,C,t,x,y,nh=nh); loe(O,t,tc,.08,.25); CH(O,'LAMPARD...',170,150,t,.1); return O
def c2c(t):
    ta,tb,tl,tc=CHAM,.70,.80,1.83; cf=((-.5,-4.6,1.0),(.3,8,1.9),60); s=San_('2c',*cf,cot=False); s.ts=cf; r=rung(t,ta,20); r2=rung(t,tl,9)
    X9,Y9,_=rakhung(s.p((-.08,.6,.8)),(540,960,1.)); k=muot(t,.66,1.45); cam=cam_(s,540+(X9-540)*k+r[0]+r2[0],960+(Y9-40-960)*k+r[1]+r2[1],1+.30*k+.13*max(0,t-1.45)); O=nen(s,t,cam,1.8)
    tay=lambda q:KH(t,[(ta,0),(ta+.45,1.)])
    dat(O,s,cam,C1('phu_0b',lambda t:{'eG':8*np.sin(t*9),'eX':-8*np.sin(t*9)}),t,-5.2,17-1.2*t,nh=.25*abs(np.sin((t-.8)*5.5)) if t>.8 else 0)
    dat(O,s,cam,chayn('lam1_3',345,3,'X',tay=0,m=.8*KH(t,[(0,1.),(1.6,1.),(2.1,0.)]),bu=lambda q:{a+c:sg*KH(t,[(ta+.1,0),(ta+.4,-v),(2.05,-v),(2.4,0)]) for a,v in(('e',60),('w',75),('g',75)) for c,sg in(('G',-1),('X',1))}),t,2.0+.1*t,18.5-2.6*min(t,1.9))
    xoe=lambda k_:(lambda q:(lambda w,z:{'D':(-7*w+5*z)*k_,'N':1.6*z,'eG':-(9+7*z)*w,'wG':-(12+10*z)*w,'gG':-(12+10*z)*w,'eX':(9-7*z)*w,'wX':(12-10*z)*w,'gX':(12-10*z)*w})(muot(t,1.55,1.95),np.sin((t-1.6)*6.5+k_)*(t>1.6)))
    chaytoi(O,s,cam,t,'duc_1b',340,(4.9,16.5),(1.75,7.4),-.35,1.75,'G',True,9,bu=xoe(1)); chaytoi(O,s,cam,t,'duc_1',20,(-4.6,14.5),(-2.35,6.6),-.25,1.95,'X',False,2,bu=xoe(-1))
    p0=bong2(BAY-ta+min(t,ta)); D_=(.80,-.80,.11); vz=6.3
    if t<ta: P=p0
    elif t<tb: u=t-ta; V=(XA[2]-D_[2]-G9/2*(tb-ta)**2)/(tb-ta); P=(XA[0]+(D_[0]-XA[0])*u/(tb-ta),XA[1]+(D_[1]-XA[1])*u/(tb-ta),XA[2]-V*u-G9/2*u*u)
    elif t<1.14: P=nem(t-tb,D_,(1.22,.35,.11),1.14-tb)
    else: P=nem(t-1.14,(1.22,.35,.11),TAYB,tc-1.14)
    if t<ta: vetbay(O,s,cam,bong2,BAY-ta+t,.16,.5)
    keo=None; b=lambda:bongx(O,s,cam,P,(t*9,t*4,0),keo=keo)
    def tay_n(q): return None
    pm=rakhung(s.p((-.3,.6,0)),cam)[2]
    TT=T('neu1_4'); KF=lambda q:KH(q,[(0,5),(.05,8),(.17,14.5),(.42,26.5),(.60,33.5),(.76,41.5),(1.10,54),(1.28,62),(1.52,72.5),(1.70,79),(1.88,85),(2.10,92)],'t'); dv=khoi('Goalkeeper_Diving_Save',KF,180); g0=dv(0); g=dv(t); TL=.93/g0['hz']; HX=(g['hx']-g0['hx'])*TL; lu=khoi('Run_Backward_3',lambda q:q*30+4,180,True); w0=muot(t,.02,.16)
    ch=muot(t,2.10,2.24); f0=lai(TT,dv,'G',1.,dau=.3,tay=1.,ngan=(.6,1.12),gapt=75); f1=lai(TT,lu,'G',1.,tay=.9); f2=lai(TT,khoi('Fast_Run',lambda q:(q-2.10)*30*1.02+11,200,True),'G',1.,tay=1.)
    def f(q):
        A=f0(q)
        if w0<1: A=tron_(f1(q),A,w0)
        if ch>0: A=tron_(A,f2(q),ch)
        G_=TT.goc(); w=muot(t,1.60,1.80); h=muot(t,1.86,2.10)                          # hai tay chộp bóng cao hơn đầu rồi kéo về hông phải
        if w>0:
            for c,x in(('G',1),('X',-1)):
                sw=np.sin((t-2.10)*13.)*muot(t,2.0,2.2)                         # tay trái hạ xuống, vung theo bước chạy
                for k_,u0,u1 in(('e',-90+x*24,38 if c=='G' else -248+12*sw),('w',-90+x*4,112 if c=='G' else -272+26*sw),('g',-90,118 if c=='G' else -272+26*sw)):
                    z=u0+(u1-u0)*h; d=do24.wr(z-np.degrees(G_[k_+c][0])); o=A.get(k_+c,0); o,l=(o if isinstance(o,tuple) else (o,1.)); A[k_+c]=(o+do24.wr(d-o)*w,l+(1-l)*w)
        return A
    xH=-1.30+HX*.42; yH=KH(t,[(0,1.7),(.17,.95),(.76,.50),(2.10,.62),(2.7,2.9)],'t'); hz=g['hz']*TL*(1-.0*ch); hz=hz+(KH(t,[(0,.93),(.16,.86)])-hz)*(1-w0); hz=max(hz,.17)
    if ch>0: hz=hz+(.93-hz)*ch
    xH+=.5*max(0,t-2.15)**1.3; gx=rakhung(s.p((xH,yH,0)),cam); ng=muot(t,.45,.76)*(1-muot(t,1.3,1.8)); bongde(O,gx[0],gx[1],gx[2]*(.34+.5*ng),gx[2]*.1,.55/(1+max(0,hz-.95)*2)); X,Y,p=rakhung(s.p((xH,yH,hz)),cam); C=Ng(TT,f)
    if CHUP is not None: CHUP.append(f(t)); return O
    if t>=tc: 
        Q=C.ve(np.zeros_like(O),t,p,{'H':(X,Y)}); m_=(Q['gX']+Q['gG'])/2; m1=Q['gG']+np.array((.0,.05))*p; u=muot(t,1.9,2.10); m_=m_+(m1-m_)*u; hq=cv2.circle; bx=bong_man(O,m_[0],m_[1]-.05*p*(1-u),p,t)
    if not t>=tc and P[1]>yH: b()
    c2c.Q=C.ve(O,t,p,{'H':(X,Y)}); c2c.P=P
    if not t>=tc and P[1]<=yH: b()
    L=luoitruoc(s,'2c'); z9=cam[2]; q=cv2.warpAffine(L,np.float32([[z9,0,540-cam[0]*z9],[0,z9,960-cam[1]*z9]]),(W,H)); O[:]=O*(1-q[...,3:]/255)+q[...,:3]
    loe(O,t,ta,.12,.4)
    if ta<=t<ta+.22: x,y,_=rakhung(s.p((.45,0,2.5)),cam); tia(O,x,y,60,130+150*(t-ta))
    if t<tb+.10: CH(O,'BAR!',230,250,t,ta)
    elif t<1.55: CH(O,'DOWN!',230,250,t,tb+.10,t1=1.55)
    else: CH(O,"IT'S IN!",230,250,t,1.55,VA)
    return O
from chay24 import Duong,chaydd
CHUP=None; TAYB=(-.13,.62,2.0)
def bong_man(O,x,y,pm,t,bk=.11,bd=0):
    r=bk*pm; d=max(5,int(2*r+2)|1); b=bg10(d,(t*2,t,0),vien=max(.036,2.2/d)).astype(np.float32)[...,[2,1,0,3]].copy(); b[...,:3]*=b[...,3:]/255; tam_(O,b,x,y,1.)
def tron_(a,b,w):
    o={}
    for k in set(a)|set(b):
        p,q=[z if isinstance(z,tuple) else (z,1.) for z in(a.get(k,0),b.get(k,0))]; o[k]=(p[0]+do24.wr(q[0]-p[0])*w,p[1]+(q[1]-p[1])*w)
    return o
D2A={}
def c2a(t):
    d=3.95; s=San_('2a',(24,42,19),(0,14,0),46); g0,g1,g2=[s.p(q) for q in((3.5,8.5,1.),(1.0,12,1.),(.2,17.6,1.))]; cam=cam_(s,KH(t,[(0,g0[0]),(1.6,g1[0]),(d,g2[0])]),KH(t,[(0,g0[1]),(1.6,g1[1]),(d,g2[1])]),KH(t,[(0,1.55),(d,2.15)])); O=nen(s,t,cam,.6)
    if not D2A:
        D2A.update(lam=Duong([(0,(-7.6,33.5)),(1.6,(-4.2,28.8)),(3.0,(-1.0,25.2)),(3.95,(.6,22.9))]),d17=Duong([(0,(4.6,6.6)),(1.0,(1.1,9.1)),(1.5,(.6,9.7)),(2.6,(1.5,11.0)),(3.95,(2.7,12.8))]),d8=Duong([(0,(-6.6,6.8)),(1.9,(-4.2,9.6)),(3.95,(-3.4,11.6))]),
            defo=Duong([(0,(7.5,16.6)),(1.4,(2.6,15.0)),(2.75,(-1.0,13.9)),(3.3,(-1.9,13.4)),(3.95,(-2.2,13.2))]),khe=Duong([(0,(6.2,21.5)),(1.6,(2.8,17.6)),(2.9,(.3,14.9)),(3.95,(-.3,14.3))]),roo=Duong([(0,(14,9.6)),(2.0,(9.0,9.2)),(3.95,(6.4,9.8))]),ger=Duong([(0,(-10.5,26)),(2.0,(-7.2,20.6)),(3.95,(-5.2,17.6))]),
            fri=Duong([(0,(-7.4,20.5)),(1.8,(-6.2,17.4)),(3.95,(-5.6,15.4))]),lah=Duong([(0,(-10.5,13.8)),(2.2,(-6.6,13.0)),(3.95,(-4.0,13.4))]))
    if t<1.0: B_=nem(t,(9,6,.5),(1.05,9.4,2.05),1.0)
    elif t<1.72: B_=nem(t-1.0,(1.05,9.4,2.05),(-2.9,12.6,.11),.72)
    elif t<2.75: B_=nem(t-1.72,(-2.9,12.6,.11),(-1.3,13.4,.16),1.03)
    else: B_=nem(t-2.75,(-1.3,13.4,.16),(1.05,17.2,1.28),1.2)
    nhay=lambda c,h,w:h*max(0,1-((t-c)/w)**2)
    danh=[('d17','duc_1b',True,'G',(290,430),.0,{},nhay(1.0,.42,.27)),('d8','duc_1',False,'X',(290,430),.35,{},0),('defo','lam1_4c',False,'G',(195,255),.1,{},0),('khe','duc_0',False,'G',(190,250),.6,{},0),('roo','lam1_4b',False,'G',(195,255),.8,{},0),('ger','lam1_4m',True,'X',(105,165),.45,{},0),('fri','duc_0d',True,'X',(105,165),.2,{},0),('lah','duc_0m',True,'X',(105,165),.7,{},0),('lam','lam1_4n',True,'X',(105,165),.3,{},0)]
    N=[(D2A[k].at(t)[0][1],k,a) for k,*a in danh]; V=[(y,lambda k=k,a=a:chaydd(O,s,cam,t,a[0],D2A[k],a[2],a[1],a[4],kep=a[3],nh=a[6],bu=(lambda q:{'kG':30*np.sin(np.pi*muot(t,2.45,2.95)),'aG':10*np.sin(np.pi*muot(t,2.45,2.95)),'N':-9*np.sin(np.pi*muot(t,2.4,3.1))}) if k=='defo' else None)) for y,k,a in N]
    V.append((1.8+.2*t,lambda:dat(O,s,cam,chayn('neu5_2',330,0,'X',do='Goalkeeper_Sidestep',tay=.35,k=30.,m=.8),t,1.6-.45*t,1.8+.2*t))); V.append((B_[1],lambda:(vetbay_(O,s,cam,t),bongx(O,s,cam,B_,(t*6,t*3,0),bk=.19))))
    for _,f in sorted(V,key=lambda q:q[0]): f()
    (x,y),*_=D2A['lam'].at(t); g=rakhung(s.p((x,y,2.35)),cam); g[0]<1060 and ten_(O,'LAMPARD',np.clip(g[0],160,920),g[1]-16,58)
    CH(O,'GERMANY 2 - 1 ENGLAND',150,118,t,1.9); CH(O,'WORLD CUP 2010',150,130,t,.1,VA,1.9); CH(O,"38'",285,120,t,2.2,VA); return O
def vetbay_(O,s,cam,t):
    M=((0,1.0,(9,6,.5),(1.05,9.4,2.05)),(1.0,1.72,(1.05,9.4,2.05),(-2.9,12.6,.11)),(1.72,2.75,(-2.9,12.6,.11),(-1.3,13.4,.16)),(2.75,3.95,(-1.3,13.4,.16),(1.05,17.2,1.28)))
    for a,b,p,q in M:
        if a<=t<b: vetbay(O,s,cam,lambda u:nem(u,p,q,b-a),t-a,.16,.45)
hinhdau_=None
