"""Bounou 37 as he was in the final: black kit, pale gloves and boots, thick curly dark-brown hair, no beard. One front drawing on bones (thu_mon.py) + five faces."""
from ao import *; from khau import lum,_depth
from thu_mon79 import ThuMon,Z
HEAD={0:(455,0,695,228),1:(40,0,325,290),2:(580,0,820,215),3:(170,0,440,290),4:(980,0,1240,155),5:(530,0,770,300)}
CRE={0:[(660,400,66),(396,636,48),(756,623,46),(575,490,66)],1:[(373,348,66),(615,653,50),(676,390,52),(372,455,66)],3:[(450,441,66),(296,935,60),(395,530,70)],5:[(763,417,66),(556,882,54),(830,855,54),(690,500,70)]}
def bou(i):
    a=rd(f'S32_{i}'); q=a[...,:3].astype(int); a[cv2.dilate(((q[...,2]>q[...,0]+16)&(q[...,2]>185)&(a[...,3]>0)).astype('u1'),np.ones((5,5)))>0,3]=0; h,w=a.shape[:2]; Y,X=np.mgrid[:h,:w]
    ct,_=cv2.findContours((a[...,3]>120).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); full=np.zeros((h,w),'u1'); cv2.drawContours(full,ct,-1,1,-1); full=cv2.erode(full,np.ones((5,5)))>0
    for x,y,r in CRE[i]: a[(np.hypot(X-x,Y-y)<r)&full,3]=255
    c=a[...,:3].astype(int); L=lum(a); sat=c.max(2)-c.min(2); d=_depth(a)
    hd=np.zeros((h,w),bool); x0,y0,x1,y1=HEAD[i]; hd[y0:y1,x0:x1]=1; boot={0:Y>.88*h,1:X>.86*w,3:Y>.79*h,5:Y>.91*h}[i]
    sk=(c[...,0]-c[...,2]>45)&(c[...,0]>150); cr=np.zeros((h,w),bool)
    for x,y,r in CRE[i]: cr|=np.hypot(X-x,Y-y)<r
    cr&=(d>9)&~(sk&(c[...,1]>140)); cr|=cv2.dilate((cr&(sat>40)).astype('u1'),np.ones((7,7)))>0
    grey=(sat<30)&(L>30)&(L<236)&(c[...,2]>=c[...,0]-4)&~boot; neckline={0:225,1:270,3:290,5:300}[i]; grey&=~(hd&(Y<neckline-55)); grey&=~(hd&(L<100)&(Y<neckline-10))
    o=a[...,:3].astype(float); f=np.where(L>112,.62+.42*np.clip((L-112)/56.,0,1),.80*np.clip(L/42.,.5,1.35)); K=np.array([46,47,55.]); a[cr&(d>9),3]=255; hole=np.zeros((h,w),bool)
    for x,y,r in CRE[i]: hole|=(np.hypot(X-x,Y-y)<r)&full
    cr|=hole&(a[...,3]<250); a[hole,3]=255; o[grey]=(K*f[...,None])[grey]; o[cr]=K
    b=boot&(L>26)&(sat<40); o[b]=(np.array([222,208,180.])*np.clip(.66+.34*(L-26)/40.,.66,1.1)[...,None])[b]
    if i in(0,1,5):                                                                 # shaven: the stubble goes back to skin
        bx={0:(488,214,662,312),1:(170,200,318,322),5:(610,205,775,335)}[i]; s=(X>bx[0])&(X<bx[2])&(Y>bx[1])&(Y<bx[3])&(sat>12)&(c[...,0]>c[...,2]+12)&(L>80)&(L<206)&(sat<88); s=cv2.GaussianBlur(cv2.morphologyEx(s.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5))).astype('f4'),(0,0),2)[...,None]*.85; o=o*(1-s)+np.array([226,166,128.])*s
    a[...,:3]=np.clip(o,0,255).astype('u1'); return a
