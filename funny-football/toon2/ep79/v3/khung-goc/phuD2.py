# 96 cham dan (clip canh 2, k 172..197) va Mane du nguoi (k 238..262): cat bang SAM; Ronaldo doan D cat nen
import sys; sys.path.insert(0,'/tmp/v4')
import cv2,numpy as np
from sam import Sam
Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
rd=lambda k:cv2.imread(f'/tmp/v8/k6f/{k+1:03d}.png')
def giu(m,moc):
    n,l,st,_=cv2.connectedComponentsWithStats((m>0).astype(np.uint8)); j=1+st[1:,4].argmax(); return ((l==j)*255).astype(np.uint8)
A=[];Am=[];B=[];Bm=[]
_o=np.load('phuD.npz'); A,Am=list(_o['a']),list(_o['am'])
for n in range(190,212):
    k=Rn(n); I=rd(k)[0:960,600:1080]; m,_=Sam(I,(0,0,480,960)).cat([(221,250),(215,70),(180,480),(262,480),(110,680),(290,680),(62,400),(352,400)],[(20,100),(215,680),(20,800),(440,700),(230,930),(440,300)]); m[int(905):]=0; B.append(I); Bm.append(giu(m,0))
np.savez_compressed('phuD.npz',a=np.array(A),am=np.array(Am),b=np.array(B),bm=np.array(Bm))
P=np.array([200,60,200]); v=lambda I,m:cv2.resize((I*(m[...,None]/255.)+P*(1-m[...,None]/255.)).astype(np.uint8),(180,360))
cv2.imwrite('z.jpg',np.vstack([np.hstack([v(A[i],Am[i]) for i in range(0,20,2)]),np.hstack([v(B[i],Bm[i]) for i in range(0,20,2)])]))
