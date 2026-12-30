"""in lại số áo và chữ trên áo đã bị máy vẽ sai: inlai.json {clip:[{p:mảng in, nen:do|trang|navy, bo:[rộng,cao] so với bề ngang chữ, k:{khung:[x,y,bề ngang,góc]}, bam:1 bám theo vệt in cũ}]}
toạ độ trên khung 576x1024. python3 inlai.py clip ra.jpg khung,khung.. x y w h : xem thử"""
import cv2,numpy as np,json,os,functools
H_=os.path.dirname(os.path.abspath(__file__))
# mảng in lấy từ chính tranh của mình: tranh, x,y,w,h, góc nghiêng trong tranh, nền
MANG={'snap':('d4d',304,654,114,66,0,'do'),'37':('d3b',177,827,80,80,15,'do')}
if os.path.exists(H_+'/mang.json'): MANG.update({k:tuple(v) for k,v in json.load(open(H_+'/mang.json')).items()})
def vet(i,nen):
    i=i.astype(np.int16); b,g,r=i[...,0],i[...,1],i[...,2]
    if nen=='do': return np.minimum(b,g)-.42*r-2.*np.maximum(0,g-np.maximum(b,r)-4)-1.*np.maximum(0,g-b-28)-2.*np.maximum(0,115-r)   # trắng trên đỏ
    if nen=='navy': return np.minimum(np.minimum(b,g),r)-95.
    return 150.-i.max(2)                                # đen trên quần trắng
@functools.lru_cache(32)
def mang(p):
    if p[0]=='@':   # chữ số vẽ bằng phông
        from PIL import Image,ImageDraw,ImageFont
        f=ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf' if len(p)==2 else '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',300); b=f.getbbox(p[1:]); im=Image.new('L',(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(im).text((-b[0],-b[1]),p[1:],font=f,fill=255); return np.asarray(im).astype(np.float32)/255
    t,x,y,w,h,a,nen=MANG[p]; k=6; c=cv2.imread(f'{H_}/mau/{t}-goc.jpg')[y:y+h,x:x+w]; c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); v=vet(c,nen).astype(np.float32); A=np.clip((v-25)/45,0,1)
    M=cv2.getRotationMatrix2D((w*k/2,h*k/2),a,1); A=cv2.warpAffine(A,M,(w*k,h*k)); ys,xs=np.where(A>.5); return A[ys.min():ys.max()+1,xs.min():xs.max()+1]
def noi(K,f):
    K=sorted((int(a),b) for a,b in K.items())
    if f<=K[0][0]: return np.array(K[0][1],float)
    for (a,p),(b,q) in zip(K,K[1:]):
        if f<=b: return np.array(p,float)+(np.array(q,float)-np.array(p,float))*(f-a)/(b-a)
    return np.array(K[-1][1],float)
def hop(sh,x,y,w,h,a):
    m=np.zeros(sh[:2],np.uint8); cv2.fillPoly(m,[cv2.boxPoints(((x,y),(w,h),a)).astype(np.int32)],1); return m
def lan(q,o,nen,rong,lon):
    """thêm cả mảnh chữ cũ chạm hộp, bỏ mảnh quá lớn (cổ áo, viền)"""
    n,L,S,_=cv2.connectedComponentsWithStats((vet(o,nen)>8).astype(np.uint8)&rong); out=np.zeros_like(q)
    for i in set(np.unique(L[q>0]))-{0}:
        if S[i,4]<lon: out[L==i]=1
    return out
