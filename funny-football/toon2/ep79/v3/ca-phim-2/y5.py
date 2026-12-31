import cv2,numpy as np
from da import *
g=k65(np.load('m5.npy').astype(np.float32)); np.save('m5d.npy',g); f=g.clip(0,255).astype(np.uint8)[...,::-1]; cv2.imwrite('goc/K6-5d.png',f)
r=lambda i,h:cv2.resize(i,None,fx=h/i.shape[0],fy=h/i.shape[0],interpolation=3)
cv2.imwrite('z.jpg',np.hstack([r(f[0:400],560),r(f[1040:1180,130:290],560)]))
