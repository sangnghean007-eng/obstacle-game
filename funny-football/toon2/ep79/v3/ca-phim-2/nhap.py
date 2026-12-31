"""clip FastWan -> khung 1080x1920 net muc (realesr-animevideov3), mau khop khung tinh. python3 nhap.py ten,... """
import sys,os,cv2,numpy as np,torch,json
from torch import nn
torch.set_num_threads(int(os.environ.get('TH','2'))); torch.set_grad_enabled(False)
class SR(nn.Module):
    def __init__(s,f=64,c=16,u=4):
        super().__init__(); b=[nn.Conv2d(3,f,3,1,1),nn.PReLU(f)]
        for _ in range(c): b+=[nn.Conv2d(f,f,3,1,1),nn.PReLU(f)]
        s.body=nn.ModuleList(b+[nn.Conv2d(f,3*u*u,3,1,1)]); s.u=u; s.ps=nn.PixelShuffle(u)
    def forward(s,x):
        o=x
        for l in s.body: o=l(o)
        return s.ps(o)+nn.functional.interpolate(x,scale_factor=s.u,mode='nearest')
m=SR(); d=torch.load('/tmp/w/sr/av3.pth',weights_only=True,map_location='cpu'); m.load_state_dict(d.get('params',d)); m.eval()
def up(i):
    x=torch.from_numpy(i[...,::-1].copy()).permute(2,0,1)[None].float()/255; y=m(x)[0].clamp(0,1).permute(1,2,0).numpy()[...,::-1]*255; return cv2.resize(y,(1080,1920),interpolation=cv2.INTER_AREA)
def nhap(t):
    v=cv2.VideoCapture(f'/tmp/w/fw/ra/{t}.mp4'); R=[]
    while 1:
        o,f=v.read()
        if not o: break
        R.append(f)
    goc=cv2.imread(f'/tmp/w/fw/anh/{t}.png').astype(np.float32); os.makedirs(f'fw/{t}',exist_ok=True); q=np.linspace(2,98,17)
    for i,f in enumerate(R):
        f=f.astype(np.float32); o=np.empty_like(f)
        for c in range(3): o[...,c]=np.interp(f[...,c],np.maximum.accumulate(np.percentile(f[...,c],q))+np.arange(17)*1e-3,np.percentile(goc[...,c],q))+ (f[...,c]-np.clip(f[...,c],np.percentile(f[...,c],2),np.percentile(f[...,c],98)))*.6
        cv2.imwrite(f'fw/{t}/{i:03d}.jpg',up(o.clip(0,255).astype(np.uint8)).clip(0,255).astype(np.uint8),[1,95])
    return len(R)
if __name__=='__main__':
    for t in sys.argv[1].split(','): print(t,nhap(t),flush=True)
