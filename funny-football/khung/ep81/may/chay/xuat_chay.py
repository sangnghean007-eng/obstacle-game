"""68 bodies per man (one every 5 cm of the stride), heads apart: m/run/VB_00.webp ..., m/run/*.png heads, run.json"""
from dau import *
from PIL import Image
import os
t=sys.argv[1]; O=M+'run/'; os.makedirs(O,exist_ok=True); m=Runner(t); N=68; X0,X1=200,1336; J_=dict(neck=[],sole=[],hip=[HX-X0],size=[X1-X0,CH-20])
for n in range(N):
    d=n/N*2*D; f,i=m.mix(d); f=m.close(f); f=f[20:,X0:X1]; A=f[...,3:]/255; g=np.dstack([(f[...,:3]/np.maximum(A,1e-3)),f[...,3:]]).clip(0,255).astype('u1'); Image.fromarray(g[...,[2,1,0,3]]).save(f'{O}{t}_{n:02d}.webp',quality=93,method=3)
    x,y,a=m.np_[n*2]; J_['neck'].append([round(float(x-X0+OFF[t][0]),1),round(float(y-20+OFF[t][1]),1),round(float(a),4)]); ys=np.where((f[...,3]>128).any(1))[0]; J_['sole'].append(int(ys.max()))
    # x of the sole of the standing foot
    o=fk(m.at(d)); s=[(o[k+'an']+o[k+'toe'])/2 for k in 'NF']; q=max(s,key=lambda p:p[1]); J_.setdefault('foot',[]).append(round(float(q[0]-X0),1))
J_['head']={}
for i in m.sp:
    im,(px,py),k=m.sp[i]; k/=2; s=.62; b=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); A=b[...,3:]/255; g=np.dstack([b[...,:3]/np.maximum(A,1e-3),b[...,3:]]).clip(0,255).astype('u1'); Image.fromarray(g[...,[2,1,0,3]]).save(f'{O}{HD[t]["n"]}_{i}.webp',quality=95); J_['head'][i]=[round(px*s,1),round(py*s,1),k/s]
q=np.fft.rfft(J_['sole']); q[5:]=0; J_['S']=[round(float(v),1) for v in np.fft.irfft(q,N)]
json.dump(J_,open(f'{O}{t}.json','w')); print(t,J_['sole'],J_['foot'])
