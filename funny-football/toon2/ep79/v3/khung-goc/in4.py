import cv2,numpy as np
from nhoA import dat,Q
from nhoB import chuanh
K=2688/1800; W=(240,240,240); B=(30,70,150)
o=cv2.imread('bonnguoi.png').astype(np.float32)
A=cv2.resize(cv2.imread('goc/K6-5.png')[440:940,230:560],None,fx=2,fy=2,interpolation=4)[312:360,466:502].astype(np.float32); H=np.dstack([np.full(A.shape,240,np.float32),((A.min(2)-90)/100).clip(0,1)*255])
def d(a,x,y,w,g=0): dat(o,a,x*K/2,(y+180)*K/2,w*K,-g)
KF,HH,NK=Q['kafd'],Q['huy-hieu'],Q['nike']
# Otavio
d(KF,292,246,112,-6); d(HH,340,186,34,-6); d(NK,250,196,34,-10); d(chuanh('25',60,B),205,424,20,12); d(HH,198,446,16,12)
# Mane
d(KF,738,232,92,6); d(HH,785,190,28,8); d(NK,702,178,30,0); d(chuanh('10',60,B),672,372,18,8); d(HH,670,396,16,8)
# 96
d(chuanh('SAVVY',60,W),1112,232,92,6); d(H,1160,196,24,8); d(chuanh('96',60,W),1040,372,28,8); d(H,1038,400,20,8)
# Koulibaly
d(chuanh('SAVVY',60,W),1512,222,108,2); d(H,1562,180,26,2); d(chuanh('3',60,W),1425,376,15,10); d(H,1422,398,18,10)
o=o.clip(0,255).astype(np.uint8); cv2.imwrite('bon-in.png',o)
if __name__=='__main__':
    D='/home/user/obstacle-game/funny-football/toon2/ep79/v3/khung-goc/'
    f=o.astype(np.float32); al=np.minimum(f[...,0],f[...,2])-f[...,1]<90; n,l,s,_=cv2.connectedComponentsWithStats(al.astype(np.uint8)); R=sorted([tuple(int(v) for v in s[k,:4])+(k,) for k in range(1,n) if s[k,4]>20000])
    P=[]
    for ten,(x,y,w,h,k),cx,yb,hh in zip(('ota2','mane2','s962','kou2'),R,(520,560,560,540),(1500,1480,1480,1480),(1050,1050,1050,1050)):
        p=np.zeros((1920,1080,3),np.float32); p[:]=(214,40,232); m=cv2.dilate((l==k).astype(np.uint8),np.ones((3,3))); m[:, :]*=1; c=np.dstack([f,m*255.])[y-4:y+h+4,x-4:x+w+4]; sc=hh/h; W_=int(c.shape[1]*sc); 
        c[...,:3]=np.where(c[...,3:]>0,c[...,:3],np.float32([214,40,232])); c=cv2.resize(c,(W_,int(c.shape[0]*sc)),interpolation=cv2.INTER_CUBIC); x0=int(cx-W_/2); y0=yb-c.shape[0]; a=(c[...,3:]/255).clip(0,1); xa=max(0,x0); xb=min(1080,x0+W_); p[y0:yb,xa:xb]=p[y0:yb,xa:xb]*(1-a[:,xa-x0:xb-x0])+c[:,xa-x0:xb-x0,:3]*a[:,xa-x0:xb-x0]
        p=p.clip(0,255).astype(np.uint8); cv2.imwrite(D+f'P-{ten}.png',p); P.append(cv2.resize(p,(450,800),interpolation=3))
    cv2.imwrite('z.jpg',np.hstack(P))
