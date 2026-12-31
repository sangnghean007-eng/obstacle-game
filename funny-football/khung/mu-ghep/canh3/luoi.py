import cv2,numpy as np,sys
f,x0,y0,x1,y1,z=sys.argv[1],*map(float,sys.argv[2:7]); x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
i=cv2.imread(f,-1)[y0:y1,x0:x1];a=i[...,3:]/255.;p=cv2.resize((i[...,:3]*a+np.array((90,190,90))*(1-a)).astype(np.uint8),None,fx=z,fy=z)
for x in range(-(-x0//50)*50,x1,50):q=int((x-x0)*z);cv2.line(p,(q,0),(q,9999),(255,255,255),1);cv2.putText(p,str(x),(q,12),0,.45,(0,0,0),1)
for y in range(-(-y0//50)*50,y1,50):q=int((y-y0)*z);cv2.line(p,(0,q),(9999,q),(255,255,255),1);cv2.putText(p,str(y),(0,q+12),0,.45,(0,0,0),1)
cv2.imwrite(sys.argv[7],p)