def crest(a,x,y,z,ang=0,puma=None):
    """white Al-Hilal crest and Puma cat, much simplified; the red patch of the photos"""
    R=[]; T=np.zeros(a.shape[:2],'f4'); P=lambda p,ox,oy,k: np.int32(np.array(p)*k+[ox,oy])
    cv2.ellipse(T,(x,y),(int(z*.42),int(z*.5)),0,0,360,1,-1,cv2.LINE_AA); cv2.ellipse(T,(x,y),(int(z*.33),int(z*.41)),0,0,360,0,-1,cv2.LINE_AA); cv2.circle(T,(x,y),int(z*.27),1,-1,cv2.LINE_AA); cv2.circle(T,(int(x+z*.11),int(y-z*.03)),int(z*.21),0,-1,cv2.LINE_AA); cv2.circle(T,(int(x+z*.12),int(y+z*.0)),int(z*.08),1,-1,cv2.LINE_AA); R.append((T,np.array([250,250,250.])))
    if puma: px,py,k=puma; T=np.zeros(a.shape[:2],'f4'); cv2.fillPoly(T,[P([(-1,.35),(-.55,.05),(-.1,-.05),(.45,-.42),(.62,-.62),(.72,-.45),(.95,-.42),(.8,-.2),(.5,-.05),(.75,.2),(.5,.18),(.2,.12),(-.1,.25),(-.3,.62),(-.42,.6),(-.35,.25),(-.65,.3),(-.95,.5)],px,py,k)],1,cv2.LINE_AA); R.append((T,np.array([250,250,250.])))
    return put(a,R)
def curls(h,cx,cy,rx,ry,a0=188,a1=352,seed=3,face=None):
    """thick curls over the drawn hair. h rgba with room above; the curls lie on an arc round the skull"""
    g=np.random.default_rng(seed); O=h.copy(); C=[]
    for row,(k,n,r) in enumerate(((1.0,9,27),(.84,8,27),(.62,6,26))):
        for j in range(n): t=np.radians(a0+(a1-a0)*(j+.5*(row%2))/(n-1)); C.append((cx+rx*k*np.cos(t)+g.uniform(-7,7),cy+ry*k*np.sin(t)+g.uniform(-7,7),r*g.uniform(.78,1.2)))
    if face is not None: C=[c for c in C if not face[int(np.clip(c[1]+c[2]*.4,0,h.shape[0]-1)),int(np.clip(c[0],0,h.shape[1]-1))]]
    def cir(col,dr):
        for x,y,r in C: cv2.circle(O,(int(x*16),int(y*16)),int((r+dr)*16),col+(255,),-1,cv2.LINE_AA,4)
    cir((14,11,12),5); cir((44,31,27),0)
    for x,y,r in C: s=g.uniform(0,360); cv2.ellipse(O,(int(x),int(y)),(int(r*.62),int(r*.55)),s,20,250,(18,13,13,255),3,cv2.LINE_AA); cv2.ellipse(O,(int(x-3),int(y-4)),(int(r*.55),int(r*.5)),0,200,275,(92,66,54,255),3,cv2.LINE_AA)
    return O
