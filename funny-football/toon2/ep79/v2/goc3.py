# góc 3: mắt Ronaldo
import cv2,numpy as np
from chung import *
I=cv2.imread('P1.png')
P=np.int32([(190,300),(180,200),(230,120),(350,75),(520,60),(700,75),(900,140),(1080,260),(1080,880),(1000,950),(985,1050),(975,1180),(985,1300),(1000,1420),(1080,1440),(1080,1920),(0,1920),(0,1610),(160,1500),(270,1430),(300,1300),(240,1290),(160,1200),(150,1100),(135,900),(90,820),(90,760),(130,690),(110,600),(85,540),(130,440),(165,340)])
def cut():
    import os
    if os.path.exists('mC.png'): return cv2.imread('mC.png',0)
    s=cv2.resize(I,(540,960),interpolation=3); m=np.zeros((960,540),'u1'); cv2.fillPoly(m,[P//2],1); k=cv2.getStructuringElement(2,(25,25))
    g=np.where(cv2.erode(m,k)>0,1,np.where(cv2.dilate(m,k)>0,np.where(m>0,3,2),0)).astype('u1'); g[-10:]=np.where(m[-10:]>0,1,0)
    cv2.grabCut(s,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); r=((g==1)|(g==3)).astype('u1')*255
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(7,7))); r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))
    r=(cv2.GaussianBlur(cv2.resize(r,(W,H),interpolation=2),(0,0),2.2)>127).astype('u1')*255; 
    d=cv2.distanceTransform(255-r,2,5); br=((d<30)&(I.min(2)>120)&(yy<1700)&~((xx<260)&(yy<560)&(yy>0)&(xx<np.interp(yy,[0,240,460,560],[400,190,110,90])))).astype('u1')*255; n,l,st,_=cv2.connectedComponentsWithStats(br); t=(cv2.dilate(r,np.ones((5,5)))>0)
    for i in range(1,n):
        if (t&(l==i)).any(): r[l==i]=255
    r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(21,21))); r=cv2.dilate(r,cv2.getStructuringElement(2,(13,13))); r=(cv2.GaussianBlur(r,(0,0),3)>127).astype('u1')*255; cv2.imwrite('mC.png',r); return r

_m=cut(); _m[(xx>985-(yy-900)*.02)&(yy>900)&(yy<1060)&((yy-870)>(1080-xx)*.0)]=0; A=cv2.GaussianBlur(_m.astype('f4')/255,(0,0),1.1)
S=cv2.imread('P2.png'); rng=np.random.default_rng(5)
def plate():
    c=S[352:548,130:950]; c=cv2.resize(c,None,fx=2.4,fy=2.4,interpolation=2); c=np.vstack([c,c[:,::-1]]); c=np.vstack([c]*2)[:1500]; c=np.hstack([c,c[:,::-1]])[:,:1300]
    B=np.zeros((2100,1300,3),'f4'); B[:]=np.array([74,38,8]); g=np.linspace(.45,1.1,2100)[:,None,None]; B*=g; B[600:]=c[:1500]*.62; w=ss(560,660,np.mgrid[0:2100,0:1300][0]).astype('f4')[...,None]; B=B*(w)+np.array([70,38,10])*(1-w)
    return cv2.GaussianBlur(B,(0,0),7)
PL=plate(); bk=[(rng.uniform(0,1300),rng.uniform(640,1500),rng.uniform(5,13),rng.uniform(0,6.3),rng.uniform(2,6)) for _ in range(70)]
def eye(L,up,lo,ic,ir,dx,dy,sh,k,skin):
    """vẽ lại mắt: tròng trắng, con ngươi dời (dx,dy), mi khép k"""
    x0=int(min(p[0] for p in up+lo)-14); x1=int(max(p[0] for p in up+lo)+14); y0=int(min(p[1] for p in up)-14); y1=int(max(p[1] for p in lo)+14); U=6
    c=L[y0:y1,x0:x1]; b=cv2.resize(c,None,fx=U,fy=U,interpolation=2).astype('f4'); g=lambda P:np.int32([((x-x0)*U,(y-y0)*U) for x,y in P])
    t=np.linspace(0,1,40); f=lambda P,n=40:np.stack([np.interp(t,np.linspace(0,1,len(P)),[p[j] for p in P]) for j in (0,1)],1)
    sm=lambda Q:np.stack([np.convolve(np.pad(Q[:,j],5,'reflect',reflect_type='odd'),np.ones(11)/11,'valid') for j in (0,1)],1)
    u,l=sm(f(up)),sm(f(lo)); e=np.full_like(b,0); e[:]=(214,226,232); C=g([(ic[0]+dx,ic[1]+dy)])[0]
    cv2.circle(e,tuple(int(v) for v in C),int(ir*U),(22,42,78),-1,16); cv2.circle(e,tuple(int(v) for v in C),int(ir*U),(8,10,16),int(2.4*U),16); cv2.circle(e,(int(C[0]),int(C[1]-ir*.18*U)),int(ir*.52*U),(8,8,12),-1,16); cv2.circle(e,(int(C[0]+ir*.42*U),int(C[1]-ir*.5*U)),int(ir*.27*U),(250,250,250),-1,16)
    e*=(1-.55*sh*(1-ss(0,1,(np.mgrid[0:e.shape[0],0:e.shape[1]][0]/U+y0-u[:,1].min())/16.)))[...,None]
    m=np.zeros(b.shape[:2],'u1'); cv2.fillPoly(m,[np.vstack([g(u),g(l)[::-1]])],255,16); a=(m/255.)[...,None]; b=b*(1-a)+e*a
    v=u*(1-k)+l*k
    if k>.02: cv2.fillPoly(b,[np.vstack([g(u),g(v)[::-1]])],skin,16)
    cv2.polylines(b,[g(v)],False,(8,8,10),int(5.5*U),16); cv2.polylines(b,[g(l)],False,(20,24,34),int(2*U),16)
    L[y0:y1,x0:x1]=cv2.resize(np.clip(b,0,255).astype('u1'),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA); return L
