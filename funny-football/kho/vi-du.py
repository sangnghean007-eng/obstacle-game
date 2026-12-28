"""A 9 s passage of play made only from the store: no new drawing, 0 credits.   python3 vi-du.py out.mp4 [frame numbers -> one sheet]
MU 5-1 Fulham, 20 Aug 2006: five men on the pitch, seven camera angles, living stands. Copy this file to start an episode.
Everybody stands at a point (X,Y) of the drawing (755 x 1343 units); the camera only looks, so men, ball and goal always move together."""
import sys,os; K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,K)
import numpy as np,cv2,subprocess; from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
from kho import Roi,San,hinh; from roi import draw,Sp,ss,shadow,man,low,leg
FPS=60; COV=.1; END=8.95; W,H=1080,1920; Z={}
CUT=dict(b=1.45,c=2.50,d=3.44,e=4.95,f=6.72,g=7.74); KR,KV,NET=1.86,3.24,3.60       # cuts; Rooney's boot, Ronaldo's boot, the net
def once(k,f):
    if k not in Z: Z[k]=f()
    return Z[k]
ez=lambda a,b,t:float(ss(a,b,t)); mix=lambda a,b,q:a+(b-a)*q
# ---------- the place: stands that never stop moving
CROWD=[((0,492),(353,492),(353,578),(0,585)),((0,614),(330,614),(330,706),(0,706)),((0,714),(245,714),(150,778),(0,778)),((372,575),(600,500),(755,455),(755,372),(600,430),(490,490)),((385,612),(755,528),(755,600),(628,596),(600,584)),((352,690),(600,690),(600,785),(352,785))]
class Cam:
    """z = screen pixels for one unit of the drawing, (cx,cy) = the point in the middle; net = (x, y, push) bulges the net there"""
    def __init__(s,t,z,cx,cy,net=None):
        s.z=z; s.cx=float(np.clip(cx,540/z,755-540/z)); s.cy=float(np.clip(cy,960/z,1343-960/z)); a=once('ot',lambda:San('old-trafford-ngay-goc')).a; u=a.shape[1]/755
        def fields():
            g=np.random.default_rng(4); m=np.zeros((1343,755),'u1'); [cv2.fillPoly(m,[np.int32(p)],255) for p in CROWD]; n=lambda:cv2.resize(g.uniform(-1,1,(110,62)).astype('f4'),(755,1343),interpolation=cv2.INTER_CUBIC)
            return cv2.GaussianBlur(m,(0,0),3).astype('f4')/255,[n() for _ in range(4)]
        m,n=once('fld',fields); dy=(n[0]*np.sin(6.2*t)+n[1]*np.sin(8.3*t+1)+.7*n[2]*np.sin(4.7*t+2))*m*2.3; dx=n[3]*np.sin(5.3*t)*m*1.6
        M=np.float32([[z,0,540-s.cx*z],[0,z,960-s.cy*z]]); dx,dy=[cv2.warpAffine(d.astype('f4'),M,(W,H)) for d in (dx,dy)]
        X=(np.arange(W,dtype='f4')-540)/z+s.cx; Y=(np.arange(H,dtype='f4')-960)/z+s.cy; X=np.broadcast_to(X,(H,W))+dx; Y=np.broadcast_to(Y[:,None],(H,W))+dy
        if net: d=np.exp(-(((X-net[0])/62)**2+((Y-net[1])/42)**2))*ss(6,34,Y-(650-.218*(X-335)))*ss(4,26,606-X); X=X-d*13*net[2]; Y=Y+d*20*net[2]
        s.F=cv2.remap(a,(X*u).astype('f4'),(Y*u).astype('f4'),cv2.INTER_AREA if z<u else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    def __call__(s,X,Y): return 540+(X-s.cx)*s.z,960+(Y-s.cy)*s.z
    def sc(s,Y): return .21*(Y-600)/630*s.z/1.43                                  # how big a man is who stands at height Y
RUN=dict(chay=520,)
def fig(C,who,move,c,X,Y,k=1.,sh=True):
    """one puppet: second c of a movement, feet at (X,Y) of the drawing"""
    r=once((who,move),lambda:Roi(who,move,scale=1.,ground=0,x=0)); c=float(np.clip(c,0,r.end)); _,hop,_,P=r.A(c); s=C.sc(Y)*k; x,y=C(X,Y)
    if move=='nga-ve': f=np.interp(c,[1.05,1.2,1.38,1.55,1.72,1.84,2.4],[-low(P),-1016,-951,-677,-251,-226,-226]); u=float(ss(1.02,1.16,c)); hop=(1-u)*hop+u*f
    if sh: shadow(C.F,x,y+4,s*(1050 if move!='nga-ve' or c<1.1 else 1700))
    man(C.F,x,y+hop*s,s,P,who); return x,y+hop*s,s,P
def boot(o): x,y,s,P=o; q=leg(P,'R')[4]; return x+q[0]*s,y+q[1]*s-60*s
run=lambda t,ph=0:1.04+(t+ph)%4.16                                              # whole strides of 'chay'
# ---------- small things: the ball of 2006-07, the keeper, words
def ball07():
    y,x=np.mgrid[-200:200,-200:200]; r=np.hypot(x,y); c=np.full((400,400,3),250,'u1')
    for a,b in [(0,0)]+[(np.cos(a)*140,np.sin(a)*140) for a in np.arange(5)*2*np.pi/5+.3]: cv2.circle(c,(int(200+a),int(200+b)),50,(28,70,170),16,cv2.LINE_AA)
    c[x+y>90]=(c[x+y>90]*.88).astype('u1'); c[r>172]=(12,12,16); return np.dstack([c,np.clip((197-r)*60,0,255).astype('u1')])
def ball(C,x,y,Y,a): draw(C.F,once('b7',lambda:Sp(ball07(),(-200,-200))),max(9,C.sc(Y)*165)/196,x,y,rot=a)
def pic(i,ax=.5,ay=1.): 
    def f(): a=hinh(i).copy(); return Sp(a,(-a.shape[1]*ax,-a.shape[0]*ay))
    return once(i,f)
def niemi(C,t,X,Y):                                                             # on his line, small steps, knees going
    s=C.sc(Y)*1.12; x,y=C(X+5*np.sin(3.1*t),Y); b=abs(np.sin(5.2*t)); shadow(C.F,x,y+3,900*s)
    draw(C.F,pic('wink-S37_0'),s,x,y-26*s*b,rot=.035*np.sin(5.2*t),pose=lambda A,B:(ss(-560,-250,-abs(A))*0+np.sign(A)*ss(230,520,abs(A))*16*np.sin(7*t),ss(230,520,abs(A))*34*np.sin(6.1*t)))
def fly(C,t,X,Y,rot):
    s=C.sc(915)*1.12; x,y=C(X,Y); draw(C.F,pic('wink-S37_4',.5,.5),s,x,y,rot=rot)
def pair(C,i,z,x,y,rot,wob,t):                                                  # the two of them, cut at the waist by the frame
    a=pic(i); h=1868; draw(C.F,a,z,x,y,rot=rot,pose=lambda X,Y:((1-ss(-h,-.15*h,Y))*wob*np.sin(8*t),(1-ss(-h,-.3*h,Y))*wob*.6*np.sin(11*t)))
WORDS=[(.0,1.40,'ROONEY, DOWN THE LEFT',92,(255,255,255)),(1.50,2.42,'HE CROSSES IT!',128,(255,255,255)),(2.52,3.40,"WHO'S GOT RONALDO?",112,(255,222,40)),(3.62,4.88,'GOAL!',300,(255,222,40)),(5.05,6.66,'50 DAYS AFTER THE WINK',94,(255,255,255)),(6.78,8.95,'STILL ENEMIES?',140,(255,222,40))]
def word(F,t,s,size,col,y=330,a=0):
    def mk(): f=ImageFont.truetype(K+'/ma/bangers.ttf',size); w=int(f.getlength(s))+60; I=Image.new('RGBA',(w,int(size*1.35)+40),(0,0,0,0)); ImageDraw.Draw(I).text((30,16),s,font=f,fill=col+(255,),stroke_width=max(6,size//13),stroke_fill=(16,16,22,255)); I=np.array(I); return Sp(I,(-I.shape[1]/2,-I.shape[0]/2))
    p=min(1,(t-a)/.14); z=1+.35*(1-p)**2-.0; draw(F,once('w'+s,mk),z,540,y,rot=-.035)
# ---------- the seven angles
def flight(q): return mix(268,452,q),mix(905,1060,q)-190*np.sin(np.pi*q)*(1-.35*q) # the cross, in units of the drawing
def A(t):                                                                       # wide: everybody at once
    p=t/CUT['b']; C=Cam(t,mix(1.72,1.86,p),mix(315,395,p),815); niemi(C,t,545,922); R=95+88*p
    fig(C,'pearce-fulham-19','chay',run(t,.31),R-62+10*p,944); x,y,s,_=fig(C,'rooney-mu-8','chay',run(t),R,956); v=(t*1.95)%1; bx,by=C(R+50+20*np.sin(np.pi*v),956); shadow(C.F,bx,by+2,s*380); ball(C,bx,by-150*s,956,8*t)
    fig(C,'brown-fulham','chay',run(t,.18),mix(415,520,p),1128); fig(C,'ronaldo-mu-7','chay',run(t,.40),mix(255,385,p),1196); return C.F
def B(t):                                                                       # Rooney's boot, Pearce throws himself at it
    a=CUT['b']; p=(t-a)/(CUT['c']-a); C=Cam(t,mix(2.75,3.0,p),mix(212,262,p),842); niemi(C,t,430,900); X=mix(178,238,ez(a,KR+.25,t)); c=1.2+(t-KR); g=1.02+(t-KR+.10)*1.05
    fig(C,'pearce-fulham-19','nga-ve',g,X-124+48*ez(KR-.2,KR+.42,t),906); o=fig(C,'rooney-mu-8','sut-vo-le',c,X,956); u=t-KR
    if u<0: b0=boot(once('kick',lambda:0) or o); r=once(('rooney-mu-8','sut-vo-le'),lambda:0); P=r.pose if 0 else r.A(1.2)[3]; q=leg(P,'R')[4]; s=o[2]; hx=C(238-(238-178)*(1-ez(a,KR+.25,KR)),956); x=hx[0]+q[0]*s+70*s; y=hx[1]-150*s; x-=60*(-u)
    else: q=u/(KV-KR); X0,Y0=flight(q); f0=flight(0); P=once(('rooney-mu-8','sut-vo-le'),lambda:0).A(1.2)[3]; hx=C(238-(238-178)*(1-ez(a,KR+.25,KR)),956); s=o[2]; w=ez(0,.25,u); fx,fy=C(X0,Y0); x=mix(hx[0]+leg(P,'R')[4][0]*s+70*s,fx+260*u*1.6,min(1,u*3)); y=mix(hx[1]-150*s,fy-420*min(1,u*2),min(1,u*3))
    shadow(C.F,x,C(0,956)[1],o[2]*380,.3); ball(C,x,y,956,(6 if u<0 else 17)*t); return C.F
def Cc(t):                                                                      # the far post: everybody looks up, he arrives
    a=CUT['c']; p=(t-a)/(CUT['d']-a); C=Cam(t,mix(2.0,2.2,p),mix(395,430,p),mix(860,850,p)); niemi(C,t,mix(520,548,p),920)
    fig(C,'pearce-fulham-19','chay',run(t*.8,.1),mix(150,205,p),944); fig(C,'rooney-mu-8','chay',run(t*.8,.4),mix(228,290,p),936); fig(C,'brown-fulham','chay',run(t,.22),mix(300,372,p),1100)
    c=1.2+(t-KV); X=lambda t:mix(365,470,ez(a-.5,KV+.35,t)); o=fig(C,'ronaldo-mu-7','sut-vo-le',c,X(t),1180); P=once(('ronaldo-mu-7','sut-vo-le'),lambda:0).A(1.2); s=o[2]; h=C(X(KV),1180); q=leg(P[3],'R')[4]; hit=(h[0]+q[0]*s+50*s,h[1]+(P[1]+q[1]-90)*s); u=t-KV
    if u<0: q=1+u/(KV-CUT['c']+.05); b=(mix(-60,hit[0],q),mix(330,hit[1],q**2.4)-120*np.sin(np.pi*q)); Y=mix(960,1180,q)
    else: q=min(1,u/(NET-KV)); g=C(525,668); b=(mix(hit[0],g[0],q),mix(hit[1],g[1],q)); Y=mix(1180,930,q)
    ball(C,*b,Y,15*t); return C.F
def Dd(t):                                                                      # roof of the net, then the camera backs off and finds them
    a=CUT['d']; p=ez(a+.35,CUT['e'],t); w=t-NET; k=np.exp(-3*w)*np.cos(13*w) if w>0 else 0; C=Cam(t,mix(3.3,2.02,p),mix(478,455,p),mix(735,850,p),(525,655,-k))
    q=min(1,(t-a+.10)/.62); X=mix(438,540,q); Yk=828-250*q*(1-q)*1.1; Yk=mix(800,858,q*q)-70*np.sin(np.pi*q); v=max(0,t-a+.10-.62); fly(C,t,X+10*(1-np.exp(-4*v)),Yk+3*np.sin(9*v)*np.exp(-3*v),mix(-.30,.16,q)+.03*np.sin(7*v)*np.exp(-1.2*v))
    if w<0: q=1+w/(NET-a+.12); x,y=mix(395,525,q),mix(1010,664,q)
    else: x=525+10*(1-np.exp(-6*w)); y=664-5*np.sin(min(w,.24)*13)+560*max(0,w-.20)**2; f=905; y=y if y<f else f-22*abs(np.sin(5*(w-.86)))*np.exp(-2.5*(w-.86))
    bx,by=C(x,y); ball(C,bx,by,mix(1010,925,1 if w>0 else q),15*min(t,NET)+4*max(0,w))
    m=max(0,t-a-.35); e=(1-ez(a,a+.75,t)); fig(C,'brown-fulham','sut-hong-om-dau',1.0+m-.35*e,mix(610,628,p)+130*e,1105); fig(C,'pearce-fulham-19','di-bo',m+.4,mix(190,238,p),958); fig(C,'rooney-mu-8','chay',run(t,.1),mix(130,290,p)-60*e,1050); fig(C,'ronaldo-mu-7','an-mung',.05+m*.95,mix(330,420,p)-290*e,1178)
    return C.F
def back(C,t,u):                                                                # Fulham behind them: hands on heads, the keeper up on an elbow
    s=C.sc(915)*1.12; x,y=C(478,908); shadow(C.F,x,y,1300*s); draw(C.F,pic('wink-S37_1'),s*1.05,x,y,rot=.03*np.sin(3*t),pose=lambda A,B:(0*A,(1-ss(-732,-300,B))*16*np.sin(4.1*t)))
    fig(C,'brown-fulham','sut-hong-om-dau',1.45+.5*(.5-.5*np.cos(2.1*u)),596-4*np.sin(2*u),975); fig(C,'pearce-fulham-19','di-bo',u+.3,mix(200,262,u/4),965)
def E(t):                                                                       # they run into each other's arms
    a=CUT['e']; u=t-a; p=u/(CUT['f']-a); C=Cam(t,mix(2.35,2.5,p),mix(400,410,p),mix(775,765,p)); back(C,t,u); pair(C,'wink-A41_0',mix(.50,.60,p),540,2010-40*abs(np.sin(u*np.pi/.34)),.022*np.sin(u*np.pi/.34),20,t); return C.F
def G(t):
    a=CUT['f']; u=t-a; p=u/(CUT['g']-a); C=Cam(t,mix(2.7,2.9,p),mix(480,500,p),765); fig(C,'pearce-fulham-19','di-bo',u*.9+2,mix(385,412,p),975); fig(C,'brown-fulham','sut-hong-om-dau',1.5+.5*(.5-.5*np.cos(2.4*u)),622,990); q=np.sin(9*t); pair(C,'wink-A41_1',mix(.70,.75,p),520+8*q,1990+14*np.sin(11*t),.016*q,16,t); return C.F
def I(t):                                                                       # both fists up
    a=CUT['g']; u=t-a; p=u/(END-a); C=Cam(t,mix(1.75,1.9,p),mix(375,395,p),mix(790,780,p)); back(C,t,u+1.8); pair(C,'wink-A41_3',mix(.55,.59,p),540,2010-46*abs(np.sin(u*np.pi/.36)),.02*np.sin(u*np.pi/.36),20,t); return C.F
def scene(t): return (A if t<CUT['b'] else B if t<CUT['c'] else Cc if t<CUT['d'] else Dd if t<CUT['e'] else E if t<CUT['f'] else G if t<CUT['g'] else I)(t)
def film(i):
    t=i/FPS-COV
    if t<-1e-6: F=scene(CUT['g']+.18); word(F,9,'STILL',230,(255,255,255),y=330); word(F,9,'ENEMIES?',250,(255,222,40),y=590); return F.tobytes()     # the cover
    t=max(0,t); F=scene(t)
    for a,b,s,z,c in WORDS:
        if a<=t<b: word(F,t,s,z,c,a=a)
    return F.tobytes()
if __name__=='__main__':
    cv2.setNumThreads(1); n=int((END+COV)*FPS)
    if len(sys.argv)>2:                                                          # a few frames on one sheet, to look at
        with Pool(4) as p: S=[cv2.resize(np.frombuffer(b,'u1').reshape(H,W,3),(300,533),interpolation=cv2.INTER_AREA) for b in p.map(film,map(int,sys.argv[2:]),chunksize=1)]
        k=min(8,len(S)); S+=[S[0]*0]*(-len(S)%k); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(S[i:i+k]) for i in range(0,len(S),k)])[...,::-1]); sys.exit()
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-',*(['-i',K+'/tieng/vi-du.wav'] if os.path.exists(K+'/tieng/vi-du.wav') else []),'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',sys.argv[1]],stdin=-1)
    with Pool(4) as p:
        for b in p.imap(film,range(n),chunksize=6): q.stdin.write(b)
    q.stdin.close(); q.wait()
