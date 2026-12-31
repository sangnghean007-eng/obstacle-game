import cv2,numpy as np
S='/mnt/project-files/lampard-2010/gemini/luan-luu-2012/'
for f,ten,n in (('neuer-them-4.png','tn',4),('lampard-them-4.png','tl',4)):
    a=cv2.imread(S+f,1); H,W=a.shape[:2]
    bg=np.median(a[:20].reshape(-1,3),0)
    d=np.linalg.norm(a.astype(float)-bg,axis=2)
    m=(d>30).astype('u1')
    k,l,st,ce=cv2.connectedComponentsWithStats(m,8)
    big=sorted([i for i in range(1,k) if st[i,4]>4000],key=lambda i:(int(ce[i][1]//(H/1)),ce[i][0]))
    print(ten,len(big))
    al=np.clip((d-18)/45,0,1)
    for j,i in enumerate(big):
        x,y,w,h=st[i,:4]; x0,y0,x1,y1=x-4,y-4,x+w+4,y+h+4
        own=cv2.dilate((l[y0:y1,x0:x1]==i).astype('u1'),np.ones((3,3),np.uint8))
        aa=al[y0:y1,x0:x1]*own
        c=a[y0:y1,x0:x1].astype(float)
        e=np.clip((c-(1-aa[...,None])*bg)/np.maximum(aa[...,None],.25),0,255)
        out=np.dstack([e,aa*255]).astype('u1')
        out=cv2.resize(out,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)
        cv2.imwrite(f'{ten}{j+1:02d}.png',out)
    G=[]
    for j in range(len(big)):
        im=cv2.imread(f'{ten}{j+1:02d}.png',-1); h,w=im.shape[:2]
        c=np.full((1500,1200,3),(70,130,70),np.uint8); al_=im[...,3:]/255.
        c[:h,:w]=(im[...,:3]*al_+c[:h,:w]*(1-al_)).astype('u1')
        for v in range(0,1500,50):
            cv2.line(c,(0,v),(8 if v%100 else 16,v),(255,255,255),1)
            if v%100==0: cv2.line(c,(0,v),(1200,v),(110,160,110),1); cv2.putText(c,str(v),(18,v+4),0,.45,(255,255,255),1)
        for v in range(0,1200,100):
            cv2.line(c,(v,0),(v,1500),(110,160,110),1); cv2.putText(c,str(v),(v+2,12),0,.45,(255,255,255),1)
        cv2.putText(c,f'{ten}{j+1:02d}',(1000,1480),0,1,(255,255,255),2); G.append(c)
    for p in range(0,len(G),3):
        r=G[p:p+3]; cv2.imwrite(f'luoi-{ten}{p//3}.png',np.hstack(r))
