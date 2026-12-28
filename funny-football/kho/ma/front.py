"""Front-view figures with jointed arms, cut from Gemini's drawings: nothing is swapped while an arm moves."""
import cv2,numpy as np
from eng import Sp,draw,ss,head
D=np.pi/180
def ld(n): return cv2.imread(f'cut/{n}.png',-1)[...,[2,1,0,3]].copy()
def nosky(a,X):
    """sky left between fingers"""
    p=a[...,:3].astype(int); m=((p[...,2]>p[...,0]+6)&(p[...,2]>150)).astype('u1'); m[:,X[0]:X[1]]=0; a[cv2.dilate(m,np.ones((7,7)))>0,3]=0; return a
def poly(sh,P): m=np.zeros(sh[:2],'u1'); cv2.fillPoly(m,[np.array(P,int)],1); return m>0
def disc(sh,c,r): Y,X=np.ogrid[:sh[0],:sh[1]]; return (X-c[0])**2+(Y-c[1])**2<r*r
class Front:
    """arms {k:(polygon, shoulder, elbow, cap r shoulder, cap r elbow)}; angles in degrees from the drawn pose, + = clockwise on the screen"""
    def __init__(s,a,arms,body=None,patch=None,crest=(0,0,1,1),skin=None):
        s.skin=skin; C=np.zeros(a.shape[:2],bool); C[crest[1]:crest[3],crest[0]:crest[2]]=1
        s.patch=patch
        s.A={}; k=np.ones(a.shape[:2],bool); s.sh=a.shape
        for n,(P,S,E,rs,re) in arms.items():
            m=poly(a.shape,P); S,E=np.array(S,float),np.array(E,float); u=(E-S)/np.hypot(*(E-S)); Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; far=((X-E[0])*u[0]+(Y-E[1])*u[1])>0
            U=a.copy(); U[~((m&(~far|disc(a.shape,E,re)))|disc(a.shape,S,rs))|C,3]=0; F=a.copy(); F[~(m&(far|disc(a.shape,E,re))),3]=0; s.A[n]=(Sp(U,-S),Sp(F,-E),S,E); k&=~m|disc(a.shape,S,rs*.8)|C
        s.B=[]
        for b in ([a]+(body or [])): b=b.copy(); b[~k,3]=0; s.B.append(b)
        s.B=[Sp(b,(0,0)) for b in s.B]
    def __call__(s,F,z,x,y,px,py,ang={},rot=0,b=0,pose=None,order=(),dark=1.):
        """figure point (px,py) on screen point (x,y), the whole figure turned by rot round it; ang {arm:(shoulder,elbow)}; arms named in order are drawn BEHIND the body"""
        c,q=np.cos(rot),np.sin(rot); at=lambda p:np.array([x,y])+z*np.array([c*(p[0]-px)-q*(p[1]-py),q*(p[0]-px)+c*(p[1]-py)])
        def arm(n):
            U,Fo,S,E=s.A[n]; a1,a2=ang.get(n,(0,0)); r1=rot+a1*D; e=E-S; o=at(S); el=o+z*np.array([np.cos(r1)*e[0]-np.sin(r1)*e[1],np.sin(r1)*e[0]+np.cos(r1)*e[1]])
            if s.skin: c0=tuple(int(v) for v in np.rint(el)); cv2.circle(F,c0,int(s.skin[1]*z+3),(22,18,20),-1,cv2.LINE_AA); cv2.circle(F,c0,int(s.skin[1]*z-2),s.skin[0],-1,cv2.LINE_AA)
            draw(F,Fo,z,el[0],el[1],rot=r1+a2*D,dark=dark); draw(F,U,z,o[0],o[1],rot=r1,dark=dark)
        for n in s.A:
            if n in order: arm(n)
        if s.patch:
            col,L=s.patch
            for (p,r) in L: c0=tuple(int(v) for v in np.rint(at(p))); cv2.circle(F,c0,int(r*z+3),(22,18,20),-1,cv2.LINE_AA); cv2.circle(F,c0,int(r*z-3),col,-1,cv2.LINE_AA)
        o=at((0,0)); draw(F,s.B[b],z,o[0],o[1],rot=rot,pose=pose,dark=dark)
        for n in s.A:
            if n not in order: arm(n)
