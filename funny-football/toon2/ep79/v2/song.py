import cv2,numpy as np,subprocess,sys
from multiprocessing import Pool
cv2.setNumThreads(1); W,H=1080,1920; FPS=30; T=5.2
exec(open('mask.py').read().split("FG=[(")[0].replace("I=cv2.imread","I=cv2.imread"))
rng=np.random.default_rng(3)
def poly(P,b=1.2):
    m=np.zeros((H,W),'f4'); cv2.fillPoly(m,[np.int32(np.array(P)*8)],1,cv2.LINE_AA,3); return cv2.GaussianBlur(m,(0,0),b)
fg=cv2.imread('m_fg.png',0)
hair=np.zeros_like(fg); cv2.fillPoly(hair,[np.int32([(700,430),(1080,430),(1080,820),(1040,800),(1000,560),(720,540)])],1)
fgd=np.where((cv2.dilate(fg,np.ones((9,9)))>0)&(hair>0)&(I.min(2)>95),255,fg)    # keep the rim light on the hair
fgA=cv2.GaussianBlur(cv2.erode(fgd,np.ones((3,3))).astype('f4')/255,(0,0),.9)
RP=[(705,532),(706,470),(760,425),(880,425),(1000,440),(1080,500),(1080,1920),(456,1920),(522,1755),(644,1611),(689,1483),(683,1467),(717,1383),(739,1289),(753,1276),(741,1212),(760,1142),(804,1072),(868,1022),(887,1000),(836,933),(817,889),(702,881),(679,850),(682,812),(697,789),(681,777),(678,751),(700,716),(662,704),(657,688),(694,627),(682,611)]
M2P=[(530,820),(560,750),(640,715),(720,740),(1000,900),(900,1030),(800,1100),(760,1250),(740,1300),(680,1480),(640,1640),(600,1700),(640,1560),(650,1500),(660,1370),(648,1290),(655,1190),(613,1173),(592,1142),(583,1092),(577,1064),(551,1057),(538,1034),(549,958),(557,906),(541,901),(513,869),(516,837)]
mR=poly(RP)*fgA; m2=poly(M2P)*fgA*(1-mR); m1=np.clip(fgA-np.maximum(mR,m2),0,1)
core=cv2.morphologyEx((m1>.5).astype('u1'),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(19,19))); n_,l_,s_,_=cv2.connectedComponentsWithStats(core); core=(l_==1+np.argmax(s_[1:,4])).astype('u1')
left_=np.where(cv2.dilate(core,cv2.getStructuringElement(2,(9,9)))>0,0,m1)*((yy0:=np.mgrid[0:H,0:W][0])<1200); toR=(np.mgrid[0:H,0:W][1]>610)&(yy0<840)
mR=np.where(toR,np.maximum(mR,left_),mR); m2=np.where(~toR&(np.mgrid[0:H,0:W][1]>500),np.maximum(m2,left_),m2); m1=np.clip(fgA-np.maximum(mR,m2),0,1)

