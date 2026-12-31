import cv2,numpy as np
S='/mnt/project-files/lampard-2010/gemini/luan-luu-2012/'
for f,ten,n in (('neuer-8-dang-1.png','gn',8),('lampard-12-dang-1.png','gl',12),('neuer-them-4.png','tn',4),('lampard-them-4.png','tl',4),('lampard-giua-8.png','g',8),('lampard-vung-3.png','v',3),('neuer-giua-4.png','n',4)):
    a=cv2.imread(S+f,1); H,W=a.shape[:2]
    bg=np.median(a[:20].reshape(-1,3),0)
    d=np.linalg.norm(a.astype(float)-bg,axis=2)
    m=(d>30).astype('u1')
    k,l,st,ce=cv2.connectedComponentsWithStats(m,8)
    big=sorted([i for i in range(1,k) if st[i,4]>4000],key=lambda i:(int(ce[i][1]//(H/(3 if n==12 else 2 if n==8 and ten=='gn' else 1))),ce[i][0]))
    print(ten,len(big))
    al=np.clip((d-18)/45,0,1)
    for j,i in enumerate(big):
        x,y,w,h=st[i,:4]; x0,y0,x1,y1=x-4,y-4,x+w+4,y+h+4
        own=cv2.dilate((l[y0:y1,x0:x1]==i).astype('u1'),np.ones((3,3),np.uint8))
        aa=al[y0:y1,x0:x1]*own
        ruot=cv2.erode((d[y0:y1,x0:x1]>30).astype('u1')&own,np.ones((5,5),np.uint8))>0
        aa=np.where(ruot,1.,aa)
        c=a[y0:y1,x0:x1].astype(float)
        e=np.clip((c-(1-aa[...,None])*bg)/np.maximum(aa[...,None],.25),0,255)
        out=np.dstack([e,aa*255]).astype('u1')
        out=cv2.resize(out,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)
        cv2.imwrite(f'{ten}{j+1:02d}.png',out)
