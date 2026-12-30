import torch
class I8(torch.nn.Module):
    """int8 tung kenh cho trong so, tung o anh cho dau vao (chia cho gia tri lon nhat cua o)"""
    def __init__(s,l):
        super().__init__();w=l.weight.data.float();c=(w.abs().amax(1)/127).clamp_min(1e-9)
        q=torch.quantize_per_channel(w,c.double(),torch.zeros(len(c),dtype=torch.long),0,torch.qint8)
        s.p=torch.ops.quantized.linear_prepack(q,None);s.b=None if l.bias is None else l.bias.data.float()
        s.in_features,s.out_features=l.in_features,l.out_features
    def forward(s,x):
        x=x.float();m=x.abs().amax(-1,keepdim=True).clamp_min(1e-9);y=torch.ops.quantized.linear_dynamic((x/m).contiguous(),s.p,False)*m
        return y if s.b is None else y+s.b
def nen(m):
    for n,c in m.named_children():
        if isinstance(c,torch.nn.Linear) and c.weight.numel()>4e6: setattr(m,n,I8(c))
        else: nen(c)
    return m
if __name__=='__main__':
    import time;l=torch.nn.Linear(3840,10240,bias=False);x=torch.randn(1,1400,3840);x[...,7]*=30;q=I8(l)
    with torch.no_grad():
        a=l(x);q(x);t=time.time();b=q(x);print(time.time()-t,((a-b).norm()/a.norm()).item())