def fill(img,known,grow=26):
    k=cv2.erode((known>.9).astype('u1'),np.ones((13,13))); d=cv2.dilate(k,np.ones((grow*2+1,)*2))
    hole=((d>0)&(k==0)).astype('u1'); r=cv2.resize(img,None,fx=.5,fy=.5,interpolation=3); h=cv2.resize(hole,(W//2,H//2),interpolation=0)
    q=cv2.resize(cv2.inpaint(r,h,5,cv2.INPAINT_TELEA),(W,H),interpolation=2); o=img.copy(); q=q*np.clip(1-.045*cv2.distanceTransform(1-k,cv2.DIST_L2,5),.42,1)[...,None]; w=cv2.GaussianBlur((hole*(known<.6)).astype('f4'),(0,0),.8)[...,None]; return (o*(1-w)+q*w).astype('u1')
def dist(m): return cv2.distanceTransform((m<=.5).astype('u1'),cv2.DIST_L2,5)
bgm=1-fgA
e1=((dist(m1)<np.minimum(dist(bgm),24))&(np.maximum(m2,mR)>.02)).astype('f4'); e2=((dist(m2)<np.minimum(dist(bgm),dist(m1)))&(dist(m2)<24)&(mR>.02)).astype('f4')
_y,_x=np.mgrid[0:H,0:W]; e1=np.maximum(e1,((_x>480)&(_x<590)&(_y>858)&(_y<1110)&(m2>.02)&(dist(m1)<34)).astype('f4'))
L1=fill(I,m1,36); _w=((_x>470)&(_x<600)&(_y>840)&(_y<1110)&(m1<.6))[...,None]; L1=np.where(_w,np.minimum(L1,np.array([26,38,62])),L1).astype('u1'); A1=cv2.GaussianBlur(np.maximum(m1,e1),(0,0),.8)
L2=fill(I,m2); A2=cv2.GaussianBlur(np.maximum(m2,e2),(0,0),.8)
_o1=cv2.GaussianBlur(np.maximum(m1,np.minimum(1,cv2.dilate(m1,np.ones((45,45)))*np.maximum(m2,mR))),(0,0),.8)
_o2=cv2.GaussianBlur(np.maximum(m2,cv2.dilate(m2,np.ones((45,45)))*mR),(0,0),.8)
LR=I.copy(); AR=mR
# ---- background plate: crowd, goal, grass without the kicker, keeper and shadows
K=gc('kick',[(147,888),(166,905),(168,928),(188,950),(192,1010),(182,1055),(172,1070),(160,1085),(158,1165),(130,1168),(118,1090),(112,1060),(95,1040),(94,960),(110,930),(130,925),(130,900)],(60,860,230,1200))
G=gc('keep',[(272,895),(284,905),(300,930),(292,950),(292,975),(252,978),(256,945),(246,935),(258,912)],(230,880,320,990))
kk,gg=[cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))).astype('f4')/255,(0,0),.7) for m in (K,G)]
hole=cv2.dilate(((K>0)|(G>0)|(fg>0)).astype('u1'),np.ones((9,9)))
sm=cv2.resize(cv2.inpaint(cv2.resize(I,(540,960),interpolation=3),cv2.resize(hole,(540,960),interpolation=0),4,cv2.INPAINT_TELEA),(W,H),interpolation=2)
B=I.copy(); B[hole>0]=sm[hole>0]
fd=cv2.dilate((fgd>0).astype('u1'),cv2.getStructuringElement(2,(35,35)))      # behind the men: the real stand and grass, mirrored at their edge
B0=B.copy()
for y in range(415,H):
    c=np.flatnonzero(fd[y]); 
    if len(c)==0: continue
    e=c[0]; j=np.arange(e,W); src=np.abs(2*e-j-1)%max(e,1); B[y,j]=I[y,src] if y>1420 or y<840 else B[y,src]

fw=cv2.GaussianBlur(fd.astype('f4'),(0,0),16)[...,None]; fw=np.clip(fw*2-.0,0,1); fw[640:]=1; B=(B0*(1-fw)+B*fw).astype('u1')
# grass texture over the hole where he stood, lifted out of the shadow
lum=cv2.GaussianBlur(cv2.cvtColor(B,cv2.COLOR_BGR2GRAY).astype('f4'),(0,0),9)
row=np.array([np.percentile(lum[y,:360],72) for y in range(H)]); row=cv2.GaussianBlur(row[:,None].astype('f4'),(1,0),0,sigmaY=14) if 0 else np.convolve(np.pad(row,20,'edge'),np.ones(41)/41,'valid')
zone=np.zeros((H,W),'f4'); cv2.fillPoly(zone,[np.int32([(118,1150),(178,1150),(345,1330),(330,1420),(20,1420),(0,1380),(0,1230)])],1); zone=cv2.GaussianBlur(zone,(0,0),12)
g=np.clip(row[:,None]/np.maximum(lum,8),1,2.6); g=1+(g-1)*zone; B=np.clip(B*g[...,None],0,255).astype('u1')
def tex(y0,y1,x0,x1,dx):
    s=B[y0:y1,x0+dx:x1+dx].astype('f4'); w=cv2.GaussianBlur((hole[y0:y1,x0:x1]>0).astype('f4'),(0,0),3)[...,None]; B[y0:y1,x0:x1]=(B[y0:y1,x0:x1]*(1-w)+s*w).astype('u1')
