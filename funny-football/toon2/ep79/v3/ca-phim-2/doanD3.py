# doan nga ban 3: them 96 va Mane phia sau, may lui rong hon, vun co manh
import cv2,numpy as np,functools,os
import ghep5 as g
from ghep5 import W,H,Rn,dong,sach,em,net,_X,_Y
from cat7 import nguoi
PL=80; CW=1400; CH=2120
Z=np.load('phuD.npz'); A,Am,B,Bm=[Z[c] for c in ('a','am','b','bm')]
_z=np.load('nenD.npz'); pl=_z['n'][:,PL:PL+1080]; PHU=_z['p'][:,PL:PL+1080]; _p=pl[:1876,10:1070]; plx=cv2.copyMakeBorder(_p,120,244,PL+10,CW-1070-PL,cv2.BORDER_REFLECT_101); _q=cv2.GaussianBlur(plx,(0,0),16); _w=np.clip((np.arange(plx.shape[0])-1960)/90,0,1)[:,None,None]; plx=(plx*(1-_w)+_q*.92*_w).astype(np.uint8)  # goc: x+PL, y+120
TY=lambda k:float(np.interp(k,[85,90,95,100,105,110,115,120,125,130,135],[-44.1,-35.7,-27.8,-19.8,-11.3,-2.1,7.3,18.8,29.2,39.2,48.6]))
@functools.lru_cache(60)
def matna(n):
    f=f'/tmp/v8/tach/D{n}.png'
    if not os.path.exists(f): 
        o=sach(Rn(n)); m=nguoi(o); t=TY(Rn(n)); M=np.float32([[1,0,0],[0,1,-t]]); p=cv2.warpAffine(pl,M,(W,H),borderMode=cv2.BORDER_REFLECT_101); h=cv2.warpAffine((PHU>0).astype(np.uint8),M,(W,H)); df=cv2.GaussianBlur(np.abs(o.astype(np.float32)-p).max(2),(0,0),2.2); nn=((df<17)&(h>0)).astype(np.uint8); nn=cv2.morphologyEx(nn,cv2.MORPH_OPEN,np.ones((9,9)))
        k_,l,st,_=cv2.connectedComponentsWithStats(nn); nn=np.isin(l,[j for j in range(1,k_) if st[j,4]>900]).astype(np.uint8); nn=cv2.dilate(nn,np.ones((5,5))); m=m*(1-cv2.GaussianBlur(nn.astype(np.float32),(0,0),1)); cv2.imwrite(f,(m*255).astype(np.uint8))
    return cv2.imread(f,0)
def sacm(k):
    k=k*.8; a=int(np.floor(k)); u=float(k-a)
    if u<.02: return matna(a).astype(np.float32)/255
    f=cv2.GaussianBlur(dong(a),(0,0),2); s=-u if u<.5 else 1-u
    return cv2.remap(matna(a if u<.5 else a+1),(_X+f[...,0]*s).astype(np.float32),(_Y+f[...,1]*s).astype(np.float32),cv2.INTER_LINEAR).astype(np.float32)/255
import chanD
_K=np.load('chanD.npy',allow_pickle=True).item()
@functools.lru_cache(4)
def giay(b):
    R=chanD.rd(chanD.B[b]['moc']); p=np.int32(chanD.B[b]['pg']); a=np.zeros(R.shape[:2],np.uint8); cv2.fillPoly(a,[p],1); g=np.full(a.shape,2,np.uint8); g[cv2.dilate(a,np.ones((13,13)))==0]=0; g[a>0]=3; g[cv2.erode(a,np.ones((13,13)))>0]=1
    y0,y1=p[:,1].min()-40,p[:,1].max()+40; c=R[y0:y1,0:220].copy(); gg=g[y0:y1,0:220].copy(); cv2.grabCut(c,gg,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); q=np.zeros_like(a); q[y0:y1,0:220]=np.isin(gg,(1,3)); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((5,5))); k_,l,st,_=cv2.connectedComponentsWithStats(q); q=(l==1+st[1:,4].argmax()).astype(np.float32); return R,q
