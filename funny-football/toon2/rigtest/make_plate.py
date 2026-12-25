"""Painted stadium + painted grass for rig3.js, built from clean areas of our own keyframes (cast/r72/k) on the bowl's geometry (r70/bg/wide.jpg)."""
import cv2, numpy as np, os
B=os.path.dirname(os.path.abspath(__file__)); K=B+'/../cast/r72/k/'; R=np.random.default_rng(5)
W,H=7680,3000; k=4.486   # sheet units (1712 wide) -> plate px
xs=np.arange(W)/k
I=lambda ys:np.interp(xs,[0,150,320,520,700,875,1050,1230,1400,1560,1712],ys)*k
rim=I([97,152,205,249,276,290,289,277,249,207,147]); con=I([300,322,350,382,410,424,424,412,390,365,335]); low=I([332,356,386,420,448,462,462,450,428,402,372]); wall=I([588,592,595,598,599,600,600,599,598,595,588])
v1=cv2.imread(K+'v1.jpg'); v4=cv2.imread(K+'v4.jpg')
up=v1[150:392,330:1066].copy(); lo=np.hstack([v4[505:600,16:100][:, :0], v1[500:660,790:1066]]) if False else v4[330:450,600:1066].copy()
def flat(p,q=60):   # even out the big light/dark patches so tiles do not repeat visibly
    f=p.astype(np.float32); m=cv2.GaussianBlur(f,(0,0),q); return np.clip(f*(m.mean((0,1))/np.maximum(m,8)),0,255)
up=flat(up); lo=flat(lo)
def tilef(p,scale):
    p=cv2.resize(p,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC); q=np.hstack([p,p[:,::-1]]); return np.vstack([q,q[::-1]])
