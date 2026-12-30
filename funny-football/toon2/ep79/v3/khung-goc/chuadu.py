import cv2,numpy as np
HH=cv2.imread('huy-hieu.png',-1).astype(np.float32)
def xoa(o,B,k=2.25,lo=92,hi=132,g=3):     # xoa vet xanh trong hop (toa do tam 480)
    h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); m=np.zeros(o.shape[:2],np.uint8)
    for x0,y0,x1,y1 in B:
        x0,y0,x1,y1=[int(v*k) for v in (x0,y0,x1,y1)]; q=h[y0:y1,x0:x1]; bg=np.median(o[y0:y1,x0:x1].reshape(-1,3),0); d=np.abs(o[y0:y1,x0:x1].astype(np.float32)-bg).max(2)>30; m[y0:y1,x0:x1]=d&(((q[...,0]>40)&(q[...,0]<140))|(q[...,2]<150))
    m=cv2.dilate(m,np.ones((2*g+1,2*g+1))); return cv2.inpaint(o,m,5,cv2.INPAINT_TELEA)
def hieu(o,x,y,w,g=0,k=2.25):             # dan huy hieu dung len ao vang
    x,y,w=x*k,y*k,w*k; h,W=HH.shape[:2]; s=w/W; bg=np.median(o[int(y-w*.9):int(y+w*.9),int(x+w*.62):int(x+w*.8)].reshape(-1,3),0)
    m=np.zeros(o.shape[:2],np.float32); cv2.ellipse(m,(int(x),int(y)),(int(w*.60),int(s*h*.60)),g,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),2.5)[...,None]; f=o*(1-m)+bg*m
    c,q=np.cos(np.radians(g))*s,np.sin(np.radians(g))*s; M=np.float32([[c,-q,x-(c*W-q*h)/2],[q,c,y-(q*W+c*h)/2]]); P=HH.copy(); P[...,:3]*=P[...,3:]/255; P=cv2.GaussianBlur(P,(0,0),max(.01,.45/s)); P=cv2.warpAffine(P,M,(o.shape[1],o.shape[0])); a=P[...,3:]/255
    return (f*(1-a)+P[...,:3]).clip(0,255).astype(np.uint8)
