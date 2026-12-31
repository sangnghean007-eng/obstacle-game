import cv2,numpy as np,sys
def z(a,x0,y0,x1,y1,w=620,h=460):
    a=a[y0:y1,x0:x1]; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC); r=x1-x0; s=5 if r<130 else 10 if r<260 else 20
    for i in range(0,x1-x0,s):
        X=int(i*w/(x1-x0)); cv2.line(a,(X,0),(X,6 if i%(5*s) else 16),(0,0,255),1)
        if i%(5*s)==0: cv2.putText(a,str(x0+i),(X,28),0,.45,(0,0,255),1)
    for i in range(0,y1-y0,s):
        Y=int(i*h/(y1-y0)); cv2.line(a,(0,Y),(6 if i%(5*s) else 16,Y),(0,0,255),1)
        if i%(5*s)==0: cv2.putText(a,str(y0+i),(18,Y+5),0,.45,(0,0,255),1)
    return a
def bang(L,cot=3,ra='z.jpg'):
    R=[z(*q) for q in L]; cv2.imwrite(ra,np.vstack([np.hstack(R[i:i+cot]) for i in range(0,len(R),cot)]))
