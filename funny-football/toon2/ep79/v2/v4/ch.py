import cv2,numpy as np,sys
sys.path.insert(0,'/tmp/v3'); cv2.setNumThreads(1)
W,H,FPS=1080,1920,30
def ss(a,b,t): t=np.clip((t-a)/(b-a),0,1); return t*t*(3-2*t)
def ek(t,P):  # nội suy mượt qua mốc
    for (a,x),(b,y) in zip(P,P[1:]):
        if t<=b: return x+(y-x)*float(ss(a,b,t))
    return P[-1][1]
def nz(t,f,s=0): return float(np.sin(t*f*6.283+s)*.6+np.sin(t*f*1.73*6.283+s*2.1)*.4)
def G(u,v,x,y,sx,sy=None): sy=sy or sx; return np.exp(-((u-x)/sx)**2-((v-y)/sy)**2)
def st(a,b,v): t=np.clip((v-a)/(b-a),0,1); return t*t*(3-2*t)
def quay(u,v,c,deg,w):
    th=np.deg2rad(-deg); du,dv=u-c[0],v-c[1]; return w*(du*np.cos(th)-dv*np.sin(th)-du),w*(du*np.sin(th)+dv*np.cos(th)-dv)
_LOP={}
def lop(n):
    if n not in _LOP:
        import sua_lop; z=np.load(f'/tmp/v4/L_{n}.npz'); L_=(z['im'],z['a'].astype('f4')/255,z['o'].astype('f4')); _LOP[n]=sua_lop.sua(n,*L_,'/tmp/v4/chu.ttf') if n in('R','M','P','B','O','K1','K5','K7') else L_
    return _LOP[n]
def dat(F,im,a,o,s,g,t,bien=None,sang=1.,kieu=cv2.INTER_LINEAR):
    """đặt lớp: điểm nguồn g -> điểm hình t, phóng s; bien(u,v)->(du,dv) cộng vào tọa độ nguồn"""
    h,w=a.shape; x0=max(0,int((o[0]-g[0])*s+t[0]-40)); x1=min(F.shape[1],int((o[0]+w-g[0])*s+t[0]+40)); y0=max(0,int((o[1]-g[1])*s+t[1]-40)); y1=min(F.shape[0],int((o[1]+h-g[1])*s+t[1]+40))
    if x1<=x0 or y1<=y0: return
    v,u=np.mgrid[y0:y1,x0:x1].astype('f4'); u=(u-t[0])/s+g[0]; v=(v-t[1])/s+g[1]
    if bien: du,dv=bien(u,v); u=u+du; v=v+dv
    mx,my=(u-o[0]).astype('f4'),(v-o[1]).astype('f4'); p=cv2.remap(im,mx,my,kieu,borderMode=cv2.BORDER_REPLICATE).astype('f4')*sang; q=cv2.remap(a,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)[...,None]
    F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-q)+np.clip(p,0,255)*q
def mat(im,o,U,L,c,r,nham=0.,da=(70,120,185),k=5,iris=(28,42,70)):
    """vẽ lại mắt trong hốc: U, L đường mi trên/dưới (tọa độ nguồn), c tâm tròng, nham 0..1"""
    U=np.array(U,float); L=np.array(L,float); x0=int(min(U[:,0].min(),L[:,0].min())-6); x1=int(max(U[:,0].max(),L[:,0].max())+7); y0=int(U[:,1].min()-7); y1=int(L[:,1].max()+7)
    R=im[int(y0-o[1]):int(y1-o[1]),int(x0-o[0]):int(x1-o[0])]; big=cv2.resize(R,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).astype('f4'); h,w=big.shape[:2]; X=np.arange(w)/k+x0
    fu=np.interp(X,U[:,0],U[:,1]); fl=np.interp(X,L[:,0],L[:,1]); sm=lambda f: np.convolve(np.pad(f,2*k,'edge'),np.ones(4*k+1)/(4*k+1),'valid'); fu,fl=sm(fu),sm(fl); a0=max(U[0,0],L[0,0]); a1=min(U[-1,0],L[-1,0]); tr=(X>=min(U[0,0],L[0,0]))&(X<=max(U[-1,0],L[-1,0]))
    yy,xx=np.mgrid[0:h,0:w]; yy=yy/k+y0; xx=xx/k+x0; op=(yy>fu)&(yy<fl)&tr; fm=fu+(fl-fu)*nham
    S=np.zeros_like(big); sh=np.clip((yy-fu)/np.maximum(fl-fu,.1),0,1)[...,None]; S[:]=np.array([232,236,238])*(.70+.30*np.clip(sh*2.2,0,1)); d=np.hypot(xx-c[0],yy-c[1])
    S[d<r]=(14,16,20); S[d<r*.86]=iris; S[d<r*.5]=(8,8,10); S[np.hypot(xx-c[0]+r*.34,yy-c[1]+r*.36)<r*.24]=(250,250,250)
    q=op&(yy>=fm); big[q]=S[q]; q=op&(yy<fm); big[q]=(np.array(da)*(.80+.2*sh))[q]
    lw=max(1.,r*.20); q=(abs(yy-fm)<lw)&tr&(yy<=fl+lw); big[q]=(12,14,20); q=(abs(yy-fl)<lw*.45)&tr; big[q]=big[q]*.35+np.array([18,24,40])*.65
    if nham>.15: q=(abs(yy-fu)<lw*.4)&tr; big[q]=big[q]*.5+np.array([30,50,85])*.5
    im[int(y0-o[1]):int(y1-o[1]),int(x0-o[0]):int(x1-o[0])]=np.clip(cv2.resize(big,(R.shape[1],R.shape[0]),interpolation=cv2.INTER_AREA),0,255)
