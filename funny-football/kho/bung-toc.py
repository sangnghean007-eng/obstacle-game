"""A flat-out run down the left touchline, filmed the way television does: the camera pans after him, he is never in the middle, boards and crowd rush by.   python3 bung-toc.py out.mp4 | out.jpg frame frame ..."""
import sys,os,importlib.util; K=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[K,K+'/ma']
import numpy as np,cv2,subprocess; from multiprocessing import Pool; from PIL import Image,ImageDraw,ImageFont
def mod(f): q=importlib.util.spec_from_file_location(f.replace('-','_'),f'{K}/{f}.py'); m=importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
T_=mod('tran-fulham'); from kho import San; from roi import shadow; from nguoi import Nguoi,kiem; from eng import ss
FPS=60; W,H=1080,1920; once,ez,mix,word=T_.once,T_.ez,T_.mix,T_.word; END=2.1
# the camera stands 9 m from him, 1.9 m up. Everything has its true distance, so it slides past at its true speed
FO,HZ,HC=5000.,930,1.25; DR,DL,DB,DS=9.0,9.9,12.6,16.5; PP=lambda d:FO/d       # runner, touchline, boards, first row of the stand
roo=Nguoi('rooney-fulham-2006',[('toc',END+.5)],x0=0.,seed=1); bro=Nguoi('brown-fulham',[('toc',END+.5)],x0=-1.45,seed=5)
t_=np.arange(0,END+.4,1/120); rx=np.array([float(roo._i(roo.x,t)) for t in t_]); c_=rx+np.interp(t_,[0,.5,1.1,1.7,2.5],[.72,.62,-.02,-.28,.2]); k_=np.hanning(61); k_/=k_.sum(); c_=np.convolve(np.pad(c_,30,'reflect',reflect_type='odd'),k_,'valid'); cam=lambda t:float(np.interp(t,t_,c_))       # he bursts ahead of the pan, then it catches him
def scr(t,d): p=PP(d); return lambda X,h:(540+(X-cam(t))*p,HZ+(HC-h)*p)
def boards():
    p=PP(DB); h=int(.95*p); L=[('SOCCER 365',(200,24,34),WH_),('OLD TRAFFORD',(20,20,24),YE_),('UNITED v FULHAM',(246,246,244),(190,20,30)),('THE SHORTS LEAGUE',(18,44,104),WH_)]; R=[]
    for s,b,c in L: w=int(6*p); I=Image.new('RGB',(w,h),b); f=ImageFont.truetype(K+'/ma/bangers.ttf',int(h*.74)); ImageDraw.Draw(I).text((w//2,h//2),s,c,f,anchor='mm'); a=np.array(I); a[:7]=a[-9:]=(16,16,20); a[:,:5]=a[:,-5:]=(16,16,20); R.append(a)
    return np.hstack(R)
WH_,YE_=(255,255,255),(255,222,40)
def crowd():
    a=San('old-trafford-ngay-goc').a; u=a.shape[1]/755; s=a[int(300*u):int(813*u),:int(200*u)]; z=1.55/u*3.0; s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); s=np.hstack([s,s[:,::-1]]); return s[:int(800*3.0)]
def grass():
    A,_=T_.tiles(); return A
def back(t):
    c=cam(t); F=np.zeros((H,W,3),'u1'); A=once('g1',grass); n=A.shape[0]; yb=int(HZ+HC*PP(DB)); Y=np.arange(yb,H,dtype='f4')+.5; P=(Y-HZ)/HC; X=(np.arange(W,dtype='f4')-540)[None]/P[:,None]+c; D=np.broadcast_to((FO/P)[:,None],X.shape)
    F[yb:]=cv2.remap(A,np.mod(X/11*n,n).astype('f4'),np.mod(D/11*n,n).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    y0,y1=HZ+HC*PP(DL+.06),HZ+HC*PP(DL-.06); cv2.rectangle(F,(0,int(y0)),(W,int(y1)),(240,244,236),-1)
    S=once('cr',crowd); h,w=S.shape[:2]; p=PP(DS); yt=int(HZ+(HC-.2)*p); b=S.shape[0]-int(30*3.0); xx=np.mod(np.arange(W,dtype='f4')+c*p+5000,w)
    def fl(): r=np.random.default_rng(4); return [np.hstack([a,a[:,::-1]])[:,:w] for a in [cv2.resize(r.uniform(-1,1,(int(h/50),int(w/100))).astype('f4'),(w//2+1,h),interpolation=cv2.INTER_CUBIC) for _ in range(3)]]
    N=once('fl',fl); i=xx.astype(int)%w; ys=np.arange(b-yt,b); G=[q[np.clip(ys,0,h-1)][:,i] for q in N]; dy=(G[0]*np.sin(6.2*t)+G[1]*np.sin(8.3*t+1)+.7*G[2]*np.sin(4.7*t+2))*7*(ys[:,None]>b-1150)
    F[:yt]=cv2.remap(S,np.broadcast_to(xx,(yt,W)).astype('f4'),np.clip(ys[:,None]+dy,0,h-1).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    B=once('bd',boards); p=PP(DB); y=yb-B.shape[0]; F[yt:yb]=(70,74,78); i=np.mod((np.arange(W)+c*p+9000).astype(int),B.shape[1]); F[y:yb]=B[:,i]; F[yb:yb+7]=(60,96,30); return F
ST=roo.steps('R'); LL=roo.steps('L')
# at a sprint he pushes the ball well ahead and runs onto it: a touch every third step (soccer tests: at least three touches in 20 m)
TC=[ST[0],ST[0]+(ST[1]-ST[0])*1.5]; TC=[a for i,a in enumerate(sorted(ST+LL)) if i%3==0]; BX=[float(roo._i(roo.x,a))+.50 for a in TC]
def ball(t):
    i=int(np.clip(np.searchsorted(TC,t,side='right')-1,-1,len(TC)-2))
    if i<0: q=t/TC[0]; return mix(BX[0]-6.,BX[0],q)
    q=(t-TC[i])/(TC[i+1]-TC[i]); return mix(BX[i],BX[i+1],1-(1-q)**1.7)
def turf(F,t,l,d):
    """bits of grass thrown up at every push-off"""
    for q in 'RL':
        for s in l.steps(q):
            w=t-s-.10
            if 0<w<.42:
                g=np.random.default_rng(int(s*997)); X0=l.toe(q,s+.08)[0]+l.x[0]*0
                for _ in range(15):
                    vx,vy,r=g.uniform(-2.2,.8),g.uniform(1.2,3.9),g.uniform(4,9); x,y=scr(t,d)(X0+vx*w,max(0,vy*w-4.9*w*w)); 
                    if vy*w-4.9*w*w>0: a=g.uniform(0,6)+9*w; v=np.array([np.cos(a),np.sin(a)])*r*1.9; n_=np.array([-v[1],v[0]])*.42; cv2.fillConvexPoly(F,np.int32([(x,y)+v,(x,y)+n_,(x,y)-v,(x,y)-n_]),((60,104,28),(88,62,36),(104,150,48))[g.integers(0,3)],cv2.LINE_AA)
def scene(t):
    F=back(t); p=PP(DR); pb=PP(DR+.5); bro.draw(F,scr(t,DR+.5),t,pb); turf(F,t,bro,DR+.5); roo.draw(F,scr(t,DR),t,p); turf(F,t,roo,DR); X=ball(t); r=T_.RB; x,y=scr(t,DR-.05)(X,r); shadow(F,x,scr(t,DR)(X,0)[1]+3,r*p*3.2,.36); T_.putball(F,x,y,r*p,X/r*.5); return F
def film(i): t=i/FPS; F=scene(t); return F.tobytes()
if __name__=='__main__':
    cv2.setNumThreads(1); kiem([roo,bro],0,END); n=int(END*FPS)
    if sys.argv[1].endswith('.jpg'):
        with Pool(4) as p: S=[cv2.resize(np.frombuffer(b,'u1').reshape(H,W,3),(300,533),interpolation=cv2.INTER_AREA) for b in p.map(film,map(int,sys.argv[2:]),chunksize=1)]
        cv2.imwrite(sys.argv[1],np.hstack(S)[...,::-1]); sys.exit()
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',sys.argv[1]],stdin=-1)
    with Pool(4) as p:
        for b in p.imap(film,range(n),chunksize=6): q.stdin.write(b)
    q.stdin.close(); q.wait()
