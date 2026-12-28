"""agy.py A41: four panels of a 2x2 sheet -> enlarged 4x, cut from the sky"""
import sys,cv2,numpy as np
from PIL import Image
src=open('prep.py').read(); i=src.index("class RDB"); j=src.index("if __name__"); exec("import torch, torch.nn as nn, torch.nn.functional as F, time\n"+src[i:j])
from cut import matte
n_=sys.argv[1]; im=np.array(Image.open(f'/mnt/project-files/ronaldo-nhay-mat/agy/{n_}.jpg').convert('RGB'))
def runs(v):                                                             # panels = stretches that are not white border
    o=[];s=None
    for i,b in enumerate(list(v)+[False]):
        if b and s is None: s=i
        if not b and s is not None: (o.append((s,i)) if i-s>150 else 0); s=None
    return o

if n_=='A40': Image.fromarray(up(im)).save('up/A40.png',compress_level=1); sys.exit()
nw=(im.min(2)<215); X=runs(nw.mean(0)>.3); Y=runs(nw.mean(1)>.3); print(X,Y)
if len(X)<2: X=[(0,512),(512,1024)]
if len(Y)<2: Y=[(0,512),(512,1024)]
k=0
for y0,y1 in Y[:2]:
    for x0,x1 in X[:2]:
        p=im[y0+4:y1-3,x0+4:x1-3]; u=up(p); a,b=matte(u); Image.fromarray(a).save(f'cut/{n_}_{k}.png',compress_level=1); ys,xs=np.where(a[...,3]>40); print(k,a.shape,xs.min(),ys.min(),xs.max(),ys.max()); k+=1
