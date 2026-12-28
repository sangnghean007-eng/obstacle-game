"""MU 5-1 Fulham, 20 Aug 2006, 19th minute, from the match reports and photos in bo-khung/duyet/fulham-2006/ho-so.md.   python3 tran-fulham.py out.mp4 [frame numbers -> one sheet]
1  Rooney runs down the left touchline and crosses long.   2  far post: Ronaldo comes in behind two defenders who watch the ball; it bounces once, right foot, roof of the net.
Not known, so only a guess: who chases Rooney, who stands near Ronaldo, what the keeper did."""
import sys,os,importlib.util; K=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[K,K+'/ma']
import numpy as np,cv2,subprocess; from multiprocessing import Pool
def mod(f): q=importlib.util.spec_from_file_location(f.replace('-','_'),f'{K}/{f}.py'); m=importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
G=mod('vi-du'); from kho import hinh,San; from eng import draw,Sp,ss; from roi import shadow; from nguoi import Nguoi,kiem
FPS=60; COV=.1; W,H=1080,1920; once,ez,mix,word=G.once,G.ez,G.mix,G.word; WH,YE=(255,255,255),(255,222,40)
def kick(l):
    """the moment the right boot passes the standing foot"""
    v=np.gradient(l.T['RS'])[l.kick0:]; i=l.kick0+int(v.argmax()); d=(l.T['Rz'][:,0]-l.T['Lz'][:,0]); j=max(0,i-4)
    while d[j]<190: j+=1
    return j/FPS
def ball06():
    """the ball of the match photos: white with big red panels"""
    y,x=np.mgrid[-200:200,-200:200]; r=np.hypot(x,y); c=np.full((400,400,3),250,'u1')
    for a in (.3,2.4,4.5): p=(int(200+118*np.cos(a)),int(200+118*np.sin(a))); cv2.ellipse(c,p,(92,46),np.degrees(a)+90,0,360,(206,28,38),-1,cv2.LINE_AA); cv2.ellipse(c,p,(92,46),np.degrees(a)+90,0,360,(120,14,22),5,cv2.LINE_AA)
    cv2.circle(c,(200,200),30,(206,28,38),-1,cv2.LINE_AA); c[x+y>90]=(c[x+y>90]*.88).astype('u1'); c[r>172]=(17,15,19); return np.dstack([c,np.clip((197-r)*60,0,255).astype('u1')])
def putball(F,x,y,r,a): draw(F,once('b06',lambda:Sp(ball06(),(-200,-200))),r/196,x,y,rot=a)
RB=.135                                                                         # ball, a little larger than life (m)
# ---------- 1: the touchline
P1,P1b,PS=330,308,66; HZ,HC,FO=610,2.35,2600.; CUTB=2.62
roo=Nguoi('rooney-fulham-2006',[('chay',1.45),('10_03',.30,1.42,1.22),('02_03','khop',1.1,1.12)],x0=0.,seed=1,arm=('L',[(0,0,0,0),(1.55,0,60,80),(1.92,1,86,94),(2.08,1,84,94),(2.36,0,30,60),(9,0,0,0)])); KR=kick(roo)
bro=Nguoi('brown-fulham',[('chay',3.2)],x0=-2.25,seed=5,start=6,nhip=1.40)
cx1=lambda t:float(np.interp(t,TT,CX1)); TT=np.arange(0,3.2,1/120); CX1=np.array([float(roo._i(roo.x,t))+mix(.45,.62,ez(0,1.2,t))+.75*ez(KR+.02,KR+.75,t) for t in TT]); k_=np.hanning(25); k_/=k_.sum(); CX1=np.convolve(np.pad(CX1,12,'edge'),k_,'valid')
at1=lambda t,p:(lambda X,h:(540+(X-cx1(t))*p,HZ+(HC-h)*p))
def tiles():
    g=np.random.default_rng(5); n=1408; A=np.zeros((n,n,3),'u1'); A[:]=(126,172,62); A[:,n//2:]=(110,155,50)
    for _ in range(420):
        x,y=g.integers(0,n,2); c=(92,136,42) if g.random()<.6 else (142,186,76)
        for j in range(3): cv2.line(A,(int(x+j*5),int(y)),(int(x+j*5+g.integers(-5,6)),int(y-g.integers(8,20))),c,2,cv2.LINE_AA)
    a=once('ot',lambda:San('old-trafford-ngay-goc')).a; u=a.shape[1]/755; s=a[int(300*u):int(813*u),:int(200*u)]; z=1.55/u; s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_AREA); return A,np.hstack([s,s[:,::-1]])
