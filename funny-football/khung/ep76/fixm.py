import cv2,numpy as np
B='/tmp/w/m_bak/'
def skin(n,box,poly=None):
    q=cv2.imread(f'{B}{n}.png',-1); x,y,w,h=box; r=q[y:y+h,x:x+w].astype('float32'); hsv=cv2.cvtColor(r[...,:3].astype('uint8'),cv2.COLOR_BGR2HSV)
    a=r[...,3]>40; m=((hsv[...,1]<75)&(hsv[...,2]>95)&a)
    m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,np.ones((3,3))); 
    N,L,st,_=cv2.connectedComponentsWithStats(m); keep=np.isin(L,[i for i in range(1,N) if st[i,4]>60]); m=(cv2.dilate(keep.astype('uint8'),np.ones((3,3)))>0)&a&(hsv[...,2]>80)
    s=(hsv[...,1]>90)&(hsv[...,2]>140)&a&~m; col=np.median(r[s][:,:3],0); v=r[...,:3].mean(2)/np.percentile(r[...,:3].mean(2)[m],70)
    v=cv2.GaussianBlur(v,(0,0),1.2); t=np.clip(.35+.65*v,.72,1.06)[...,None]*col; f=cv2.GaussianBlur(m.astype('float32'),(0,0),.8)[...,None]; r[...,:3]=r[...,:3]*(1-f)+t*f
    ds=cv2.distanceTransform((q[...,3]>40).astype('uint8'),cv2.DIST_L2,5)[y:y+h,x:x+w]; mm=((cv2.dilate(m.astype('uint8'),np.ones((11,11)))>0)&(ds>6.5)&a).astype('uint8'); u=np.clip(r[...,:3],0,255).astype('uint8'); big=q[max(0,y-60):y+h+60,max(0,x-60):x+w+60]; hb=cv2.cvtColor(big[...,:3],cv2.COLOR_BGR2HSV); sb=(hb[...,0]<16)&(hb[...,1]>70)&(hb[...,1]<175)&(hb[...,2]>165)&(big[...,3]>200); col2=np.median(big[sb][:,:3],0); sh=np.clip(.80+.20*(ds-6)/9,.80,1.0)[...,None]; ip=np.clip(col2*sh,0,255); f=cv2.GaussianBlur(mm.astype('float32'),(0,0),1)[...,None]; r[...,:3]=u*(1-f)+ip*f
    # the seams of the cloth become soft folds
    dark=(r[...,:3].mean(2)<95)&a; q[y:y+h,x:x+w]=np.clip(r,0,255).astype('uint8'); return q
def save(n,q): cv2.imwrite(f'm/{n}.png',q)
for n,b in dict(C2_3=(80,405,75,60),C2_4=(92,466,72,58),D_3=(66,490,72,52),D_4=(14,655,52,52),Z_2=(38,538,60,60),Z_1=(66,500,36,54),R_Z_1=(66,500,36,54),Z_4=(98,588,56,48),R_Z_4=(98,588,56,48)).items(): save(n,skin(n,b))
for n,b,sq in (('X_1',(138,512,92,90),(122,562,52,44)),('X_2',(140,528,82,82),(120,574,56,42)),('X_3',(48,198,82,80),(44,248,48,34))):
    q=skin(n,b); x,y,w,h=sq; r=q[y:y+h,x:x+w]; g=r[...,:3].max(2); m=((g<120)|(cv2.cvtColor(r[...,:3],cv2.COLOR_BGR2HSV)[...,1]<80)).astype('uint8'); m=cv2.dilate(m,np.ones((5,5))); q[y:y+h,x:x+w,:3]=cv2.inpaint(r[...,:3].copy(),m,5,cv2.INPAINT_TELEA); save(n,q)
q=cv2.imread(B+'S_3.png',-1); h=cv2.cvtColor(q[...,:3],cv2.COLOR_BGR2HSV); H,W=q.shape[:2]
c=((h[...,0]>82)&(h[...,0]<104)&(h[...,1]>18)&(h[...,1]<130)&(h[...,2]>190)).astype('uint8'); c[:540]=0; c[760:]=0; c[:,106:]=0; c[620:,94:]=0; c=cv2.dilate(cv2.morphologyEx(c,cv2.MORPH_OPEN,np.ones((3,3))),np.ones((3,3))); N,L,st,_=cv2.connectedComponentsWithStats(c); c=np.isin(L,[i for i in range(1,N) if st[i,4]>500]).astype('uint8'); print('cyan',c.sum()); q[c>0]=0
o=q.copy()
for y in range(450,516):
    for x in range(26,100):
        if ((x-62)/36.)**2+((y-482)/31.)**2<=1: k=y-447; sx=int(round(x+.27*k)); q[y,x]=o[447,min(max(sx,0),W-1)] if sx<103 else o[y,x]
