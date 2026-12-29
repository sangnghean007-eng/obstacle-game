import cv2,numpy as np
a=cv2.imread('e5.png'); b=cv2.imread('e4.png'); d=cv2.absdiff(a,b).max(2); m=(d>10).astype('u1'); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9))); m[776:781,780:900]=0
n,l,st,_=cv2.connectedComponentsWithStats(m); B=[(i,*st[i]) for i in range(1,n) if st[i,4]>20000]; B.sort(key=lambda s:(s[2]>600,s[1])); print(len(B)); out=[]
for q,(i,x,y,w,h,_) in enumerate(B):
    p=6; x0,y0=max(x-p,0),max(y-p,0); k=(l==i).astype('u1')[y0:y+h+p,x0:x+w+p]; bg,lb,s2,_=cv2.connectedComponentsWithStats(1-k)
    for j in range(1,bg):
        if s2[j,4]<900: k[lb==j]=1
    k=(cv2.GaussianBlur(k.astype('f4'),(0,0),1.5)>.6).astype('u1'); c=a[y0:y+h+p,x0:x+w+p].copy(); c[cv2.erode(k,np.ones((5,5)))==0]=(16,12,14); cv2.imwrite(f'n{q}.png',c); cv2.imwrite(f'n{q}m.png',k*255)
    c=c.copy(); c[k==0]=255; g=np.full((840,1130,3),255,'u1'); g[20:20+c.shape[0],20:20+c.shape[1]]=c[:820,:1110]
    for z in range(0,840,50): cv2.line(g,(20,20+z),(1130,20+z),(120,120,255) if z%100==0 else (210,210,210),1); cv2.putText(g,str(z),(0,18+z),0,.45,(0,0,255),1)
    for z in range(0,1110,50): cv2.line(g,(20+z,20),(20+z,840),(120,120,255) if z%100==0 else (210,210,210),1); cv2.putText(g,str(z),(8+z,14),0,.45,(0,0,255),1)
    out.append(g)
cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(out[:2]),np.hstack(out[2:4])]))