tex(1014,1180,85,205,118)
_st=I[872:974,204:248]; _st=np.hstack([_st[:,::-1],_st,_st[:,::-1]]).astype('f4')          # net and boards behind him: clean strip beside him, mirrored
_w=cv2.GaussianBlur((hole[872:974,72:204]>0).astype('f4'),(0,0),2.5)[...,None]; B[872:974,72:204]=(B[872:974,72:204]*(1-_w)+_st*_w).astype('u1')
_y0,_y1=1130,1400; _g=cv2.resize(I[1010:1160,212:334],(219,270),interpolation=cv2.INTER_CUBIC).astype('f4'); _g=np.hstack([_g[:,::-1],_g])[:,20:420]   # clean lawn beside his path, larger, over the painted shadow
_t=B[_y0:_y1,0:400].astype('f4'); _a=np.median(I[1110:1150,230:330].astype('f4'),axis=(0,1)); _c=np.median(I[1370:1420,0:330].astype('f4'),axis=(0,1)); _v=np.linspace(0,1,_y1-_y0)[:,None]
_g=np.clip(_g/np.maximum(cv2.GaussianBlur(_g,(0,0),40),1),.3,1.7)**1.7*(_a*(1-_v)+_c*_v)[:,None]
_z=np.zeros((_y1-_y0,400),'f4'); cv2.fillPoly(_z,[np.int32([(90,30),(190,30),(330,110),(352,225),(-60,225),(-60,110)])],1); _z=cv2.GaussianBlur(_z,(0,0),12,borderType=cv2.BORDER_REPLICATE)[...,None]; B[_y0:_y1,0:400]=np.clip(_t*(1-_z)+_g*_z,0,255).astype('u1')
yy,xx=np.mgrid[0:H,0:W].astype('f4')
def warp(img,mx,my,b=cv2.BORDER_REPLICATE): return cv2.remap(img,mx,my,cv2.INTER_LINEAR,borderMode=b)
def bump(x,y,sx,sy=None): sy=sy or sx; return np.exp(-((xx-x)/sx)**2-((yy-y)/sy)**2)
def ss(a,b,t): t=np.clip((t-a)/(b-a),0,1); return t*t*(3-2*t)
def pulse(t,c,w): return float(np.exp(-((t-c)/w)**2))
# crowd: every small group jumps in its own time
cell=14; ch,cw=(1000-560)//cell+2,W//cell+2
cf=rng.uniform(1.1,2.3,(ch,cw)); cp=rng.uniform(0,6.28,(ch,cw)); ca=rng.uniform(.3,1,(ch,cw))**2*5.5
cz=ss(575,620,yy)*(1-ss(925,940,yy))
goalz=np.zeros((H,W),'f4'); cv2.fillPoly(goalz,[np.int32([(56,860),(376,860),(376,978),(56,978)])],1); cz=cz*(1-cv2.GaussianBlur(goalz,(0,0),2))
gn=cv2.resize(rng.uniform(0,6.28,(40,24)).astype('f4'),(W,H),interpolation=2); gz=ss(1330,1800,yy)
lights=((I.min(2)>205)&(yy>500)&(yy<930)&(goalz<.5)).astype('u1'); nl,ll,st,cen=cv2.connectedComponentsWithStats(lights); LP=[(cen[i],st[i,4]) for i in range(1,nl) if 6<st[i,4]<160 and fg[int(cen[i][1]),int(cen[i][0])]==0]
fl=[(rng.uniform(0,T),rng.uniform(20,640),rng.uniform(590,840)) for _ in range(26)]
def over(F,L,a): a=a[...,None]; return F*(1-a)+L.astype('f4')*a
def kicker(F,t):
    d0=6.; q=np.clip(t/4.35,0,1); d=d0+1.95*(t if t<3.9 else 3.9+.45*(1-np.exp(-(t-3.9)/.35))); s=d0/d; go=1-ss(4.0,4.5,t); bend=ss(4.35,4.95,t); X0,Y0,Yh=146.,1163.,896.; X=X0+(204-X0)*ss(0,.56,1-s); Y=Yh+(Y0-Yh)*s
    ph=2*np.pi*(d-d0)/1.75+.4
    # shadows, four floodlights
    S=np.zeros((H,W),'f4')
    for dx,dy,k in ((-150,190,.42),(-52,235,.5),(60,225,.42),(165,180,.36)):
        p=np.array([(X-13*s,Y-6),(X+13*s,Y-6),(X+dx*s*1.05+26*s,Y+dy*s),(X+dx*s-26*s,Y+dy*s)]); m=np.zeros((H,W),'f4'); cv2.fillConvexPoly(m,np.int32(p*8),1,cv2.LINE_AA,3)
        fall=1-ss(0,dy*s,yy-Y)*.75; S=1-(1-S)*(1-k*m*fall)
    y0,y1=int(Y-30),min(H,int(Y+300)); S[y0:y1]=cv2.GaussianBlur(S[y0:y1],(0,0),5); F*=(1-S[...,None])
    # the man himself: legs take turns, arms and shoulders answer
    x0,x1,ya,yb=0,420,840,1240; gx,gy=xx[ya:yb,x0:x1],yy[ya:yb,x0:x1]
    bob=4*abs(np.sin(ph))*go; roll=.03*np.sin(ph)*go
    u=(gx-X)/s; v=(gy-Y)/s+0.; u=u-roll*(-v-130)*1.; vv=v+bob*ss(-150,-70,-v*-1) if 0 else v+bob
    hp=-101.; vv=np.where(vv<hp,hp+(vv-hp)/(1-.30*bend),vv); u=u*(1-.10*bend*ss(-101,-200,-0-(-vv))) if 0 else u; sx=X0+u; sy=Y0+vv
    side=(sx<142); 
    out=None
    for left in (True,False):
        q=ph if left else ph+np.pi; lift=max(0,np.sin(q))*go; fwd=np.cos(q)*go
        L=1-.20*lift-.045*fwd                                        # the leg shortens as the knee bends and the boot leaves the grass
        hip=1062.; my=np.where(sy>hip,hip+(sy-hip)/L,sy); mx=sx-(3.2*go*np.sin(q)*(1 if left else -1))*ss(hip,1160,sy)
        m=warp(kk,mx.astype('f4'),my.astype('f4'),cv2.BORDER_CONSTANT); part=(mx<143) if left else (mx>=143)
        m=m*np.where(sy>hip,part,1)*(sy>hip); c=warp(I,mx.astype('f4'),my.astype('f4')); 
        if lift>.25: c=(c*(1-.25*lift*ss(1105,1150,my)[...,None])).astype('u1')
        F[ya:yb,x0:x1]=over(F[ya:yb,x0:x1],c,m)
    arm=np.sin(ph)*go; al=ss(118,106,sx) if 0 else (1-ss(104,118,sx)); ar=ss(174,186,sx); low=ss(955,1040,sy)
    mx=sx+low*(al*5*arm+ar*5*arm); my=sy+low*(al*9*np.clip(arm,-1,1)-ar*9*np.clip(arm,-1,1))*.8
    m=warp(kk,mx.astype('f4'),my.astype('f4'),cv2.BORDER_CONSTANT)*((sy<=1066)|((al+ar)>.5)); c=warp(I,mx.astype('f4'),my.astype('f4')); F[ya:yb,x0:x1]=over(F[ya:yb,x0:x1],c,np.clip(m,0,1))
    return F
