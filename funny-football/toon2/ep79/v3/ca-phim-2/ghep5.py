# cu moc ban 5: ghep tu clip Canva K6 (k6f/), K6-4 dong, sau khung thanh. 30 fps, BGR
import cv2,numpy as np,functools
import c3,inclip
W,H=1080,1920
raw=functools.lru_cache(64)(lambda k:cv2.imread(f'/tmp/v8/k6f/{int(k)+1:03d}.png'))
_Y,_X=np.mgrid[0:H,0:W].astype(np.float32)
STILL=cv2.imread('/tmp/v8/goc/K6-5f.png')
def mat_bounou(o,k):
    """dan lai mat Bounou tu hinh tinh K6-5, bam theo khung"""
    x0,y0,x1,y1=385,470,530,640; g=lambda a:cv2.GaussianBlur(cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32)
    A=g(STILL[y0:y1,x0:x1]); best=None
    for dx,dy in ((0,0),(4,-14),(8,-28),(0,-40),(-8,-14)):
        M=np.float32([[1,0,dx],[0,1,dy]])
        try: c,M=cv2.findTransformECC(A,g(o[y0-60:y1+60,x0-60:x1+60]),np.float32([[1,0,60+dx],[0,1,60+dy]]),cv2.MOTION_AFFINE,(3,80,1e-5),None,3)
        except cv2.error: continue
        if best is None or c>best[0]: best=(c,M)
    if best is None or best[0]<.8: return o,0
    m=np.zeros(A.shape,np.float32); cv2.fillPoly(m,[np.array([(x-x0,y-y0) for x,y in [(424,545),(440,528),(490,524),(494,548),(498,575),(494,600),(486,610),(470,612),(446,594),(428,584)]],np.int32)],1.); m=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5))),(0,0),2)
    M=best[1]; s=(x1-x0+120,y1-y0+120); im=cv2.warpAffine(STILL[y0:y1,x0:x1],M,s,flags=cv2.INTER_CUBIC); mm=cv2.warpAffine(m,M,s)[...,None]
    q=o[y0-60:y1+60,x0-60:x1+60].astype(np.float32); o=o.copy(); o[y0-60:y1+60,x0-60:x1+60]=(q*(1-mm)+im*mm).clip(0,255).astype(np.uint8); return o,best[0]
