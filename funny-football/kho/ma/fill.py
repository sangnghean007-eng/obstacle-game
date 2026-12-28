"""grey shading of white cloth and silver that the matte took for sky: put back (python3 fill.py S35 ..)"""
import cv2,numpy as np,sys,glob
for k in sys.argv[1:]:
    U=cv2.imread(f'up/{k}.png'); c=np.median(U[:60].reshape(-1,3),0)
    for f in sorted(glob.glob(f'cut/{k}_*.png')):
        a=cv2.imread(f,-1); x,y=np.load(f[:-3]+'npy').astype(int); h,w=a.shape[:2]; u=U[y:y+h,x:x+w]; d=np.abs(cv2.GaussianBlur(u,(0,0),1.5).astype(int)-c).max(2); z=((a[...,3]<128)&(d>9)).astype('u1'); z=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((9,9),'u1')); n,l,st,_=cv2.connectedComponentsWithStats(z); q=np.zeros_like(z); t=0
        for i in range(1,n):
            if st[i,4]>250: q[l==i]=1; t+=st[i,4]
        g=(cv2.dilate(q,np.ones((15,15),'u1'))>0)&((d>7)|(a[...,3]>0)); a[g,:3]=u[g]; a[g,3]=255; cv2.imwrite(f,a); print(f,t)