def ap(F,ds):
    """F: danh sách khung BGR, sửa tại chỗ"""
    for d in ds:
        nen=d.get('nen','do'); A=mang(d['p']) if d.get('p') else None; A=cv2.resize(A,(A.shape[1],int(A.shape[0]*d['cao']))) if d.get('cao') else A; r=A.shape[0]/A.shape[1] if A is not None else 1; bw,bh=d.get('bo',[1.15,1.2]); f0,f1=d.get('tu',0),d.get('den',len(F)-1); P=[]
        for f in range(f0,min(f1,len(F)-1)+1):
            x,y,w,a=noi(d['k'],f); 
            if d.get('bam',1):
                for _ in range(3):
                    q=hop(F[f].shape,x,y,w*bw,w*r*bh,a)&(vet(F[f],nen)>25); ys,xs=np.where(q)
                    if len(xs)>30: x+=np.clip(xs.mean()-x,-6,6); y+=np.clip(ys.mean()-y,-6,6)
            P.append((x,y,w,a))
        P=np.array(P); Q=P.copy()
        for i in range(len(P)): a,b=max(0,i-1),i+2; Q[i]=P[a:b].mean(0)
        for i,f in enumerate(range(f0,f0+len(P))):
            x,y,w,a=Q[i]; o=F[f]; LU=((o.min(2)>135)&(o[...,0].astype(int)>o[...,2].astype(int)-70)).astype(np.float32)
            if d.get('to'): # tô kín hộp bằng màu vải rồi in số
                m=cv2.GaussianBlur(hop(o.shape,x,y,w*bw,w*bh,a).astype(np.float32),(0,0),.8)[...,None]; o[:]=(o*(1-m)+np.array(d['to'],float)*m).astype(np.uint8)
            q=hop(o.shape,x,y,w*bw,w*r*bh,a)&(vet(o,nen)>8); q=lan(q,o,nen,hop(o.shape,x,y,w*bw*1.45,w*r*bh*1.6,a),d.get('lon',.45)*w*w*r); q=cv2.dilate(q,np.ones((5,5),np.uint8)); q=q&(1-hop(o.shape,*noi(d['che'],f))) if d.get('che') else q; x0,x1,y0,y1=int(max(0,x-w*1.2)),int(min(o.shape[1],x+w*1.2)),int(max(0,y-w*1.2)),int(min(o.shape[0],y+w*1.2)); R=o[y0:y1,x0:x1]
            if d.get('son'):   # tô vệt chữ cũ bằng màu vải sáng ngay trong hộp (không hút viền đen vào)
                u=o[hop(o.shape,x,y,w*bw,w*r*bh,a)>0]; u=u[u.min(1)>200]; m_=cv2.GaussianBlur(q.astype(np.float32),(0,0),.8)[...,None]; o[:]=(o*(1-m_)+(np.median(u,0) if len(u)>20 else np.array([244,244,243.]))*m_).astype(np.uint8); q=q*0
            if d.get('vai'):
                z=hop(o.shape,x,y,w*bw,w*r*bh,a)&(vet(o,nen)>-60); z=cv2.dilate(z,np.ones((3,3),np.uint8))[y0:y1,x0:x1].astype(np.float32); z=(z*(1-LU[y0:y1,x0:x1]))[...,None]; u=o[int(y-w*.6):int(y+w*.6),int(x-w*.7):int(x+w*.7)].reshape(-1,3); u=u[(u[:,1]>150)&(u[:,0]<110)]; vv=np.median(u,0) if len(u)>40 else np.array(d['vai'],float); R[:]=(R*(1-z)+vv*z).astype(np.uint8)
            else: R[:]=R if d.get('to') else cv2.inpaint(R,q[y0:y1,x0:x1],4,cv2.INPAINT_TELEA)
            if A is None: continue
            k=w*d.get('co',1)/A.shape[1]; h_,w_=A.shape; h_,w_=A.shape; M=cv2.getRotationMatrix2D((w_/2,h_/2),-a,k); M[0,2]+=x-w_/2-x0; M[1,2]+=y-h_/2-y0; B=cv2.GaussianBlur(A,(0,0),.45/k)
            m=cv2.warpAffine(B,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA)[...,None]; mau=np.array(d.get('mau',[26,22,24] if nen=='trang' else [238,240,242]),float)
            if d.get('che'): m=m*(1-hop(o.shape,*noi(d['che'],f))[y0:y1,x0:x1,None])
            if d.get('luoi'): m=m*(1-cv2.GaussianBlur(cv2.dilate(LU,np.ones((2,2))),(0,0),.5)[y0:y1,x0:x1,None])
            R[:]=(R*(1-m)+mau*m).astype(np.uint8)
    return F
if __name__=='__main__':
    import sys; c=sys.argv[1]; V=cv2.VideoCapture(os.environ.get('CLIP','/tmp/w/fw/ra/')+c+'.mp4'); F=[]
    while 1:
        ok,f=V.read()
        if not ok: break
        F.append(f)
    J=json.load(open(H_+'/inlai.json')).get(c,[]); G=[f.copy() for f in F]; ap(G,J); x,y,w,h=map(int,sys.argv[4:8]); N=[int(n) for n in sys.argv[3].split(',')]; s=1960/len(N)/w
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack([cv2.resize(X[n][y:y+h,x:x+w],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC) for n in N]) for X in (F,G)]))
