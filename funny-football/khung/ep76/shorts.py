# the number on Zidane's shorts, drawn whole and clear of the edge (run after fixm.py)
import cv2,numpy as np
def fix(n,x,y,w,h,one,flag,o,ax,rot,P):
    i=cv2.imread(f'm/{n}.png',-1); c=i[y:y+h,x:x+w,:3].astype(float); K=8; g=np.zeros((h*K,w*K),'uint8'); e=np.zeros((h,w),'uint8'); p=lambda q:(int(q[0]*K),int(q[1]*K))
    cv2.fillPoly(e,[np.array(P)],255); e=cv2.GaussianBlur(e,(3,3),0)[...,None]/255.
    cv2.line(g,p(one[0]),p(one[1]),255,6*K); cv2.line(g,p(one[0]),p(flag),255,5*K); cv2.ellipse(g,p(o),p(ax),rot,0,360,255,int(5.5*K)); g=cv2.resize(g,(w,h),interpolation=cv2.INTER_AREA)[...,None]/255.
    c=c*(1-e)+np.array([243,245,245])*e; i[y:y+h,x:x+w,:3]=(c*(1-g)+np.array([178,96,54])*g).astype('uint8'); cv2.imwrite(f'm/{n}.png',i); return i[y:y+h,x:x+w,:3]
a=fix('C2_4',260,640,160,130,((78,43),(74,83)),(70,51),(92,63),(7,18),6,[(82,37),(113,37),(106,86),(82,86)])
b=fix('D_3',330,580,160,130,((43,52),(57,84)),(37,61),(64,64),(7,16),-24,[(38,46),(56,40),(66,42),(90,80),(66,84),(56,86)])
cv2.imwrite('/tmp/b.jpg',cv2.resize(np.hstack([a,b]),None,fx=4,fy=4,interpolation=3))
