# jumpcheck.py: finds picture jumps inside a shot (not at cuts) in rendered 60 fps frames
import numpy as np,sys,glob
D,TLF=sys.argv[1:3]   # frames folder, timeline file (ep72/tl5.js style)
N=len(glob.glob(D+'/f*.jpg'))
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as P
L=lambda i:np.asarray(Image.open(f'{D}/f{i:05d}.jpg').convert('L').resize((90,160)),float)
with P(4) as p: F=list(p.map(L,range(N)))
d=np.array([np.abs(F[i]-F[i-1]).mean() for i in range(1,N)])
import re
import json
T,t=[],0
for k,d_ in json.loads(re.search(r'TL = (\[.*?\]);',open(TLF).read(),re.S).group(1)): T.append(t); t+=d_
for i in range(3,len(d)-3):
    m=np.median(np.r_[d[i-3:i],d[i+1:i+4]])
    if d[i]>2.6*m+2 and min(abs((i+1)/60-t) for t in T)>.03: print(f'{(i+1)/60:.2f}s diff {d[i]:.1f} vs {m:.1f}')
