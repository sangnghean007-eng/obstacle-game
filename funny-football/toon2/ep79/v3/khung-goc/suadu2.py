import sys; sys.path.insert(0,'/tmp/v8')
from chuadu import *
R=lambda n:cv2.imread(f'du/{n}.png')
def ve(n,o): cv2.imwrite(f'du/{n}k.png',o)
def lay(o,B,k=2.25,thr=26,g=3):     # xoa vet la (khac mau nen) trong hop
    m=np.zeros(o.shape[:2],np.uint8)
    for b in B:
        x0,y0,x1,y1=[int(v*k) for v in b]; q=o[y0:y1,x0:x1].astype(np.float32); bg=np.median(q.reshape(-1,3),0); m[y0:y1,x0:x1]=(np.abs(q-bg).max(2)>thr)
    return cv2.inpaint(o,cv2.dilate(m,np.ones((2*g+1,2*g+1),np.uint8)),5,cv2.INPAINT_TELEA)
def giay(o,B,k=2.25,col=(75,205,95)):     # giay trang -> xanh la
    h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); m=np.zeros(o.shape[:2],np.uint8)
    for b in B:
        x0,y0,x1,y1=[int(v*k) for v in b]; q=h[y0:y1,x0:x1]; m[y0:y1,x0:x1]=((q[...,1]<75)|((q[...,0]>5)&(q[...,0]<30)&(q[...,1]<140)))&(q[...,2]>95)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1)[...,None]; g=o.max(2,keepdims=True)/235.; return (o*(1-a)+np.float32(col)*g*a).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    o=R('M7-C'); ve('M7-C',lay(o,[(136,404,163,464)],g=4))
    o=R('M5-Ak'); X=(538,587,642,698,756,812,863,912); 
    for i,x in enumerate(X):
        a,b=(325,340) if i==3 else (339,353); x0,y0,x1,y1=[int(v*2.25) for v in (x-480-(-3 if i==4 else 14),a,x-480+(8 if i==0 else 14),b)]; q=o[y0:y1,x0:x1].astype(np.float32); hs=cv2.cvtColor(o[y0:y1,x0:x1],cv2.COLOR_BGR2HSV); y_=(hs[...,0]>17)&(hs[...,0]<32)&(hs[...,2]>150)&(hs[...,1]>120)
        bg=np.median(q[y_],0); m=(~y_).astype(np.float32); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),.7)[...,None]; o[y0:y1,x0:x1]=(q*(1-m)+bg*m)
    h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); x0,y0,x1,y1=[int(v*2.25) for v in (299,466,321,501)]; q=h[y0:y1,x0:x1]; m=np.zeros(o.shape[:2],np.float32); m[y0:y1,x0:x1]=((q[...,0]>95)&(q[...,0]<130)&(q[...,1]>90)); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),1)[...,None]; L=o.max(2,keepdims=True)/150.; o=(o*(1-m)+np.float32((45,185,235))*L.clip(.3,1.05)*m).astype(np.uint8)
    o=giay(o,[(178,808,247,852),(262,790,322,832)]); ve('M5-Ak',o)
    o=R('M7-D'); ve('M7-D',o)
    for n in ('M7-A','M7-B','M9-A','M5-B','M8-C'): ve(n,R(n))
    c=lambda n,x0,y0,x1,y1:cv2.resize(cv2.imread(f'du/{n}k.png')[int(y0*2.25):int(y1*2.25),int(x0*2.25):int(x1*2.25)],(int(600*(x1-x0)/(y1-y0)),600),interpolation=3)
    cv2.imwrite('a.jpg',np.hstack([c('M7-C',90,330,320,480),c('M5-Ak',0,240,480,520)])); cv2.imwrite('b.jpg',np.hstack([c('M5-Ak',150,330,350,853),c('M7-D',150,330,400,853)]))