def Mk(b,p):
    r=_K[b]; lo,hi=min(r),max(r); p=min(max(p,lo),hi); n=int(np.floor(p)); u=p-n; return r[n]*(1-u)+r[min(hi,n+1)]*u
def bu(C,a,o,ks,b,t):
    """ve giay day du ra ngoai mep trai cua khung goc; lam sach mat na quanh giay. ks: cac thoi diem (k) de nhoe"""
    R,q=giay(b); S=0; A=0
    for k in ks:
        M=np.vstack([Mk(b,k*.8),[0,0,1]])@np.float32([[1,0,-PL],[0,1,0],[0,0,1]]); M=M[:2].astype(np.float32); f=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP; m=cv2.warpAffine(q,M,(CW,CH),flags=f); im=cv2.warpAffine(R,M,(CW,CH),flags=f,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); A=A+m; S=S+im*m[...,None]
    n=len(ks); A=A/n; S=S/n/np.maximum(A[...,None],1e-3); return S,cv2.GaussianBlur(A,(0,0),.7)
def ghep(o,img,m,s,x,y,ax,ay,mo=1.1,sang=.93):
    """dat (ax,ay) cua lop vao (x,y)"""
    M=np.float32([[s,0,x-ax*s],[0,s,y-ay*s]]); sz=(o.shape[1],o.shape[0]); a=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),.4/s); q=cv2.warpAffine(cv2.GaussianBlur(img,(0,0),.42/s),M,sz).astype(np.float32); a=cv2.warpAffine(a,M,sz).astype(np.float32)/255; q=cv2.GaussianBlur(q,(0,0),mo) if 0 else q
    a=cv2.GaussianBlur(np.clip((a-.35)/.5,0,1),(0,0),.6)[...,None]; return o*(1-a)+q*sang*a
def bd(o,cx,cy,rx,ry,d=.4):
    a=np.zeros(o.shape[:2],np.float32); cv2.ellipse(a,(int(cx),int(cy)),(int(rx),int(ry)),0,0,360,d,-1); return o*(1-cv2.GaussianBlur(a,(0,0),4)[...,None]*np.array([.9,.75,.9]))
def vun(o,x,y,u,hat,n=34,ngang=60):
    """vun co: soi manh cung mau mat san, bung len roi roi trong 6 khung"""
    if u<0 or u>.2: return o
    r=np.random.default_rng(hat); a=np.zeros(o.shape[:2],np.float32); c=np.zeros(o.shape,np.float32)
    for _ in range(n):
        gc=r.uniform(-2.75,-.4); v=r.uniform(120,560); x0=x+r.uniform(-ngang,ngang); px=x0+np.cos(gc)*v*u; py=y+np.sin(gc)*v*u+2600*u*u/2*1.15; l=r.uniform(3,8); t=r.uniform(0,3.1)+u*r.uniform(-20,20)
        if py>y+16: continue
        vx,vy=np.cos(t)*l,np.sin(t)*l; m=np.zeros(o.shape[:2],np.float32); p0=(int((px-vx)*16),int((py-vy)*16)); p1=(int((px+vx)*16),int((py+vy)*16)); ph=[(46,112,100),(38,92,82),(70,140,122)][int(r.integers(3))]; cv2.line(a,p0,p1,.92,int(r.integers(2,4)),cv2.LINE_AA,4); cv2.line(c,p0,p1,ph,5,cv2.LINE_AA,4)
    a=(cv2.GaussianBlur(a,(0,0),.7)*(1 if u<.13 else (.2-u)/.07))[...,None]; return o*(1-a)+c*a
