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
S={'d5e_2':d5e,'d5a':d5a,'d3c':d3c,'d4c':d4c}