def keeper(F,t):
    x0,x1,ya,yb=200,350,870,1000; gx,gy=xx[ya:yb,x0:x1],yy[ya:yb,x0:x1]
    dx=9*np.sin(2*np.pi*.55*t); hop=5*abs(np.sin(2*np.pi*1.1*t)); sp=np.sin(2*np.pi*1.1*t+1)
    u=gx-dx; v=gy+hop*(1-ss(955,978,gy)); a=ss(8,22,abs(u-272)); my=v+a*(sp*7+3)*(1-ss(945,955,v)); mx=272+(u-272)/(1+.16*ss(935,975,v)*(.5+.5*sp)*1.2)
    F[ya:yb,x0:x1]=over(F[ya:yb,x0:x1],warp(I,mx.astype('f4'),my.astype('f4')),warp(gg,mx.astype('f4'),my.astype('f4'),cv2.BORDER_CONSTANT)); return F
def lid(L,P,skin,k,line=(18,16,20),w=4):
    """close an eye: skin comes down from the brow side, the ink line stays at its edge"""
    if k<=.02: return L
    up,lo=np.array(P[0],'f4'),np.array(P[1],'f4'); e=up*(1-k)+lo*k; p=np.vstack([up,e[::-1]]); L=L.copy(); cv2.fillPoly(L,[np.int32(p*8)],skin,cv2.LINE_AA,3); cv2.polylines(L,[np.int32(e*8)],False,line,w,cv2.LINE_AA,3); return L
