import cv2,numpy as np,sys,glob
# python3 xc.py ten x y s [n]
R=[]
for q in sys.argv[1:]:
    t,x,y,s=(q.split(':')+['0','0','0'])[:4] if ':' in q else (q,'0','0','0'); x,y,s=int(x),int(y),int(s); F=sorted(glob.glob('fw/%s/*.jpg'%t)); I=[F[int(i)] for i in np.linspace(0,len(F)-1,7)]; a=[cv2.imread(f) for f in I]
    R.append(np.hstack([cv2.resize(i,(285,507)) for i in a])); 
    if s: R.append(np.hstack([cv2.resize(i[y:y+s,x:x+s],(285,285)) for i in a]))
cv2.imwrite('/tmp/anh/z.png',np.vstack(R))