T1,T2=tilef(up,1.5),tilef(lo,2.1)
im=np.zeros((H,W,3),np.float32); Y=np.arange(H,dtype=np.float32)[:,None]; X=np.arange(W)[None]
base=cv2.resize(cv2.imread(B+'/../cast/r70/bg/wide.jpg')[:1500],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
im[:]=base*np.array([.62,.55,.55])*.8                                      # sky, concrete and floodlights, pulled down to night
def fill(T,a,b,g0,g1):
    v=(Y-a[None]); m=(v>=0)&(Y<b[None]); ty=np.mod(v,T.shape[0]).astype(int); tx=np.mod(X+0*Y,T.shape[1]).astype(int); q=np.clip(v/np.maximum(1,(b-a)[None]),0,1); g=(g0+(g1-g0)*q)
    n=cv2.resize(R.random((14,60)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); c=T[ty,tx]*(g*(.72+.5*n))[...,None]; im[m]=c[m]
fill(T1,rim+20,con,.85,1.15); fill(T2,low+16,wall,1.0,1.35); fill(T1,con+30,low-10,.35,.5)
# people: rows of painted-looking fans, sky blue / white mostly (Argentina held most of the ground), some France navy
C=[(214,168,104),(226,220,212),(200,150,90),(92,48,30),(60,50,48),(40,60,150)]; PW=[.36,.24,.14,.13,.08,.05]; SK=[(96,132,186),(70,100,150),(120,160,205),(45,62,96)]
def crowd(a,b,rows,s0,s1,l0,l1):
    for r in range(rows):
        q=(r+.6)/rows; s=s0+(s1-s0)*q; L=l0+(l1-l0)*q; x=R.uniform(0,s)
        while x<W-1:
            y=a[int(x)]+(b[int(x)]-a[int(x)])*q+R.uniform(-.2,.2)*s; l=L*R.uniform(.55,1.15); c=tuple(v*l for v in C[R.choice(6,p=PW)]); h=SK[R.integers(4)]; h=tuple(v*l for v in h); X_,Y_=int(x),int(y); q8=lambda v:int(round(v))
            if R.random()<.28:
                for d in (-1,1): cv2.line(im,(X_+q8(d*s*.42),Y_+q8(s*.1)),(X_+q8(d*s*R.uniform(.4,.8)),Y_-q8(s*R.uniform(.7,1.1))),h,max(1,q8(s*.17)),cv2.LINE_AA)
            cv2.ellipse(im,(X_,Y_+q8(s*.62)),(q8(s*.52),q8(s*.72)),0,180,360,c,-1,cv2.LINE_AA); cv2.rectangle(im,(X_-q8(s*.52),Y_+q8(s*.6)),(X_+q8(s*.52),Y_+q8(s*1.0)),c,-1)
            cv2.ellipse(im,(X_-q8(s*.2),Y_+q8(s*.55)),(q8(s*.16),q8(s*.45)),10,0,360,tuple(min(255,v*1.25) for v in c),-1,cv2.LINE_AA)
            cv2.circle(im,(X_,Y_-q8(s*.18)),q8(s*.29),h,-1,cv2.LINE_AA); cv2.ellipse(im,(X_,Y_-q8(s*.28)),(q8(s*.31),q8(s*.24)),0,180,360,tuple(v*.2 for v in h),-1,cv2.LINE_AA); x+=s*R.uniform(.98,1.35)
crowd(rim+34,con-6,17,17,25,.36,.62); crowd(low+34,wall-16,13,25,46,.46,.85)
n=cv2.resize(R.random((10,46)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); mk=((Y>rim[None])&(Y<wall[None])); im[mk]*=(.72+.55*n)[...,None][mk]
# concourse and rim: dark edge, warm string of lights
glow=np.zeros((H//4,W//4,3),np.float32)
for c,step,rad,col in ((con+12,118,8,(120,205,255)),(rim+4,150,6,(120,200,255)),(low-2,210,5,(150,215,255))):
    for x in range(30,W,step): x2=min(W-1,x+int(R.integers(-14,14))); y=int(c[x2]); s=R.uniform(.6,1.3); cv2.circle(im,(x2,y),int(rad*s),(225,245,255),-1,cv2.LINE_AA); cv2.circle(glow,(x2//4,y//4),int(rad*1.5*s),col,-1)
fl=base.max(2)>250; fl=cv2.resize((fl&(Y<900)).astype(np.float32),(W//4,H//4),interpolation=cv2.INTER_AREA); glow+=fl[...,None]*np.array([255,240,225])*1.2
for s,a in ((5,1.5),(22,1.6),(70,1.3)): im+=cv2.resize(cv2.GaussianBlur(glow,(0,0),s),(W,H),interpolation=cv2.INTER_LINEAR)*a*.55
# flags cut from the painting
d=cv2.imread(K+'dimaria.jpg'); 
fl=[d[395:535,40:195],d[440:530,845:945],d[665:760,920:1024]]
# one clean flag kept as its own sprite: rig3.js waves it over the moving crowd
f=cv2.resize(fl[0],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); m=(((hsv[...,0]>85)&(hsv[...,0]<125)&(hsv[...,1]>45))|((hsv[...,1]<70)&(hsv[...,2]>130))).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9))); m=cv2.morphologyEx(cv2.copyMakeBorder(m,99,99,99,99,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,np.ones((91,91)))[99:-99,99:-99]
n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype(np.uint8); q=cv2.boxPoints(cv2.minAreaRect(np.argwhere(m)[:,::-1].astype(np.float32))); c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0].astype(np.float32); a_=c.sum(1); b_=c[:,0]-c[:,1]; q=np.float32([c[a_.argmin()],c[b_.argmax()],c[a_.argmax()],c[b_.argmin()]]); q=q+(q.mean(0)-q)*.07
cv2.imwrite(B+'/a/flag.png',cv2.warpPerspective(f,cv2.getPerspectiveTransform(q,np.float32([[0,0],[480,0],[480,300],[0,300]])),(480,300),flags=cv2.INTER_CUBIC))
im[:]=np.clip(im,0,255); out=im.astype(np.uint8); cv2.imwrite(B+'/a/bowl2.jpg',out,[1,86])
# grass card: a painted strip with blade tips cut into its top edge; and an out-of-focus foreground strip
g=v1[1490:1650,14:1066]; g=np.hstack([g,g[:,::-1]]); h,w=g.shape[:2]; f=g.astype(np.float32); m=cv2.GaussianBlur(f,(0,0),50); f=f*(m.mean((0,1))/m); lum=f.mean(2); a=np.zeros((h,w),np.float32)
for i in range(1500): x=R.uniform(0,w); y0=R.uniform(4,46); L=R.uniform(-9,9); cv2.fillPoly(a,[np.array([[x-4,h],[x-3,60],[x+L,y0],[x+3,60],[x+4,h]],np.int32)],1.,cv2.LINE_AA)
a[56:]=1; a[-30:]*=np.linspace(1,0,30)[:,None]; tip=np.clip((70-np.arange(h))/60,0,1)[:,None,None]; f=f*(1+.45*tip); cv2.imwrite(B+'/a/grass.png',np.dstack([np.clip(f,0,255).astype(np.uint8),(a*255).astype(np.uint8)]))
b=v1[1660:1905,14:1066]; b=np.hstack([b,b[:,::-1]]); a=np.ones(b.shape[:2],np.float32); n=cv2.resize(R.random((1,80)).astype(np.float32),(b.shape[1],1),interpolation=cv2.INTER_CUBIC)[0]; a*=np.clip((np.arange(b.shape[0])[:,None]-20-60*n[None])/70,0,1); cv2.imwrite(B+'/a/fore.png',np.dstack([b,(a*255).astype(np.uint8)]))
print(f.mean((0,1))[::-1], b.mean((0,1))[::-1])
