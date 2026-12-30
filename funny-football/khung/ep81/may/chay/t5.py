import sys
from dau import *
m=Runner('VI'); R=[]
hd=len(sys.argv)>1
for n in range(24):
    d=n/24*2*D; f,i=m.mix(d); f=m.close(f) if not hd else m.full(d,h=1+n//6); b=flat(f)[20:1270,200:1330].copy(); cv2.putText(b,f'{n} {i}',(10,60),0,2,(255,255,255),4); R.append(b)
cv2.imwrite('/tmp/u.jpg',cv2.resize(np.vstack([np.hstack(R[k:k+8]) for k in(0,8,16)]),None,fx=.22,fy=.22,interpolation=3))