cv2.imwrite(B+'S_3b.png',q); q=skin('S_3b',(34,692,48,58)); save('S_3',q)
# the referee's running shirt: the adidas mark and the dark curves of the real one
O=cv2.imread('m/O_3.png',-1); p=O[482:518,172:222]; d=np.clip((120-p[...,:3].max(2).astype('float32'))/60,0,1); d=cv2.resize(d,None,fx=1.0,fy=1.0); 
for n in [f'{r}IJ_1{i}' for r in('','R_') for i in(1,2,3,4)]:
    q=cv2.imread(f'{B}{n}.png',-1); L=np.zeros(q.shape[:2],'float32'); x,y=272,668
    M=cv2.getRotationMatrix2D((25,18),-10,1); e=cv2.warpAffine(d,M,(50,36)); L[y:y+36,x:x+50]=e
    S=4; G=np.zeros((q.shape[0],q.shape[1]),'uint8')
    def curve(P,w0,w1):
        P=np.array(P,'float32'); t=np.linspace(0,1,60)[:,None]; c=(1-t)**2*P[0]+2*(1-t)*t*P[1]+t**2*P[2]
        for i,(a,b) in enumerate(c): cv2.circle(G,(int(a*16),int(b*16)),int(16*(w0+(w1-w0)*abs(i/59-.35)/.65)),255,-1,cv2.LINE_AA,4)
    curve([(292,598),(262,606),(244,642)],5.5,1); curve([(398,560),(440,575),(452,622)],5.5,1); curve([(300,720),(316,760),(318,800)],4.5,2)
    L=np.maximum(L,G/255.); red=(q[...,2]>120)&(q[...,1]<110)&(q[...,3]>200); L*=red; q[...,:3]=(q[...,:3]*(1-L[...,None]*.88)+np.array([44,38,40])*L[...,None]*.88).astype('uint8'); save(n,q)
cv2.imwrite(B+'S_3c.png',cv2.imread('m/S_3.png',-1)); save('S_3',skin('S_3c',(66,696,20,34)))
def tape(n,P):
    q=cv2.imread(f'm/{n}.png',-1); H,W=q.shape[:2]; P=np.array(P,'float32'); K=4
    M=np.zeros((H,W),'uint8'); cv2.fillPoly(M,[np.int32(P*16)],255,cv2.LINE_AA,4); al=(q[...,3]>40).astype('uint8'); ds=cv2.distanceTransform(al,cv2.DIST_L2,5); lum=q[...,:3].max(2)
    m=(M/255.)*(ds>2.6); m=cv2.GaussianBlur(m.astype('float32'),(0,0),.7)*(ds>1.5); sh=np.clip(.80+.2*(ds-2)/9,.80,1)[...,None]; t=np.array([218,232,238])*sh
    q[...,:3]=np.clip(q[...,:3]*(1-m[...,None])+t*m[...,None],0,255); a,b,c,d=P   # a-b and c-d run across the arm
    L=np.zeros((H,W),'uint8')
    for u,w in ((0,2),(1,2),(.36,1),(.68,1)): p,r=a+(d-a)*u,b+(c-b)*u; T=np.zeros((H,W),'uint8'); cv2.line(T,tuple(int(v*16) for v in p),tuple(int(v*16) for v in r),255 if w>1 else 120,w,cv2.LINE_AA,4); L=np.maximum(L,T)
    l=(L/255.*(ds>1.5)*.85)[...,None]; q[...,:3]=q[...,:3]*(1-l)+np.array([30,38,60])*l; save(n,q)
tape('C2_3',[(562,508),(568,552),(596,543),(588,500)]); tape('C2_4',[(455,566),(480,536),(494,556),(472,586)]); tape('D_3',[(433,558),(457,527),(471,547),(449,577)])
tape('D_4',[(296,650),(338,642),(344,667),(300,676)]); tape('S_3',[(294,690),(324,682),(332,706),(297,714)]); tape('Z_2',[(556,366),(566,406),(592,394),(582,360)])
tape('Z_3',[(168,452),(168,504),(193,504),(193,452)])
for n in('Z_4','R_Z_4'): tape(n,[(400,604),(450,600),(451,622),(402,628)])
