import cv2,numpy as np
K=cv2.imread('KL.png'); a=cv2.imread('a_B.png',0); PD=120
I=cv2.copyMakeBorder(K[1290:2050,:440],0,0,PD,0,cv2.BORDER_REPLICATE); A=cv2.copyMakeBorder(a[1290:2050,:440],0,0,PD,0,cv2.BORDER_CONSTANT).astype('f4')/255
ax=156+PD; H,W=A.shape; xx=np.arange(W); src=np.clip(2*ax-xx,0,W-1); Im=I[:,src]; Am=A[:,src]*((2*ax-xx)<W)
yy=np.mgrid[0:H,0:W][0]; cut=np.interp(np.arange(H),[0,250,330,420,470,600,760],[0,0,44,52,60,70,70])[:,None]+PD
w=np.clip((cut-xx[None])/6,0,1)*(yy>255); w=w.astype('f4')[...,None]
I=(I*(1-w)+Im*w).astype('u1'); A=A*(1-w[...,0])+Am*w[...,0]; np.savez_compressed('L_B.npz',im=I,a=(A*255).astype('u1'),o=(-PD,1290))
F=I*A[...,None]+np.array([200,0,200])*(1-A[...,None]); cv2.imwrite('z.jpg',cv2.resize(F.astype('u1'),None,fx=1.6,fy=1.6))