def ronaldo():
    a=nosky(ld('S33_4'),(430,1190)); b=ld('S33_0'); g=lambda i:cv2.cvtColor(i[...,:3],cv2.COLOR_RGB2GRAY); T=g(a)[600:900,720:1000]; r=cv2.matchTemplate(g(b),T,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r); dx,dy=p[0]-720,p[1]-600; print('kiss head',round(v,2),dx,dy)
    h,w=a.shape[:2]; q=cv2.warpAffine(b,np.float32([[1,0,-dx],[0,1,-dy]]),(w,h)); m=poly(a.shape,[(600,-5),(1060,-5),(1060,430),(940,500),(945,560),(880,625),(735,560),(715,490),(640,440)]); k=a.copy(); k[m]=q[m]; k[:470,600:1060][~m[:470,600:1060]]=0 if False else k[:470,600:1060][~m[:470,600:1060]]
    return Front(a,dict(L=([(-5,-5),(300,-5),(590,440),(590,500),(603,692),(430,760),(-5,700)],(655,592),(400,512),92,72),R=([(1617,-5),(1330,-5),(1025,440),(1015,500),(1030,690),(1200,700),(1620,560)],(975,592),(1225,520),88,70)),None,((138,26,44),[((655,592),84),((975,592),84),((690,660),70),((950,660),70)]),(925,600,1012,720),((226,160,112),60))
def redden(a,k):
    """skin of the head and neck goes red, k 0..1"""
    b=a.copy(); r,g,bl=[a[...,i].astype(int) for i in range(3)]; Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; m=((r>g+18)&(g>=bl-25)&(r>150)&(Y<690)&(X>640)&(X<1300)).astype('f4'); m=cv2.GaussianBlur(m,(0,0),2)*k
    for i,q in enumerate((.97,.60,.56)): b[...,i]=np.clip(a[...,i]*(1-m*(1-q)),0,255).astype('u1')
    return b
def rooney(n=20):
    a=nosky(ld('S35_2'),(300,1260)); bs=[redden(a,i/n) for i in range(1,n+1)]
    return Front(a,dict(L=([(-5,1180),(-5,700),(250,700),(440,560),(520,560),(478,900),(478,960),(330,1180)],(500,680),(345,850),88,78),R=([(1696,1180),(1696,800),(1270,740),(1150,600),(1110,700),(1090,930),(1150,960),(1300,1180)],(1125,725),(1275,905),88,78)),bs,((250,250,252),[((512,690),112),((535,650),92),((1105,740),100),((560,830),90),((1050,850),80)]),(985,715,1090,850),((240,190,170),80))
if __name__=='__main__':
    R=ronaldo(); W_=rooney(); L=[]
    P=[(R,{},0),(R,dict(L=(-25,-20),R=(28,25)),0),(R,dict(L=(20,25),R=(-20,-25)),0),(R,dict(L=(8,5),R=(-55,-10)),0),(R,dict(L=(0,0),R=(-62,8)),0),(W_,{},0),(W_,dict(L=(-20,-10),R=(20,15)),6),(W_,dict(L=(10,10),R=(-60,-40)),12),(W_,dict(L=(18,12),R=(-75,-25)),18),(W_,dict(L=(25,30),R=(-40,-20)),20)]
    for O,g,b in P:
        F=np.full((1920,1080,3),(120,180,110),'u1'); O(F,.62,540,1100,800,700,g,b=b); L.append(cv2.resize(F[460:1560],(432,440),interpolation=3))
    cv2.imwrite('t.jpg',np.vstack([np.hstack(L[:5]),np.hstack(L[5:])])[...,::-1])