_B=None
def bounou(F,t,x,y,s,g,lean,arm,cr,hd,nham=.05,sway=0.,bong=None,kieu=cv2.INTER_LINEAR,lat=False):
    """thủ môn: tay cắt rời, xoay ở mép tay áo; chân đứng, thân lắc"""
    global _B
    if _B is None:
        im,a,o=lop('B'); P=[(236,548),(262,556),(276,580),(270,652),(214,716),(207,826),(172,874),(90,874),(98,790),(160,700),(200,600)]; R=[]
        for sg in (1,-1):
            q=np.int32([((X if sg==1 else 883-X)/1.6,Y/1.6) for X,Y in P]); m=np.zeros(a.shape,'f4'); cv2.fillPoly(m,[q],1.,cv2.LINE_AA); R.append(m)
        _B=(im,a*(1-np.maximum(*R)),[a*r for r in R],o)
    im,base,tay,o=_B; im=im.copy(); s0=1/1.6; U=lambda P:[(X*s0-120,Y*s0+1290) for X,Y in P]; c1=(478*s0-120+g*3.5,217*s0+1290); c2=(536*s0-120+g*3,217*s0+1290)
    mat(im,o,U([(455,212),(466,203),(482,202),(498,210)]),U([(455,220),(470,230),(486,230),(498,222)]),c1,5.2,nham,(70,115,170),6); mat(im,o,U([(520,209),(532,202),(544,203),(554,211)]),U([(520,222),(532,230),(544,229),(554,220)]),c2,5.0,nham,(70,115,170),6)
    if lat:
        x_=300; w_=min(x_,im.shape[1]-x_)-1; m_=np.zeros(base.shape,'f4'); m_[:222]=1; cv2.fillPoly(m_,[np.int32([(256,215),(344,215),(342,238),(330,252),(318,268),(300,288),(282,268),(270,252),(258,238)])],1.,cv2.LINE_AA); m_=cv2.GaussianBlur(m_,(0,0),1.)[:,x_-w_:x_+w_]; f1=im[:,x_-w_:x_+w_]; b1=base[:,x_-w_:x_+w_]
        nb=b1*(1-m_)+b1[:,::-1]*m_; ni=(f1*(b1*(1-m_))[...,None]+f1[:,::-1]*(b1[:,::-1]*m_)[...,None])/np.maximum(nb,1e-3)[...,None]; ni=np.where(nb[...,None]>.02,ni,f1); im=im.copy(); base=base.copy(); im[:,x_-w_:x_+w_]=np.clip(ni,0,255).astype('u1'); base[:,x_-w_:x_+w_]=nb
    def than(u,v):
        w=st(2010,1720,v); d=quay(u,v,(156,1990),lean,w); return d[0]-sway*w,d[1]-cr*w
    def dau(u,v):
        d=than(u,v); h=quay(u+d[0],v+d[1],(180,1545),hd,st(1560,1505,v+d[1])); return d[0]+h[0],d[1]+h[1]
    def ta(i):
        pv=((256 if i==0 else 627)*s0-120,566*s0+1290); sg=1 if i==0 else -1
        def b(u,v): d=than(u,v); q=quay(u+d[0],v+d[1],pv,sg*arm[i],1.); return d[0]+q[0],d[1]+q[1]
        return b
    if bong:
        for dx in (-215,215): bong(F,x+dx*s,y+4,75*s,11*max(1,s),.7)
    for i in (0,1): dat(F,im,tay[i],o,s,(156,2015),(x,y),ta(i),kieu=kieu)
    dat(F,im,base,o,s,(156,2015),(x,y),dau,kieu=kieu)
