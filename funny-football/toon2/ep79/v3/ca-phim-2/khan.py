# khan dai: nan phang tranh dam dong roi trai len mat khan dai trong khong gian san, guong xen ke cho lien mep
import cv2,numpy as np
from sancao import p,WW,HH
def khan():
    k=cv2.imread('/tmp/w/kd1.png'); W,H=1600,900
    M=cv2.getPerspectiveTransform(np.float32([(300,30),(980,196),(980,420),(300,470)]),np.float32([(0,0),(W,0),(W,H),(0,H)])); t=cv2.warpPerspective(k,M,(W,H),flags=cv2.INTER_LANCZOS4).astype(np.float32)
    sc=.70; t=cv2.resize(t,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); h,w=t.shape[:2]; T=np.hstack([t,t[:,::-1],t,t[:,::-1],t])
    for j in (1,2,3,4):
        x0=j*w-90; m=np.zeros((h,180),np.float32); q=[[45+30*np.sin(y*.05*(j+1))+14*np.sin(y*.13),y] for y in range(0,h+6,6)]; q+=[[135+30*np.sin(y*.06*(j+1))+14*np.sin(y*.11),y] for y in range(h+6,-6,-6)]; cv2.fillPoly(m,[np.int32(q)],1.); m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]; T[:,x0:x0+180]=T[:,x0:x0+180]*(1-m)+t[:,300+j*150:480+j*150]*m
    T=T[:,260:260+WW]
    A,B=p([(-60,-7,1.1),(60,-7,1.1)]); k_=(B[1]-A[1])/(B[0]-A[0]); X,Y=np.meshgrid(np.arange(WW,dtype=np.float32),np.arange(HH,dtype=np.float32)); ye=A[1]+(X-A[0])*k_
    my=(h-1-(ye-Y)).astype(np.float32); o=cv2.remap(T,X,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    # toi va diu hon san: do sau
    g=o.mean(2,keepdims=True); o=(o*.80+g*.20)*.62+np.float32([20,14,12]); o=cv2.GaussianBlur(o,(0,0),1.3)
    # loi di va lan can sau bang
    for z0,z1,col in ((0,1.35,(30,26,26)),):
        q=p([(-90,-7,z1),(70,-7,z1),(70,-7,z0),(-90,-7,z0)]); cv2.fillPoly(o,[np.int32(q)],col,cv2.LINE_AA)
    # tho anh, nhan vien dung sau bang: bong nguoi toi, mo
    N=np.load('nguoi-cu.npz',allow_pickle=True); r=np.random.default_rng(4); S_=np.zeros((HH,WW,3),np.float32); A_=np.zeros((HH,WW),np.float32)
    ks=['trong','tam','xoa','kou','trong','tam']; x=-72.
    while x<50:
        x+=r.uniform(.6,2.3); c=N[ks[r.integers(6)]]; c=c[:, ::-1] if r.random()<.5 else c; f_,t_=p([(x,-5.6,0),(x,-5.6,r.uniform(1.72,1.92))]); hh=int(f_[1]-t_[1]); ww=int(c.shape[1]*hh/c.shape[0]*r.uniform(.95,1.15))
        if f_[0]<ww or f_[0]>WW-ww or t_[1]<2: continue
        a=cv2.resize(c,(ww,hh),interpolation=cv2.INTER_AREA); al=a[...,3:]/255; hv=cv2.cvtColor(a[...,:3].clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); da=((hv[...,0]<16)&(hv[...,1]>60)&(hv[...,1]<195)&(hv[...,2]>70))[...,None]; ao=np.float32([(44,38,38),(52,48,46),(36,32,34),(66,58,52),(70,150,120)][r.choice(5,p=[.35,.25,.2,.15,.05])]); col=np.where(da,a[...,:3]*.62,ao*(.75+.4*a[...,:3].max(2,keepdims=True)/255)); y0=int(t_[1]); x0=int(f_[0]-ww/2); q=o[y0:y0+hh,x0:x0+ww]; q[:]=q*(1-al)+col*al
        if r.random()<.35:   # may anh ong dai
            cx,cy=x0+ww//2,y0+int(hh*.30); cv2.rectangle(o,(cx-9,cy-6),(cx+7,cy+7),(26,24,24),-1,cv2.LINE_AA); cv2.line(o,(cx,cy),(cx+int(r.choice([-1,1])*16),cy+5),(200,200,204),7,cv2.LINE_AA)
    kq=cv2.GaussianBlur(o,(0,0),1.5); yy=np.zeros((HH,WW),np.float32); q=p([(-90,-7,3.2),(70,-7,3.2),(70,-4.4,0),(-90,-4.4,0)]); cv2.fillPoly(yy,[np.int32(q)],1.); o=o*(1-yy[...,None])+kq*yy[...,None]
    for z in (1.35,1.2):
        A,B=p([(-90,-6.8,z),(70,-6.8,z)]); cv2.line(o,tuple(np.int32(A)),tuple(np.int32(B)),(128,124,120),3,cv2.LINE_AA)
    for x in np.arange(-88,60,1.6):
        A,B=p([(x,-6.8,1.35),(x,-6.8,.2)]); cv2.line(o,tuple(np.int32(A)),tuple(np.int32(B)),(112,108,104),3,cv2.LINE_AA)
    return o
if __name__=='__main__':
    from canhcao import ve
    kd=khan(); np.save('khan.npy',kd.astype(np.uint8)); o=ve(kd); cv2.imwrite('toancanh.png',o); cv2.imwrite('z.jpg',cv2.resize(o,None,fx=.6,fy=.6,interpolation=3))
