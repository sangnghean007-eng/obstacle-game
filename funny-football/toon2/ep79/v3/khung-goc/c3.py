# canh 3 (K6-5): xoa bong cua Canva sau khi cham, thay bang bong bay ve cot trai
import cv2,numpy as np
f=lambda k:cv2.imread(f'/tmp/v8/k6f/{k+1:03d}.png')
KS=[284,287,290,293,296,299,302,305,308,311,314,317,320,323,326,329,332,335,338,341]
T={284:(570,374),288:(570,366),290:(566,360),292:(574,344),294:(586,334),296:(586,330),298:(590,318),300:(594,308),304:(602,298),308:(606,286),316:(618,268),328:(648,246),341:(678,238)}
kk=sorted(T); tx=lambda k:(np.interp(k,kk,[T[i][0] for i in kk]),np.interp(k,kk,[T[i][1] for i in kk]))
ref=f(314); Y=700; g0=cv2.cvtColor(ref[:Y],cv2.COLOR_BGR2GRAY).astype(np.float32)
def khop(a):
    M=np.eye(2,3,dtype=np.float32); m=np.zeros_like(g0,np.uint8); m[150:480]=255; m[150:480,440:720]=0
    try: _,M=cv2.findTransformECC(g0,cv2.cvtColor(a[:Y],cv2.COLOR_BGR2GRAY).astype(np.float32),M,cv2.MOTION_AFFINE,(3,60,1e-5),m,5)
    except cv2.error as e: print(e)
    return M
Ms={}; st=[]
for k in range(268,360,4):
    a=f(k); M=khop(a); Ms[k]=M; a=a[:Y].astype(np.float32); x,y=tx(k); hs=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2HSV); g=((hs[...,0]>38)&(hs[...,0]<82)&(hs[...,1]>75)&(hs[...,2]>60)).astype(np.uint8); g=cv2.dilate(cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((5,5))),np.ones((45,45))); g=cv2.circle(g,(int(x),int(y)),60,1,-1)
    w=cv2.warpAffine(1-g,M,(1080,Y),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP); b=cv2.warpAffine(a,M,(1080,Y),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP); b[w==0]=np.nan; st.append(b)
print(Ms[268].round(3).tolist(),Ms[368 if 368 in Ms else max(Ms)].round(3).tolist())
tam=np.nan_to_num(np.nanmedian(np.stack(st),0)).clip(0,255).astype(np.uint8); cv2.imwrite('/tmp/v8/c3tam.png',tam)
def sach(k):
    a=f(k); M=khop(a); p=cv2.warpAffine(tam,M,(1080,Y),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    x,y=tx(k); yy,xx=np.mgrid[0:Y,0:1080]; c=np.hypot(xx-x,yy-y)<53
    hs=cv2.cvtColor(a[:Y],cv2.COLOR_BGR2HSV)
    gi=(((hs[...,0]>38)&(hs[...,0]<82)&(hs[...,1]>75)&(hs[...,2]>60))|((hs[...,0]>14)&(hs[...,0]<32)&(hs[...,1]>140)&(hs[...,2]>150)&(xx>520)&(yy>380))).astype(np.uint8)
    gi=cv2.morphologyEx(gi,cv2.MORPH_OPEN,np.ones((3,3))); gi=cv2.morphologyEx(gi,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(13,13)))
    n,l,s,_=cv2.connectedComponentsWithStats(gi); 
    if n>1: gi=np.isin(l,[i for i in range(1,n) if s[i][4]>900]).astype(np.uint8); gi=cv2.morphologyEx(gi,cv2.MORPH_CLOSE,np.ones((41,3)))
    gi=cv2.dilate(gi,cv2.getStructuringElement(2,(9,9)))
    m=(c&(gi==0)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]
    o=a.copy(); o[:Y]=(a[:Y]*(1-m)+p*m).astype(np.uint8); return o
cu=cv2.imread('/tmp/v8/k6f/271.png'); bx,by=559,392
def tim():
    # bong sach cat tu hinh tinh K6-5 (bong lon hon, net)
    b=cv2.imread('/tmp/v8/goc/K6-3q.png')[70:260,405:590]; return b
_b=tim(); _h,_w=_b.shape[:2]; _b=cv2.resize(_b,(_w,177),interpolation=cv2.INTER_AREA); _h=177; _c=(89.6,87.); _r=79.
_h=cv2.cvtColor(_b.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32); _g=((_h[...,0]>28)&(_h[...,0]<85)&(_h[...,1]>40)); _h[...,1][_g]*=.08; _b=cv2.cvtColor(_h.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32); _h,_w=_b.shape[:2]   # khu xanh giay con dinh
def bong(o,tam_,r,quay):
    a=np.zeros((_h,_w),np.float32); cv2.circle(a,(int(_c[0]*16),int(_c[1]*16)),int(_r*16),1.,-1,cv2.LINE_AA,4); s=r/_r; M=cv2.getRotationMatrix2D(_c,quay,s); M[0,2]+=tam_[0]-_c[0]; M[1,2]+=tam_[1]-_c[1]
    q=cv2.warpAffine(cv2.GaussianBlur(_b,(0,0),max(.01,.4/s)),M,(1080,1920),flags=cv2.INTER_AREA); a=cv2.warpAffine(a,M,(1080,1920),flags=cv2.INTER_LINEAR)[...,None]; return o*(1-a)+q*a
def canh3(k,b=None,N=10):
    """b=((x,y,r) dau, cuoi khung, quay)"""
    o=sach(k).astype(np.float32)
    if b is None: return o.astype(np.uint8)
    p,q,t=b; s=0
    for i in range(N): u=i/(N-1); s=s+bong(o,(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u),p[2]+(q[2]-p[2])*u,t+25*u)
    return (s/N).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    R=[]
    for k in KS[:15]:
        o=sach(k); q=cv2.resize(o[120:620,300:868],(400,352)); cv2.putText(q,str(k),(4,18),0,.55,(255,255,255),2); R.append(q)
    cv2.imwrite('/tmp/v8/z.jpg',np.vstack([np.hstack(R[i:i+5]) for i in (0,5,10)]))