UPAD=60
def heads():
    a=bou(0); y,x=np.mgrid[:a.shape[0],:a.shape[1]]; h=a[:330].copy(); X,Y=x[:330],y[:330]; c=h[...,:3].astype(int); sk=(c[...,0]-c[...,2]>45)
    h[(np.abs(X-575)>126-0*(Y>0))]=0; jaw=(Y>232)&~sk&(Y>232+0*X); cloth=(c.max(2)-c.min(2)<16)&(Y>228)&(np.abs(X-575)>0)
    ok=np.zeros(h.shape[:2],'u1'); cv2.fillPoly(ok,[np.int32([(445,0),(705,0),(705,228),(664,236),(655,262),(648,272),(609,308),(575,318),(541,308),(502,272),(494,262),(485,236),(445,228)])],1,cv2.LINE_AA); h[ok==0]=0; h[(Y>226)&(c.max(2)-c.min(2)<34)&(np.abs(X-575)>58+np.maximum(0,(300-Y))*.35)]=0
    M=np.vstack([np.zeros((UPAD,)+h.shape[1:],'u1'),h]); M=curls(M,575,UPAD+92,104,96)
    D=M.copy(); eye=np.zeros(D.shape[:2],'u1'); E=[[(511,171),(518,163),(530,160),(546,162),(554,172),(548,181),(535,185),(522,182)],[(596,170),(605,162),(622,159),(636,165),(640,171),(630,182),(615,185),(603,181)]]; [cv2.fillPoly(eye,[np.int32(np.array(e)*16+[0,UPAD*16])],1,cv2.LINE_8,4) for e in E]; big=cv2.resize(D,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); eb=cv2.resize(eye*255,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)>127
    big[eb]=(250,250,246,255); z=np.zeros_like(big); y0=UPAD*4
    for cx in(529,611): cv2.circle(big,(cx*4,180*4+y0),36,(24,17,16,255),-1,cv2.LINE_AA); cv2.circle(big,(cx*4-9,177*4+y0),8,(236,236,236,255),-1,cv2.LINE_AA)
    lid=np.zeros(eb.shape,'u1'); cv2.rectangle(lid,(500*4,150*4+y0),(650*4,int(168.5*4)+y0),1,-1); big[eb&(lid>0)]=(214,154,116,255); cv2.line(big,(513*4,170*4+y0),(552*4,169*4+y0),(20,15,16,255),9,cv2.LINE_AA); cv2.line(big,(598*4,169*4+y0),(638*4,170*4+y0),(20,15,16,255),9,cv2.LINE_AA)
    k4=cv2.resize(cv2.imread('/dev/null') if 0 else big,(D.shape[1],D.shape[0]),interpolation=cv2.INTER_AREA); ne=cv2.dilate(eye,np.ones((9,9)))>0; D[ne]=k4[ne]
    b=bou(1); q=b[:310].copy(); Y,X=np.mgrid[:310,:b.shape[1]]; ok=np.zeros(q.shape[:2],'u1'); cv2.fillPoly(ok,[np.int32([(40,0),(326,0),(326,140),(312,215),(308,290),(296,318),(200,318),(140,285),(100,240),(40,210)])],1); q[ok==0]=0; c=q[...,:3].astype(int); q=q[:,:330]
    R=np.vstack([np.zeros((UPAD,)+q.shape[1:],'u1'),q]); R=curls(R,165,UPAD+96,112,98,150,338,5)
    e=bou(5); q=e[:345,500:790].copy(); ok=np.zeros(q.shape[:2],'u1'); cv2.fillPoly(ok,[np.int32([(30,0),(288,0),(288,190),(268,250),(256,286),(238,310),(222,340),(170,342),(110,290),(80,235),(20,220)])],1); q[ok==0]=0; S=cv2.copyMakeBorder(q,UPAD,0,40,20,cv2.BORDER_CONSTANT,value=0); S=curls(S,190,UPAD+92,112,98,150,342,7)
    return dict(D=(D,(575,325+UPAD)),M=(M,(575,325+UPAD)),R=(R,(166,310+UPAD)),S=(S,(175,322+UPAD)))
def body():
    a=bou(0); a=crest(a,655,392,74,puma=(500,392,34)); a=put(a,[(lambda T:(cv2.ellipse(T,(578,392),(20,14),0,0,360,1,-1,cv2.LINE_AA),np.array([214,36,44.])))(np.zeros(a.shape[:2],'f4'))]); a=put(a,text(a.shape,[('37',752,622,78,28,(250,250,250))])); a=crest(a,392,636,50)
    T=np.zeros(a.shape[:2],'f4'); cv2.fillPoly(T,[np.int32([(292,372),(326,340),(346,366),(312,400)])],1,cv2.LINE_AA); a=put(a,[(T,np.array([206,164,64.]))]); T=np.zeros(a.shape[:2],'f4'); cv2.fillPoly(T,[np.int32([(301,372),(325,351),(337,366),(313,389)])],1,cv2.LINE_AA); a=put(a,[(T,np.array([20,22,26.]))])
    y,x=np.mgrid[:a.shape[0],:a.shape[1]]; c=a[...,:3].astype(int); sk=(c[...,0]-c[...,2]>45); hd=(y<332)&(np.abs(x-575)<130); cloth=(c.max(2)-c.min(2)<16)&(y>222)&(c.max(2)>26); keep=cv2.dilate(cloth.astype('u1'),np.ones((9,9)))>0; keep&=(y>222)&~sk; a[hd&~keep]=0; m=cv2.morphologyEx((a[...,3]>200).astype('u1'),cv2.MORPH_CLOSE,np.ones((25,25)))>0; m&=(a[...,3]<200)&hd&(y>250); a[m]=(204,142,108,255); T=np.zeros(a.shape[:2],'u1'); [cv2.fillPoly(a,[np.int32([(575+q*92,236),(575+q*52,236),(575+q*44,292),(575+q*66,300)])],(38,39,46,255)) for q in(-1,1)]; cv2.ellipse(T,(575,288),(59,47),0,0,180,1,-1); cv2.rectangle(T,(516,250),(634,290),1,-1); a[(T>0)]=(204,142,108,255); a[(y<237)&(np.abs(x-575)<112)]=0; return a
