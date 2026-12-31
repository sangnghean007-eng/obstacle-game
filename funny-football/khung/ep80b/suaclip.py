"""sửa riêng từng clip trước khi ráp: S[clip](F) sửa danh sách khung tại chỗ"""
import cv2,numpy as np,os
H_=os.path.dirname(os.path.abspath(__file__))
def xoa_ngang(o,cx,cy,r):
    """xoá vật tròn trên cỏ: lấy cỏ hai bên cùng hàng (vạch ngang vẫn liền)"""
    h,w=o.shape[:2]; x0,x1=int(max(0,cx-r)),int(min(w,cx+r)); y0,y1=int(max(0,cy-r)),int(min(h,cy+r)); n=x1-x0; Y,X=np.mgrid[y0:y1,x0:x1]
    L=o[y0:y1,max(0,x0-8):x0].astype(np.float32).mean(1) ; R=o[y0:y1,x1:min(w,x1+8)].astype(np.float32).mean(1) if x1<w-4 else L; u=((X-x0)/max(1,n))[...,None]; P=L[:,None]*(1-u)+R[:,None]*u; P=P+cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,P.shape[:2]).astype(np.float32),(0,0),2.2)[...,None]*14
    d=np.hypot(X-cx,Y-cy)[...,None]; m=np.clip((r-d)/4,0,1); q=o[y0:y1,x0:x1]; q[:]=(q*(1-m)+P*m).astype(np.uint8)
def d3c(F):
    # bóng trong tranh gốc rời chân: bỏ bóng của máy, vẽ đường bay riêng (xem them.py)
    for i in range(0,7): x,y=[(484,777),(484,777),(484,777),(484,777),(484,777),(487,800),(498,838)][i]; xoa_ngang(F[i],x,y,72 if i<5 else 82)
def bong(clip,x,y,r):
    """mảng bóng RGBA từ tranh gốc"""
    o=cv2.imread(f'{H_}/mau/{clip}-goc.jpg'); q=o[y-r:y+r,x-r:x+r].copy(); Y,X=np.mgrid[-r:r,-r:r]; a=np.clip(r-1-np.hypot(X+.5,Y+.5),0,1)*255; return np.dstack([q[...,::-1],a]).astype(np.float32)
def d4c(F):
    # băng tay thứ hai máy vẽ thừa ở tay kia: nhuộm lại thành tay áo đỏ
    for o in F[20:]:
        q=o[500:640,285:380]; f=q.astype(np.float32); m=np.clip((f.min(2)-105)/40,0,1); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),.8)[...,None]; v=f.mean(2,keepdims=True)/235; q[:]=np.clip(f*(1-m)+v*np.array([38,30,196.])*m,0,255).astype(np.uint8)
def d3b(F):
    # vệt đỏ lem trên cỏ: trả về màu cỏ, giữ độ sáng
    for o in F:
        for x0,x1,y0,y1 in((0,300,205,330),(430,576,235,335)):
            q=o[y0:y1,x0:x1]; f=cv2.GaussianBlur(q,(0,0),1.5).astype(np.float32); d=f[...,2]-f[...,1]; e=np.abs(cv2.blur(d,(9,9))-d); m=((d>-6)&(d<72)&(f[...,2]>45)&(f[...,0]<f[...,1]+12)&(e<16)).astype(np.float32); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,13))); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))),(0,0),2)[...,None]
            g=q.astype(np.float32); L=g@np.array([.114,.587,.299]); c=np.stack([L*.62,L*1.13,L*.86],2); q[:]=np.clip(g*(1-m)+c*m,0,255).astype(np.uint8)
def d5a(F):
    # bảng điện: máy đổi 6 thành 8; lấy lại số 6 của khung đầu (bảng đứng yên)
    P=F[0][100:255,372:452].astype(np.float32); r=P[...,2]-P[...,:2].max(2); P=np.clip((P-20)*1.15+np.dstack([r*0,r*0,np.clip(r,0,80)*.5]),0,255); Y,X=np.mgrid[:155,:80]; m=np.clip(np.minimum(np.minimum(X,79-X),np.minimum(Y,154-Y))/5,0,1)[...,None]
    for o in F[1:]: q=o[100:255,372:452]; q[:]=(q*(1-m)+P*m).astype(np.uint8)
