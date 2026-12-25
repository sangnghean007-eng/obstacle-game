# jumpcheck.py: finds picture jumps inside a shot (not at cuts) in rendered frames /tmp/f72; paths are for Ep72 scene4, edit for another episode
import numpy as np,sys
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as P
L=lambda i:np.asarray(Image.open(f'/tmp/f72/f{i:05d}.jpg').convert('L').resize((90,160)),float)
with P(4) as p: F=list(p.map(L,range(1800)))
d=np.array([np.abs(F[i]-F[i-1]).mean() for i in range(1,1800)])
import re
T=[float(x) for x in re.findall(r':\s*([\d.]+)',re.search(r'const T = \{(.*?)\}',open('/home/user/obstacle-game/funny-football/toon2/ep72/scene4.html').read()).group(1))]
for i in range(3,len(d)-3):
    m=np.median(np.r_[d[i-3:i],d[i+1:i+4]])
    if d[i]>2.6*m+2 and min(abs((i+1)/60-t) for t in T)>.03: print(f'{(i+1)/60:.2f}s diff {d[i]:.1f} vs {m:.1f}')
