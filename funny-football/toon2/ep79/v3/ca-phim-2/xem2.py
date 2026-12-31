import numpy as np,cv2,sys
a=np.load('/tmp/v8/nH.npy',mmap_mode='r')
S=lambda j,x,y,w,h:cv2.resize(a[j][y:y+h,x:x+w],(900,int(900*h/w)),interpolation=2)
A=[tuple(map(int,q.split(','))) for q in sys.argv[1:]]
cv2.imwrite('/tmp/v8/z.jpg',np.vstack([np.hstack([S(*A[i]),S(*A[i+1])]) for i in range(0,len(A),2)]))
