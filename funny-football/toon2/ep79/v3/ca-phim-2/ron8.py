# lop Ronaldo roi that khung 50..74 (canh 1), 96 buoc chay k172..216, Mane k 238..262
import sys; sys.path.insert(0,'/tmp/v4')
import cv2,numpy as np
from cat7 import nguoi,rd,Sam
from inclip import dan
L=120; Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]; ks=[Rn(50+i) for i in range(25)]
g=lambda k:cv2.cvtColor(rd(k),cv2.COLOR_BGR2GRAY); K0=40; I0=rd(K0); m0,_=Sam(I0,(0,1140,330,1420)).cat([(110,1330),(80,1370),(150,1290)],[(230,1230),(20,1200),(200,1400)]); m0=m0.astype(np.float32)/255
p=cv2.goodFeaturesToTrack(g(K0),150,.01,3,mask=(cv2.erode(m0,np.ones((3,3)))*255).astype(np.uint8)); q0=p.copy(); T={}; a=g(K0)
for k in range(K0+1,max(ks)+1):
    b=g(k); p1,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(21,21),maxLevel=3); s=(s[:,0]==1)&(p1[:,0,0]>3); p,q0=p1[s],q0[s]; T[k],_=cv2.estimateAffinePartial2D(q0,p,ransacReprojThreshold=2.5); a=b
F=[];M=[]
for k in ks:
    I=rd(k); m=nguoi(I); o=dan(I.copy(),k); W2=1080+L; oo=np.zeros((1920,W2,3),np.float32); mm=np.zeros((1920,W2),np.float32); oo[:,L:]=o; mm[:,L:]=m
    A=T[k].copy(); A[0,2]+=L; w=cv2.warpAffine(I0,A,(W2,1920),flags=cv2.INTER_CUBIC).astype(np.float32); wm=cv2.warpAffine(m0,A,(W2,1920)); X=np.arange(W2)[None]; al=np.clip((L+60-X)/30,0,1)*wm
    oo=oo*(1-al[...,None])+w*al[...,None]; mm=np.maximum(mm*np.clip((X-L-2)/4,0,1),al); F.append(oo.clip(0,255).astype(np.uint8)); M.append((mm*255).astype(np.uint8))
np.savez_compressed('/tmp/v8/ron8.npz',f=np.array(F),m=np.array(M))
C=[];Cm=[]
ns=[n for n in range(138,176) if 170<=Rn(n)<=216]
for n in ns:
    k=Rn(n); I=rd(k); m,_=Sam(I,(0,380,460,1300)).cat([(230,680),(250,520),(200,900),(170,1000)],[(420,430),(400,1180),(60,1180),(330,950),(440,760)]); hs=cv2.cvtColor(I,cv2.COLOR_BGR2HSV); y=((hs[...,0]>15)&(hs[...,0]<85)&(hs[...,1]>110)).astype(np.uint8); m[cv2.morphologyEx(y,cv2.MORPH_OPEN,np.ones((5,5)))>0]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); N,l,st,_=cv2.connectedComponentsWithStats(m); m=((l==1+st[1:,4].argmax())*255).astype(np.uint8); C.append(I[380:1300,:460]); Cm.append(m[380:1300,:460])
np.savez_compressed('/tmp/v8/chay96.npz',a=np.array(C),am=np.array(Cm)); print(len(C),ns)
P=np.array([200,60,200]); v=lambda I,m,s:cv2.resize((I*(m[...,None]/255.)+P*(1-m[...,None]/255.)).astype(np.uint8),s)
r=np.hstack([v(F[i],M[i],(300,480)) for i in range(0,25,4)]); q=np.hstack([v(C[i],Cm[i],(200,400)) for i in range(0,len(C),4)]); w=max(r.shape[1],q.shape[1]); pd=lambda x:cv2.copyMakeBorder(x,0,0,0,w-x.shape[1],0)
b=cv2.imread('goc/bn8.png',-1).astype(np.float32); z=(b[...,:3]+P*(1-b[...,3:]/255) if 0 else b[...,:3]*(b[...,3:]/255)+P*(1-b[...,3:]/255)).astype(np.uint8)[1000:1700,0:700]
for t in range(0,700,100): cv2.line(z,(t,0),(t,699),(255,255,255),1); cv2.line(z,(0,t),(699,t),(255,255,255),1); cv2.putText(z,str(t),(t,12),0,.4,(255,255,255),1); cv2.putText(z,str(t+1000),(0,t+12),0,.4,(255,255,255),1)
cv2.imwrite('z.jpg',np.vstack([pd(r),pd(q),pd(z)]))
