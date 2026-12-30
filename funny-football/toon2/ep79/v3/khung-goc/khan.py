# khan dai: nan phang tranh dam dong roi trai len mat khan dai trong khong gian san, guong xen ke cho lien mep
import cv2,numpy as np
from sancao import p,WW,HH
def khan():
    k=cv2.imread('/tmp/w/kd1.png'); W,H=1600,900
    M=cv2.getPerspectiveTransform(np.float32([(300,30),(980,196),(980,420),(300,470)]),np.float32([(0,0),(W,0),(W,H),(0,H)])); t=cv2.warpPerspective(k,M,(W,H),flags=cv2.INTER_LANCZOS4).astype(np.float32)
    sc=.70; t=cv2.resize(t,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); h,w=t.shape[:2]; T=np.hstack([t,t[:,::-1],t,t[:,::-1]])
    for j in (1,2,3):
        x0=j*w-90; m=np.zeros((h,180),np.float32); q=[[45+30*np.sin(y*.05*(j+1))+14*np.sin(y*.13),y] for y in range(0,h+6,6)]; q+=[[135+30*np.sin(y*.06*(j+1))+14*np.sin(y*.11),y] for y in range(h+6,-6,-6)]; cv2.fillPoly(m,[np.int32(q)],1.); m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]; T[:,x0:x0+180]=T[:,x0:x0+180]*(1-m)+t[:,300+j*150:480+j*150]*m
    T=T[:,260:260+WW]
    A,B=p([(-60,-7,1.1),(60,-7,1.1)]); k_=(B[1]-A[1])/(B[0]-A[0]); X,Y=np.meshgrid(np.arange(WW,dtype=np.float32),np.arange(HH,dtype=np.float32)); ye=A[1]+(X-A[0])*k_
    my=(h-1-(ye-Y)).astype(np.float32); o=cv2.remap(T,X,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    # toi va diu hon san: do sau
    g=o.mean(2,keepdims=True); o=(o*.80+g*.20)*.62+np.float32([20,14,12]); o=cv2.GaussianBlur(o,(0,0),1.3)
    # loi di va lan can sau bang
    for z0,z1,col in ((0,1.35,(30,26,26)),):
        q=p([(-70,-7,z1),(70,-7,z1),(70,-7,z0),(-70,-7,z0)]); cv2.fillPoly(o,[np.int32(q)],col,cv2.LINE_AA)
    for z in (1.35,1.2):
        A,B=p([(-70,-6.8,z),(70,-6.8,z)]); cv2.line(o,tuple(np.int32(A)),tuple(np.int32(B)),(128,124,120),3,cv2.LINE_AA)
    for x in np.arange(-60,60,1.6):
        A,B=p([(x,-6.8,1.35),(x,-6.8,.2)]); cv2.line(o,tuple(np.int32(A)),tuple(np.int32(B)),(112,108,104),3,cv2.LINE_AA)
    return o
if __name__=='__main__':
    from canhcao import ve
    kd=khan(); np.save('khan.npy',kd.astype(np.uint8)); o=ve(kd); cv2.imwrite('toancanh.png',o); cv2.imwrite('z.jpg',cv2.resize(o,None,fx=.6,fy=.6,interpolation=3))
