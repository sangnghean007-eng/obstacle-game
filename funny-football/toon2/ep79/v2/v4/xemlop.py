from mk2 import *
R=[]
for n in ('K1','K2','K3','K4','K5','K6','K7','KK','P','B'):
    im,a,o=L[n]; print(n,im.shape,o,HIP.get(n)); g=im*a[...,None]+np.array([200,120,200])*(1-a[...,None]); s=600/max(g.shape[:2]); g=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); c=np.zeros((600,480,3),"u1"); g=g[:,:480]; c[:g.shape[0],:g.shape[1]]=g; cv2.putText(c,n,(5,30),0,1,(255,255,255),2); R.append(c.copy())
cv2.imwrite('lop.jpg',np.vstack([np.hstack(R[:5]),np.hstack(R[5:])]))
