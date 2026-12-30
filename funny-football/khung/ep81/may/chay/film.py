import torch,cv2,numpy as np,time,sys
from keys import *
torch.set_num_threads(4); m=torch.jit.load('film.pt',map_location='cpu').eval()
def mid(a,b,dt):
    f=lambda x:torch.from_numpy(x[...,::-1].copy()).permute(2,0,1)[None].float()/255
    with torch.no_grad(): r=m(f(a),f(b),torch.full((1,1),dt))
    return (r[0].permute(1,2,0).numpy()[...,::-1]*255).clip(0,255).round().astype('u1')
if __name__=='__main__':
    t=sys.argv[1]; o=[i for s in VQ[t]['ST'] for i in s]; R=[]
    for j in range(4):
        a,b=[key(t,o[k])[:,256:1280] for k in (j,j+1)]; s=time.time(); q=mid(a,b,.5); print(j,time.time()-s,flush=True); R.append(np.vstack([a,q,b]))
    cv2.imwrite(f'f_{t}.jpg',cv2.resize(np.hstack(R),None,fx=.45,fy=.45,interpolation=3))