def mat_ron(o,k):
    """tu khung 125 hai mat lech nhau: dan mat cua khung 122, bam theo dau"""
    if k<=122 or k>137: return o
    A0=raw(122); x0,y0,x1,y1=850,780,1010,1000; g=lambda a:cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32); M=np.float32([[1,0,60],[0,1,60]])
    if DAU is None:
        return o
    x0,y0,x1,y1=DAU; m0=np.zeros((y1-y0,x1-x0),np.float32); cv2.ellipse(m0,((x1-x0)//2-4,(y1-y0)//2),(int((x1-x0)*.33),int((y1-y0)*.36)),12,0,360,1.,-1); m0=cv2.GaussianBlur(m0,(0,0),7)
    for j in range(123,k+1):
        a=g(raw(j)[y0-60:y1+60,x0-60:min(W,x1+60)]); _,M=cv2.findTransformECC(g(A0[y0:y1,x0:x1]),a,M,cv2.MOTION_EUCLIDEAN,(3,80,1e-5),None,3)
    s=a.shape[::-1]; im=cv2.warpAffine(A0[y0:y1,x0:x1],M,s,flags=cv2.INTER_CUBIC); mm=cv2.warpAffine(m0,M,s)[...,None]*min(1,(k-122)/3); o=o.copy(); q=o[y0-60:y1+60,x0-60:min(W,x1+60)]; q[:]=(q*(1-mm)+im*mm).clip(0,255).astype(np.uint8); return o
DAU=(820,955,1010,1145)
DD=np.array([(406,528),(408,508),(416,496),(432,489),(452,488),(467,495),(474,512),(474,548),(469,580),(455,584),(436,575),(428,567),(418,562),(409,551),(406,538)],np.float32)
def quay(o,k,goc=None):
    """quay dau Bounou sang trai nhin theo bong: lat dau quanh co"""
    G=lambda a:cv2.GaussianBlur(cv2.cvtColor(a[440:640,370:520],cv2.COLOR_BGR2GRAY),(0,0),1.5).astype(np.float32); d=np.eye(2,3,dtype=np.float32)
    _,d=cv2.findTransformECC(G(raw(290)),G(raw(k)),d,cv2.MOTION_TRANSLATION,(3,60,1e-4),None,3); dx,dy=float(d[0,2]),float(d[1,2]); D=np.float32([[1,0,dx],[0,1,dy]])
    P_=lambda l:np.int32((np.array(l,np.float32)+[dx,dy])*16); o=o.astype(np.float32); m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[P_(DD)],1.,cv2.LINE_AA,4)
    ax=439+dx; F_=np.float32([[-1,0,2*ax],[0,1,0]]); dau=cv2.warpAffine(o,F_,(W,H)); md=cv2.warpAffine(m,F_,(W,H))
    den=(cv2.dilate(m,np.ones((5,5))))[...,None]; nen=np.roll(o,-60,1); o1=o*(1-den)+nen*den
    vai=np.zeros((H,W),np.float32); cv2.fillPoly(vai,[P_([(408,566),(428,557),(452,556),(484,565),(484,600),(408,600)])],1.,cv2.LINE_AA,4); vai=(cv2.GaussianBlur(vai,(0,0),1.2)*den[...,0])[...,None]; o1=o1*(1-vai)+np.array([36,33,33])*vai
    da=np.zeros((H,W),np.float32); cv2.fillPoly(da,[P_([(427,556),(453,556),(453,574),(440,593),(427,580)])],1.,cv2.LINE_AA,4); mau=np.median(o[int(576+dy):int(586+dy),int(431+dx):int(437+dx)].reshape(-1,3),0); da=da[...,None]; o1=o1*(1-da)+mau*.86*da
    cv2.polylines(o1,[P_([(454,554),(454,574),(441,594)])],False,(16,14,14),2,cv2.LINE_AA,4)
    md=cv2.GaussianBlur(md,(0,0),.6)[...,None]; return (o1*(1-md)+dau*md).clip(0,255).astype(np.uint8)
@functools.lru_cache(40)
def sach(k):
    if 267<=k<=345:
        o=c3.sach(k) if k>=283 else raw(k); o=mat_bounou(o,k)[0]; return quay(o,k) if k>=293 else o
    return mat_ron(inclip.dan(raw(k),k),k)
# clip Canva la 24 hinh/giay nhoi vao 30: cu 5 khung lap 1 (khung k%5==1 trung khung truoc). Danh so lai theo khung that
Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
_dis=cv2.DISOpticalFlowGenerator_create if hasattr(cv2,'DISOpticalFlowGenerator_create') else None
@functools.lru_cache(8)
def dong(k):
    g=lambda j:cv2.resize(cv2.cvtColor(sach(Rn(j)),cv2.COLOR_BGR2GRAY),(W//2,H//2)); D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f=D.calc(g(k),g(k+1),None); return cv2.resize(f,(W,H))*2
def giua(k):
    """khung o vi tri le k (noi bang luong quang hoc)"""
    k=k*.8; a=int(np.floor(k)); u=float(k-a)
    if u<.02: return sach(Rn(a)).astype(np.float32)
    f=dong(a); p=cv2.remap(sach(Rn(a)),(_X-f[...,0]*u).astype(np.float32),(_Y-f[...,1]*u).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); q=cv2.remap(sach(Rn(a+1)),(_X+f[...,0]*(1-u)).astype(np.float32),(_Y+f[...,1]*(1-u)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); return p*(1-u)+q*u
def vet(k0,k1,n=None,cua=.5):
    """khung ra: tron tu k0 toi k0+(k1-k0)*cua"""
    d=(k1-k0)*cua; n=n or max(1,int(6*d)); return sum(giua(k0+d*i/max(1,n-1)) for i in range(n))/n

def may(o,z,cx,cy,rx=0,ry=0,nghieng=0):
    """may quay: phong z quanh (cx,cy) dua ve giua khung"""
    M=cv2.getRotationMatrix2D((cx,cy),nghieng,z); M[0,2]+=W/2-cx+rx; M[1,2]+=H/2-cy+ry
    # khong lo mep
    if nghieng==0: M[0,2]=min(0,max(W-W*z,M[0,2])); M[1,2]=min(0,max(H-H*z,M[1,2]))
    return cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def net(o,a=.55): b=cv2.GaussianBlur(o,(0,0),1.5); return o+(o-b)*a
def co(o,x,y,u,hat=5,n=16,dai=1.):
    """manh co ban len; u giay sau luc cham"""
    if u<0 or u>.45: return o
    r=np.random.default_rng(hat); o=o.clip(0,255).astype(np.uint8).copy()
    for _ in range(n):
        g=r.uniform(-2.7,-.45); v=r.uniform(260,760)*dai; px=x+r.uniform(-45,45)+np.cos(g)*v*u; py=y+np.sin(g)*v*u+1500*u*u; a=r.uniform(0,3.1)+u*r.uniform(-14,14); l=r.uniform(7,15)
        if py>y+30: continue
        d=np.array([np.cos(a),np.sin(a)])*l; e=np.array([-d[1],d[0]])*.22; p=np.array([[px,py]]); q=np.int32(np.vstack([p-d,p+e,p+d,p-e])); cv2.fillPoly(o,[q],[(62,150,96),(52,128,84),(80,176,120)][int(r.integers(3))],cv2.LINE_AA); cv2.polylines(o,[q],True,(22,44,26),1,cv2.LINE_AA)
    return o.astype(np.float32)
em=lambda u:u*u*(3-2*u)
def doanA(n=9):
    ks=138+(26.6*np.linspace(0,1,12)**1.15)[:n+1]; R=[]
    for i in range(n): u=i/(n-1); R.append(net(may(vet(ks[i],ks[i+1]),1.04+.20*u,540+20*u,960-330*u)))
    return R
P=lambda u:(540+(66-540)*u,372+(470-372)*u-70*np.sin(np.pi*u*.8),46-18*u)          # duong bong toi mep trong cot trai
def doanB(n=11,toi=11):
    q=np.linspace(284,312,n+1); R=[]
    for i in range(n):
        o=vet(q[i],q[i+1]); u=i/toi; v=(i+.45)/toi; p,r=P(u),P(v); s=0
        for j in range(24): w=j/23; s=s+c3.bong(o,(p[0]+(r[0]-p[0])*w,p[1]+(r[1]-p[1])*w),p[2]+(r[2]-p[2])*w,-55*i-26*w)
        t=em(min(1,i/(n-1))); R.append(net(may(s/24,1.5,600-300*t,640-40*t)))
    return R
def sac(k):
    """khung o vi tri le, luon net: chi keo tu khung goc gan nhat, khong tron hai khung"""
    k=k*.8; a=int(np.floor(k)); u=float(k-a)
    if u<.02: return sach(Rn(a)).astype(np.float32)
    f=dong(a); f=cv2.GaussianBlur(f,(0,0),2); s=-u if u<.5 else 1-u
    return cv2.remap(sach(Rn(a if u<.5 else a+1)),(_X+f[...,0]*s).astype(np.float32),(_Y+f[...,1]*s).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
def doanD(n=26):
    """roi: may giu rong thay ca hai ban chan toi khi hong cham co, roi moi tien vao mat"""
    x=np.linspace(0,1,n+1); ks=90+43*np.minimum(1,(x/.72))**.9; ks=np.where(x>.72,133+3*(x-.72)/.28,ks); tay=np.argmax(ks>=109)/30; hong=np.argmax(ks>=131)/30; R=[]; ih=int(round(hong*30))
    for i in range(n):
        t=i/30; k=min(ks[i],136.2); o=sac(k); d=(ks[i+1]-ks[i])*.55
        if d>.5: # chi chan nhoe, mat va than net
            fl=dong(int(k*.8)); mg=cv2.GaussianBlur(np.hypot(fl[...,0],fl[...,1]),(0,0),18)*.8*(ks[i+1]-ks[i]); m=np.clip((mg-9)/12,0,1)*np.clip((640-_X)/120,0,1); v=sum(sac(min(136.2,k+d*j/6)) for j in range(7))/7; o=o*(1-m[...,None])+v*m[...,None]
        o=co(co(o,905,1672,t-tay,3,12,.8),640,1668,t-hong,8,14,.62)
        rg=lambda t0,a:a*np.exp(-(t-t0)*16)*np.sin((t-t0)*70+.9) if t>=t0 else 0
        u=em(np.clip((i-ih-1)/(n-ih),0,1)); y=rg(tay,6)+rg(hong,16); R.append(net(may(o,1.02+.20*u,540+120*u,960+110*u,0,y)))
    return R
if __name__=='__main__':
    import time,sys; t=time.time()
    for ten in sys.argv[1:]:
        F=np.array(globals()['doan'+ten]()).clip(0,255).astype(np.uint8); np.save(f'/tmp/v8/seg{ten}.npy',F); print(ten,F.shape,time.time()-t)
        w=1980//min(11,len(F)); r=[cv2.resize(f,(w,w*16//9),interpolation=cv2.INTER_AREA) for f in F]
        while len(r)%11: r.append(r[0]*0)
        cv2.imwrite(f'/tmp/v8/z{ten}.jpg',np.vstack([np.hstack(r[i:i+11]) for i in range(0,len(r),11)]))
