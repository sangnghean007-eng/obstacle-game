import cv2,numpy as np,sys
L='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nhan-vat/roi/';o=[]
for n in sys.argv[2:]:
    i=cv2.imread(L+n+'.png',-1);a=i[...,3:]/255.;p=(i[...,:3]*a+np.array((90,190,90))*(1-a)).astype(np.uint8);z=min(1.,900/p.shape[0]); 
    st=50; p=cv2.resize(p,None,fx=z,fy=z,interpolation=3)
    for x in range(0,i.shape[1],st):q=int(x*z);cv2.line(p,(q,0),(q,9999),(255,255,255),1 if x%100 else 2);x%100==0 and cv2.putText(p,str(x),(q,12),0,.45,(0,0,0),1)
    for y in range(0,i.shape[0],st):q=int(y*z);cv2.line(p,(0,q),(9999,q),(255,255,255),1 if y%100 else 2);y%100==0 and cv2.putText(p,str(y),(0,q+12),0,.45,(0,0,0),1)
    cv2.putText(p,n,(4,p.shape[0]-6),0,.6,(0,0,255),2);print(n,i.shape);o.append(p)
h=max(x.shape[0] for x in o);cv2.imwrite(sys.argv[1],np.hstack([cv2.copyMakeBorder(x,0,h-x.shape[0],0,6) if 0 else cv2.copyMakeBorder(x,0,h-x.shape[0],0,6,0) for x in o]))
