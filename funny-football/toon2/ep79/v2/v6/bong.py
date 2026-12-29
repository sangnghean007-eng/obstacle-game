# mảng mực đen dày trong ống quần -> bóng nâu vàng, giữ nét viền mảnh
import numpy as np,cv2
R={'r13':(130,385,275,462),'r23':(262,360,400,462),'r22':(200,372,345,455)}
o=[]
for n,(x0,y0,x1,y1) in R.items():
    d=np.load(f'G_{n}.npz'); im=d['im'].astype('f4').copy(); L=im.max(2)
    m=(L<95).astype('u1'); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((4,4),'u1')); m=cv2.erode(m,np.ones((3,3),'u1'))
    k=np.zeros_like(m); k[y0:y1,x0:x1]=1; m=m*k*(cv2.erode(d['a'],np.ones((5,5)))>240)
    f=cv2.GaussianBlur(m.astype('f4'),(0,0),.7)[...,None]
    im2=im*(1-f)+np.float32([8,112,168])*f
    o.append(np.hstack([im[y0-10:y1+10,x0-10:x0+155],im2[y0-10:y1+10,x0-10:x0+155]])); np.savez(f'G_{n}.npz',im=im2.clip(0,255).astype('u1'),a=d['a'],o=d['o'])
cv2.imwrite('/tmp/v4/z.jpg',np.hstack([cv2.resize(q,(q.shape[1]*2,360),interpolation=3) for q in o]))