UN=[(372,646),(384,614),(402,594),(430,592),(458,600),(486,614),(512,628)]; LN=[(372,647),(395,650),(420,652),(446,651),(470,647),(492,639),(512,628)]
UF=[(133,664),(136,636),(148,618),(168,616),(184,620),(203,632)]; LF=[(133,664),(144,669),(156,670),(170,668),(184,663),(203,632)]
def face(t,T=2.4):
    """0-0,55 mắt liếc theo Al-Hassan lấy đà; chớp; nuốt; nheo mắt"""
    L=I.copy(); sac=ss(.42,.50,t); gx=26*(1-sac)-1*sac+1.2*np.sin(t*9)*.6; gy=3*(1-sac)-1
    bl=max(pulse(t,.46,.065),pulse(t,1.72,.06)); sq=.10+.20*ss(.9,1.5,t); k=min(1,max(bl*1.08,sq))
    eye(L,UN,LN,(414,622),23,gx,gy,1,k,(66,120,186)); eye(L,UF,LF,(156,645),17,gx*.62,gy,1,k,(60,110,172)); return L
hC=1-ss(1150,1430,yy+(xx-600)*.10)
def frame(t,T=2.4):
    z=1.0+.0*t; px=-30*t
    F=np.empty((H,W,3),'f4'); M=np.float32([[1,0,-60+px*.6],[0,1,-60+10*t]]); F=cv2.warpAffine(PL,M,(W,H),flags=1,borderMode=1)
    F=warp(F,xx,yy+4*np.sin(xx/37.+t*7)*np.abs(np.sin(xx/90.+t*5))*ss(560,700,yy))
    for x,y,r,p,f in bk:
        a=.5+.5*np.sin(p+f*t*2); x_,y_=int(x-60+px*.6),int(y-60)
        if a>.3 and 20<x_<W-20: o=F.copy()[y_-20:y_+21,x_-20:x_+21]; cv2.circle(o,(20,20),int(r),(255,240,215),-1,16); F[y_-20:y_+21,x_-20:x_+21]=F[y_-20:y_+21,x_-20:x_+21]*(1-.45*a)+o*.45*a
    L=face(t); br=.5-.5*np.cos(2*np.pi*(.62*t+.1)); rot=.022*ss(.38,.75,t)-.03*ss(1.2,2.2,t); c,s=np.cos(rot),np.sin(rot); hx,hy=700,1330; w=hC
    dx=-9*ss(.38,.75,t)-16*ss(1.2,2.3,t); dy=4*ss(1.2,2.3,t); mx,my=xx-dx*w,yy-dy*w; rx=hx+(mx-hx)*c+(my-hy)*s; ry=hy-(mx-hx)*s+(my-hy)*c; mx=mx*(1-w)+rx*w; my=my*(1-w)+ry*w
    my=my+br*15*ss(1380,1650,yy); mx=mx-br*6*np.clip((xx-560)/500,-1,1)*ss(1380,1650,yy)
    sw=np.sin(np.pi*np.clip((t-1.0)/.42,0,1))**2; cl=ss(.8,1.0,t)*(1-ss(1.45,1.7,t))+ss(1.75,2.0,t); bw=ss(.85,1.4,t); fl=.5+.5*np.sin(2*np.pi*.62*t+1.2)
    for x,y,sx,sy,ax,ay in [(430,1370,70,85,0,-34*sw),(690,1010,75,95,9*cl,-4*cl),(230,985,95,36,3*cl,-5*cl+0*sw),(180,1010,100,30,0,-4*sw),(420,525,170,42,-5*bw,9*bw),(150,560,70,40,2*bw,7*bw),(250,800,45,34,5*fl,-3*fl),(860,1010,90,120,3*cl,0)]:
        q=bump(x,y,sx,sy); mx=mx-ax*q; my=my-ay*q
    L=warp(L,mx,my); a=warp(A,mx,my); F=over(F,L,a)
    z=1.04+.30*(.55*ss(.35,1.0,t)+.45*np.clip(t/T,0,1)); M=np.float32([[z,0,(1-z)*330],[0,z,(1-z)*640]]); F=cv2.warpAffine(F,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=1)
    return np.clip(F,0,255).astype('u1')
if __name__=='__main__': cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(frame(float(v)),None,fx=.45,fy=.45,interpolation=3) for v in sys.argv[1:]]))
