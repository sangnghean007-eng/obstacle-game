from PIL import Image
import numpy as np
m=Image.open('/mnt/user-data/uploads/Downloads/Gemini_Generated_Image_ea9fc45ac8fe8daf.jpeg').convert('RGB')
a=np.asarray(m).astype(int)
w=(a.min(2)>235).mean(0); xs=np.where(w>.9)[0]
g=np.split(xs,np.where(np.diff(xs)>3)[0]+1)
e=[0]+[int(v) for q in g for v in (q[0]-4,q[-1]+5)]+[m.width]
i=0
for l,r in zip(e[::2],e[1::2]):
  if r-l<400: continue
  i+=1; c=m.crop((l,0,r,m.height)); print(c.size); c.save(f'khung/goc{i}.png')
