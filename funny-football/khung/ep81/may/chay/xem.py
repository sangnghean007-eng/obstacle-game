import cv2,numpy as np,sys
def sh(L,out,d='m/run'):
    R=[]
    for i,(x0,y0,x1,y1) in L:
        a=cv2.imread(f'{d}/VI_{i:02d}.webp',-1); c=a[y0:y1,x0:x1]; q=c[...,3:]/255.; b=(c[...,:3]*q+np.array([60,120,60])*(1-q)).astype('u1'); s=480/(x1-x0); b=cv2.resize(b,None,fx=s,fy=s,interpolation=3)
        for g in range((x0+49)//50*50,x1,50): cv2.line(b,(int((g-x0)*s),0),(int((g-x0)*s),6),(255,255,255),1); cv2.putText(b,str(g),(int((g-x0)*s),20),0,.4,(255,255,255),1)
        for g in range((y0+49)//50*50,y1,50): cv2.putText(b,str(g),(0,int((g-y0)*s)),0,.4,(255,255,255),1)
        cv2.putText(b,'#%d'%i,(380,40),0,.8,(0,255,255),2); R.append(b[:360] if len(b)>=360 else cv2.copyMakeBorder(b,0,360-len(b),0,0,0))
    while len(R)%4: R.append(R[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(R[k:k+4]) for k in range(0,len(R),4)]))
