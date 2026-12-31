"""hai canh do hoa: dong ho quay nguoc (27 khung) va bang luan luu (60 khung). python3 dohoa.py dongho|bang [khung,...]"""
import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; FT='/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf'; BN='/tmp/bangers.ttf'
import os
FT=FT if os.path.exists(FT) else '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
O=11                                   # co mot bong den
def vet(s,z,f=FT):
    F=ImageFont.truetype(f,z); b=F.getbbox(s); i=Image.new('L',(b[2]-b[0]+2,b[3]-b[1]+2)); ImageDraw.Draw(i).text((1-b[0],1-b[1]),s,font=F,fill=255); return np.asarray(i).astype(np.float32)/255
def den(L):
    """L: h x w x 3 (0..1.6) -> tam den tron co quang"""
    h,w=L.shape[:2]; B=cv2.resize(L,(w*O,h*O),interpolation=0); y,x=np.mgrid[0:h*O,0:w*O]; r=np.hypot(x%O-O/2+.5,y%O-O/2+.5); m=np.clip(4.7-r,0,1)[...,None]
    o=np.float32([20,15,12])+np.float32([22,18,16])*m+B*m*255; o+=cv2.GaussianBlur(B*m*255,(0,0),9)*.55+cv2.GaussianBlur(B*m*255,(0,0),34)*.5; hot=np.clip(3-r,0,1)[...,None]; o+=B.max(2,keepdims=True)*hot*60; return o
def dat(L,a,y,x,mau,giua=True):
    h,w=a.shape; x=int(x-w/2) if giua else int(x); y=int(y); y0,x0=max(0,y),max(0,x); y1,x1=min(L.shape[0],y+h),min(L.shape[1],x+w)
    if y1>y0 and x1>x0: L[y0:y1,x0:x1]=np.maximum(L[y0:y1,x0:x1],a[y0-y:y1-y,x0-x:x1-x,None]*np.float32(mau))
