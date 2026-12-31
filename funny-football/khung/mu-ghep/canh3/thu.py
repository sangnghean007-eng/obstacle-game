import sys;sys.argv=['x']
import cv2,numpy as np
R=[]
A3=open('canh3a.py').read().split("if __name__")[0]; C3=open('canh3c.py').read().split("if __name__")[0]
for cu,ca in ((6,6.),(3.5,9.),(6,30.)):
    a=A3.replace("1000.,le=0); LE_","1000.,le=0,cung=%s); LE_"%cu); c=C3.replace("K_R3,2230/1.8,","K_R3,2230/1.8,cung=%s,"%cu)
    g={}; exec(a,g); g['XG_'].CANG=ca; r=[g['F'](k/24)[300:1000,320:] for k in(24,25,27)]
    h={}; exec(c,h); h['X_'].CANG=ca; r+=[h['F'](k/24)[500:1200,320:] for k in (24,27)]
    R.append(np.hstack([cv2.resize(i,None,fx=.55,fy=.55,interpolation=3) for i in r]))
cv2.imwrite('z.jpg',np.vstack(R))
