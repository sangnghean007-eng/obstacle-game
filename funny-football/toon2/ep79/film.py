"""Ep79: the keeper who grew. python3 film.py sheet t t ... | run out.mp4 [a b]"""
import sys; sys.path.insert(0,'/tmp/ep79')
from canh import *; import canh; from roi import Roi; import json,os,subprocess
from ron import Ron,tay; import bou; from thu_mon79 import chuoi,tay as tk; import film_real as real, doan
from multiprocessing import Pool
FPS=60; S_=np.sin; pi=np.pi
def ez(a,b,t): return float(ss(a,b,t))
# ---- times: start of every shot; filled from the voice (times.json), else these guesses
T=dict(a=0,small=1.7,r1=3.2,puff=4.75,b1=5.5,b2=6.2,b3=6.75,miss=7.9,drop=8.8,cupw=9.9,eye=11.2,kick=12.0,they=14.4,post=15.1,win=16.3,kneel=17.1,norm=19.2,turn=21.9,end=23.8)
if os.path.exists('/tmp/ep79/times.json'): T.update(json.load(open('/tmp/ep79/times.json')))
CAP=json.load(open('/tmp/ep79/caps.json')) if os.path.exists('/tmp/ep79/caps.json') else []
RIG=lambda:once('rig',bou.rig); RON=lambda:once('ron',Ron); MATE=lambda:once('mate',lambda:Ron(False))
def keeper(F,C,x,d,tall,p,w='go'):
    X,Y,q=C(x,d,0); s=tall*q/1150; shadow(F,X+p.get('px',0)*s,Y+3,900*s,.34)
    if p.get('w',0)<.1:                                                         # dark contact shadow under each sole
        for e,n in((-1,'lx'),(1,'rx')):
            x0=int(X+(e*410+p.get(n,0))*s); a,b=max(8,int(215*s)),max(3,int(34*s)); y0=int(Y-6*s); sl=F[max(0,y0-b):y0+b+1,max(0,x0-a):x0+a+1]
            if sl.size: yy,xx=np.mgrid[max(0,y0-b):max(0,y0-b)+sl.shape[0],max(0,x0-a):max(0,x0-a)+sl.shape[1]]; k=np.clip(1.6*(1-np.hypot((xx-x0)/a,(yy-y0)/b)),0,1)[...,None]*.78; sl[:]=(sl*(1-k)).astype('u1')
    RIG()[w].draw(F,X,Y,s,p)
def idle(t,a=1.,f=5.,v=0.):
    """on his toes, from foot to foot; arms, head and body never still"""
    q=S_(f*t); return dict(px=26*q*a,py=16+14*S_(2*f*t)*a,b=2.4*q*a,t=2*S_(f*t+.6)*a,h=-3*q*a+2*S_(1.7*t),v=v,UL=9*S_(f*t+.4)*a,UR=9*S_(f*t+1.1)*a,FL=18*S_(f*t+1)*a+8,FR=18*S_(f*t+.2)*a-8,HL=10*S_(1.6*f*t),HR=10*S_(1.6*f*t+1),ly=-20*max(0,q)*a,ry=-20*max(0,-q)*a)
def add(p,**k): p=dict(p); [p.__setitem__(n,p.get(n,0)+v) for n,v in k.items()]; return p
def pump(t,K):
    """size over time: K=[(second,size)], each step swells past the mark and settles"""
    s=K[0][1]
    for (a,b) in K[1:]: u=t-a; s+= (b-s)*(1-np.exp(-13*u)*np.cos(17*u)) if u>0 else 0
    return s
def man(F,C,who,mv,t,x,d,clock=0.,sc=1.):
    X,Y,p=C(x,d,0); r=once((who,mv,round(X),round(Y),round(p,1)),lambda:Roi(who,mv,scale=sc*p*1.80/3428,ground=float(Y),x=float(X))); return r(F,t+clock)