def openeye(L,k):
    if k<.05: return L
    L=L.copy(); y0,x0=870,430; c=L[y0:910,x0:495].copy(); U=8; big=cv2.resize(c,None,fx=U,fy=U,interpolation=2); g=lambda P:np.int32([((x-x0)*U,(y-y0)*U) for x,y in P])
    up=[(445,891),(450,891-6*k),(459,890-8.5*k),(470,891-5.5*k),(481,892)]; lo=[(471,895.5),(457,896.5),(449,894.5)]
    cv=[tuple(p) for p in up]; m=np.zeros(big.shape[:2],'u1'); cv2.fillPoly(m,[g(cv+lo)],255,cv2.LINE_AA); e=np.full_like(big,(205,212,220)); cv2.circle(e,tuple(int(v) for v in g([(454,889.5)])[0]),int(5.6*U),(20,38,66),-1,cv2.LINE_AA); cv2.circle(e,tuple(int(v) for v in g([(453.5,889.5)])[0]),int(3*U),(8,8,10),-1,cv2.LINE_AA); cv2.circle(e,tuple(int(v) for v in g([(456,887.5)])[0]),int(1*U),(240,240,240),-1,cv2.LINE_AA)
    e=(e*np.clip(np.linspace(.62,1.2,e.shape[0]),0,1)[:,None,None]).astype('u1'); a=m[...,None]/255.; big=(big*(1-a)+e*a).astype('u1'); cv2.polylines(big,[g(up)],False,(12,10,12),int(2.6*U),cv2.LINE_AA); cv2.polylines(big,[g([up[-1]]+lo+[up[0]])],False,(18,16,22),int(1.0*U),cv2.LINE_AA)
    L[y0:910,x0:495]=cv2.resize(big,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA); return L
EYR=([(742,618),(752,611),(768,608),(784,612),(796,620)],[(744,634),(754,638),(768,636),(784,628),(796,621)])
EY2=([(612,969),(624,966),(638,965),(650,968)],[(614,979),(626,982),(638,980),(650,970)])
def man(L,A,t,head,neck,sh,dx,dy,br,rot,loc=()):
    """head turns about the neck, shoulders rise with the breath, chest fills; loc = small pulls (mouth, jaw, throat, hand)"""
    hx,hy=neck; w=head; c,s=np.cos(rot),np.sin(rot); mx=xx-dx; my=yy-dy
    rx=hx+(mx-hx)*c+(my-hy)*s; ry=hy-(mx-hx)*s+(my-hy)*c; mx=mx*(1-w)+rx*w; my=my*(1-w)+ry*w
    cx,cy,r=sh; b=bump(cx,cy,r,r*1.25); mx=mx-br*9.5*b*np.clip((xx-cx)/r,-1,1)*1.2; my=my+br*13*bump(cx,cy-r*.55,r*1.2,r)
    fold=2.2*np.sin(yy/62.+cx+t*2.6)*bump(cx,cy+260,r*1.3,330); mx=mx+fold
    for x,y,sx,sy,ax,ay in loc: q=bump(x,y,sx,sy); mx=mx-ax*q; my=my-ay*q
    mx,my=mx.astype('f4'),my.astype('f4'); return warp(L,mx,my),warp(A,mx,my,cv2.BORDER_CONSTANT if 0 else cv2.BORDER_REPLICATE)
