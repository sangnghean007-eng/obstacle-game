import sys;sys.argv=['x']
import cv2,numpy as np
s=open('/tmp/c3/canh3c.py').read().split('if __name__')[0]; r=[]
for cu,ex,wx,gx in ((3,-50,33,24),(12,-50,33,24),(6,-30,40,20),(12,-30,40,20),(3,-30,40,20)):
    z=s.replace("cung=6","cung=%d"%cu).replace("GIUA=dict(eX=(-50,1.),wX=(33,.94),gX=(24,1.),eG=(48,1.),wG=(-40,.94),gG=(-30,1.)","GIUA=dict(eX=(%d,1.),wX=(%d,.94),gX=(%d,1.),eG=(%d,1.),wG=(%d,.94),gG=(%d,1.)"%(ex,wx,gx,-ex,-wx-5,-gx-5)); assert z!=s or cu==6
    g={};exec(z,g);r.append(g['F'](27/24)[650:1250,250:1000])
r.append(r[0]*0);q=np.vstack([np.hstack(r[:3]),np.hstack(r[3:])]);cv2.imwrite('z.jpg',cv2.resize(q,None,fx=.85,fy=.85))
