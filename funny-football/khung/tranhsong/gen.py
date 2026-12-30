"""python gen.py viec.json nhung.pt : viec=[{ten,anh,loi,kh(so khung 4k+1),hat,w,h}]"""
import torch,json,sys,time,cv2,numpy as np,os,gc
sys.path[:0]=['/tmp/w/fw','/tmp/w']; from i8 import I8
from safetensors import safe_open
from diffusers import WanTransformer3DModel,AutoencoderKLWan
from taehv import TAEHV
torch.set_num_threads(4); torch.set_grad_enabled(False)
V=json.load(open(sys.argv[1])); E=torch.load(sys.argv[2]); T0=time.time(); say=lambda *a:print(*a,round(time.time()-T0),flush=True)
os.makedirs('/tmp/w/fw/ra',exist_ok=True)
# ma hoa anh dau
vae=AutoencoderKLWan.from_pretrained('/tmp/w/vae',torch_dtype=torch.float32).eval(); mu=torch.tensor(vae.config.latents_mean).view(1,-1,1,1,1); sd=torch.tensor(vae.config.latents_std).view(1,-1,1,1,1)
A={}
for v in V:
    i=cv2.resize(cv2.imread(v['anh']),(v['w'],v['h']),interpolation=cv2.INTER_AREA)[:,:,::-1].copy(); x=torch.from_numpy(i).float().permute(2,0,1)[None,:,None]/127.5-1
    A[v['ten']]=((vae.encode(x).latent_dist.mode()-mu)/sd); say('ma hoa',v['ten'])
del vae; gc.collect()
c=json.load(open('/tmp/w/t/config.json')); c={k:q for k,q in c.items() if k[0]!='_'}
with torch.device('meta'): m=WanTransformer3DModel(**c)
f=safe_open('/tmp/w/t/diffusion_pytorch_model.safetensors','pt'); K=set(f.keys())
for n,l in list(m.named_modules()):
    if isinstance(l,torch.nn.Linear) and l.weight.numel()>4e6:
        q=torch.nn.Linear(1,1); q.in_features,q.out_features=l.in_features,l.out_features; q.weight=torch.nn.Parameter(f.get_tensor(n+'.weight').float(),False); q.bias=torch.nn.Parameter(f.get_tensor(n+'.bias').float(),False) if n+'.bias' in K else None
        p,_,a=n.rpartition('.'); setattr(m.get_submodule(p),a,I8(q)); K-={n+'.weight',n+'.bias'}; del q
for n in K:
    p,_,a=n.rpartition('.'); o=m.get_submodule(p); setattr(o,a,torch.nn.Parameter(f.get_tensor(n).float(),False))
c2=dict(attention_head_dim=128,patch_size=(1,2,2),max_seq_len=1024)
from diffusers.models.transformers.transformer_wan import WanRotaryPosEmbed
m.rope=WanRotaryPosEmbed(128,(1,2,2),1024); m.eval(); print([n for n,p in list(m.named_parameters())+list(m.named_buffers()) if p.is_meta]); say('nap mo hinh')
# dtype co trong so I8
WanTransformer3DModel.dtype=property(lambda s:torch.float32)
tae=TAEHV('/tmp/w/taew2_2.pth').eval().float()
for v in V:
    if os.path.exists(f"/tmp/w/fw/ra/{v['ten']}.mp4"): continue
    z0=A[v['ten']]; F=(v['kh']-1)//4+1; g=torch.Generator().manual_seed(v.get('hat',1)); H,W=z0.shape[-2:]; r=lambda:torch.randn(1,48,F,H,W,generator=g)
    x=r(); x[:,:,:1]=z0; S=[1000,757,522]; n=(H//2)*(W//2)
    for k,t in enumerate(S):
        ts=torch.full((1,F*n),float(t)); ts[:,:n]=0
        u=m(hidden_states=x,timestep=ts,encoder_hidden_states=E[v['loi']][None],return_dict=False)[0]; s=t/1000; x0=x-s*u; x0[:,:,:1]=z0
        if k<2: s2=S[k+1]/1000; x=(1-s2)*x0+s2*r(); x[:,:,:1]=z0
        else: x=x0
        say(v['ten'],'buoc',k+1)
    torch.save(x,f"/tmp/w/fw/ra/{v['ten']}.pt")
    y=tae.decode_video(x.permute(0,2,1,3,4),parallel=False,show_progress_bar=False)[0].clamp(0,1); y=(y.permute(0,2,3,1).numpy()*255).astype(np.uint8)
    o=cv2.VideoWriter(f"/tmp/w/fw/ra/{v['ten']}.mp4",cv2.VideoWriter_fourcc(*'mp4v'),24,(v['w'],v['h'])); [o.write(q[:,:,::-1]) for q in y]; o.release(); say(v['ten'],'xong',y.shape)
