"""One tracking shot, real running: Rooney carries the ball down the left, Pearce chases, Ronaldo asks for it.  python3 pha-chay.py out.mp4 [frame numbers -> one sheet]
Each man runs on the recorded steps of a different person (ma/nguoi.py). Everything stands in metres: X along the pitch, a plane = pixels in a metre; the camera drives beside them."""
import sys,os; K=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[K,K+'/ma']
import numpy as np,cv2,subprocess; from multiprocessing import Pool; from PIL import Image,ImageDraw,ImageFont
from eng import draw,Sp,ss; from roi import shadow
from nguoi import Nguoi,kiem
FPS=60; COV=.1; W,H=1080,1920; HZ,HC,FO=560,3.0,2600.                            # horizon, camera height (m), focal length
PR,PP,PC,PS=240,226,392,72                                                      # planes: Rooney, Pearce, Ronaldo, the stand
Z={}
def once(k,f):
    if k not in Z: Z[k]=f()
    return Z[k]
ez=lambda a,b,t:float(ss(a,b,t)); mix=lambda a,b,q:a+(b-a)*q
def kick(l):                                                                    # the moment the right boot is quickest
    s=l.T['RS']; a=l.kick0; v=np.gradient(s)[a:]; return (a+int(v.argmax()))/FPS
roo=Nguoi('rooney-mu-8',[('chay',2.55),('10_03',.30,2.9,1.22)],x0=0.,seed=1); KR=kick(roo)
pea=Nguoi('pearce-fulham-19',[('chay',KR+.05),('127_05',.3,3.2,1.12)],x0=-.862,seed=71,start=1,nhip=1.377)      # start, tempo and x0 chosen by search so that the
ron=Nguoi('ronaldo-mu-7',[('chay',4.10),('11_01',2.72,4.95,1.25)],x0=1.257,seed=35,start=22,nhip=1.285,arm=('R',[(0,0,0,0),(1.15,0,150,165),(1.50,1,158,172),(2.75,1,163,178),(3.2,0,120,140)])); KV=kick(ron)   # three keep their distances at their own pace
END=KV+.62; MEN=[roo,pea,ron]
def camx(t):
    a=float(roo._i(roo.x,t))+1.0+.1*ez(0,2.5,t); b=float(ron._i(ron.x,t))-.10+.5*ez(KV-.1,KV+.4,t); q=ez(KR,KR+.85,t); return mix(a,b,q)
CX=np.array([camx(i/240) for i in range(int(8*240))]); k_=np.hanning(49); k_/=k_.sum(); CX=np.convolve(np.pad(CX,24,'edge'),k_,'valid')
cx=lambda t:float(np.interp(t,np.arange(len(CX))/240,CX))
at=lambda t,ppm:(lambda X,h:(540+(X-cx(t))*ppm,HZ+(HC-h)*ppm))
# ---------- the ground and the stand
def tiles():
    g=np.random.default_rng(5); n=1408; G=np.zeros((n,n,3),'u1'); G[:]=(126,172,62); G[:,n//2:]=(110,155,50)                          # 11 m x 11 m, two mown stripes
    for _ in range(420):
        x,y=g.integers(0,n,2); c=(92,136,42) if g.random()<.6 else (142,186,76)
        for j in range(3): cv2.line(G,(int(x+j*5),int(y)),(int(x+j*5+g.integers(-5,6)),int(y-g.integers(8,20))),c,2,cv2.LINE_AA)
    a=cv2.imread(K+'/san/old-trafford-dem-mua-ngang.png')[205:783]; h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); m=(h[...,0]>17)&(h[...,0]<95)&(h[...,1]>95)&(h[...,2]>70); m[:150]=0; y_=m&(h[...,0]<33); h[...,1][y_]=30; h[...,0][m&~y_]=2
    a=cv2.cvtColor(h,cv2.COLOR_HSV2RGB); a=(255*(a/255.)**.58).astype('u1'); s=HC*PS+HZ; a=cv2.resize(a,None,fx=1.42,fy=1.42,interpolation=cv2.INTER_LANCZOS4); return G,np.hstack([a,a[:,::-1]])
def place(t):
    G,S=once('tiles',tiles); c=cx(t); yb=int(HZ+HC*PS); F=np.zeros((H,W,3),'u1'); n=G.shape[0]
    def grid(): Y=np.arange(yb,H,dtype='f4')+.5; P=(Y-HZ)/HC; return np.broadcast_to(((np.arange(W,dtype='f4')-540)[None]/P[:,None]),(len(Y),W)),np.broadcast_to((FO/P)[:,None],(len(Y),W)),P
    X,D,P=once('grid',grid); u=(X+c)/11*n; v=D/11*n
    g=cv2.remap(G,np.mod(u,n).astype('f4'),np.mod(v,n).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); st=np.where((np.mod(X+c,11)<5.5)[...,None],np.uint8([126,172,62]),np.uint8([110,155,50])); w=np.clip((P-150)/130,0,1)[:,None,None]
    F[yb:]=(g*w+st*(1-w)).astype('u1')
    for z in (15.6,): p=FO/z; y=HZ+HC*p; cv2.rectangle(F,(0,int(y-6)),(W,int(y+6)),(236,240,232),-1)                                   # the touchline behind them
    h,w_=S.shape[:2]; 
    def fl(): r=np.random.default_rng(4); f=lambda:cv2.resize(r.uniform(-1,1,(34,46)).astype('f4'),(W,yb),interpolation=cv2.INTER_CUBIC); m=np.ones((yb,1),'f4'); hh=h; top=yb-hh; q=(np.arange(yb)-top)/hh; m[:,0]=((q>.18)&(q<.44)|(q>.50)&(q<.93)); m=cv2.GaussianBlur(m,(1,0) if 0 else (1,15),4); return m.reshape(yb,1),[f() for _ in range(3)]
    m,N=once('fl',fl); xx=np.arange(W,dtype='f4')[None]+c*PS+4000; dy=(N[0]*np.sin(6.2*t)+N[1]*np.sin(8.3*t+1)+.7*N[2]*np.sin(4.7*t+2))*m*5; Y=np.arange(yb,dtype='f4')[:,None]-(yb-h)+dy
    F[:yb]=cv2.remap(S,np.broadcast_to(np.mod(xx,w_),(yb,W)).astype('f4'),np.clip(Y,0,h-1).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); return F
