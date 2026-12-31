import sys; sys.path.insert(0,'/tmp/c3'); from catlib import lam2
import cv2,numpy as np
k=2986/1500
if __name__=='__main__':
  for f,b,t in [('cap-quang-co.jpg',(88,48,420,622),'c1'),('cap-quang-co.jpg',(490,78,935,622),'c2'),('cap-quang-co.jpg',(1170,34,1455,620),'c3r'),('maguire-2.jpg',(390,45,625,618),'dung'),('maguire-2.jpg',(50,85,360,618),'do'),('maguire.jpg',(362,335,700,528),'sap'),('reinildo.jpg',(392,30,582,625),'om'),('reinildo.jpg',(30,165,395,620),'quy'),('maguire-2.jpg',(660,125,930,505),'meu'),('maguire-2.jpg',(932,125,1200,505),'he'),('reinildo.jpg',(645,105,900,520),'rsoc')]:
    lam2(f,[int(v*k) for v in b],t+'.png')
def xem(t,s,lu=100):
    a=cv2.imread(t+'.png',-1); m=a[...,3:]/255.; v=(a[...,:3]*m+np.array((120,180,120))*(1-m)).astype('uint8'); v=cv2.resize(v,None,fx=s,fy=s,interpolation=3)
    for x in range(0,a.shape[1],lu): cv2.line(v,(int(x*s),0),(int(x*s),6),(0,0,255),1); cv2.putText(v,str(x),(int(x*s),16),0,.35,(0,0,255),1)
    for y in range(0,a.shape[0],lu): cv2.line(v,(0,int(y*s)),(6,int(y*s)),(0,0,255),1); cv2.putText(v,str(y),(8,int(y*s)+4),0,.35,(0,0,255),1)
    return v
if __name__=='__main__':
    A=[xem(t,.42) for t in ('c1','c2','c3r')]; H=max(a.shape[0] for a in A); cv2.imwrite('w1.png',np.hstack([cv2.copyMakeBorder(a,0,H-a.shape[0],0,0,0) for a in A]))
    A=[xem(t,.42) for t in ('dung','do','om','quy')]; H=max(a.shape[0] for a in A); cv2.imwrite('w2.png',np.hstack([cv2.copyMakeBorder(a,0,H-a.shape[0],0,0,0) for a in A]))
