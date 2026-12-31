import sys;ks=[int(k) for k in sys.argv[1:]];sys.argv=['x']
import cv2,numpy as np
g={};exec(open('/tmp/c3/canh3a.py').read().split('if __name__')[0],g);r=[cv2.resize(g['F'](k/24)[300:1700],None,fx=.5,fy=.5,interpolation=3) for k in ks]
cv2.imwrite('/tmp/c3/z.jpg',np.vstack([np.hstack(r[:4]),np.hstack(r[4:])]))
