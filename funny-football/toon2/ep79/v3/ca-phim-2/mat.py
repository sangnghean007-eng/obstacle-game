import cv2,numpy as np
T=cv2.cvtColor(cv2.imread('t2/080.jpg'),cv2.COLOR_BGR2GRAY)[400:600,440:640]
import glob
P={}
for j in range(58,106):
    g=cv2.cvtColor(cv2.imread(f't2/{j:03d}.jpg'),cv2.COLOR_BGR2GRAY)[250:700,350:720]
    r=cv2.matchTemplate(g,T,5); _,v,_,p=cv2.minMaxLoc(r); P[j]=(p[0]+350,p[1]+250,v)
if __name__=='__main__':
    print({k:(a,b,round(v,2)) for k,(a,b,v) in P.items()})
    r=[]
    for j in (60,64,80,102):
        x,y,_=P[j]; q=cv2.imread(f't2/{j:03d}.jpg')[y+20:y+150,x+20:x+180]; r.append(cv2.resize(q,None,fx=6,fy=6,interpolation=3))
    cv2.imwrite('a.jpg',np.vstack([np.hstack(r[:2]),np.hstack(r[2:])]))
