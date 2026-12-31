import cv2,numpy as np
g=cv2.imread('goc/K6-5.png')
r=lambda i,h:cv2.resize(i,None,fx=h/i.shape[0],fy=h/i.shape[0],interpolation=3)
cv2.imwrite('z.jpg',np.hstack([r(g[620:770,200:380],700),r(g[505:565,415:485],700)]))
