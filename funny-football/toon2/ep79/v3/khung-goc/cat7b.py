# lop sach ban 3: Ronaldo (chu in moi, giay du mui, them le trai 120), Mane tron nguoi (khung 200 + doi xung ong chan trai)
import sys; sys.path.insert(0,'/tmp/v4')
import cv2,numpy as np
from cat7 import nguoi,rd,Sam
from inclip import dan
L=120
if __name__=='__main__':
    Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]; ks=[Rn(50+i) for i in range(10)]
    # giay du o khung 40, bam ve khung 62..72
    g=lambda k:cv2.cvtColor(rd(k),cv2.COLOR_BGR2GRAY); K0=40; I0=rd(K0); m0,_=Sam(I0,(0,1140,330,1420)).cat([(110,1330),(80,1370),(150,1290)],[(230,1230),(20,1200),(200,1400)]); m0=m0.astype(np.float32)/255
    ys,xs=np.where(m0>.5); print('giay',xs.min(),xs.max(),ys.min(),ys.max())
    p=cv2.goodFeaturesToTrack(g(K0),150,.01,3,mask=(cv2.erode(m0,np.ones((3,3)))*255).astype(np.uint8)); q0=p.copy(); T={}
    a=g(K0)
    for k in range(K0+1,max(ks)+1):
        b=g(k); p1,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(21,21),maxLevel=3); s=(s[:,0]==1)&(p1[:,0,0]>3); p,q0=p1[s],q0[s]; T[k],_=cv2.estimateAffinePartial2D(q0,p,ransacReprojThreshold=2.5); a=b
    F=[];M=[]
    for k in ks:
        I=rd(k); m=nguoi(I); o=dan(I.copy(),k); W2=1080+L; oo=np.zeros((1920,W2,3),np.float32); mm=np.zeros((1920,W2),np.float32); oo[:,L:]=o; mm[:,L:]=m
        A=T[k].copy(); A[0,2]+=L; w=cv2.warpAffine(I0,A,(W2,1920),flags=cv2.INTER_CUBIC).astype(np.float32); wm=cv2.warpAffine(m0,A,(W2,1920)); X=np.arange(W2)[None]; al=np.clip((L+60-X)/30,0,1)*wm       # chi mui giay
        oo=oo*(1-al[...,None])+w*al[...,None]; mm=np.maximum(mm*np.clip((X-L-2)/4,0,1),al); F.append(oo.clip(0,255).astype(np.uint8)); M.append((mm*255).astype(np.uint8))
    np.savez_compressed('/tmp/v8/ron7b.npz',f=np.array(F),m=np.array(M))
    J=rd(200); J=np.pad(J,((0,0),(0,60),(0,0)),mode='edge'); b,_=Sam(J,(640,0,1140,920)).cat([(905,260),(900,80),(960,480),(840,480),(975,700),(1000,850),(735,430),(1040,430)],[(850,640),(700,300),(1020,650),(760,760)])
    c,_=Sam(J,(640,0,1140,920)).cat([(975,720),(1000,850)],[(900,700),(1030,700),(960,560)]); b=np.maximum(b,0)
    # doi xung ong chan phai sang trai duoi goi
    ax=(800+977)/2; Xm=np.float32([[-1,0,2*ax],[0,1,-8]]); jm=cv2.warpAffine(J,Xm,(1140,1920)); bm=cv2.warpAffine(b,Xm,(1140,1920)); Y=np.arange(1920)[:,None]; t=((Y>628)&(np.arange(1140)[None]<ax)).astype(np.uint8); b=np.where((Y>628)&(np.arange(1140)[None]<ax),bm,b); J=np.where(t[...,None]>0,jm,J)
    # mat nhin ve bong (sang trai): toi nua trai trong mat
    h=cv2.cvtColor(J,cv2.COLOR_BGR2HSV); tr=((h[...,2]>115)&(h[...,1]<110)).astype(np.uint8); tr[:60]=0; tr[86:]=0; tr[:,:870]=0; tr[:,985:]=0; J=J.astype(np.float32)
    n,l,st,ce=cv2.connectedComponentsWithStats(cv2.dilate(tr,np.ones((3,3))))
    for j in range(1,n):
        x,y,w,hh=st[j,:4]; z=(l==j)&(np.arange(1140)[None]>x+w*.0)&(np.arange(1140)[None]<x+w*.45); J[z]=(22,20,24)
    J=J.clip(0,255).astype(np.uint8); np.savez_compressed('/tmp/v8/mane7.npz',b=J,bm=b)
    P=np.array([200,60,200]); v=lambda I,m:(I*(m[...,None]/255.)+P*(1-m[...,None]/255.)).astype(np.uint8)
    cv2.imwrite('/tmp/v8/z.jpg',np.hstack([cv2.resize(v(F[0],M[0]),(600,960),interpolation=3),cv2.resize(v(F[9],M[9]),(600,960),interpolation=3),cv2.resize(v(J,b)[0:930,640:],(500,930))[:930].copy() if 0 else np.vstack([v(J,b)[0:930,640:],np.zeros((30,500,3),np.uint8)])]))