def d5e(F):
    # chữ số trên bảng: máy đổi 6 thành 8; vẽ lại số 6 kiểu bảng điện đúng chỗ, nghiêng theo bảng
    B=[]
    for o in F:
        f=o[400:660,180:560].astype(np.int16); m=((f[...,2]>110)&(f[...,2]-f[...,:2].max(2)>70)).astype(np.uint8); n,L,S_,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((5,5))))
        k=max(range(1,n),key=lambda i:S_[i,4] if S_[i,3]>S_[i,2] else 0) if n>1 else 0; ys,xs=np.where((L==k)&(m>0)); r=cv2.minAreaRect(np.stack([xs,ys],1).astype(np.float32)); (cx,cy),(w,h),a=r
        if w>h: w,h,a=h,w,a-90
        B.append((cx+180,cy+400,w,h,a if abs(a)<20 else 0))
    B=np.array(B); B=np.array([np.median(B[max(0,i-2):i+3],0) for i in range(len(B))]); w,h=np.median(B[:,2]),np.median(B[:,3])
    K=8; W_,H=int(w*K),int(h*K); t=W_//5; G=np.zeros((H,W_),np.uint8); g=t//4; seg=lambda x0,y0,x1,y1:cv2.line(G,(int(x0),int(y0)),(int(x1),int(y1)),255,t)
    e=t//2+2; mid=H//2; seg(e+g+t//2,e,W_-e-g-t//2,e); seg(e+g+t//2,mid,W_-e-g-t//2,mid); seg(e+g+t//2,H-e,W_-e-g-t//2,H-e); seg(e,e+g+t//2,e,mid-g-t//2); seg(e,mid+g+t//2,e,H-e-g-t//2); seg(W_-e,mid+g+t//2,W_-e,H-e-g-t//2)
    for i,o in enumerate(F):
        x,y,_,_,a=B[i]; M=cv2.getRotationMatrix2D((W_/2,H/2),-a,1/K); M[0,2]+=x-W_/2; M[1,2]+=y-H/2; sh=(o.shape[1],o.shape[0])
        n=cv2.warpAffine(np.full((H+16*K,W_+12*K),255,np.uint8),cv2.getRotationMatrix2D((0,0),0,1)*0+np.array([[M[0,0],M[0,1],M[0,2]-M[0,0]*6*K-M[0,1]*8*K],[M[1,0],M[1,1],M[1,2]-M[1,0]*6*K-M[1,1]*8*K]]),sh,flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255
        m=cv2.warpAffine(cv2.GaussianBlur(G,(0,0),K*.45),M,sh,flags=cv2.INTER_AREA).astype(np.float32)/255; q=cv2.GaussianBlur(m,(0,0),4)[...,None]*.45; m=m[...,None]; f=o*(1-n)+np.array([9,5,5.])*n; f=f+q*np.array([5,5,110.]); f=f*(1-m)+np.array([40,45,255.])*m; o[:]=np.clip(f,0,255).astype(np.uint8)
def _da(o,x0,y0,x1,y1,k,tru=None):
    # sạm da Reinildo như người thật; giày xanh đổi đỏ. k: độ tối
    q=o[y0:y1,x0:x1]; f=q.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; m=((r>78)&(r-b>32)&(r-g>14)&(g-b>4)&(r<245)&(g<r*.86)&(g>r*.42)&(b>r*.18)).astype(np.uint8)
    if tru is not None: m&=1-tru[y0:y1,x0:x1]
    n,L,S_,_=cv2.connectedComponentsWithStats(m)
    for i in range(1,n):
        if S_[i,4]<60: m[L==i]=0
    m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.9)[...,None]; q[:]=np.clip(f*(1-m)+f*np.array(k)*m,0,255).astype(np.uint8)
def _giay(o,x0,y0,x1,y1):
    q=o[y0:y1,x0:x1]; f=q.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; m=((b>62)&(b-r>.36*b)&(b-g>8)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]; q[:]=np.clip(f*(1-m)+np.dstack([r*.35+18,g*.18+16,b*.92+18])*m,0,255).astype(np.uint8)
def d1a(F):
    for o in F: _da(o,283,560,515,790,(.50,.56,.64)); _giay(o,280,822,510,935)
def d1b(F):
    for i,o in enumerate(F):
        Y,X=np.mgrid[:1024,:576]; t=((X<(300+(i-4)*13 if i>4 else 0))&(Y<738)).astype(np.uint8); _da(o,300,505,576,860,(.52,.57,.64),t)
def d2a(F):
    for o in F: _giay(o,0,760,335,905)
def d2d(F):
    # tóc Roefs: máy đổi sang đen; trả về nâu như các cảnh khác
    K=[(2,278,605),(4,285,591),(6,285,584),(8,275,567),(19,250,542),(22,236,559),(26,229,567),(32,229,570)]; a=np.array(K,float)
    for i,o in enumerate(F):
        if i<2: continue
        x,y=np.interp(i,a[:,0],a[:,1]),np.interp(i,a[:,0],a[:,2]); Y,X=np.mgrid[:1024,:576]; e=np.clip((1.12-np.hypot((X-x)/46,(Y-y)/50))/.12,0,1); f=o.astype(np.float32); v=f.max(2); c=f.max(2)-f.min(2); m=e*np.clip((92-v)/25,0,1)*(c<60); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None]
        o[:]=np.clip(f*(1-m)+np.array([21,54,108.])*(.42+v[...,None]/70)*m,0,255).astype(np.uint8)
        # nét mực quanh tóc như mọi người khác trong tranh
        b=(cv2.morphologyEx((m[...,0]>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))); n,L,S_,_=cv2.connectedComponentsWithStats(b); b=(L==1+int(np.argmax(S_[1:,4]))).astype(np.uint8) if n>1 else b; g=cv2.dilate(b,np.ones((3,3)))-cv2.erode(b,np.ones((3,3))); g[int(y+22):]=0; g=cv2.GaussianBlur(g.astype(np.float32),(0,0),.6)[...,None]; o[:]=np.clip(o*(1-.9*g)+np.array([14,16,22.])*.9*g,0,255).astype(np.uint8)
