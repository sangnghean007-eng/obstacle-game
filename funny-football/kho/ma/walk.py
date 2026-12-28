from eng import *
def mask(a,P,grow=0):
    m=np.zeros(a.shape[:2],'u1'); cv2.fillPoly(m,[np.array(P)],255); r=a.copy(); r[...,3]=np.minimum(r[...,3],m); return r
A1,_=load('S5_1',(0,0)); A2,_=load('S5_2',(0,0))
NEAR=[(150,583),(292,627),(268,665),(262,700),(130,1000),(-5,1000),(-5,780)]; FAR=[(622,602),(727,538),(800,700),(800,1010),(640,1010),(655,850),(626,700)]
def without(a,Ps):
    m=np.zeros(a.shape[:2],'u1'); [cv2.fillPoly(m,[np.array(P)],255) for P in Ps]; r=a.copy(); r[m>0,3]=0; return r
body=without(A1,[NEAR,FAR]); hem=np.array([(0,0),(805,0),(805,935),(632,935),(560,948),(450,952),(330,944),(268,930),(0,930)]); body=mask(body,hem)
narm,farm=mask(A1,NEAR),mask(A1,FAR); sleeve=mask(A1,[(140,400),(300,400),(330,500),(292,620),(152,584)])
LEG=[(100,940),(400,940),(395,980),(345,1235),(345,1262),(312,1340),(318,1420),(330,1500),(350,1700),(350,1842),(40,1842),(40,1690),(170,1500),(170,1360),(145,1262),(100,1240)]
leg=mask(A2,LEG); q=leg[:1000]; q[cv2.dilate((q[...,0]>150).astype('u1')*(np.arange(1000)[:,None]<985).astype('u1'),np.ones((13,13)))*(~((q[...,0]>q[...,1]+60)))>0,3]=0; far=leg.copy(); p=far[:1262,...,:3]; t=(p.max(2)>52)&(np.arange(1262)[:,None]<1248)&~((p[...,0]>150)&(p[...,1]>110)&(p[...,1]<215)&(np.arange(1262)[:,None]>1225)); p[t]=(36,52,88)
HIP,KNEE,ANK=np.array([262.,960]),np.array([240.,1335]),np.array([285.,1690])
def disc(a,c,r,below):                                                    # keep one side of a joint plus a round cap so the bend stays closed
    Y,X=np.ogrid[:a.shape[0],:a.shape[1]]; k=((Y>=c[1]) if below else (Y<=c[1]))|((X-c[0])**2+(Y-c[1])**2<r*r); r_=a.copy(); r_[~k,3]=0; return r_
def parts(a): th=disc(a,KNEE,70,False); lo=disc(a,KNEE,70,True); sh=disc(lo,ANK,46,False); ft=disc(lo,ANK,46,True); return [Sp(x) for x in (th,sh,ft)]
PL,PR=parts(leg),parts(far); Sb,Sn,Sf,Ss=[Sp(x) for x in (body,narm,farm,sleeve)]
rot=lambda v,a:np.array([v[0]*np.cos(a)-v[1]*np.sin(a),v[0]*np.sin(a)+v[1]*np.cos(a)])
D=np.pi/180; bmp=lambda f,c,w:sum(np.exp(-((f-c+k)/w)**2) for k in (-1,0,1))
def ang(f):
    f%=1; th=(21*np.cos(2*np.pi*f)+2+6*bmp(f,.84,.10))*D; kn=(5+10*bmp(f,.14,.07)+48*bmp(f,.72,.115))*D; ft=(-9*bmp(f,.0,.06)+30*bmp(f,.60,.085)+10*bmp(f,.75,.08))*D; return th,kn,ft
TOE,HEEL=np.array([75.,1832]),np.array([325.,1828])
def fk(f):
    th,kn,ft=ang(f); k=rot(KNEE-HIP,th); a=k+rot(ANK-KNEE,th-kn); g=th-kn-ft+ (0); tt=a+rot(TOE-ANK,g); h=a+rot(HEEL-ANK,g); return th,th-kn,g,k,a,tt,h
def solve(n=400):                                                         # how far the body moves while a foot stands still
    xs=[0]; 
    for i in range(n):
        f0,f1=i/n,(i+1)/n; best=max((0,.5),key=lambda o:max(fk(f0+o)[5][1],fk(f0+o)[6][1])); j=5 if fk(f0+best)[5][1]>fk(f0+best)[6][1] else 6; xs.append(xs[-1]+(fk(f1+best)[j][0]-fk(f0+best)[j][0]))
    return np.array(xs)
TR=solve()
def adv(f): return np.interp(f%1,np.linspace(0,1,len(TR)),TR)+np.floor(f)*TR[-1]
def _low(f): L,R=fk(f),fk(f+.5); return max(L[5][1],L[6][1],R[5][1],R[6][1])
def _sm(v,s): k=np.exp(-.5*(np.arange(-60,61)/s)**2); k/=k.sum(); return np.convolve(np.r_[v[-60:],v,v[:60]],k,'valid')
_N=400; LOW=_sm(np.array([_low(i/_N) for i in range(_N)]),13); DV=_sm(np.diff(TR),13); TR=np.r_[0,np.cumsum(DV)]*TR[-1]/DV.sum()      # hips glide: no kink when the weight changes foot
def part(F,sp,o,p,s,a,piv): q=o+s*np.array(p); r=-rot(np.array(piv),a)*s+q; draw(F,sp,s,r[0],r[1],rot=a)
def walker(F,x,yg,s,f,rate=1.):
    """f = cycle position (1 = two steps); hips at x, soles on yg"""
    L,R_=fk(f),fk(f+.5); low=np.interp(f%1,np.arange(_N+1)/_N,np.r_[LOW,LOW[0]]); o=np.array([x,yg-(low-30)*s]); sw=np.cos(2*np.pi*f)   # near leg forward: near arm back
    def lg(P,q,dx): h=o+np.array([dx*s,-30*s]); part(F,P[0],h,(0,0),s,q[0],HIP); part(F,P[1],h,q[3],s,q[1],KNEE); part(F,P[2],h,q[4],s,q[2],ANK)
    U=np.array([410.,960]); w=.012*np.sin(4*np.pi*f)
    def up(sp,piv=None,a=0):
        if piv is None: part(F,sp,o,(0,0),s,w,U)
        else: part(F,sp,o,rot(np.array(piv)-U,w),s,w+a,piv)
    def ub(sp): part(F,sp,o,(0,0),s,w,U)
    up(Sf,(680,560),(6-15*sw)*D)
    # far leg, then near leg, both under the shirt
    def th(P,q,dx): lg(P,q,dx)
    th(PR,R_,28); th(PL,L,-22); ub(Sb); up(Sn,(222,590),(-16-17*sw)*D); ub(Ss)
if __name__=='__main__':
    T=[]
    for i in range(16):
        F=np.full((1920,1080,3),(90,150,80),"u1"); walker(F,300,880,.45,i/16); T.append(F[:900,:560])
    cv2.imwrite('t.jpg',np.vstack([np.hstack(T[:8]),np.hstack(T[8:])])[...,::-1]); print(TR[-1])