def side(t):
    A,S=once('tiles1',tiles); c=cx1(t); yb=int(HZ+HC*PS); F=np.zeros((H,W,3),'u1'); n=A.shape[0]; Y=np.arange(yb,H,dtype='f4')+.5; P=(Y-HZ)/HC; X=(np.arange(W,dtype='f4')-540)[None]/P[:,None]+c; D=np.broadcast_to((FO/P)[:,None],X.shape)
    g=cv2.remap(A,np.mod(X/11*n,n).astype('f4'),np.mod(D/11*n,n).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); st=np.where((np.mod(X,11)<5.5)[...,None],np.uint8([126,172,62]),np.uint8([110,155,50])); w=np.clip((P-150)/130,0,1)[:,None,None]; F[yb:]=(g*w+st*(1-w)).astype('u1')
    y=HZ+HC*283; cv2.rectangle(F,(0,int(y-9)),(W,int(y+9)),(238,242,234),-1)                                                      # the left touchline, just beyond his feet
    h,w_=S.shape[:2]
    def fl():
        r=np.random.default_rng(4); f=lambda:cv2.resize(r.uniform(-1,1,(34,46)).astype('f4'),(W,h),interpolation=cv2.INTER_CUBIC); q=300+np.arange(h)/1.55; m=((q>494)&(q<578)|(q>616)&(q<704)|(q>716)&(q<776)).astype('f4')[:,None]; return cv2.GaussianBlur(m,(1,9),2.5).reshape(h,1),[f() for _ in range(3)]
    m,N=once('fl1',fl); y0=yb-h; F[:max(0,y0)]=S[2,3]; dy=(N[0]*np.sin(6.2*t)+N[1]*np.sin(8.3*t+1)+.7*N[2]*np.sin(4.7*t+2))*m*3.4; xx=np.arange(W,dtype='f4')[None]+c*PS+5000
    F[max(0,y0):yb]=cv2.remap(S,np.broadcast_to(np.mod(xx,w_),(h,W)).astype('f4'),np.clip(np.arange(h,dtype='f4')[:,None]+dy,0,h-1).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)[max(0,-y0):]; return F
T_=[a-.03 for a in roo.steps('R') if a<KR-.35]; T_=[T_[0]-.55]+T_+[KR]; B_=[float(roo._i(roo.x,max(0,a)))+min(0,a)*6.5+.60 for a in T_[:-1]]+[roo.toe('R',KR)[0]+.10]
def A(t):
    F=side(t)
    if t<KR: i=max(0,int(np.searchsorted(T_,t,side='right'))-1); q=(t-T_[i])/(T_[i+1]-T_[i]); v=1.35 if i<len(T_)-2 else 1.8; X,h=mix(B_[i],B_[i+1],1-(1-q)**v),RB+.05*np.sin(np.pi*q)*(i<len(T_)-2); p=P1
    else: u=t-KR; X,h=B_[-1]+.08+19*u,RB+10.*u-3.2*u*u; p=P1*(1+.35*u)                       # a long high ball, across the area towards the camera's side
    bro.draw(F,at1(t,P1b),t,P1b); roo.draw(F,at1(t,P1),t,P1); x,y=at1(t,p)(X,h); gx,gy=at1(t,p)(X,0)
    if h<1.2: shadow(F,gx,gy+3,RB*p*3.2/(1+h),.36)
    putball(F,x,y,RB*p,X/RB*.55 if t<KR else 13*t); return F
