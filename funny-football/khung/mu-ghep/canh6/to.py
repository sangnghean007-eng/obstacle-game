import sys,cv2,numpy as np
c=sys.argv[1];x0,y0,x1,y1=map(int,sys.argv[2].split(','));cot=int(sys.argv[3]);r=[]
for k in map(int,sys.argv[4:]):
    i=cv2.imread(f'/tmp/p1/kh/{c}/{k:04d}.jpg')[y0:y1,x0:x1];w=1990//cot;i=cv2.resize(i,(w,int(w*i.shape[0]/i.shape[1])),interpolation=3);cv2.putText(i,str(k),(5,24),0,.8,(0,255,255),2);r.append(i)
while len(r)%cot:r.append(r[0]*0)
cv2.imwrite('/tmp/c6/z.jpg',np.vstack([np.hstack(r[i:i+cot]) for i in range(0,len(r),cot)]))