def red(h,k=.42):
    """the same face, gone red"""
    h=h.copy(); c=h[...,:3].astype(float); sk=(c[...,0]-c[...,2]>45)&(c[...,0]>120); f=np.where(sk,k,0.)[...,None]; h[...,:3]=(c*(1-f)+np.array([226,66,48.])*np.clip(c[...,:1]/235.,.5,1.05)*f).clip(0,255).astype('u1'); return h
def nham(M,mo):
    """front face with the eyes shut; mo: size of the open mouth (yawn 1, pain .55)"""
    from mat import skin,bez,fill,line,Z as Q
    a=cv2.resize(M,None,fx=Q,fy=Q,interpolation=cv2.INTER_CUBIC); al=a[...,3].copy(); a=a[...,[2,1,0,3]].copy().copy()
    for cx in(529,611): skin(a,cx,239,31,15,((132,170,226),(134,172,228)))
    skin(a,574,322,44,24,((122,158,214),(122,158,214)))
    for cx,s in((529,1),(611,-1)):
        if mo>.8: line(a,bez((cx-24,238),(cx,250),(cx+24,238)),5)
        else: line(a,bez((cx-s*22,228),(cx,236),(cx+s*20,242)),5); line(a,bez((cx-s*22,252),(cx,248),(cx+s*20,242)),5)
    w,h=26+8*(mo>.8),34*mo+4; t=np.linspace(0,2*np.pi,40); E=lambda x,y,p,q:np.stack([x+p*np.cos(t),y+q*np.sin(t)],1); y=326; fill(a,E(575,y,w,h),(30,18,66)); fill(a,E(575,y+h*.5,w*.62,h*.4),(92,92,214)); fill(a,np.array([(575-w*.7,y-h*.72),(575+w*.7,y-h*.72),(575+w*.62,y-h*.45),(575-w*.62,y-h*.45)]),(244,248,250)); e=E(575,y,w,h); [cv2.line(a,tuple(np.int32(e[i]*Q*16)),tuple(np.int32(e[i+1]*Q*16)),(16,17,22,255),4*Q,cv2.LINE_AA,4) for i in range(39)]
    a=a[...,[2,1,0,3]]; a[...,3]=al; return cv2.resize(a,(M.shape[1],M.shape[0]),interpolation=cv2.INTER_AREA)
def rig(k=1.,g=30):
    B=body(); H=heads(); z=.95; fl=lambda t:(t[0][:,::-1].copy(),(t[0].shape[1]-t[1][0],t[1][1])); r=H['R']; s=H['S']; M=H['M']
    rd_=red(s[0]); ng={n:(lambda h:ThuMon(B,{q:(h,M[1],z) for q in 'MLR'},k,g))(nham(M[0],v)) for n,v in (('ngap',1.),('dau',.55))}; return {**ng,'do':ThuMon(B,{'M':(rd_,s[1],z),'R':(rd_,s[1],z),'L':(rd_[:,::-1].copy(),(rd_.shape[1]-s[1][0],s[1][1]),z)},k,g),'nhin':ThuMon(B,{'M':H['D']+(z,),'R':r+(z,),'L':fl(r)+(z,)},k,g),'go':ThuMon(B,{'M':M+(z,),'R':r+(z,),'L':fl(r)+(z,)},k,g),'het':ThuMon(B,{'M':s+(z,),'R':s+(z,),'L':fl(s)+(z,)},k,g)}
if __name__=='__main__':
    import time; R=rig(); L=[]
    for w,p in (('go',{}),('go',dict(v=.8,px=60,py=40,UL=20,FL=40,UR=-20,FR=-50)),('het',dict(UL=60,UR=-60,FL=40,FR=-40,lx=40,rx=-40,py=-30)),('go',dict(px=440,py=120,b=92,h=-34,v=1,w=1,UL=110,FL=24,UR=-92,FR=-6,TL=2,SL=16,TR=22,SR=22,san=0)),('go',dict(py=190,UL=-20,UR=20,lx=-30,rx=30))):
        F=np.full((1300,1300,3),(150,170,200),'u1'); t=time.time(); R[w].draw(F,600,1230,.95,p); print(time.time()-t); L.append(cv2.resize(F,(640,640),interpolation=3))
    F=np.full((1300,1300,3),(150,170,200),'u1'); R['go'].draw(F,650,2600,2.2,{}); L.append(F[200:1100,200:1100]); L[-1]=cv2.resize(L[-1],(640,640)); cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(L[:3]),np.hstack(L[3:])])[...,::-1])
