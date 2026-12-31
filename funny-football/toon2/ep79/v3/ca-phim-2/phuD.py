# 96 cham dan (clip canh 2, k 172..197) va Mane du nguoi (k 238..262): cat bang SAM; Ronaldo doan D cat nen
import sys; sys.path.insert(0,'/tmp/v4')
import cv2,numpy as np
from sam import Sam
Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
rd=lambda k:cv2.imread(f'/tmp/v8/k6f/{k+1:03d}.png')
def giu(m,moc):
    n,l,st,_=cv2.connectedComponentsWithStats((m>0).astype(np.uint8)); j=1+st[1:,4].argmax(); return ((l==j)*255).astype(np.uint8)
A=[];Am=[];B=[];Bm=[]
for n in range(138,159):
    k=Rn(n); I=rd(k)[380:1240,0:470]; m,_=Sam(I,(0,0,470,860)).cat([(215,220),(240,110),(180,390),(230,560),(215,690)],[(420,250),(420,760),(60,760),(380,520),(440,130)]); A.append(I); Am.append(giu(m,0))
for n in range(191,211):
    k=Rn(n); I=np.pad(rd(k)[0:940,680:1080],((0,0),(0,20),(0,0)),mode='edge'); m,_=Sam(I,(0,0,420,940)).cat([(230,250),(225,60),(190,480),(270,480),(160,700),(300,700),(120,430),(355,400)],[(60,100),(230,640),(40,800),(390,850)]); B.append(I); Bm.append(giu(m,0))
np.savez_compressed('phuD.npz',a=np.array(A),am=np.array(Am),b=np.array(B),bm=np.array(Bm))
P=np.array([200,60,200]); v=lambda I,m:cv2.resize((I*(m[...,None]/255.)+P*(1-m[...,None]/255.)).astype(np.uint8),(180,360))
cv2.imwrite('z.jpg',np.vstack([np.hstack([v(A[i],Am[i]) for i in range(0,20,2)]),np.hstack([v(B[i],Bm[i]) for i in range(0,20,2)])]))
