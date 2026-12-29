# hai dáng nối của Ronaldo: J = chân phải đang vung (r3 trái), K = đang rơi (r4 dưới trái); về cùng cỡ với r24
import numpy as np,cv2
for n,s in(('m1',.52),('m2',.85)):
    d=np.load(f'G_{n}_goc.npz'); im=d['im'].astype('f4'); a=d['a'].astype('f4')/255
    if n=='m1':                                              # băng đội trưởng vẽ nhầm xanh lá -> xanh dương
        q=np.zeros(a.shape,'f4'); b=im[640:760,60:200]; h=cv2.cvtColor(b.astype('u1'),cv2.COLOR_BGR2HSV); m=((h[...,0]>42)&(h[...,0]<85)&(h[...,1]>90)).astype('u1'); m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),'u1')),np.ones((3,3),'u1')); q[640:760,60:200]=cv2.GaussianBlur(m.astype('f4'),(0,0),1.)
        L=im.max(2); c=np.float32([165,72,24])*np.clip(L/205,.12,1.1)[...,None]; im=im*(1-q[...,None])+c*q[...,None]
    gx=(im[...,1].astype('f4')); hv=cv2.cvtColor(im.clip(0,255).astype('u1'),cv2.COLOR_BGR2HSV); g=((hv[...,0]>42)&(hv[...,0]<80)&(hv[...,1]>90)&(a>.8)).astype('u1'); g=cv2.dilate(cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((7,7),'u1')),np.ones((61,61),'u1'))   # vùng quanh giày
    da=(hv[...,0]<14)&(hv[...,1]>90)&(im[...,2]>150)&(im[...,1]>85); hong=(g>0)&(im[...,2]>im[...,1]+8)&(im[...,0]>im[...,1]-6)&~da; hong=cv2.dilate(hong.astype('u1'),np.ones((3,3),'u1')).astype(bool)&(g>0)&(im[...,2]>im[...,1]); L=im.max(2); im[hong]=(np.float32([40,190,60])*np.clip(L/230,.1,1)[...,None])[hong]; print('vien hong',hong.sum())
    A=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); C=cv2.resize(im*a[...,None],None,fx=s,fy=s,interpolation=cv2.INTER_AREA)/np.maximum(A,.02)[...,None]
    np.savez(f'G_{n}.npz',im=C.clip(0,255).astype('u1'),a=(A*255).astype('u1'),o=np.array([0,0])); print(n,C.shape)
