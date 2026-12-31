"""sua2.py : làm sạch DA DB NF, lật gương DB -> DM (giữ huy hiệu bên ngực trái)"""
import cv2,numpy as np,pickle
KD=pickle.load(open('/tmp/v2/khde.pkl','rb'))
for n in [k for k in KD if k[:2]!='DM']:
    a=cv2.imread(f'/tmp/v2/roi/{n}.png',-1).astype(np.float32); c=a[...,:3]; e=((c[...,0]-c[...,2]>30)&(c[...,0]>205)&(c[...,1]>185)&(a[...,3]>0)).astype(np.uint8); e[:int(KD[n]['N'][1])]=0
    e=cv2.morphologyEx(e,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); e=cv2.dilate(e,np.ones((5,5),np.uint8))*((c[...,0]-c[...,2]>8)&(c.min(-1)>70)); print(n,int(e.sum()),end='; '); a[e>0,3]=0; cv2.imwrite(f'/tmp/v2/s/{n}.png',a.astype(np.uint8))
    if n in('DB_1','DB_2'):
        i=n[-1]; m=a[:,::-1].copy(); (x,y),(X,Y)={'1':((118,254),(214,250)),'2':((137,253),(232,247))}[i]; r=19
        cr=m[y-r:y+r,x-r:x+r][:,::-1].copy(); yy,xx=np.mgrid[-r:r,-r:r]+.5; k=np.hypot(xx,yy)<r-1.5
        g=m[...,:3].clip(0,255).astype(np.uint8); mk=np.zeros(g.shape[:2],np.uint8); cv2.circle(mk,(x,y),r+2,255,-1); m[...,:3]=cv2.inpaint(g,mk,5,cv2.INPAINT_TELEA); m[Y-r:Y+r,X-r:X+r][k]=cr[k]
        cv2.imwrite(f'/tmp/v2/s/DM_{i}.png',m.clip(0,255).astype(np.uint8))
V=[]
for n in KD:
    a=cv2.imread(f'/tmp/v2/s/{n}.png',-1).astype(np.float32); al=a[...,3:]/255; v=a[...,:3]*al+np.array((70,150,110))*(1-al); f=700/v.shape[0]; V.append(cv2.resize(v,None,fx=f,fy=f,interpolation=cv2.INTER_AREA))
A=np.hstack(V[:7]); B=np.hstack(V[7:]); w=max(A.shape[1],B.shape[1]); p=lambda q:cv2.copyMakeBorder(q,0,0,0,w-q.shape[1],0); cv2.imwrite('/tmp/v2/x.jpg',np.vstack([p(A),p(B)]))