r=np.random.default_rng(5)
def nen(k,ten,dich):
    """khan dai ve tay cua khung canh ket, phong to, mo nhe; den may anh chop"""
    n=nen.c.get(1)
    if n is None:
        n=cv2.imread('m/M7-D.png')[70:640]; n=cv2.resize(n,None,fx=1920/570,fy=1920/570,interpolation=cv2.INTER_CUBIC).astype(np.float32); m=cv2.GaussianBlur(n,(0,0),5.5); n=(m*np.interp(np.arange(1920),[0,900,1920],[.8,.75,1.15])[:,None,None]); nen.c[1]=n
    x=int(1000+dich*1.6); dy=int(round(3*np.sin(k*.9))); o=n[:,x:x+W].copy(); d=o[1150:].copy(); o[1150:]=np.roll(d,dy,0) if 0 else d
    g=np.random.default_rng(abs(k)//2+40); L=np.zeros((480,270),np.float32)
    for _ in range(4): cv2.circle(L,(int(g.uniform(0,270)),int(g.uniform(290,470))),1,float(g.uniform(.5,1.2)),-1)
    L=cv2.resize(cv2.GaussianBlur(L,(0,0),1.8)*6,(W,1920)); return o+L[...,None]*np.float32([255,245,235])
nen.c={}
NG=[(i*150-60+r.uniform(-22,22),r.uniform(0,60),r.uniform(.86,1.12),r.uniform(0,6.28),r.integers(0,3)) for i in range(9)]
def khan(o,t,gio,mau):
    return o
def khan_cu(o,t,gio,mau):
    """lung khan gia duoi khung, nhay len, tay gio (0..1)"""
    for hang,(yy,s0,toi) in enumerate(((1500,1.25,.7),(1700,1.75,1.))):
        for i,(x,dy,s,ph,loai) in enumerate(NG):
            x=x+(75 if hang else 0); s=s*s0; g=np.clip(gio*1.25-.25*((i*7)%5)/4,0,1); y=yy+dy-26*abs(np.sin(t*7+ph))*(.35+g)
            ao=np.float32(mau[(i+hang)%len(mau)])*toi; da=np.float32([(70,104,160),(96,140,200),(44,66,110)][loai])*toi; toc=(22,18,18); den_=(12,10,10)
            P=lambda a,b:(int(x+a*s),int(y+b*s)); d=max(1,int(5*s))
            for sg in (-1,1):          # tay
                v=P(sg*52,66); kh=P(sg*(80-8*g),66+50*(1-g)-42*g); c=P(sg*(62-30*(1-g)+14*g),40*(1-g)-112*g)
                for th,m in ((int(30*s)+2*d,den_),(int(30*s),tuple(map(float,ao)))): cv2.line(o,v,kh,m,th,cv2.LINE_AA)
                for th,m in ((int(22*s)+2*d,den_),(int(22*s),tuple(map(float,da)))): cv2.line(o,kh,c,m,th,cv2.LINE_AA)
                cv2.circle(o,c,int(17*s)+d,den_,-1,cv2.LINE_AA); cv2.circle(o,c,int(17*s),tuple(map(float,da)),-1,cv2.LINE_AA)
            th=np.int32([P(-72,240),P(-72,70),P(-46,48),P(46,48),P(72,70),P(72,240)]); cv2.fillPoly(o,[th],tuple(map(float,ao)),cv2.LINE_AA); cv2.polylines(o,[th],False,den_,d,cv2.LINE_AA)
            cv2.line(o,P(0,40),P(0,56),tuple(map(float,da)),int(34*s)); cv2.ellipse(o,P(0,0),(int(36*s),int(45*s)),0,0,360,toc,-1,cv2.LINE_AA)
            for sg in (-1,1): cv2.ellipse(o,P(sg*37,8),(int(8*s),int(13*s)),0,0,360,tuple(map(float,da)),-1,cv2.LINE_AA)
    return o
def bang3(o,B,cx,cy,rong,xoay,nga=0.):
    """dat tam bang vao khung, phoi canh xoay ngang"""
    h,w=B.shape[:2]; k=rong/w; X=np.float32([[-w/2,-h/2,0],[w/2,-h/2,0],[w/2,h/2,0],[-w/2,h/2,0]])*k; f=2100.
    c,s=np.cos(xoay),np.sin(xoay); a,b=np.cos(nga),np.sin(nga)
    def ch(p): x,y,z=p; x,z=x*c+z*s,-x*s+z*c; y,z=y*a-z*b,y*b+z*a; q=f/(f+z); return [cx+x*q,cy+y*q]
    v=70*k*1.; K=np.float32([ch(p) for p in X]); V=np.float32([ch(p) for p in X+np.float32([[-v,-v,0],[v,-v,0],[v,v,0],[-v,v,0]])])
    S=V+np.float32([18*np.sign(xoay+1e-6),16]); cv2.fillPoly(o,[S.astype(np.int32)],(16,12,10),cv2.LINE_AA)
    for sg in (.22,.78):                 # cot treo
        x=int(V[0,0]+(V[1,0]-V[0,0])*sg); y=int(V[0,1]+(V[1,1]-V[0,1])*sg); cv2.line(o,(x,y),(x,-10),(10,9,9),44); cv2.line(o,(x,y),(x,-10),(58,48,42),32)
    cv2.fillPoly(o,[V.astype(np.int32)],(64,52,45),cv2.LINE_AA); cv2.polylines(o,[V.astype(np.int32)],True,(12,10,10),9,cv2.LINE_AA)
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),K); q=cv2.warpPerspective(B.astype(np.float32),M,(W,H),flags=cv2.INTER_AREA); m=cv2.warpPerspective(np.ones((h,w),np.float32),M,(W,H))[...,None]
    o[:]=o*(1-m)+q; cv2.polylines(o,[K.astype(np.int32)],True,(10,9,9),6,cv2.LINE_AA); o+=cv2.resize(cv2.GaussianBlur(cv2.resize(q*m,(W//4,H//4),interpolation=3),(0,0),22),(W,H))*.35; return o
def may(o,z,x,y,rg=0):
    a=np.float32([[z,0,540-z*(540+x)],[0,z,960-z*(960+y)]]); return cv2.warpAffine(o,a,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
HO=(.10,.62,1.25); TR=(1.1,1.12,1.15); LUC=(.25,1.1,.32); DO=(.16,.16,1.35); XL=(1.3,.62,.22); VA=(.12,.95,1.25)
def dongho(j):
    t=j/30; L=np.zeros((58,88,3),np.float32); u=np.clip((j-3)/18,0,1); e=u*u*(3-2*u); gi=int(round(7200-(7200-420)*e)); v=np.interp(j,[0,3,6,12,18,21,27],[0,0,9,22,8,0,0])
    dat(L,vet("KING'S CUP FINAL",9),2,44,TR); L[13:14]=np.float32(XL)*.7
    s=f'{gi//60:02d}:{gi%60:02d}' if j>3 else '120:00'
    if j>=21: s='07:00'
    a=vet(s,25 if len(s)>5 else 30)
    if v>1:                              # chu so nhoe doc theo toc do
        n=int(v)|1; b=np.zeros((a.shape[0]+2*n,a.shape[1]),np.float32); b[n:-n]=a; b=cv2.blur(b,(1,n)); a=np.clip(b*1.7,0,1)
        for k in (-1,1): dat(L,vet(f'{max(0,gi//60+k*(3+j%4)):02d}:{(gi*7+k*13)%60:02d}',25)*.28,24+k*(16+(j*5)%9),44,HO)
    nh=1.5 if j in (21,22) else (0 if j in (24,) else 1.); dat(L,a*nh,30-a.shape[0]/2+4,44,HO if j<21 else VA)
    L[50:51]=np.float32(XL)*.7; w=int(80*(1-e)); L[53:55,4:4+max(w,5)]=np.float32(HO)
    o=nen(j,'goc/M1-B.png',-60+j*3); sh=np.random.default_rng(j).normal(0,1,2)*np.interp(j,[0,20,21,24,27],[1,5,16,3,0]); o=bang3(o,den(L),540+sh[0],830+sh[1],880,.30-.30*e,.0)
    khan(o,t,np.interp(j,[0,20,23],[.15,.1,.9]),[(214,96,40),(40,196,244),(200,84,34)])
    o=may(o,np.interp(j,[0,8,20,21,27],[1.16,1.05,1.0,1.10,1.13]),0,-60)
    if j in (21,22): o=o*(.62 if j==21 else .84)+255*(.38 if j==21 else .16)
    return o
AH=[0,1,1,1,1,0]; AN=[0,1,1,1,1]
def bang(j):
    t=j/30; L=np.zeros((84,92,3),np.float32); thu=[]                       # thu tu sang: tung cap; o cuoi do luc j=38
    B={}
    for i in range(5): B[(0,i)]=1+i*5; B[(1,i)]=3+i*5
    B[(0,5)]=37
    dat(L,vet('PENALTIES',10),2,46,TR); L[14:15]=np.float32(XL)*.7
    for h,(ten,q,mc) in enumerate((('AL-HILAL',AH,XL),('AL-NASSR',AN,VA))):
        y=18+h*23; dat(L,vet(ten,10),y,4,mc,False)
        for i in range(6):
            cx,cy=10+i*14,y+15; c=np.zeros(L.shape[:2],np.float32); cv2.circle(c,(cx,cy),3,1.,1); L[:]=np.maximum(L,c[...,None]*.22)
            k=B.get((h,i))
            if k is not None and j>=k:
                a=min(1,(j-k+1)/2); m=np.float32(LUC if q[i] else DO)*(1.4 if j-k<3 else 1.); g=np.zeros(L.shape[:2],np.float32)
                if q[i]: cv2.line(g,(cx-4,cy),(cx-1,cy+3),1,2); cv2.line(g,(cx-1,cy+3),(cx+4,cy-4),1,2)
                else: cv2.line(g,(cx-4,cy-4),(cx+4,cy+4),1,2); cv2.line(g,(cx+4,cy-4),(cx-4,cy+4),1,2)
                L[cy-5:cy+6,cx-6:cx+7]*=.0; L[:]=np.maximum(L,g[...,None]*m*a)
        if h==0 and j>=33 and j<37 and j%2: cv2.circle(c:=np.zeros(L.shape[:2],np.float32),(80,y+15),5,1.,1); L[:]=np.maximum(L,c[...,None]*np.float32(TR))
    a=sum(q for i,q in enumerate(AH[:5]) if j>=B[(0,i)]); b=sum(q for i,q in enumerate(AN) if j>=B[(1,i)])
    L[64:65]=np.float32(XL)*.7; dat(L,vet(f'{a} - {b}',18),68,46,HO)
    tre=j>=37; o=nen(j,'goc/M1-B.png',40-j*1.6); im=np.exp(-max(0,j-37)/3.) if tre else (.28 if any(j-k in (0,1) for k in B.values()) else 0); sh=np.random.default_rng(abs(j)).normal(0,1,2)*13*im
    o=bang3(o,den(L),540+sh[0],800+sh[1],900,np.interp(j,[0,30,60],[-.26,-.05,.10]),.0)
    khan(o,t,np.interp(j,[0,8,30,36,37,41,60],[.4,.7,.5,.05,.05,1,.9]),[(40,196,244),(36,186,236)] if tre else [(40,196,244),(214,96,40),(36,186,236)])
    z=np.interp(j,[0,28,36,38,60],[1.0,1.02,1.04,1.10,1.14]); o=may(o,z,np.interp(j,[28,38],[0,24]),np.interp(j,[28,38],[-60,-130]))
    if tre and j<40: o=o*(1-.3*(40-j)/3)+np.float32([40,40,255])*.3*(40-j)/3
    return o
if __name__=='__main__':
    k=sys.argv[1]; f,N=(dongho,27) if k=='dongho' else (bang,60); L=[int(v) for v in sys.argv[2].split(',')] if len(sys.argv)>2 else range(N)
    if len(sys.argv)>2: cv2.imwrite(f'dh-{k}.jpg',np.hstack([cv2.resize(f(j).clip(0,255).astype(np.uint8),(432,768),interpolation=3) for j in L]))
    else: np.save(f'dh-{k}.npy',np.stack([f(j).clip(0,255).astype(np.uint8) for j in L]))
