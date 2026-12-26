import cv2,numpy as np
L=cv2.imread('leaf.png');h,w=L.shape[:2];s=w/330
x0,x1,y0,y1=[int(v*s) for v in(214,308,352,450)];L[y0:y1,x0:x1]=cv2.GaussianBlur(L[y0-(y1-y0):y0,x0:x1],(0,0),2)
m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(x0-6,y0-8),(x1+6,y0+8),255,-1);cv2.rectangle(m,(x0-6,y1-8),(x1+6,y1+8),255,-1);b=cv2.GaussianBlur(L,(0,0),14);a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),6)[...,None];L=(L*(1-a)+b*a)
L=np.clip(L*1.18+4,0,255).astype(np.uint8)
# recessed panel below, handle on the opening side
def bev(x0,y0,x1,y1):
    cv2.rectangle(L,(x0,y0),(x1,y1),(14,26,16),7,cv2.LINE_AA);cv2.line(L,(x0+8,y1+7),(x1+7,y1+7),(92,130,100),4,cv2.LINE_AA);cv2.line(L,(x1+7,y0+8),(x1+7,y1+7),(92,130,100),4,cv2.LINE_AA)
bev(int(.09*w),int(.80*h),int(.91*w),int(.955*h))
hx,hy=int(.10*w),int(.64*h)
cv2.rectangle(L,(hx-24,hy-62),(hx+24,hy+62),(18,18,20),-1);cv2.rectangle(L,(hx-18,hy-56),(hx+18,hy+56),(176,184,190),-1);cv2.rectangle(L,(hx-18,hy-56),(hx-6,hy+56),(222,228,232),-1)
cv2.line(L,(hx,hy-10),(hx+128,hy-6),(18,18,20),38,cv2.LINE_AA);cv2.line(L,(hx,hy-10),(hx+128,hy-6),(170,178,184),26,cv2.LINE_AA);cv2.line(L,(hx,hy-15),(hx+126,hy-11),(232,238,242),8,cv2.LINE_AA);cv2.circle(L,(hx,hy+36),7,(18,18,20),-1,cv2.LINE_AA)
cv2.rectangle(L,(0,0),(w-1,h-1),(16,20,14),12);cv2.imwrite('leaf_ok.png',L)