def doan(n=26):
    x=np.linspace(0,1,n+1); ks=90+43*np.minimum(1,(x/.72))**.9; ks=np.where(x>.72,133+3*(x-.72)/.28,ks); it=int(np.argmax(ks>=109)); ih=int(np.argmax(ks>=131)); print('tay',it,'hong',ih); R=[]
    for i in range(n):
        k=min(ks[i],136.2); o=g.sac(k); a=sacm(k); d=(ks[i+1]-ks[i])*.55
        if d>.5:
            fl=dong(int(k*.8)); mg=cv2.GaussianBlur(np.hypot(fl[...,0],fl[...,1]),(0,0),18)*.8*(ks[i+1]-ks[i]); m=np.clip((mg-9)/12,0,1)*np.clip((640-_X)/120,0,1); jj=[min(136.2,k+d*j/6) for j in range(7)]; v=sum(g.sac(j) for j in jj)/7; va=sum(sacm(j) for j in jj)/7; o=o*(1-m[...,None])+v*m[...,None]; a=a*(1-m)+va*m
        t=TY(k); u=i/(n-1); p8=k*.8; BU=[]
        for b in (['duoi'] if p8<91.9 else [])+(['tren'] if 99.9<p8 else []):
            S,mg_=bu(None,a,o,[k] if d<=.5 else [min(136.2,k+d*j/6) for j in range(7)],b,t); BU.append((S,mg_)); s_=mg_[:H,PL:PL+W]; ys=np.where(s_.max(1)>.5)[0]
            vg=np.clip((112-_X)/20,0,1)*np.clip((_Y-(ys.min()-70))/20,0,1)*np.clip((ys.max()+70-_Y)/20,0,1); a=a*(1-vg*(1-np.clip(cv2.dilate(s_,np.ones((3,3)))*1.2,0,1))); vb=vg
            if b=='tren': wx=1-vg
            else: wx=1-vg
            BU[-1]+=(wx,)
        # nen: tam sach (rong) + khung that o giua
        C=cv2.warpAffine(plx,np.float32([[1,0,0],[0,1,-120-t]]),(CW,CH),borderMode=cv2.BORDER_REFLECT_101).astype(np.float32); C[:, :]=C
        w=np.clip((np.minimum(_X[0],1079-_X[0])-3)/24,0,1)*np.ones((H,1)); w*=np.clip((H-_Y[:,:1])/130,0,1); w*=np.clip((_Y[:,:1]-70)/40,0,1); 
        for q_ in BU: w=w*q_[2]
        w=np.maximum(w,a)[...,None]; C[:H,PL:PL+W]=C[:H,PL:PL+W]*(1-w)+o*w
        e=1-(1-u)**2
        x9,y9=PL+212+58*e,1492-t; j9=min(16,2+int(round(15*e))); C=bd(C,x9+4,y9,60,7); C=ghep(C,A[j9],Am[j9],.50,x9,y9,235,828)
        ng=np.exp(-((u-.18)/.16)**2); xm,ym=PL+1092+10*e,1484-t; jm=min(21,8+int(round(13*u))); C=bd(C,xm,ym,66,7); C=ghep(C,B[jm],Bm[jm],.415*(1-.012*ng),xm,ym+3*ng,230,872)
        aa=np.clip((a-.45)/.45,0,1)[...,None]; C[:H,PL:PL+W]=C[:H,PL:PL+W]*(1-aa)+o*aa
        for S,mb,_ in BU: e_=(mb*np.clip((PL+16-np.arange(CW))/8,0,1))[...,None]; C=C*(1-e_)+S*e_
        C=vun(C,PL+905,1672-6,(i-it)/30,3,30,42); C=vun(C,PL+640,1655,(i-ih)/30,8,46,120)
        rg=lambda q,b:b*np.exp(-(i-q)/30*16)*np.sin((i-q)/30*70+.9) if i>=q else 0
        p=em(np.clip((i-ih-1)/(n-ih),0,1)); s=.905+.27*p; cx=PL+560+110*p; cy=1010+95*p+.0; M=np.float32([[s,0,540-cx*s],[0,s,990-cy*s+rg(it,6)+rg(ih,16)]])
        M[0,2]=min(M[0,2],-s*(PL-24)); M[1,2]=min(0,M[1,2]); R.append(net(cv2.warpAffine(C,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)))
    return R
if __name__=='__main__':
    F=np.array([f.clip(0,255).astype(np.uint8) for f in doan()]); np.save('segD.npy',F); r=[cv2.resize(f,(220,391),interpolation=3) for f in F]; r+= [r[0]*0]*(27-len(r)); cv2.imwrite('z.jpg',np.vstack([np.hstack(r[i:i+9]) for i in (0,9,18)]))
