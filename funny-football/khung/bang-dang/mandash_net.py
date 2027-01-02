import cv2,numpy as np
a=cv2.resize(cv2.imread('m3.jpg')[55:445,545:867],(576,704),interpolation=cv2.INTER_LANCZOS4)
b=a
for _ in range(4): b=cv2.bilateralFilter(b,9,35,9)
Z=b.reshape(-1,3).astype(np.float32); cv2.setRNGSeed(1)
_,l,c=cv2.kmeans(Z,8,None,(3,30,.5),3,cv2.KMEANS_PP_CENTERS); q=c[l.ravel()].reshape(b.shape).astype(np.uint8); q=cv2.medianBlur(q,7)
g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY).astype(np.float32)
d=cv2.GaussianBlur(g,(0,0),1.1)-.98*cv2.GaussianBlur(g,(0,0),1.8); q[d<-1.6]=(16,16,20)
# nền trắng
m=np.zeros(a.shape[:2],np.uint8); bg=np.zeros((1,65)); fg=np.zeros((1,65))
cv2.grabCut(a,m,(45,15,486,688),bg,fg,6,cv2.GC_INIT_WITH_RECT); q[(m==0)|(m==2)]=255
cv2.imwrite('net.png',q)
