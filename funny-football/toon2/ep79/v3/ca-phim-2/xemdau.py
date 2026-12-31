import sys
sys.argv=['x']
import cv2,numpy as np,ghep5 as g
h=[]
for k in (294,303,312):
    o=cv2.resize(g.sach(k)[420:680,340:600],None,fx=2.4,fy=2.4,interpolation=2)
    h.append(o)
cv2.imwrite('z.jpg',np.hstack(h))