def zoom(F,z,cx=540,cy=960,dx=0,dy=0): return F if abs(z-1)<1e-3 and not dx and not dy else cv2.warpAffine(F,np.float32([[z,0,cx-z*cx+dx],[0,z,cy-z*cy+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
_g=None
def glow(F,x,y,r,k,col=(255,226,150)):
    X,Y=np.meshgrid(np.arange(0,W,8),np.arange(0,H,8)); g=np.clip(1-np.hypot(X-x,(Y-y)*.8)/r,0,1)**1.5*k; g=cv2.resize(g.astype('f4'),(W,H))[...,None]; F[:]=(F+(np.array(col,'f4')-F)*g).astype('u1')
class Lift:
    def __init__(s,C,up,tilt=0.,dx=0.): s.C,s.up,s.a,s.dx=C,up,tilt,dx; s.f=C.f
    def __call__(s,x,d,h=0.): c,k=np.cos(s.a),np.sin(s.a); return s.C(s.dx+np.asarray(x)*c-np.asarray(h)*k,d,np.asarray(h)*c+np.asarray(x)*k+s.up)
def sao(F,x,y,r,t,n=8,col=(255,236,120)):
    for i in range(n): a=2*pi*i/n+.3; r0,r1=r*(.5+.5*t),r*(.8+1.1*t); cv2.line(F,(int(x+r0*np.cos(a)),int(y+r0*np.sin(a))),(int(x+r1*np.cos(a)),int(y+r1*np.sin(a))),col,max(1,int(11*(1-t))),cv2.LINE_AA)
# ---- score board
def board(F,t,NA,HI,y=400,pop=None,k=1.):
    """rows of kicks: x missed, o scored. pop=(row,second) the last mark of that row lands then"""
    def base():
        I=Image.new('RGBA',(900,250),(0,0,0,0)); d=ImageDraw.Draw(I); f=ImageFont.truetype('/tmp/kho/ma/bangers.ttf',72)
        for j,(n,c,tc) in enumerate((("RONALDO'S TEAM",(250,214,30),(24,40,110)),('AL-HILAL',(26,92,214),WH))): d.rounded_rectangle((6,6+j*122,894,116+j*122),22,fill=(14,16,26),outline=(250,250,250),width=6); d.rounded_rectangle((12,12+j*122,330,110+j*122),18,fill=c); d.text((171,60+j*122),n,font=f if j else ImageFont.truetype('/tmp/kho/ma/bangers.ttf',50),fill=tc,anchor='mm')
        return Sp(np.array(I),(-450,-125))
    draw(F,once('board',base),k,540,y)
    for j,row in enumerate((NA,HI)):
        for i,m in enumerate(row):
            s=1.
            if pop and pop[0]==j and i==len(row)-1:
                u=t-pop[1]
                if u<0: continue
                s=1+1.6*np.exp(-14*u)
            x,yy=540+k*(-450+378+i*74),y+k*(-125+61+j*122); r=int(31*k*s); c=(64,200,84) if m=='o' else (226,44,44); cv2.circle(F,(int(x),int(yy)),r,(250,250,250),-1,cv2.LINE_AA); cv2.circle(F,(int(x),int(yy)),int(r*.86),c,-1,cv2.LINE_AA)
            q=r*.42
            if m=='x': [cv2.line(F,(int(x-q),int(yy-q*e)),(int(x+q),int(yy+q*e)),(255,255,255),max(2,int(9*k*s)),cv2.LINE_AA) for e in(1,-1)]
            else: cv2.polylines(F,[np.int32([(x-q*1.1,yy),(x-q*.2,yy+q*.8),(x+q*1.2,yy-q*.8)])],False,(255,255,255),max(2,int(9*k*s)),cv2.LINE_AA)
def cup():
    I=Image.new('RGBA',(520,640),(0,0,0,0)); d=ImageDraw.Draw(I); o=(24,18,12); g=(246,196,54); l=(255,236,150); e=(196,138,30)
    for x0,x1,s,a in((30,200,90,270),(320,490,270,90)): d.arc((x0,90,x1,330),s,a,fill=o,width=52); d.arc((x0+10,100,x1-10,320),s,a,fill=g,width=30)
    P=[(110,60),(410,60),(396,250),(330,370),(290,410),(290,470),(230,470),(230,410),(190,370),(124,250)]; d.polygon(P,fill=g,outline=o,width=12); d.polygon([(140,75),(190,75),(205,350),(160,260)],fill=l); d.polygon([(350,75),(396,75),(380,250),(320,350)],fill=e); d.ellipse((104,36,416,86),fill=e,outline=o,width=10); d.rounded_rectangle((160,466,360,520),14,fill=g,outline=o,width=12); d.rounded_rectangle((120,516,400,600),14,fill=(34,120,70),outline=o,width=12); return Sp(np.array(I),(-260,-320))
# ---- cameras
CA=lambda t:Cam(t,f=5324,dc=44,hc=5.5,xc=.8,gy=1440,ks=1.10)                        # the view of the first frame
def CG(t,xc=0,hc=1.7,gy=1430,dc=12.5,f=1650,ks=1.): return Cam(t,f=f,dc=dc,xc=xc,hc=hc,gy=gy,ks=ks)
BIG=8.1; KX=.65
def ronbust(F,t,k,face=1,x=868,y=1840,z=.42,up=1.,pk=0.):
    """Ronaldo at the bottom, hands on his head"""
    q=S_(4.1*t); RON()(F,z,x+5*S_(2.3*t),y+(1-k)*800+7*S_(5*t),(dict(L=tay('L',-90-20*q-130*pk,-520+70*pk),R=tay('R',90+20*q+110*pk,-520+70*pk)) if face=='N' else dict(L=tay('L',-140,-730+10*q),R=tay('R',100,-730-10*q)) if face==1 else dict(L=tay('L',-70,-300+20*q),R=tay('R',70,-300+20*q))),face,rot=.02*S_(2.1*t),tilt=.03*q,mid=face==1)
def ben(F,C,t,mood='tay',ev=None,x=4.55,boy=-4.5,d=1.2,seed=0,db=-.6,hai=False):
    """beside the goal: the referee, and the ball boy behind the line; they watch and react"""
    for k,x_,d_,j in (('ref',x,d,2),('boy',boy,db,5))+((('boy',boy+.85,db+1.3,8),) if hai else ()):
        if x_ is None: continue
        X,Y,p=C(x_,d_,0)
        if -.6*p<X<W+.6*p: shadow(F,X,Y,.55*p,.3); n=doan.ng(k,mood,None if ev is None else ev+.11*(j%3),sec=6.,seed=j); doan.ve(F,C,n,(t+2.6)%n.end if ev is None else min(n.end,max(0,t)),x_,d_,.10*abs(S_(9*t+j)) if ev is not None and t>ev and k=='boy' else 0.)
def canh_ben(F,t,mood,x=(215,880),y=1500,z=.84,ev=None):
    """two team-mates at Ronaldo's sides, half behind him. mood: 'cho' they wait, 'mung' they jump, 'guc' they sink"""
    M=MATE(); q=S_(3.1*t)
    for i,(w,X) in enumerate(zip('YT',x)):
        sg=-1 if i==0 else 1; u=1. if ev is None else ez(ev+.05*i,ev+.22+.05*i,t); md=mood if u>0 else 'cho'
        P=dict(cho=((sg*190+8*q,-330+10*S_(4*t+i)) if i==0 else (-60+8*q,-620+10*S_(3*t))),mung=(sg*430+20*S_(9*t+i),-980),guc=((-70+6*q,-700+8*S_(7*t)) if i==0 else (110,-715+8*S_(6*t))))
        a=P['cho']; b=P[md]; hx,hy=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u); arm='L' if i==0 else 'R'; oth='R' if i==0 else 'L'; hx=hx if i==0 or md!='cho' else -hx
        ar={arm:tay(arm,hx,hy),oth:(14+3*S_(2*t),18)}
        jump=(62*abs(S_(8.2*t+i))*u if md=='mung' else -120*u if md=='guc' else 0)+9*S_(2.6*t+1.3*i)
        M(F,z,X+7*S_(1.9*t+i),y-jump+(i*26),ar,w+('V' if md=='mung' else ''),rot=sg*-.03+.03*S_(2.3*t+2*i),tilt=sg*-.06+.08*S_(2.7*t+1.7*i),front='LR')
def opening(t,who='alhassan-nassr-19',size=BIG,k=1.,face=1):
    C=CA(t); F=nen(C,.45); glow(F,540,780,900,.55); khung(F,C,0); ben(F,C,t,boy=-3.4); p=idle(t,1.1,4.2); p=add(p,UL=-14,UR=14,t=0,h=0); keeper(F,C,KX,1.3,size,p,'nhin'); khung(F,C,1) if False else None
    bong(F,C,0,11,RB*1.15); man(F,C,who,'dung-cho',(1.3*t)%5,-.75,11.2,.1); ronbust(F,t,k,face); return F
def a_(t):
    F=opening(max(0,t-.1)); z=1.03-.03*ez(0,1.5,t); return F
def bong_(F,C,k,x,d,h,rot=0.):
    X,Y,q=C(x,d,h); X0,Y0,_=C(x,d,0); shadow(F,X0,Y0,RB*q*1.3*k,.3); draw(F,once('b',lambda:Sp(qua(),(-200,-200))),RB*q*k/196,X,Y,rot=rot)
def r1(t):                                                                   # Ronaldo's own penalty
    C=CG(t,xc=.25-1.5*(1-ez(-.1,.55,t)),hc=1.9,dc=17.4,gy=1240); hit=.62; g=hit+.40; u=np.clip((t-hit)/.40,0,1); w=t-g; F=nen(C,1.*(w>0)); am=.75*np.exp(-3.2*w)*np.cos(11*w) if w>0 else 0; khung(F,C,0,(-2.5,1.5),am); ben(F,C,t,'tay+gio',g,x=4.7,boy=-4.6)
    K=[(0,idle(0)),(hit-.05,add(idle(.5),py=30)),(hit+.12,dict(px=150,py=30,b=30,t=12,h=0,v=.4,w=0,UL=60,FL=50,UR=-52,FR=-22,rx=96,lx=56)),(hit+.25,dict(px=300,py=-120,b=56,t=12,h=-14,v=1,w=.8,UL=112,FL=30,UR=-74,FR=-10,TL=-12,SL=16,TR=18,SR=22)),(hit+.55,dict(px=560,py=190,b=90,h=-34,v=1,w=1,UL=110,FL=24,UR=-92,FR=-6,TL=2,SL=16,TR=22,SR=22)),(hit+.95,dict(px=575,py=225,b=86,t=-20,h=-60,v=-1,w=1,UL=60,FL=40,UR=-60,FR=-40,TL=10,SL=24,TR=30,SR=36))]
    p=idle(t) if t<hit-.05 else chuoi(K,t); keeper(F,C,0,.3,1.75,p)
    b=lambda:bong_(F,C,1+.7*ez(g-.1,g,t),*( (0,11,RB) if t<hit else (-2.5*u,11-12.3*u,RB+1.4*u+.45*S_(pi*u)) if w<0 else (-2.5+.1*w,-1.25+.4*w,max(RB*1.5,1.5-5*w*w))),rot=-14*max(0,t-hit))
    if t>hit+.33: b(); khung(F,C,1)
    else: khung(F,C,1)
    if hit<t<=hit+.33: b()
    if t<=hit: b()
    real.kick(F,C,'7',t,hit); k=ez(g-.12,g+.22,t); return zoom(F,1.0+.16*ez(.1,g,t)*(1-k)+.62*k,mix(500,210,k),1190,110*k)
def kneel(t,mode=0):
    """he kneels, both hands over his face, and sobs; one team-mate kneels with a hand on his back, the other holds his own head"""
    C=Cam(t,f=1650,dc=22,hc=2.6,gy=820,xc=1.5,ks=1.05); F=nen(C,.12); F=cv2.resize(cv2.GaussianBlur(cv2.resize(F,(270,480),interpolation=cv2.INTER_AREA),(0,0),1.6),(W,H)); F=(F*.72).astype('u1'); M=MATE(); e=lambda x,k:dict(L=tay('L',-x,k),R=tay('R',x,k))
    z=.56; T_=1760; so=max(0,S_(9.6*t))**1.2; tr=S_(38*t)*so; cui=ez(.35,.9,t); dat=ez(.45,.72,t); mo=0<(t*1.0-1.35)<.12 or 0<t-2.1<.12; lo=ez(1.44,1.75,t)*(1-ez(2.2,2.5,t)); K=lambda x,g,z,r,n:(x+n*z*np.sin(r),g-n*z*np.cos(r)); rot=.018*S_(2.1*t)+.010*S_(14.8*t)*so; NQ=2930-1080-1360*(1-.60); x,y=K(500,T_,z,rot,NQ); y-=26*so-5*tr; x+=3*tr      # everybody turns about his own knees or boots, which stay on the grass
    zy,gy_,ry=.40,T_-120,.20+.025*S_(1.6*t); xy,yy=K(48,gy_,zy,ry,3575-1080-1360*.22); zt,gt,rt=.47,T_-50,-.12+.03*S_(1.9*t); rt-=.065*ez(.45,1.05,t); xt,yt=K(985-4*ez(.45,1.05,t),gt,zt,rt,1850)
    for X,Y,w in ((70,gy_,330),(985,gt,420),(500,T_,520)): shadow(F,X,Y-4,w,.36)
    M(F,zy,xy,yy,dict(L=(10+3*S_(2*t),12)),'YK' if mo or .42<t<.56 else 'Y',rot=ry+.03*S_(3.1*t),tilt=.06-.26*cui+.05*S_(3.1*t+.5),front='',quy_='khom'); M(F,zt,xt,yt,dict(R=(12+2*S_(2*t),8)),'TK' if t>.62 else 'T',rot=rt+.03*S_(2.7*t+1),tilt=-.02-.26*ez(.5,1.05,t)+.05*S_(5.2*t),front='R',quy_='goi')
    hh,M.hh=M.hh,once('trong',lambda:Sp(np.zeros((4,4,4),'u1'),(0,0)))
    for n,X,Y,Z_,R_,hx,hy in (('R',xy,yy,zy,ry,x+40,y+40),): c,g=np.cos(R_),np.sin(R_); tx,ty=(hx-X)/Z_,(hy+6*S_(6.3*t+X)-Y)/Z_; M._arms(F,Z_,X,Y,{n:tay(n,c*tx+g*ty,-g*tx+c*ty)},R_,[n])                  # an arm round his back from each side: it goes behind him
    M.hh=hh
    b=5*S_(14.8*t)*so; hd=330-250*lo+26*so; ar=dict(L=tay('L',-88+b,-500+hd+210*lo,1),R=tay('R',88-b,-500+hd+230*lo,1)); RON()(F,z,x,y,ar,'K' if lo>.2 else 'J',rot=rot,tilt=-.05*lo+.06*so+.05*dat,quy_='cui',ha=hd)
    return zoom(F,1.74+.09*ez(0,2.6,t),500,570)
def the(F,s_,X,Y,t,w=330,col=(250,214,30),tc=(24,40,110)):
    """name tag with a small arrow"""
    def mk(): I=Image.new('RGBA',(w,120)); d=ImageDraw.Draw(I); d.rounded_rectangle((5,5,w-5,80),18,fill=col,outline=(14,16,26),width=6); d.polygon([(w/2-25,78),(w/2+25,78),(w/2,112)],fill=col,outline=(14,16,26)); d.text((w/2,43),s_,font=ImageFont.truetype('/tmp/kho/ma/bangers.ttf',62),fill=tc,anchor='mm'); return Sp(np.array(I),(-w/2,-112))
    draw(F,once(('the',s_),mk),min(1,max(.01,t/.12)),X,Y+5*S_(6*t))
def small(t):                                                                # a moment earlier: an ordinary keeper leans on his post and yawns
    if t<.32: return rew(t)
    u=t-.32; C=Cam(t,f=1650,dc=5.9-.35*ez(0,1.4,u),xc=-2.95,hc=1.4,gy=1600); F=nen(C,.1); glow(F,540,1250,760,.3); khung(F,C,0); khung(F,C,1)
    y=ez(.12,.40,u)*(1-ez(1.0,1.25,u)); q=S_(2.6*u); st=tk('R',mix(230,34,y)+5*q,mix(330,-58,y)+9*S_(16*u)*y,1 if y>.5 else 0); sc=1.75*C(0,.35)[2]/1150; gx=(C(-3.70,.05)[0]-C(-3.02,.35)[0])/sc
    p=dict(px=6*q,py=-72+8*S_(3.1*u),b=-5+1.2*q,t=1.5*q-3*y,h=-15*y+4*q,v=0,lx=230,rx=-120,ly=0,che=1. if y>.35 else 0.,**tk('L',gx+36-6*q,-20),**st,HL=14); keeper(F,C,-3.02,.35,1.75,p,'ngap' if .2<u<1.05 else 'go')
    X,Y,_=C(-3.02,.35,1.75*1.0); the(F,'BOUNOU',X+40,Y-40,u-.1,300,(26,92,214),WH); draw(F,once('bien',bien),.82*min(1,max(.01,u/.12)),540,590+5*S_(3*t)); return F
def bien():
    """sign of the night: which game this is"""
    I=Image.new('RGBA',(760,260)); d=ImageDraw.Draw(I); f=lambda n:ImageFont.truetype('/tmp/kho/ma/bangers.ttf',n)
    d.rounded_rectangle((6,6,754,254),26,fill=(14,16,26),outline=(250,250,250),width=7); d.rounded_rectangle((20,20,740,124),18,fill=(250,214,30)); d.text((380,72),'CUP FINAL',font=f(96),fill=(24,40,110),anchor='mm'); d.text((380,186),'PENALTIES',font=f(112),fill=WH,anchor='mm'); return Sp(np.array(I),(-380,-130))
def lon(T0):
    """one unbroken shot: Ronaldo's goal makes him angry, the next one makes him grow into the bar, and the whole goal stays on his head while two more go in. T0 = second of the film"""
    t0,t1,t2,t3=T['puff'],T['b1'],T['b2'],T['b3']; h1,h2,h3=t1+.20,t2+.10,t3+.10; t=T0; o=.45*ez(h1-.02,h1+.20,t)+.25*ez(h2-.02,h2+.20,t)+.30*ez(h3-.04,h3+.26,t); C=Cam(t,f=1650,dc=mix(6.7,14.4,o),xc=0,hc=1.35,gy=1600+50*o); F=nen(C,.8); glow(F,540,1000,800,.35); hb=h1+.05
    sz=pump(t,[(0,1.75),(t0+.24,2.05),(t0+.42,2.4),(h1,3.6),(h2,5.2),(h3,7.6)]); X0,Y0,q0=C(0,.35,0)
    B3=((h1,-1.75,1.5),(h2,1.9,.9),(h3,-1.2,.5))
    def ball(tt,x,h): u=np.clip((t-tt+.24)/.24,0,1); w=t-tt; return u,((x*u,5.2-6.*u,.35+(h-.35)*u+.35*S_(pi*u)) if w<0 else (x*(1+.06*w),-.9+.3*w,max(RB,h-5*w*w)))
    hit,amp=None,0
    if h1<=t<hb: hit=(-1.75,1.5); amp=.6
    red=ez(t0+.16,t0+.26,t)*(1-ez(t1-.02,t1+.06,t)); bonk=np.exp(-9*max(0,t-hb))*S_(42*(t-hb)) if t>hb else 0
    L0=dict(px=0,py=16,b=0,t=0,h=0,hx=0,hy=0,v=0,lx=0,rx=0,UL=0,FL=0,UR=0,FR=0)
    anh=dict(L0,py=-20,**tk('L',-330,330),**tk('R',330,330)); om=dict(L0,py=26,b=3,h=7,**tk('L',-172,-238),**tk('R',172,-238)); hoi=dict(L0,py=-40,b=-4,h=-10,v=-.9,lx=60,rx=-60,**tk('L',-470,120),**tk('R',330,-60)); tim=dict(L0,py=-60,b=5,h=8,v=.9,lx=80,rx=-80,**tk('L',-330,-60),**tk('R',470,160)); giu=dict(L0,py=-75,lx=110,rx=-110,**tk('L',-420,-60),**tk('R',420,-60))
    p=chuoi([(t0,dict(L0,v=-.8,h=-4)),(t0+.16,dict(L0,v=-.8,h=-4)),(t0+.34,anh),(h1-.04,dict(anh,py=20)),(h1+.09,dict(om,py=-60)),(h1+.20,om),(h2-.02,dict(om,b=-2,h=-3)),(h2+.13,hoi),(h3-.01,dict(hoi,b=-2,h=-4)),(h3+.16,tim),(h3+.36,dict(giu,b=6,h=7,px=20)),(h3+.54,dict(giu,b=-9,h=-10,px=-28,py=-110)),(h3+.74,dict(giu,b=9,h=10,px=28,py=-50)),(h3+.94,dict(giu,b=-9,h=-9,px=-28,py=-115)),(h3+1.14,dict(giu,b=9,h=10,px=28,py=-55)),(h3+1.34,dict(giu,b=-10,h=-11,px=-30,py=-120)),(h3+1.54,dict(giu,b=9,h=9,px=26,py=-40)),(h3+1.72,dict(giu,b=-6,h=-6,px=-14,py=-90))],t)
    q=S_(9*t); p=add(p,px=8*q,UL=2.2*S_(8*t)+5*S_(40*t)*red,UR=2.2*S_(8*t+1)-5*S_(40*t)*red,h=1.6*S_(5*t)+12*bonk,b=1.0*S_(4.4*t)); w=('do' if red>.5 else 'go') if t<hb else 'dau' if t<h2+.04 else 'go' if t<h3+.05 else 'het' if t<h3+.60 else 'dau' if t<h3+1.0 else 'het'
    keeper(np.zeros((H,W,3),'u1'),C,0,.35,sz,p,w); dx,dy=RIG()[w].dinh; top=(Y0-dy)/q0-.062*sz; tren=t>hb; nay=.55*np.exp(-6*(t-hb))*abs(S_(13*(t-hb))) if tren else 0; w3=sum(np.exp(-4*(t-a))*S_(15*(t-a)) for a in (h2,h3) if t>a)          # stiff bar: it hops, lands on his hair and rocks with his head
    L=Lift(C,max(0,top-2.5)+nay+.10*abs(w3),(np.radians(p['h']+p['b'])*.5+.05*w3)*(1 if tren else 0),(dx-540)/q0) if tren else C
    ben(F,C,t-t0,'tay+dau',h2-t0,x=2.5,boy=-2.55,d=mix(.4,5.2,o),db=mix(.2,4.8,o),hai=True)
    balls=[(tt,)+ball(tt,x,h) for tt,x,h in B3 if tt-.24<t<tt+.62]
    if not tren: khung(F,C,0,hit,amp)
    for tt,u,b in balls:
        if u>.86: bong(F,C,*b,rot=14*(t-tt))
    if not tren: khung(F,C,1); keeper(F,C,0,.35,sz,p,w)
    else: keeper(F,C,0,.35,sz,p,w); khung(F,L,0); khung(F,L,1)
    for tt,u,b in balls:
        if u<=.86: bong(F,C,*b,rot=14*(t-tt))
    if red>.5:
        k_=sz*q0/1150
        for sg in (-1,1):
            for i in range(7): e=(t*4+i/7)%1; cv2.circle(F,(int(dx+sg*(100+300*e)*k_),int(dy+(205-150*e+26*S_(i*2.4))*k_)),int((20+52*e*(1.25-e))*k_)+2,(248,249,252),-1,cv2.LINE_AA)
    if hb<t<hb+.42: u=(t-hb)/.42; sao(F,dx,dy+20,190,u); [cv2.circle(F,(int(dx+(i-6)*78+20*S_(i*7)),int(dy+30+(170+60*S_(i*5))*u*u)),int(15*(1-u)+3),(226,220,204),-1,cv2.LINE_AA) for i in range(13)]    # dust falls off the bar
    n=(t>=h1)+(t>=h2)+(t>=h3)+1; row='x'+'o'*n; board(F,t,row,row,mix(505,530,ez(t3,t3+.1,t)),(0,{1:-9,2:h1,3:h2,4:h3}[n]),.92); sh=sum(9*np.exp(-9*(t-a))*S_(50*(t-a)) for a in (hb,h3+.1) if t>a); return zoom(F,1,540,960,0,sh)
puff=lambda t:lon(t+T['puff']); b1=lambda t:lon(t+T['b1']); b2=lambda t:lon(t+T['b2']); b3=lambda t:lon(t+T['b3'])
def nhan(F,X,Y,t):
    """TEAMMATE tag with a small arrow, over a yellow shirt"""
    def mk(): I=Image.new('RGBA',(330,120)); d=ImageDraw.Draw(I); d.rounded_rectangle((5,5,325,80),18,fill=(250,214,30),outline=(14,16,26),width=6); d.polygon([(140,78),(190,78),(165,112)],fill=(250,214,30),outline=(14,16,26)); d.text((165,43),'TEAMMATE',font=ImageFont.truetype('/tmp/kho/ma/bangers.ttf',62),fill=(24,40,110),anchor='mm'); return Sp(np.array(I),(-165,-112))
    draw(F,once('nhan',mk),.8*min(1,max(0.01,t/.12)),X,Y+5*S_(6*t))
def miss(t):                                                                 # 4-4, Al-Hilal to kick: he can't look. How it missed is not known, so only his face and the board tell it
    pop=1.30; C=CG(t,hc=1.6,dc=20,gy=1500); F=nen(C,.15+1.1*(t>pop),.55+.45*ez(pop,pop+.05,t)); glow(F,540,900,900,.3); up=ez(pop+.06,pop+.26,t); q=S_(9*t);
    f=S_(26*t)*(1-ez(pop-.35,pop-.2,t)); m=lambda A,B:tuple(a+(b-a)*up for a,b in zip(A,B)); pk=ez(.55,.8,t)*(1-ez(.95,1.1,t))*(t<pop); ar=dict(L=m(tay('L',-84-60*pk+2*f,-540+135*pk),(168+4*q,182-6*q)),R=m(tay('R',84+22*pk+2*f,-540+40*pk),(168-4*q,182+6*q))); RON().nam=up>.35
    canh_ben(F,t,'mung',(85,985),1500,.56,pop+.03)
    RON()(F,.66-.08*up,540+22*S_(4.6*t)*(1-up)+4*up*S_(3*t),1560-60*up-70*up*abs(S_(7*t))-14*abs(S_(9.2*t))*(1-up)+(1-ez(0,.2,t))*260,ar,'V' if up>.3 else 'N',rot=.045*S_(4.6*t)*(1-up)+.02*S_(4*t)*up+.04*up*S_(6*t),tilt=.10*S_(4.6*t+.7)*(1-up)+.03*S_(5*t)*up); RON().nam=False
    F=zoom(F,1+.06*ez(0,pop,t)*(t<pop),540,1400); board(F,t,'xoooo','xoooo'+('x' if t>=pop else ''),470,(1,pop) if t>=pop else None,1.08)
    if t<pop and int(t*5)%2==0: cv2.circle(F,(int(540+1.08*(-450+378+5*74)),int(470+1.08*(-125+61+122))),30,(255,226,40),6,cv2.LINE_AA)
    if pop<t<pop+.38: sao(F,860,532,130,(t-pop)/.38,col=(255,120,110))
    return F
def drop(t):                                                                 # the goal comes down round him; the team-mate walks up
    d=T['cupw']-T['drop']; C=CA(t); fl=np.clip((t-.12)/.26,0,1); bb=np.exp(-7*max(0,t-.38))*abs(S_(15*(t-.38))) if t>.38 else 0; sz=6.0+(BIG-6.)*pump(t,[(0,0),(.45,.5),(.85,1.)]); lift=(sz*1.0-2.7)*(1-fl*fl)+.5*bb; F=nen(C,.6); glow(F,540,780,900,.5); L=Lift(C,lift,.10*(1-fl)*S_(6*t),KX*(1-fl)); khung(F,L,0); ben(F,C,t,'tay+dau',.35,boy=-3.4)
    if fl<1: p=add(idle(t,.7,5)); keeper(F,C,KX,.35,sz,p); khung(F,L,1)
    else: khung(F,L,1); g=ez(.45,.8,t)*(1-ez(1.1,1.5,t)); p=add(idle(t,.8,4.2),UL=-14+50*g,UR=14-50*g,FL=30*g,FR=-30*g); keeper(F,C,KX,.35,sz,p,'het' if .1<g else 'nhin')
    bong(F,C,0,11,RB*1.15); xy=real.walk(F,C,t,-.75,d); nhan(F,max(170,xy[0]),C(0,11.2,2.04)[1],t); 
    dy=16*np.exp(-6*max(0,t-.38))*S_(44*(t-.38)) if t>.38 else 0; return zoom(F,1.03,540,1200,0,dy)
def cupw(t):                                                                 # seen from further back: the giant looks down at the cup and at the man who hides his face
    T1=t+T['cupw']; C=Cam(T1,f=4150,dc=44,hc=5.5,xc=.65,gy=1290,ks=1.0); F=nen(C,.45); glow(F,540,900,800,.5); khung(F,C,0); ben(F,C,T1); p=add(idle(T1,1.,4.2),UL=-14,UR=14,t=0,h=0); keeper(F,C,KX,1.3,BIG,p,'nhin'); X,Y,_=C(KX,1.3,0)
    k=ez(.0,.28,t); pk=ez(.55,.95,t); q=S_(4.1*t); RON()(F,.56,660+5*S_(2.3*t),1790+(1-k)*800+8*S_(5*t),dict(L=tay('L',-90-14*q-150*pk,-500+150*pk),R=tay('R',90+14*q+130*pk,-500+150*pk)),'N' if pk<.5 else 'V',rot=.02*S_(2.1*t),tilt=.03*q)
    u=ez(.05,1.25,t); y=mix(860,1560,u)+10*S_(4*t); X=mix(150,185,u); glow(F,X,y,300,.5,(255,240,170)); draw(F,once('cup',cup),.56*min(1,max(.01,t/.12)),X,y,rot=.09*S_(5*t))     # the cup comes down to him
    return zoom(F,1+.04*ez(0,1.6,t),540,1200)
def mat_liec(F,t):
    """his eyes jump to the kicker's hip and back, one brow twitches, a drop of sweat runs down"""
    G=RIG()['go'].dinh; k=(2.75+.35*ez(0,.9,t)); X,Y=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4')); dx=15*(-ez(.10,.15,t)+2*ez(.27,.33,t)-1.*ez(.46,.52,t)); e=np.zeros((H,W),'f4')
    for q in (-46*.95,36*.95): e=np.maximum(e,np.exp(-((X-(G[0]+q*k))/(15*k))**4-((Y-(G[1]+234*k))/(9*k))**4))
    F=cv2.remap(F,(X-dx*e).astype('f4'),Y,cv2.INTER_LINEAR); u=np.clip((t-.12)/.62,0,1)
    if u>0: x,y,r=G[0]+(66-3*u)*k,G[1]+(205+95*u*u)*k,4.6*k*min(1,u*8); P=np.array([(x+r*np.sin(a)*(1 if np.cos(a)<.2 else max(.1,1-np.cos(a))),y-r*np.cos(a)*(1.9 if np.cos(a)>0 else 1)) for a in np.linspace(0,2*pi,30)]); cv2.fillPoly(F,[np.int32(P*16)],(178,224,250),cv2.LINE_AA,4); cv2.polylines(F,[np.int32(P*16)],True,(40,70,120),4,cv2.LINE_AA,4); cv2.circle(F,(int(x-r*.3),int(y+r*.2)),max(1,int(r*.28)),(255,255,255),-1,cv2.LINE_AA)
    return F
def eye(t):                                                                  # silence: his eyes, then the kick
    C=CA(t); F=nen(C,0.,.45); F=zoom(F,1.6,540,500); p=dict(idle(t,.25,3),v=0,UL=-10,UR=10); s=2.75+.35*ez(0,.9,t); RIG()['go'].draw(F,540,960+905*s,s,p); return mat_liec(F,t)
GL=(1.55,1.35)
def kick(t):                                                                 # the shot, the giant falls, the glove shuts on it
    C=CA(t); hit=.78; dt=.42; g=hit+dt; w=t-g; F=nen(C,.9*(w>0),.55+.45*ez(g-.02,g+.05,t)); glow(F,540,780,900,.5); khung(F,C,0); khung(F,C,1); ben(F,C,t,boy=-3.4)
    K=[(0,idle(0,.4,4)),(hit-.1,dict(px=-20,py=40,b=-3,t=-2,UL=10,UR=-10,FL=30,FR=-30,h=0,v=0,lx=0,rx=0,ly=0,ry=0,HL=0,HR=0)),(hit+.12,dict(px=110,py=60,b=8,t=8,UR=14,FR=30,v=.5,h=6)),(g,dict(px=320,py=120,b=14,t=20,UL=36,FL=20,UR=-16,FR=36,HR=10,h=10,v=.9,rx=150)),(g+.15,dict(px=332,py=140,b=15,t=23,UL=38,FL=20,UR=-18,FR=42,HR=14,h=12,v=.9,rx=156)),(g+.6,dict(px=290,py=90,b=8,t=12,UL=40,FL=26,UR=-16,FR=-10,h=4,v=.9,rx=140))]
    p=chuoi(K,t); q=S_(9*t)*4; KX=.65-1.95*ez(.0,.42,t); p=add(p,UL=q*1.6,FL=2*S_(7*t)*4,h=q*1.2,py=12*S_(6*t)*(t>g)); X,Y,_=C(KX,.3,0); keeper(F,C,KX,.3,BIG,p,'go' if t<g+.12 else 'het'); u=np.clip((t-hit)/dt,0,1); bx,bd,bh=GL[0]*2.1*u,11-10.*u,RB*1.15+(GL[1]-RB)*u+.9*S_(pi*u)
    GX,GY=RIG()['go' if t<g+.12 else 'het'].tay['R']; x0,y0,p0=C(0,11,RB*1.15); shadow(F,mix(x0,GX,u),mix(y0+24,Y,u),60,.3) if u<1 else None; draw(F,once('b',lambda:Sp(qua(),(-200,-200))),mix(RB*1.15*p0,30,u)/196,mix(x0,GX,u),mix(y0,GY,u)-150*S_(pi*u),rot=12*min(u,1))
    if w>=0:
        if w<.45: sao(F,GX,GY,190,w/.45,12)
    real.kick(F,C,'19',t,hit); sh=14*np.exp(-7*w)*S_(50*w) if w>0 else 0; F=zoom(F,1.03+.10*ez(hit-.7,g,t),640,1300,sh,sh*.6-80); doan.hang(F,W,H,t,('n15','n2','ronaldo-nassr-7','n78','n29'),'vai+dau',g+.06,vui=-60,cao=1.22); return F
def HAND(p,X,Y,C): q=C(0,.3,0)[2]; return X+3.35*q,Y-1.0*q
def rew(t):                                                                  # the tape runs back: the giant shrinks, the walk goes backwards
    d=.32; u=t/d; C=CA(-3*t); F=nen(C,.5); khung(F,C,0); khung(F,C,1); keeper(F,C,KX*(1-u),.3,mix(BIG,1.75,ez(0,1,u)),add(idle(T['small']-.1-2*t,1.1,4.2),UL=-14*(1-u),UR=14*(1-u),t=0,h=0),'nhin' if u<.4 else 'go'); real.walk(F,C,1.15-2.4*t,-.75,1.15); ronbust(F,T['small']-.1-2*t,1-ez(0,.6,u)); g=np.random.default_rng(int(t*30)); G=F.copy()
    for i in range(9): y=int(g.integers(0,H-90)); h_=int(g.integers(20,90)); F[y:y+h_]=np.roll(G[y:y+h_],int(g.integers(-90,90)),1)
    F[::6]=(F[::6]*.6).astype('u1'); y=int((1-u)*H)%H; F[y:y+26]=np.minimum(255,F[y:y+26].astype('u2')+90).astype('u1')
    for i in(0,1): X=540-60+i*130+12*S_(30*t); cv2.fillPoly(F,[np.int32([(X+60,860),(X+60,1060),(X-70,960)])],(255,255,255),cv2.LINE_AA)
    return F
def win(t):                                                                  # Al-Hilal have won
    C=CG(t,hc=1.1,dc=14.5,gy=1560); F=nen(C,1.4); glow(F,540,900,900,.4,(110,170,255)); khung(F,C,0); khung(F,C,1); j=abs(S_(7*t)); q=S_(7*t); keeper(F,C,0,.4,BIG,add(idle(t,.6,7),py=30-60*j,UL=70+8*q,UR=-70+8*q,FL=34+14*q,FR=-34+14*q),'het'); r=np.random.default_rng(8)
    for i,(k_,x0,x1,d0,d1,ta) in enumerate((('h28',-4.6,-2.05,6.0,4.6,.80),('h9',-1.4,2.2,9.6,5.0,.90),('h8',-4.2,-1.0,9.4,6.2,.95),('h66',-2.6,1.15,10.2,6.6,.90),('h14',-3.0,.05,10.6,7.6,.85))):
        u=min(1.,t/ta); d_=d0+(d1-d0)*u*(2-u); v0=(x1-x0)/ta*1.25; n=doan.ng(k_,'tay+gio',ta-.45,toc=[(0,v0),(ta*.6,v0),(ta+.05,.3),(4,.15)],seed=i); doan.ve(F,C,n,t,x0+.06,d_,.32*abs(S_(7.5*t+i))*ez(ta,ta+.15,t)); X,Y,p_=C(x1,d_,0)
    for i in range(70): x=r.uniform(0,W)+30*S_(3*t+i); y=(r.uniform(-900,1500)+900*t); cv2.ellipse(F,(int(x),int(y)),(13,7),t*300+i*40,0,360,[(255,255,255),(60,130,240),(150,200,255)][i%3],-1,cv2.LINE_AA)
    return zoom(F,1+.05*ez(0,.8,t),540,1200)
def mat(t,dx=0.,gx=13.):
    """backdrop for his face: the yellow end, dim"""
    C=Cam(t,f=1650,dc=16,hc=2.4,gy=1500,xc=gx+dx,ks=1.35); F=nen(C,.3,.62); F=cv2.resize(cv2.GaussianBlur(cv2.resize(F,(270,480),interpolation=cv2.INTER_AREA),(0,0),2.0),(W,H)); glow(F,540,900,900,.28); return F
def hope(t):                                                                 # he can only watch: hands folded, he dares to hope
    F=mat(t,.3*t); q=S_(5*t); canh_ben(F,t,'cho',(150,945),1560,.70); RON()(F,.80,545+5*q,1510-40*ez(0,.7,t)+6*S_(7*t),dict(L=tay('L',-60+5*q,-345+8*S_(9*t),1),R=tay('R',70+5*q,-330+8*S_(9*t),1)),1,rot=.012*q,tilt=.03+.03*S_(3*t)); return zoom(F,1+.05*ez(0,.75,t),540,900)
def tuong(t):                                                                # the ball is past the glove: for a blink he believes
    F=mat(t); k=ez(0,.16,t); q=S_(16*t); canh_ben(F,t,'mung',(95,968),1400,.60,0); R_=RON(); R_.nam=True; R_(F,.60,540+5*q,1440-80*k*abs(S_(9*t)),dict(L=(90+78*k+3*q,120+62*k-4*q),R=(90+78*k-3*q,120+62*k+4*q)),'V',rot=.03*q,tilt=.05*q); R_.nam=False; return zoom(F,1+.10*ez(0,.42,t),540,900)
def fall(t):                                                                 # the ball has hit the post: his hands fly to his head and he goes down
    F=mat(t); k=ez(.0,.24,t); s=ez(.28,.80,t); q=S_(9*t); canh_ben(F,t,'guc',(135,955),1540,.70,.12); RON()(F,.80,545+4*q,1480+280*s,dict(L=tay('L',mix(-560,-140,k),mix(-330,-730,k)+8*q),R=tay('R',mix(520,100,k),mix(-330,-730,k)-8*q)),1 if t<.42 else 'K',rot=-.05*s,tilt=.03+.10*s,mid=True); return zoom(F,1.05,540,900)
def they(t):
    C=CG(t,hc=1.5,dc=15,gy=1330); F=nen(C,1.4); glow(F,540,1000,700,.25,(120,180,255)); khung(F,C,0,(1.8,1.2),.5*np.exp(-3*(t-.17))*np.cos(11*(t-.17))*(t>.17)); khung(F,C,1); ben(F,C,t,x=4.4,boy=-4.4); u_=min(1.,t/.17); w_=max(0,t-.17); X_,Y_,p_=C(2.35,-1.0,max(.2,1.25-5*w_*w_)); a_x,a_y,_=C(-.6,8.2,.3); X_,Y_=mix(a_x,X_,u_),mix(a_y,Y_,u_)-40*S_(pi*u_); shadow(F,X_,C(2.35,-1.0,0)[1],46,.4); draw(F,once('b',lambda:Sp(qua(),(-200,-200))),mix(60,34,u_)/196,X_,Y_,rot=6*np.exp(-2*t)); board(F,t,'xoooox','xooooxo',480,(1,.19),1.)
    real.joy(F,C,t,-1.9,8.2); r=np.random.default_rng(3)
    for i in range(46): x=r.uniform(0,W)+30*S_(3*t+i); y=(r.uniform(-900,900)+900*t); cv2.ellipse(F,(int(x),int(y)),(11,6),t*300+i*40,0,360,[(255,255,255),(60,130,240),(150,200,255)][i%3],-1,cv2.LINE_AA)
    F=zoom(F,1+.05*ez(0,1,t),500,1200); doan.hang(F,W,H,t,('h8','h28',None,'h66','h9'),'vai+gio',.20,vui=95,cao=1.16); return F
T['fall']=round((T['post2']+.66)*FPS)/FPS
KP=-1.6
def post(t,gan=False):                                                                 # no run-up: struck at once, glove, post
    hit=T.get('hit30',.50); dt=.42; g=hit+dt; pt=g+.22; C=CG(t,xc=1.62,hc=1.2,dc=17.2,gy=1560,f=2700,ks=1.35) if gan else CG(t,xc=1.05-2.65*(1-ez(.5,1.4,t)),hc=1.9,dc=17.2,gy=1330); w=t-g; F=nen(C,1.1*(t>pt),.6+.4*ez(g,g+.06,t)); glow(F,480,900,800,.45); khung(F,C,0); None if gan else ben(F,C,t,x=4.6,boy=None); sz=BIG; kx=KP; bk=np.exp(-5*(t-pt))*S_(46*(t-pt)) if t>pt else 0
    t=t if t<pt+.004 else max(pt+.004,t-.32)                                         # the ball touches the post and everything stops for a moment
    w=t-g; K=[(0,idle(0,.5,5)),(hit-.3,idle(.3,.6,5)),(hit-.06,dict(px=-10,py=60,b=0,t=0,UL=8,UR=-8,FL=30,FR=-30,h=0,v=0,lx=0,rx=0,ly=0,ry=0,HL=0,HR=0)),(hit+.14,dict(px=0,py=75,b=2,t=2,UL=8,UR=-8,FL=30,FR=-30,v=.3)),(g,dict(px=130,py=90,b=19,t=18,UL=70,FL=30,UR=-16,FR=20,h=8,v=1,rx=80,ry=0,lx=60,ly=-30)),(g+.20,dict(px=165,py=150,b=25,t=20,UL=84,FL=30,UR=-10,FR=26,h=12,v=1,rx=90,ly=-60)),(g+.62,dict(px=205,py=205,b=30,t=22,UL=62,FL=44,UR=-26,FR=30,h=20,v=1,rx=110,lx=30,ly=-40))]
    p=chuoi(K,t); q=4*S_(9*t); p=add(p,UL=q,FR=-q); khung(F,Lift(C,0,(.030 if gan else .012)*bk),1); keeper(F,C,kx,.4,sz,p,'go' if t<g+.1 else 'het')
    GX,GY=once(('g30',gan),lambda:RIG()['go'].draw(np.zeros((H,W,3),'u1'),*C(kx,.4,0)[:2],sz*C(kx,.4,0)[2]/1150,chuoi(K,g)) or RIG()['go'].tay['R']-np.array([C(kx,.4,0)[0],0])); GX=GX+C(kx,.4,0)[0]; X,_,pp_=C(3.72,0,0); Y=C(3.72,0,1.55)[1]; X=X-(.02*pp_ if gan else 0); x0,y0,p0=C(0,11,RB); u=np.clip((t-hit)/dt,0,1); v=np.clip((t-g)/.22,0,1); z=t-pt
    if t<g: bx,by=mix(x0,GX,u**.6),mix(y0,GY,u)-150*S_(pi*u)
    elif t<pt: bx,by=mix(GX,X-(30 if gan else 14),v),mix(GY,Y,v)
    else: bx,by=X-(30 if gan else 14)+(1500 if gan else 500)*z,Y-(420 if gan else 200)*z+(2400 if gan else 620)*z*z
    if t<g: shadow(F,mix(x0,GX,u),mix(y0+RB*p0,C(0,0,0)[1],u),70,.3)
    draw(F,once('b',lambda:Sp(qua(),(-200,-200))),(mix(RB*p0,17,u) if t<pt else 17+(70 if gan else 16)*min(z,1))*(1.8 if gan else 1)/196,bx,by,rot=13*max(0,t-hit))
    if gan: k_=t-pt; sh=12*np.exp(-8*k_)*S_(50*k_) if k_>0 else 0; (sao(F,X-10,Y,170,min(k_/.4,.99),10) if 0<k_<.4 else None); kz=ez(g+.02,pt,t); return zoom(F,1+1.55*kz,mix(540,X,kz),mix(960,Y,kz),kz*(540-X)+sh,kz*(860-Y))
    xy=real.kick(F,C,'30',t,hit,11.0); (nhan(F,max(170,xy[0]),C(0,11,2.0)[1],t) if t<.80 else None); sh=12*np.exp(-8*(t-pt))*S_(50*(t-pt)) if t>pt else 0; F=zoom(F,1.0+.34*ez(.05,g+.25,t),600,1330,sh,-95); doan.hang(F,W,H,t,('n15','n2','ronaldo-nassr-7','n78','n29'),'vai+gio',g+.03,vui=80,cao=1.24); return F
def bay(u):
    """path of a balloon that loses its air: u 0..1 -> metres across, metres up, turn in degrees, size"""
    u=float(np.clip(u,0,1)); a=2*pi*2.4*u; r_=(1-u)**.7*min(1,u*5); return 2.7*r_*S_(a), 3.1*S_(pi*min(1,u*1.02))**.8*(.75+.35*np.cos(a*1.3))*(1-.35*u), 46*r_*np.cos(a)+30*S_(3*a)*r_, mix(BIG,1.75,u**.62)
def norm(t):                                                                 # the air goes out: he shoots about like a balloon and drops on the grass
    C=CG(t,hc=1.5,dc=13.5,gy=1430); a=T.get('air',.95); D=1.05; u=(t-a)/D; F=nen(C,.25); glow(F,540,1000,700,.35); khung(F,C,0); ben(F,C,t,'tay+dau',a+.1,x=4.25,boy=-4.2); v=t-a-D
    u0=ez(a-.22,a-.02,t); gio=dict(py=95,UL=34,UR=-34,FL=20,FR=-20,h=-4)
    if u<=0 or v>=0:
        k=np.exp(-9*v)*np.cos(24*v) if v>=0 else 0; g=ez(.25,.5,v)*(1-ez(1.05,1.3,v)); cl=S_(15*v); sit=(1-ez(.18,.42,v)) if v>=0 else 0; p=add(idle(t,.5*(1-sit),3.6),py=150*sit+40*k,UL=30*sit-8*g,UR=-30*sit+8*g,FL=20*sit+g*(-62+13*cl),FR=-20*sit+g*(62-13*cl)); p['v']=float(.9*S_(3.1*max(0,v-.3))) if v>.3 else 0.
        if u<=0: p={n:mix(p.get(n,0),gio.get(n,0),u0) for n in set(p)|set(gio)}            # he sinks, then the air lets go
        keeper(F,C,0,.3,1.75 if v>=0 else BIG,p,'dau' if 0<=v<.3 else 'het' if u0>.5 and v<0 else 'go'); khung(F,C,1)
        if 0<=v<.3: X,Y,_=C(0,.3,0); [cv2.circle(F,(int(X+sg*(90+420*v)+30*S_(i*3)*sg),int(Y-14-60*v*(i%3))),int(26*(1-v/.3))+3,(196,214,150),-1,cv2.LINE_AA) for sg in(-1,1) for i in range(4)]
    else:
        khung(F,C,1); P=[]
        for q in np.linspace(max(0,u-.30),u,26): x_,h_,_,z_=bay(q); P.append(C(x_,.5,h_+z_*.45)[:2])
        for o_ in(-1,0,1):                                                           # thin speed lines along his path
            pts=np.int32([(X+14*o_,Y+22*o_) for X,Y in P[:-3]]); [cv2.line(F,tuple(int(c) for c in pts[i]),tuple(int(c) for c in pts[i+1]),(255,255,255),max(1,int(6*i/len(pts))),cv2.LINE_AA) for i in range(len(pts)-1)]
        x_,h_,r_,z_=bay(u); q=S_(34*t); p=dict(w=1,b=r_,py=0,UL=60+14*q,FL=34-20*q,UR=-60+14*q,FR=-34-20*q,TL=16+12*q,TR=-16+12*q,SL=14-16*q,SR=-14-16*q,h=-r_*.3+8*q); k0=ez(0,.13,u); p={n:mix(gio.get(n,0),p.get(n,0),k0) for n in set(p)|set(gio)}; keeper_bay(F,C,x_,h_,z_*(1+.05*S_(60*t)),p)
    return zoom(F,1+1.0*ez(a+D+.40,a+D+.85,t),540,1340)
def keeper_bay(F,C,x,h,z,p):
    X,Y,q=C(x,.5,h); G=C(x,.5,0); shadow(F,G[0],G[1]+3,max(60,500*z*q/1150),.22); RIG()['het'].draw(F,X,Y,z*q/1150,p)
def turn(t):                                                                 # from the penalty spot again; back to the first frame
    d=T['end']-T['turn']; a=d-1.05; F=nen(CA(t),.3+.2*ez(a,d,t)); C=CA(t-d); glow(F,540,780,900,.55*ez(a,a+.5,t)); khung(F,C,0); ben(F,C,t-d,boy=-3.4); sz=1.75+(BIG-1.75)*pump(t,[(0,0),(a,.3),(a+.28,.65),(a+.56,1.)]); f=t-d; p=add(idle(f,.8,4.2),UL=-14,UR=14); keeper(F,C,KX*ez(0,a+.5,t),.3,sz,p,'nhin')
    bong(F,C,0,11,RB*1.15); man(F,C,'alhassan-nassr-19','dung-cho',(1.3*f)%5 if f>=0 else max(0.,.1*(1+f/d)),-.75,11.2,.1 if f>=0 else 0.); ronbust(F,f,ez(a+.35,a+.85,t),1); return F
ORD=['a','small','r1','puff','b1','b2','b3','miss','drop','cupw','eye','hope','kick','they','post','tuong','post2','fall','win','kneel','norm','turn']; FN=dict(a=a_,r1=r1,small=small,puff=puff,win=win,b1=b1,b2=b2,b3=b3,miss=miss,drop=drop,cupw=cupw,eye=eye,kick=kick,they=they,post=post,hope=hope,fall=fall,tuong=tuong,post2=lambda t:post(t+T['hit30']+.44,True),kneel=lambda t:kneel(t,1),norm=norm,turn=turn)
def film(t):
    if t<.1-1e-6: F=opening(.0); chu(F,9,'WOULD YOU',108,WH,168); chu(F,9,'SHOOT AT THIS?!',142,YE,272); return F
    n=[k for k in ORD if T[k]<=t+1e-6][-1]; F=np.ascontiguousarray(FN[n](t-T[n]))
    for a,b,s,z,c,y in CAP:
        if a<=t<b: chu(F,t,s,z,tuple(c),y,a)
    return F
def one(i): cv2.setNumThreads(1); return film(i/FPS).tobytes()
def seg(j):
    a,b,o=j; cv2.setNumThreads(1); q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-f','mpegts',o],stdin=-1)
    for i in range(a,b): q.stdin.write(film(i/FPS).tobytes())
    q.stdin.close(); q.wait()
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        with Pool(4) as p: L=[cv2.resize(np.frombuffer(b,'u1').reshape(H,W,3),(324,576),interpolation=3).copy() for b in p.map(one,[round(float(v)*FPS) for v in sys.argv[2:]],chunksize=1)]
        for q,v in zip(L,sys.argv[2:]): cv2.putText(q,v,(4,570),0,.6,(255,0,255),2)
        k=6; L+=[L[0]*0]*(-len(L)%k); cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(L[i:i+k]) for i in range(0,len(L),k)])[...,::-1])
    else:                                                                        # every worker writes its own pieces, so no frame waits in memory
        out=sys.argv[2]; a,b=(float(v) for v in sys.argv[3:5]) if len(sys.argv)>4 else (0,T['end']); n0,n1=round(a*FPS),round(b*FPS); J=[(i,min(i+45,n1),f'/tmp/seg/{i:05d}.ts') for i in range(n0,n1,45)]; os.makedirs('/tmp/seg',exist_ok=True)
        with Pool(4) as p: p.map(seg,J,chunksize=1)
        open('/tmp/seg/l.txt','w').write(''.join(f"file '{j[2]}'\n" for j in J)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/seg/l.txt','-c','copy',out],check=True)
