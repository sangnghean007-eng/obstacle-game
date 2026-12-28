"""The scene of the shoot-out: camera behind the penalty spot, true metres. x across (0 = middle of the goal), d = metres in front of the goal line, h = height."""
import sys,os; sys.path[:0]=['/tmp/ep79','/tmp/kho','/tmp/kho/ma']
import numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
from eng import Sp,draw,ss; from roi import shadow; import importlib.util
W,H=1080,1920; WH,YE=(255,255,255),(255,214,0); RB=.125; _M={}
def once(k,f):
    if k not in _M: _M[k]=f()
    return _M[k]
mix=lambda a,b,q:a+(b-a)*q
def grass():
    g=np.random.default_rng(5); n=1408; A=np.full((n,n,3),250,'u1'); A[:]=(118,168,58)
    for _ in range(620):
        x,y=g.integers(0,n,2); c=(90,138,42) if g.random()<.6 else (140,188,76)
        for j in range(3): cv2.line(A,(int(x+j*5),int(y)),(int(x+j*5+g.integers(-5,6)),int(y-g.integers(8,20))),c,2,cv2.LINE_AA)
    return A
def stand():
    a=cv2.imread('/tmp/ep79/khan-dai.png')[...,::-1][:1302]; return a.copy()
def boards():
    h=150; L=[('SOCCER 365',(214,46,108),WH),("KING'S CUP FINAL",(196,36,92),WH),('JEDDAH 2024',(120,34,150),WH)]; R=[]
    for s,b,c in L: w=900; I=Image.new('RGB',(w,h),b); ImageDraw.Draw(I).text((w//2,h//2+4),s,c,ImageFont.truetype('/tmp/kho/ma/bangers.ttf',104),anchor='mm'); a=np.array(I); a[:6]=a[-8:]=(16,16,20); a[:,:4]=(16,16,20); R.append(a)
    return np.hstack(R)
class Cam:
    """f: lens, dc: metres from the goal line, xc: sideways, hc: height, gy: screen height of the goal line, ox: slide of the picture"""
    def __init__(s,t=0,f=1650.,dc=17.,xc=0.,hc=1.9,gy=1230.,ox=0.,k=0.,ks=1.): s.ks=ks; s.t,s.f,s.dc,s.xc,s.hc,s.ox,s.k=t,f,dc,xc,hc,ox,k; s.hz=gy-hc*f/dc
    def __call__(s,x,d,h=0.): z=np.maximum(s.dc-d,.15); return 540+s.ox+s.f*(x-s.xc)/z,s.hz+s.f*(s.hc-h)/z,s.f/z
def nen(C,cheer=0.,dim=1.):
    F=np.zeros((H,W,3),'u1'); S=once('st',stand); hS,wS=S.shape[:2]; db=-6.; pb=C.f/(C.dc-db); yb=C.hz+C.hc*pb; yt=yb-1.0*pb
    k=C.ks*1.02; X,Y=np.meshgrid(np.arange(W,dtype='f4'),np.arange(max(1,min(H,int(yt)+2)),dtype='f4')); u=(X-540-C.ox)/k+wS/2+C.xc*8; v=(Y-yt)/k+hS
    def fl(): r=np.random.default_rng(4); return [cv2.resize(r.uniform(-1,1,(hS//45,wS//70)).astype('f4'),(wS,hS),interpolation=cv2.INTER_CUBIC) for _ in range(3)]
    n=once('fl',fl); iu=np.clip(u,0,wS-1).astype(int); iv=np.clip(v,0,hS-1).astype(int); t=C.t; on=ss(560,680,v)
    dy=(n[0][iv,iu]*np.sin(6.2*t)+n[1][iv,iu]*np.sin(8.3*t+1)+.7*n[2][iv,iu]*np.sin(4.7*t+2))*(3+3*cheer)*on+cheer*6*np.abs(np.sin(7*t+n[2][iv,iu]*3))*on
    F[:X.shape[0]]=cv2.remap(S,u.astype('f4'),(v+dy).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    B=once('bd',boards); pB=150/1.0; y0,y1=max(0,int(yt)),min(H,int(yb)+1)
    if y1>y0: Y2,X2=np.mgrid[y0:y1,0:W].astype('f4'); F[y0:y1]=cv2.remap(B,np.mod((X2-540-C.ox)/pb*pB+C.xc*pB*0+450+900+t*30,B.shape[1]).astype('f4'),((Y2-yt)/pb*pB).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    A=once('g',grass); m=A.shape[0]; ys=np.arange(max(0,int(yb)),H,dtype='f4')+.5; z=C.hc*C.f/(ys-C.hz); gx=C.xc+(np.arange(W,dtype='f4')[None]-540-C.ox)*z[:,None]/C.f; gd=np.broadcast_to((C.dc-z)[:,None],gx.shape); sc=m/9.
    g=cv2.remap(A,np.mod(gx*sc,m).astype('f4'),np.mod(gd*sc,m).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype('f4'); w=np.clip((C.f/z-110)/120,0,1)[:,None,None]; g=g*w+np.array([118,168,58],'f4')*(1-w)
    g*=np.where(np.mod(np.floor((gd+100)/5.5),2)[...,None]>0,1.06,.90); lw=.06
    def ln(a): e=np.clip((lw-a)/np.maximum(z[:,None]/C.f*1.2,1e-4)+.5,0,1)[...,None]; return e
    for a in (np.abs(gd-0),np.where(np.abs(gx)<9.16,np.abs(gd-5.5),9),np.where(np.abs(gx)<20.16,np.abs(gd-16.5),9),np.where((gd>0)&(gd<5.5),np.abs(np.abs(gx)-9.16),9),np.where((gd>0)&(gd<16.5),np.abs(np.abs(gx)-20.16),9)): e=ln(a); g=g*(1-e)+np.array([240,245,236],'f4')*e
    e=np.clip((.13-np.hypot(gx,gd-11))/.02,0,1)[...,None]; g=g*(1-e)+np.array([240,245,236],'f4')*e; F[len(F)-len(g):]=np.clip(g,0,255).astype('u1')
    return F if dim==1. else (F*dim).astype('u1')
def khung(F,C,part,hit=None,amp=0.,cong=None):
    """goal: part 0 net, part 1 posts and bar. hit (x,h), amp metres: the net gives there"""
    def pt(x,b,h):                                                                  # b metres behind the line
        x,b,h=np.broadcast_arrays(np.asarray(x,float),b,h)
        if hit is not None and amp: g=np.exp(-((x-hit[0])**2+(h-hit[1])**2)/.7)*amp*np.clip(b,0,1); b=b+g; h=h+g*.25
        return np.stack(C(x,-b,h)[:2],-1)
    def ln(P,c,w): cv2.polylines(F,[np.int32(np.clip(P,-9e3,9e3)*16)],False,c,max(1,int(round(w))),cv2.LINE_AA,4)
    X0,Hb=3.72,2.50; p=C(0,0)[2]; N=(222,229,234); q=np.linspace(0,1,14)
    if part==0:
        lw=max(1,p/60)
        for x in np.linspace(-X0,X0,31): ln(np.vstack([pt(x,np.linspace(0,.9,5),Hb),pt(x,mix(.9,1.7,q),Hb*(1-q))]),N,lw)
        for v in np.linspace(0,1,11): ln(pt(np.linspace(-X0,X0,40),mix(.9,1.7,v),Hb*(1-v)),N,lw)
        for b in(.3,.6): ln(pt(np.linspace(-X0,X0,40),b,Hb),N,lw)
        for x in(-X0,X0):
            for b in np.arange(.25,1.7,.24): ln(pt(x,b,np.linspace(0,Hb if b<.9 else Hb*(1-(b-.9)/.8),6)),N,lw)
            for h in np.arange(.25,Hb,.25): ln(pt(x,np.linspace(0,.9+.8*(1-h/Hb),6),h),N,lw)
    else:
        P=[(-X0,0,0),(-X0,0,Hb)]+([(x,0,Hb+cong[1]*np.exp(-((x-cong[0])/cong[2])**2)) for x in np.linspace(max(-X0,cong[0]-3*cong[2]),min(X0,cong[0]+3*cong[2]),33)] if cong else [])+[(X0,0,Hb),(X0,0,0)]; P=np.vstack([pt(*a) for a in P])
        for c,r in(((17,15,19),.13*p+7),((250,250,250),.13*p)): ln(P,c,r)
def qua():
    """the ball of the photos: white, black swooping panels edged in sky blue"""
    yy,xx=np.mgrid[-200:200,-200:200].astype('f4'); r=np.hypot(xx,yy); c=np.full((400,400,3),250,'u1')
    def blade(a,k,col,w): th=np.linspace(-1.15,1.15,40); P=np.stack([np.cos(a)*(92+0*th)-np.sin(a)*th*105+np.cos(a)*38*th**2,np.sin(a)*(92+0*th)+np.cos(a)*th*105+np.sin(a)*38*th**2],1)+200; cv2.polylines(c,[np.int32(P*16)],False,col,w,cv2.LINE_AA,4)
    for i in range(3): blade(i*2.094+.4,0,(70,178,236),62)
    for i in range(3): blade(i*2.094+.4,0,(24,26,34),34)
    for i in range(3): a=i*2.094+1.447; q=np.array([np.cos(a),np.sin(a)])*30+200; cv2.fillPoly(c,[np.int32([q+30*np.array([np.cos(a+j*2.094),np.sin(a+j*2.094)]) for j in range(3)])],(196,204,232),cv2.LINE_AA)
    c[(xx+yy>95)]=(c[(xx+yy>95)]*.86).astype('u1'); c[r>180]=(12,12,16); return np.dstack([c,np.clip((197-r)*60,0,255).astype('u1')])
def bong(F,C,x,d,h,rot=0.):
    X,Y,p=C(x,d,h); gx,gy,_=C(x,d,0)
    if h<4: shadow(F,gx,gy+2,RB*p*3.2/(1+h*.5),.36)
    draw(F,once('b',lambda:Sp(qua(),(-200,-200))),max(5,RB*p)/196,X,Y,rot=rot)
def hinh(F,sp,x,y,z,rot=0,pose=None,dark=1.): draw(F,sp,z,x,y,rot=rot,pose=pose,dark=dark)
def chu(F,t,s,size,col=WH,y=250,a=0.,x=540):
    def mk(): f=ImageFont.truetype('/tmp/kho/ma/bangers.ttf',size); w=int(f.getlength(s))+90; I=Image.new('RGBA',(w,int(size*1.35)+50)); d=ImageDraw.Draw(I); d.text((45+5,20+10),s,font=f,fill=(0,0,0,255),stroke_width=int(size*.11),stroke_fill=(0,0,0,255)); d.text((45,20),s,font=f,fill=col+(255,),stroke_width=int(size*.075),stroke_fill=(10,10,14,255)); i=np.array(I); return Sp(i,(-w/2,-i.shape[0]/2))
    u=t-a; k=1+.22*np.exp(-16*u)*np.cos(24*u) if u<.5 else 1.; draw(F,once(('w',s,size,col),mk),k,x,y+size*.6)