def d4d(F):
    # quần Maguire: máy viết 13/15; xoá trong mép quần rồi in số 5 lên vải, không đè viền
    import inlai; A=inlai.mang('@5'); K=np.array([(24,362,562,382,671,633),(30,368,565,382,672,631),(36,371,569,386,674,640),(42,374,572,388,675,641),(48,376,575,389,677,644)],float)
    for i in range(23,len(F)):
        o=F[i]; xa,ya,xb,yb,yc=[np.interp(i,K[:,0],K[:,j]) for j in range(1,6)]; Y,X=np.mgrid[:1024,:576].astype(np.float32); e=8.2+xa+(Y-ya)/(yb-ya)*(xb-xa); R=((X>e-40)&(X<e-2.2)&(np.abs(Y-yc)<24)); f=o.astype(np.float32)
        m=(f.max(2)<205)&R; m=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))&R; w=f[R&(f.min(2)>215)]; w=np.median(w,0) if len(w)>30 else np.array([244,244,243.]); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.6)[...,None]*R[...,None]; f=f*(1-m)+w*m
        cx=xa+(yc-ya)/(yb-ya)*(xb-xa)-10; k=18/A.shape[1]; M=np.float32([[k,k*.06,cx-9],[0,k,yc-A.shape[0]*k/2]]); q=cv2.warpAffine(cv2.GaussianBlur(A,(0,0),.45/k),M,(576,1024),flags=cv2.INTER_AREA)[...,None]; f=f*(1-q)+np.array([26,22,24.])*q
        v=np.clip(1.6-np.abs(X-(e-.8)),0,1)*np.clip((25-np.abs(Y-yc))/3,0,1); v=v[...,None]; o[:]=np.clip(f*(1-v)+np.array([20,17,18.])*v,0,255).astype(np.uint8)
S={'d4d':d4d,'d2d':d2d,'d1a':d1a,'d1b':d1b,'d2a':d2a,'d5e_2':d5e,'d5e_1':d5e,'d5a':d5a,'d3c':d3c,'d4c':d4c}
def _gau(c,F):
    import gauquan,json; gauquan.ve(F,json.load(open(f'{H_}/mau/{c}-gau.json')))
_d1a=S['d1a']
def d1a_(F): _d1a(F); _gau('d1a',F)
S['d1a']=d1a_
def d3b_(F): _gau('d3b',F)
S['d3b']=d3b_
_d5e=S['d5e_1']
def d5e1_(F):
    # khung máy làm nhòe mặt, tay: thay bằng khung rõ sát bên
    for a,b in((10,11),(13,14),(17,18),(22,21),(23,24),(25,26)): F[a][:]=F[b]
    _d5e(F)
S['d5e_1']=d5e1_
_d4c=S['d4c']
def d4c_(F): F[21][:]=F[22]; _d4c(F)
S['d4c']=d4c_
def d2b(F):
    # tất hậu vệ Sunderland: máy vẽ xanh, thật là trắng kem; tất MU: đen
    for i,o in enumerate(F):
        y0=int(508+i*.6); q=o[y0:580,76:118]; f=q.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]; v=f.max(2); m=((b>r*1.35)&(b>g*1.12)&(v>52)&(v<158)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3)))
        n,L,S_,_=cv2.connectedComponentsWithStats(m)
        if n>1: m=(L==1+int(np.argmax(S_[1:,4]))).astype(np.uint8)
        m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.6)[...,None]; q[:]=np.clip(f*(1-m)+np.array([205,226,234.])*np.clip(.55+(v-60)/110,.55,1)[...,None]*m,0,255).astype(np.uint8)
        q=o[y0-6:600,0:60]; f=q.astype(np.float32); m=((f[...,0]>f[...,2]*1.25)&(f[...,0]>f[...,1]*1.1)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),.7)[...,None]; q[:]=np.clip(f*(1-m)+(f.mean(2,keepdims=True)*.55+8)*m,0,255).astype(np.uint8)
S['d2b']=d2b
def d2c(F):
    # băng đội trưởng thừa ở tay phải: nhuộm thành tay áo đỏ
    for o in F[7:]:
        q=o[332:398,136:204]; f=q.astype(np.float32); m=np.clip((f.min(2)-85)/40,0,1); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),.8)[...,None]; v=f.mean(2,keepdims=True)/235; q[:]=np.clip(f*(1-m)+v*np.array([38,30,196.])*m,0,255).astype(np.uint8)
S['d2c']=d2c