# ---------- the ball: pushed on by the right boot every stride, then crossed, then volleyed
def ball07():
    y,x=np.mgrid[-200:200,-200:200]; r=np.hypot(x,y); c=np.full((400,400,3),250,'u1')
    for a,b in [(0,0)]+[(np.cos(a)*140,np.sin(a)*140) for a in np.arange(5)*2*np.pi/5+.3]: cv2.circle(c,(int(200+a),int(200+b)),50,(28,70,170),16,cv2.LINE_AA)
    c[x+y>90]=(c[x+y>90]*.88).astype('u1'); c[r>172]=(12,12,16); return np.dstack([c,np.clip((197-r)*60,0,255).astype('u1')])
R_=.135                                                                         # a little larger than life
T_=[a-.03 for a in roo.steps('R') if a<KR-.35]; T_=[T_[0]-.55]+T_+[KR]; B_=[float(roo._i(roo.x,max(0,a)))+(min(0,a))*6.5+.62 for a in T_[:-1]]+[roo.toe('R',KR)[0]+.20]
def ball(t):
    """-> X, height, plane"""
    if t<KR:
        i=max(0,int(np.searchsorted(T_,t,side='right'))-1); q=(t-T_[i])/(T_[i+1]-T_[i]); v=1.35 if i<len(T_)-2 else 1.8; return mix(B_[i],B_[i+1],1-(1-q)**v),R_+.05*np.sin(np.pi*q)*(i<len(T_)-2),PR
    tx,ty=ron.toe('R',KV); X1=tx+.16; h1=max(R_,ty+.10); x0=B_[-1]
    if t<KV: q=(t-KR)/(KV-KR); return mix(x0,X1,q),mix(R_,h1,q)+4*3.1*q*(1-q),1/mix(1/PR,1/PC,q)
    u=t-KV; return X1+19*u,h1+6.5*u-3*u*u,1/(1/PC+u*.0012)
def put_ball(F,t):
    X,h,p=ball(t); x,y=at(t,p)(X,h); g=at(t,p)(X,0); shadow(F,g[0],g[1]+3,R_*p*3.2/(1+.25*h),.36); draw(F,once('b',lambda:Sp(ball07(),(-200,-200))),R_*p/196,x,y,rot=X/R_*.55 if t<KR else 13*t)
def word(F,t,s,size,col,y,a=0):
    def mk(): f=ImageFont.truetype(K+'/ma/bangers.ttf',size); w=int(f.getlength(s))+60; I=Image.new('RGBA',(w,int(size*1.35)+40),(0,0,0,0)); ImageDraw.Draw(I).text((30,16),s,font=f,fill=col+(255,),stroke_width=max(6,size//13),stroke_fill=(16,16,22,255)); I=np.array(I); return Sp(I,(-I.shape[1]/2,-I.shape[0]/2))
    p=min(1,(t-a)/.14); draw(F,once(('w',s,size),mk),1+.35*(1-p)**2,540,y,rot=-.035)
YE,WH=(255,222,40),(255,255,255); WORDS=[(.05,KR-.25,'ROONEY, DOWN THE LEFT',94,WH),(KR-.10,KR+.75,'HE CROSSES IT!',132,WH),(KR+.95,END+1,"WHO'S GOT RONALDO?",114,YE)]
def scene(t):
    F=place(t); far=ball(t)[2]<PR+1; pea.draw(F,at(t,PP),t,PP); roo.draw(F,at(t,PR),t,PR)
    if far: put_ball(F,t)
    ron.draw(F,at(t,PC),t,PC)
    if not far: put_ball(F,t)
    return F
def film(i):
    t=i/FPS-COV
    if t<-1e-6: F=scene(1.9); word(F,9,"WHO'S GOT",220,WH,300); word(F,9,'RONALDO?',250,YE,560); return F.tobytes()
    t=max(0,t); F=scene(t)
    for a,b,s,z,c in WORDS:
        if a<=t<b: word(F,t,s,z,c,330,a)
    return F.tobytes()
if __name__=='__main__':
    cv2.setNumThreads(1); n=int((END+COV)*FPS); kiem(MEN,0,2.5)                       # stops here if two men move alike or a foot slides
    if len(sys.argv)>2:
        with Pool(4) as p: S=[cv2.resize(np.frombuffer(b,'u1').reshape(H,W,3),(300,533),interpolation=cv2.INTER_AREA) for b in p.map(film,map(int,sys.argv[2:]),chunksize=1)]
        k=min(8,len(S)); S+=[S[0]*0]*(-len(S)%k); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(S[i:i+k]) for i in range(0,len(S),k)])[...,::-1]); sys.exit()
    w=K+'/tieng/pha-chay.wav'; q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',*(['-i',w,'-shortest'] if os.path.exists(w) else []),'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',sys.argv[1]],stdin=-1)
    with Pool(4) as p:
        for b in p.imap(film,range(n),chunksize=6): q.stdin.write(b)
    q.stdin.close(); q.wait()
