import numpy as np,cv2
a=np.load('/tmp/v8/nH2.npy',mmap_mode='r')
r=[cv2.putText(cv2.resize(a[j],(222,395),interpolation=3),str(j),(5,20),0,.6,(255,255,255),2) for j in (0,6,11,13,15,17,19,22,25,28,31,34,37,40,43,47,51,56)]
cv2.imwrite('/tmp/v8/z.jpg',np.vstack([np.hstack(r[:9]),np.hstack(r[9:])]))
