# goalkeeper gloves as on the photos: neon yellow with blue tips (the first Cesar sheet drew them white). glove(rgba) -> rgba
import cv2,numpy as np
def glove(i):
    b,g,r,a=[i[...,k].astype(int) for k in range(4)]; H=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2HSV); blue=((H[...,0]>95)&(H[...,0]<118)&(H[...,1]>140)&(H[...,2]>90)&(a>100)).astype(np.uint8); blue=cv2.morphologyEx(blue,cv2.MORPH_OPEN,np.ones((3,3)))
    near=cv2.dilate(blue,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(91,91)))>0; L=(r+g+b)/3; m=near&(a>0)&(r>=b-4)&(r>120)&(r-b<75)&(np.abs(r-g)<26)&(L>125)&((r-b>6)|(L>215))
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[q for q in range(1,n) if st[q,4]>120]); w=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)[...,None]
    l_=np.clip(L/235,0,1.05)[...,None]; y=np.concatenate([40*l_**2,238*l_,232*l_],2); o=i.copy(); o[...,:3]=(i[...,:3]*(1-w)+np.clip(y,0,255)*w).astype(np.uint8); return o