hR=1-ss(870,1040,yy); h2=1-ss(1120,1215,yy-(xx-640)*.12); h1=1-ss(1060,1180,yy)
drop=[(842,548),(836,600),(846,660),(840,725),(822,790),(806,850)]
def text():
    from PIL import Image
    a=np.asarray(Image.open('khung-mau.jpg').convert('RGB'))[...,::-1].astype('f4'); b=I.astype('f4'); return a
def frame(i):
    cv2.setNumThreads(1); t=i/FPS
    # far layer
    dy=cv2.resize((ca*np.abs(np.sin(np.pi*cf*t+cp))).astype('f4'),(cw*cell,ch*cell),interpolation=2); D=np.zeros((H,W),'f4'); D[560:1000]=dy[:440,:W]; dxm=cv2.resize((1.6*np.sin(2*np.pi*cf*.5*t+cp*2)).astype('f4'),(cw*cell,ch*cell),interpolation=2); E_=np.zeros((H,W),'f4'); E_[560:1000]=dxm[:440,:W]
    mx=xx+E_*cz+gz*(3.5*np.sin(gn+t*2.4+xx/90)+2*np.sin(t*5+gn*2))*(.5+.5*gz); my=yy+D*cz
    F=warp(B,mx.astype('f4'),my.astype('f4')).astype('f4')
    for (c,ar),j in zip(LP,range(999)):
        k=.5+.5*np.sin(t*(2+j%5)+j*1.7); x,y=int(c[0]),int(c[1]); r=9
        if r<x<W-r and r<y<H-r: q=np.exp(-(((np.mgrid[-r:r+1,-r:r+1])**2).sum(0))/18.)[...,None]; F[y-r:y+r+1,x-r:x+r+1]+=q*60*k
    for t0,x,y in fl:
        k=pulse(t,t0,.045)
        if k>.02: x,y=int(x),int(y); r=26; q=np.exp(-(((np.mgrid[-r:r+1,-r:r+1])**2).sum(0))/60.)[...,None]; x=max(r,x); F[y-r:y+r+1,x-r:x+r+1]+=q*230*k
    F=keeper(F,t); F=kicker(F,t)
    hz=.5+.5*np.sin(xx/210+t*.9+np.sin(yy/170-t*.6)); F+=(ss(150,420,yy)*(1-ss(620,900,yy))*hz*9)[...,None]*np.array([1.3,1.05,.8],'f4')
    z=1.03+.03*ss(0,T,t); M=np.float32([[z,0,(1-z)*230-16*ss(0,T,t)],[0,z,(1-z)*930]]); F=cv2.warpAffine(F,M,(W,H),flags=1,borderMode=1)
    # three men, each with his own breath
    b1,b2,bR=[.5-.5*np.cos(2*np.pi*(f*t+p)) for f,p in ((.33,.1),(.52,.55),(.42,.3))]
    P1=openeye(L1,ss(1.5,1.75,t)*(1-pulse(t,2.7,.07))*(1-pulse(t,4.3,.07))); pr=np.sin(2*np.pi*3.1*t)*(.4+.6*(np.sin(2*np.pi*.7*t)>-.3)); 
    a=man(P1,A1,t,h1,(560,1130),(520,1330,170),-2*np.sin(t*1.3),0,b1,-.075*ss(.2,1.9,t)+.10*ss(2.3,3.1,t)-.07*ss(3.7,4.5,t)+.014*np.sin(t*2.1),[(402,968,20,16,0,3.6*pr),(395,1010,34,26,0,3.2*pr),(388,1235,34,60,8*pulse(t,1.3,.22)+8*pulse(t,3.1,.3),4*pulse(t,1.3,.22)+4*pulse(t,3.1,.3))])
    m2h=L2; blk=max(pulse(t,.75,.07),pulse(t,2.45,.07)); m2h=lid(m2h,EY2,(52,92,150),min(1,blk*1.05),w=3)
    ch2=np.sin(2*np.pi*1.7*t); b=man(m2h,A2,t,h2,(740,1120),(660,1330,140),3*np.sin(t*1.7+1),1.5*np.sin(t*2.2),b2,.065*ss(1.25,2.1,t)-.02-.075*ss(3.2,3.9,t)+.014*np.sin(t*1.9+2),[(600,1080,26,16,1.5*ch2,3.4*ch2),(610,1130,46,34,0,2.8*ch2),(640,940,40,16,0,-4*ss(1.4,2.1,t))])
    R=LR; blr=max(pulse(t,1.15,.075),pulse(t,3.3,.07)); sq=.28*ss(2.2,2.7,t); R=lid(R,EYR,(66,118,190),min(1,max(blr*1.05,sq)))
    q=np.clip((t-.5)/2.9,0,1); 
    if 0:
        q2=q*q*(3-2*q); s_=q2*(len(drop)-1); j=min(int(s_),len(drop)-2); p=np.array(drop[j])*(1-s_+j)+np.array(drop[j+1])*(s_-j); R=R.copy(); x,y=p
        cv2.line(R,(int(x-1),int(y-26)),(int(x),int(y)),(120,170,225),3,cv2.LINE_AA); cv2.ellipse(R,(int(x),int(y)),(5,8),0,0,360,(30,60,110),-1,cv2.LINE_AA); cv2.ellipse(R,(int(x),int(y)-1),(4,6),0,0,360,(235,235,225),-1,cv2.LINE_AA)
    cl=max(pulse(t,.7,.2),pulse(t,2.6,.35)); sw=pulse(t,1.75,.16)+pulse(t,3.9,.16); gl=ss(.35,.5,t)*(1-ss(1.05,1.2,t))+.55*ss(3.0,3.15,t)*(1-ss(3.45,3.6,t))
    c=man(R,AR,t,hR,(960,960),(900,1230,210),2*np.sin(t*1.1+2)-13*ss(2.1,3.0,t),5*ss(2.1,3.0,t),bR*1.3,.03*ss(.2,1.0,t)*(1-ss(1.6,2.3,t))-.05*ss(2.1,2.9,t)+.008*np.sin(t*1.6),[(885,790,40,46,5*cl,-2*cl),(706,765,26,18,2.5*cl,-3*cl),(850,945,30,40,-6*sw,-16*sw),(765,621,20,13,13*gl,0),(745,585,60,20,0,4*ss(2.2,2.7,t)),(700,790,26,30,0,-3*sw)])
    fz=1+.055*ss(0,T,t); M=np.float32([[fz,0,(1-fz)*900+34*ss(-.6,T,t)-34*ss(-.6,T,0)],[0,fz,(1-fz)*820]])
    for L,A in (a,b,c):
        L=cv2.warpAffine(L,M,(W,H),flags=1,borderMode=1); A=cv2.warpAffine(A,M,(W,H),flags=1,borderMode=1); F=over(F,L,A)
    F=np.clip(F,0,255); F=np.where(TM>0,F*(1-TM)+TX,F)
    return np.clip(F,0,255).astype('u1')
# title layer: difference of the lettered still, as alpha
_a=cv2.imread('khung-mau.png').astype('f4'); _m=(np.abs(_a-I.astype('f4')).max(2)>10).astype('f4'); _m[470:]=0; TM=cv2.GaussianBlur(cv2.dilate(_m,np.ones((3,3))),(0,0),.8)[...,None]; TX=_a*TM
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[float(v) for v in sys.argv[2:]]
        with Pool(4) as p: cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(f,None,fx=.6,fy=.6,interpolation=3) for f in p.map(frame,[round(v*FPS) for v in ts],chunksize=1)]))
    else:
        P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p {sys.argv[1]}'.split(),stdin=subprocess.PIPE)
        with Pool(4) as p:
            for f in p.imap(frame,range(int(T*FPS)),chunksize=2): P.stdin.write(f.tobytes())
        P.stdin.close(); P.wait()
