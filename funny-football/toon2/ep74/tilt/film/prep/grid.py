import cv2,sys,numpy as np
f,x0,y0,x1,y1,k,o=sys.argv[1],*map(int,sys.argv[2:6]),float(sys.argv[6]),sys.argv[7]
a=cv2.imread(f,-1)[y0:y1,x0:x1]; 
if a.shape[2]==4: al=a[...,3:]/255.; a=(a[...,:3]*al+np.array([200,60,200])*(1-al)).astype(np.uint8)
a=cv2.resize(a,None,fx=k,fy=k,interpolation=3)
st=50
for x in range((x0//st+1)*st,x1,st): cv2.line(a,(int((x-x0)*k),0),(int((x-x0)*k),a.shape[0]),(0,255,0) if x%100 else (0,0,255),1); cv2.putText(a,str(x),(int((x-x0)*k)+2,12),0,.42,(0,0,0),1)
for y in range((y0//st+1)*st,y1,st): cv2.line(a,(0,int((y-y0)*k)),(a.shape[1],int((y-y0)*k)),(0,255,0) if y%100 else (0,0,255),1); cv2.putText(a,str(y),(2,int((y-y0)*k)-2),0,.42,(0,0,0),1)
cv2.imwrite(o,a)