# ---------- 2: the far post. The drawing is 755 x 1343 units; the six-yard line on it says how far out he is
M=lambda Y:.21*(Y-600)/630*2217/1.8*.80                                         # units in a metre for a man who stands at height Y
Y_R,Y_P,Y_Q=1052,905,965; X_K=236                                              # Ronaldo, Pearce, Queudrue; the ball is struck at the six-yard line
ron=Nguoi('ronaldo-fulham-2006',[('chay',.80),('11_01',2.72,4.12,1.30),('35_18','khop',1.3,.90)],x0=0,seed=35,start=22,sut=.3,arm=[('L',[(0,0,60,80),(1.36,0,60,80),(1.72,1,98,112),(9,1,102,116)]),('R',[(0,0,-20,0),(1.40,0,-20,0),(1.78,1,-58,-36),(9,1,-62,-40)])]); K0=kick(ron); KV=3.98; NET=KV+.24; END=KV+1.24
S0=KV-K0; toe=ron.toe('R',K0); XR=X_K/M(Y_R)-toe[0]                             # his own clock and place, so that the boot meets the ball at X_K at second KV
pea=Nguoi('pearce-fulham-19',[('chay',.9),('16_57',.5,2.0,1.1),('35_28','khop',2.4,.72)],x0=0,seed=71,start=1,dau=[(0,0),(2.65,0),(3.1,-8),(3.4,18),(9,22)],lung=[(0,0),(3.0,0),(3.5,9),(9,10)],arm=[('L',[(0,0,60,80),(2.62,0,60,80),(2.85,1,72,98),(3.1,1,66,92),(3.45,0,10,20),(9,0,0,0)]),('R',[(0,0,30,50),(2.66,0,30,50),(2.9,1,48,80),(3.15,1,40,70),(3.5,0,5,15),(9,0,0,0)])]); que=Nguoi('queudrue-fulham-4',[('chay',.75),('104_57',.45,2.1,1.15),('12_01','khop',2.4,1.)],x0=0,seed=9,dau=[(0,0),(2.5,0),(3.0,24),(9,28)],lung=[(0,0),(2.6,0),(3.1,11),(9,13)])
PX=316-float(pea._i(pea.x,KV-CUTB+1.0))*M(Y_P); QX=128-float(que._i(que.x,KV-CUTB+1.08))*M(Y_Q)      # they back off towards their goal and look at the ball, nobody looks behind
def man(C,m,t,X,Y,p=0.):
    """X = his place (drawing units) when his own clock is 0"""
    u=M(Y); m.draw(C.F,lambda x,h:C(X+(x-p)*u,Y-h*u),t,u*C.z)
def green(n):
    """Niemi's green shirt and socks (photos of the match) over the store's yellow ones"""
    a=hinh('wink-S37_'+n).copy(); h=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV); y,x=np.mgrid[:a.shape[0],:a.shape[1]]; hair={'0':y<235,'1':(y<200)&(x<330),'4':(y<170)&(x>1000)&(x<1290)}[n]; m=(h[...,0]>17)&(h[...,0]<33)&(h[...,1]>120)&~hair
    h[...,0][m]=66; h[...,1][m]=(h[...,1][m]*.80).astype('u1'); h[...,2][m]=(h[...,2][m]*.62).astype('u1'); a[...,:3]=cv2.cvtColor(h,cv2.COLOR_HSV2RGB); return Sp(a,(-a.shape[1]/2,-a.shape[0] if n!='4' else -a.shape[0]/2))
TD,TL=KV+.09,KV+.50                                                             # he leaves the ground late, and lands
def niemi(C,t):
    """follows the ball on his toes, dives late, lies there and looks at the net (what he really did is not known)"""
    Y=912; k=1.80/2217*1.18*C.z; s=M(Y)*k; g=lambda X:shadow(C.F,*[v+d for v,d in zip(C(X,Y),(0,3))],900*s,.36)
    if t<TD:
        X=mix(438,470,ez(KV-.95,KV-.1,t)); c=ez(TD-.10,TD,t); b=abs(np.sin(7*t))*(1-c); g(X); x,y=C(X+10*c,Y); draw(C.F,once('n0',lambda:green('0')),s,x,y-22*s*b*1.8,rot=.04*np.sin(7*t)+.42*c,pose=lambda A,B:(np.sign(A)*ss(230,520,abs(A))*16*np.sin(7*t),ss(230,520,abs(A))*34*np.sin(6.1*t)-70*c*ss(200,520,abs(A))))
    elif t<TL: q=(t-TD)/(TL-TD); X=mix(482,528,1-(1-q)**1.6); h=mix(.62,.34,q)+.75*np.sin(np.pi*q**.8); g(X); x,y=C(X,Y-h*M(Y)); draw(C.F,once('n4',lambda:green('4')),s*.95,x,y,rot=mix(-.62,.30,q**1.3))
    else: w=t-TL; X=528+10*(1-np.exp(-7*w)); g(X); x,y=C(X,Y+4); a=ez(.22,.62,w); draw(C.F,once('n1',lambda:green('1')),s,x,y-26*s*abs(np.sin(9*w))*np.exp(-7*w),rot=.03*np.sin(5*w)*np.exp(-2*w),pose=lambda A,B:(-40*a*ss(180,420,A)*ss(-420,-560,B),150*a*ss(120,330,A)*ss(-420,-560,B)+18*a*ss(-460,-640,B)*ss(-60,-240,A)))
