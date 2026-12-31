# K6-8: hinh xam co (lay ket cau xam cua chinh canh tay), co chan tat vang
import cv2,numpy as np
a=cv2.imread('/mnt/project-files/al-hilal/v8/khung-goc/K6-8.png').astype(np.float32); g=lambda x,y:(640+x/3,440+y/3)
src=a[int(440+405/3):int(440+560/3),int(640+1085/3):int(640+1235/3)]; l=src.mean(2); al=np.clip((np.percentile(l,85)-l)/np.percentile(l,85),0,.6)   # do toi cua muc xam
s=np.float32([(0,0),(src.shape[1],0),(src.shape[1],src.shape[0]),(0,src.shape[0])]); d=np.float32([g(455,590),g(600,680),g(610,790),g(440,700)]); w=cv2.warpPerspective(al.astype(np.float32),cv2.getPerspectiveTransform(s,d),(1080,1920),flags=cv2.INTER_CUBIC)
m=np.zeros((1920,1080),np.float32); cv2.fillPoly(m,[np.int32([g(*p) for p in [(455,605),(520,650),(580,700),(605,745),(590,775),(520,745),(465,700)]])],1.)
hs=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2HSV); skin=((hs[...,0]<16)&(hs[...,1]>60)&(hs[...,2]>90)).astype(np.float32); m=cv2.GaussianBlur(cv2.GaussianBlur(m,(0,0),4.)*skin,(0,0),.6); a*=1-np.clip(w*m*1.15,0,.5)[...,None]
# tat
y0,y1,x0,x1=1655,1715,868,915; c=a[y0:y1,x0:x1]; h=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_BGR2HSV); t=((h[...,1]<110)&(h[...,2]>120)&(np.mgrid[0:60,0:47][0]<52)).astype(np.uint8); t=cv2.dilate(t,np.ones((3,3))).astype(np.float32); t=cv2.GaussianBlur(t,(0,0),.8)[...,None]; k=(c.max(2,keepdims=True)/225).clip(.4,1.02); a[y0:y1,x0:x1]=c*(1-t)+np.float32([48,196,238])*k*t
a=a.clip(0,255).astype(np.uint8); cv2.imwrite('goc/K6-8b.png',a)
cv2.imwrite('z.jpg',np.hstack([cv2.resize(a[560:760,740:900],(640,800),interpolation=3),cv2.resize(a[1580:1780,800:960],(640,800),interpolation=3)]))
