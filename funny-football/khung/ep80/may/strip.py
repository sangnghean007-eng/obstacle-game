import sys,glob
from PIL import Image
W,out=sys.argv[1:3]; rows=[]
for a in sys.argv[3:]:
    s,f0,n,st=a.split(':'); rows.append([f'{W}/{s}_{int(f0)+i*int(st):03d}.jpg' for i in range(int(n))])
w,h=150,267; S=Image.new('RGB',(w*max(map(len,rows)),h*len(rows)))
import os
for j,r in enumerate(rows):
    for i,f in enumerate(r):
        if os.path.exists(f): S.paste(Image.open(f).resize((w,h)),(i*w,j*h))
S.save(out)
