"""to nhan vat (cac manh roi tren nen phang) -> phong 4x -> cat tung manh, vien sach.  python3 tach.py to.png ten [thu_muc=cut]
ra: <thu_muc>/<ten>_<i>.png (trai sang phai, tu 0) + .npy goc manh tren to 4x + <ten>_xem.jpg co so manh, luoi toa do cua to"""
import cv2,numpy as np,sys,os,torch,torch.nn as nn,torch.nn.functional as F
from cut import matte
class V(nn.Module):
    def __init__(s,nf=64,nc=16):
        super().__init__(); s.body=nn.ModuleList([nn.Conv2d(3,nf,3,1,1),nn.PReLU(nf)])
        for _ in range(nc): s.body+= [nn.Conv2d(nf,nf,3,1,1),nn.PReLU(nf)]
        s.body.append(nn.Conv2d(nf,48,3,1,1)); s.up=nn.PixelShuffle(4)
    def forward(s,x):
        o=x
        for l in s.body: o=l(o)
        return s.up(o)+F.interpolate(x,scale_factor=4,mode='nearest')
def phong(im,mo=os.path.join(os.path.dirname(os.path.abspath(__file__)),'av3.pth')):
    n=V(); n.load_state_dict(torch.load(mo,weights_only=True,map_location='cpu')['params']); n.eval(); H,W=im.shape[:2]; o=np.zeros((H*4,W*4,3),'u1'); t,p=256,16; P=np.pad(im,((p,p),(p,p),(0,0)),'edge')
    for y in range(0,H,t):
        for x in range(0,W,t):
            c=P[y:min(y+t,H)+2*p,x:min(x+t,W)+2*p]
            with torch.inference_mode(): r=(n(torch.from_numpy(c.copy()).permute(2,0,1)[None].float()/255)[0].clamp(0,1)*255).round().byte().permute(1,2,0).numpy()
            r=r[4*p:-4*p,4*p:-4*p]; o[y*4:y*4+r.shape[0],x*4:x*4+r.shape[1]]=r
    return o
def cat(up,min_=30000):
    r,b=matte(np.ascontiguousarray(up[...,::-1])); n,l,st,_=cv2.connectedComponentsWithStats(1-b,connectivity=8); L=[]
    for i in range(1,n):
        x,y,w,h,A=st[i]
        if A<min_: continue
        c=r[y:y+h,x:x+w].copy(); c[...,3][l[y:y+h,x:x+w]!=i]=0; L.append((x,y,c))
    return sorted(L,key=lambda q:q[0])
if __name__=='__main__':
    f,ten=sys.argv[1:3]; d=sys.argv[3] if len(sys.argv)>3 else 'cut'; os.makedirs(d,exist_ok=True); im=cv2.imread(f); h,w=im.shape[:2]
    if w!=1344: im=cv2.resize(im,(1344,round(h*1344/w)),interpolation=cv2.INTER_AREA if w>1344 else cv2.INTER_CUBIC)
    up=phong(im); L=cat(up); bg=np.uint8([90,200,90]); X=np.full((up.shape[0]//4,1344,3),bg,'u1').astype('f4')
    for i,(x,y,c) in enumerate(L):
        cv2.imwrite(f'{d}/{ten}_{i}.png',c[...,[2,1,0,3]],[cv2.IMWRITE_PNG_COMPRESSION,1]); np.save(f'{d}/{ten}_{i}.npy',np.array([x,y]))
        M=np.float32([[.25,0,x/4],[0,.25,y/4]]); a=c[...,[2,1,0,3]].astype('f4'); a[...,:3]*=a[...,3:]/255; q=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),1.2),M,(1344,X.shape[0])); X=X*(1-q[...,3:]/255)+q[...,:3]; print(i,x//4,y//4,c.shape[1]//4,c.shape[0]//4)
    X=X.clip(0,255).astype('u1').copy()
    for x in range(0,1344,100): cv2.line(X,(x,0),(x,X.shape[0]),(60,150,60),1); cv2.putText(X,str(x),(x+2,10),0,.35,(0,0,0),1)
    for y in range(0,X.shape[0],100): cv2.line(X,(0,y),(1344,y),(60,150,60),1); cv2.putText(X,str(y),(2,y-2),0,.35,(0,0,0),1)
    for i,(x,y,c) in enumerate(L): cv2.putText(X,'#%d'%i,(x//4,y//4-6),0,.8,(0,0,220),2)
    cv2.imwrite(f'{d}/{ten}_xem.jpg',X)