HX,HY=X_K+.17*M(Y_R),Y_R-max(RB,toe[1]+.12)*M(Y_R)                              # where boot and ball meet
TB=KV-.15; BX,BY=HX-7,Y_R-RB*M(Y_R)                                            # the bounce, just before
def flight(t):
    if t<TB: q=(t-KR)/(TB-KR); return mix(205,BX,q**.8),mix(430,BY,q)-190*np.sin(np.pi*q)*(1-.3*q),mix(780,Y_R,q)          # from the far touchline, high over the area, down in front of him
    if t<KV: q=(t-TB)/(KV-TB); return mix(BX,HX,q),mix(BY,HY,q)-17*np.sin(np.pi*q*.8),Y_R
    q=min(1,(t-KV)/(NET-KV)); q=1-(1-q)**1.9; X,Y=mix(HX,556,q),mix(HY,642,q)-14*np.sin(np.pi*q)
    if t>NET: w=t-NET; X=556+9*(1-np.exp(-6*w)); Y=642-6*np.sin(min(w,.24)*13)+560*max(0,w-.22)**2; f=918; Y=Y if Y<f else f-26*abs(np.sin(5*(w-.92)))*np.exp(-2.5*(w-.92))
    return X,Y,mix(Y_R,930,q)
def B(t,low=0):
    w=t-NET; k=np.exp(-3*w)*np.cos(13*w) if w>0 else 0; p=ez(KV-.05,KV+.40,t); C=G.Cam(t,mix(2.34,2.08,p),mix(238,430,p)+58*ez(KV+.5,END+.1,t),mix(868,840,p)-low,(556,640,-k)); s=t-S0
    niemi(C,t); man(C,pea,t-CUTB+1.0,PX,Y_P)
    man(C,que,t-CUTB+1.08,QX,Y_Q); X,Y,yy=flight(t); far=t>KV+.03; x,y=C(X,Y); gx,gy=C(X,Y_R)
    if far: putball(C.F,x,y,max(9,RB*M(yy)*C.z),15*min(t,NET)+4*max(0,w))
    yr=mix(Y_R,1118,ez(KV+.55,END+.3,t)); x0=float(ron._i(ron.x,min(s,K0+.5))); man(C,ron,s,XR*M(Y_R)+x0*M(Y_R),yr,x0)               # the photo of the celebration run: mouth open, arms away
    if not far:
        if t>TB-.25: shadow(C.F,gx,gy+2,RB*M(Y_R)*C.z*3,.36)
        putball(C.F,x,y,max(9,RB*M(yy)*C.z),15*t)
    return C.F
WORDS=[(.05,KR-.25,'ROONEY, DOWN THE LEFT',94,WH),(KR-.10,CUTB-.04,'HE CROSSES IT!',132,WH),(CUTB+.12,KV-.04,"WHO'S GOT RONALDO?",114,YE),(NET+.02,END,'GOAL!',300,YE)]
def scene(t): return A(t) if t<CUTB else B(t)
def film(i):
    t=i/FPS-COV
    if t<-1e-6: F=B(KV-.06,95); word(F,9,"WHO'S GOT",150,WH,180); word(F,9,'RONALDO?',190,YE,345); return F.tobytes()
    t=max(0,t); F=scene(t)
    for a,b,s,z,c in WORDS:
        if a<=t<b: word(F,t,s,z,c,250,a)
    return F.tobytes()
if __name__=='__main__':
    from khau import khau; [khau(l.who) for l in (roo,bro,pea,que,ron)]
    cv2.setNumThreads(1); kiem([roo,bro],0,CUTB); kiem([pea,que],1.,2.4); kiem([ron],max(0,CUTB-S0),END-S0); n=int((END+COV)*FPS); print('cross %.2f cut %.2f strike %.2f net %.2f end %.2f'%(KR,CUTB,KV,NET,END),'ron clock at cut %.2f'%(CUTB-S0))
    if len(sys.argv)>2:
        with Pool(4) as p: S=[cv2.resize(np.frombuffer(b,'u1').reshape(H,W,3),(300,533),interpolation=cv2.INTER_AREA) for b in p.map(film,map(int,sys.argv[2:]),chunksize=1)]
        k=min(8,len(S)); S+=[S[0]*0]*(-len(S)%k); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(S[i:i+k]) for i in range(0,len(S),k)])[...,::-1]); sys.exit()
    w=K+'/tieng/tran-fulham.wav'; q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',*(['-i',w,'-shortest'] if os.path.exists(w) else []),'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',sys.argv[1]],stdin=-1)
    with Pool(4) as p:
        for b in p.imap(film,range(n),chunksize=6): q.stdin.write(b)
    q.stdin.close(); q.wait()
