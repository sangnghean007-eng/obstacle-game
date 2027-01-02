"""lap.py <bốn mặt m_*.png 768> + than.png -> khoanh-tay-<mặt>(-to).png : dán đầu, da cùng màu mặt, xanh Hilal thật, hình in."""
import sys,cv2,numpy as np
sys.path.insert(0,'/mnt/project-files/al-nassr-al-hilal-2027/ma-ve-ronaldo'); import ao_hilal as A
K=2.5; L=cv2.LINE_AA
_tt=A.ImageFont.truetype; A.ImageFont.truetype=lambda f,s,**k:_tt(f,s,layout_engine=A.ImageFont.Layout.BASIC) if "DejaVu" in f else _tt(f,s,**k)   # chữ Ả Rập không bị đảo hai lần
b=cv2.imread('/tmp/md/than.png'); H,W=int(1280*K),int(640*K)
o0=cv2.resize(b,(W,H),interpolation=cv2.INTER_LANCZOS4); o0=cv2.bilateralFilter(o0,7,18,3)
# tách nền
t=(b.min(2)>236).astype(np.uint8)*255; t=cv2.copyMakeBorder(t,1,1,1,1,cv2.BORDER_CONSTANT,value=255); cv2.floodFill(t,None,(0,0),128); al=np.uint8(t[1:-1,1:-1]!=128)*255
n_,lb,st,_=cv2.connectedComponentsWithStats(al); al=np.uint8(lb==1+st[1:,4].argmax())*255
P=lambda q:np.int32(np.float32(q)*K); yy,xx=np.mgrid[0:H,0:W]; Y=yy/K
def skin(img):
    h=cv2.cvtColor(img,cv2.COLOR_BGR2HSV); return (((h[...,0]<24)|(h[...,0]>172))&(h[...,1]>45)&(h[...,2]>90))
def lab_med(img,m): l=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32); return np.array([np.median(l[...,i][m]) for i in range(3)])
def lam(mat):
    o=o0.copy(); m=cv2.imread(f'/tmp/md/m_{mat}.png')
    f=cv2.resize(m,(int(320*K),int(320*K)),interpolation=cv2.INTER_LANCZOS4); x0,y0=int(136*K),int(8*K)
    full=o.copy(); full[y0:y0+f.shape[0],x0:x0+f.shape[1]]=f
    ref=lab_med(cv2.imread('/tmp/md/m_nhech.png'),skin(cv2.imread('/tmp/md/m_nhech.png')))
    da=skin(o)&(Y>300)&(Y<1080); md=lab_med(o,da)
    l=cv2.cvtColor(o,cv2.COLOR_BGR2LAB).astype(np.float32); q=cv2.cvtColor(np.clip(l+(ref-md),0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
    s=cv2.GaussianBlur(cv2.morphologyEx(da.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))).astype(np.float32),(0,0),1.2)[...,None]; o=(o*(1-s)+q*s).astype(np.float32)
    # áo quần, tất xanh thật
    h=cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32); va=h[...,2]
    xa=cv2.GaussianBlur(((h[...,0]>98)&(h[...,0]<130)&(h[...,1]>80)&(va>45)).astype(np.float32),(0,0),1.1); rx=np.median(va[xa>.9])
    for vung,mau in ((Y<860,(205,100,24)),(Y>=860,(172,76,17))):
        kk=np.clip(va/rx,0,1.15)**1.1; c=np.clip(np.float32(mau)*kk[...,None]+np.clip(kk-1,0,1)[...,None]*200,0,255); z=(xa*vung)[...,None]; o=o*(1-z)+c*z
    # đầu
    mk=np.zeros((H,W),np.uint8)
    cv2.fillPoly(mk,[P([(210,8),(420,8),(420,190),(385,232),(345,252),(318,258),(290,250),(240,225),(210,180)])],255); mk=cv2.GaussianBlur(mk,(0,0),3*K/2)[...,None]/255.
    o=o*(1-mk)+full*mk
    # mảng trắng dưới nách và hông
    for q in ([(414,480),(427,466),(422,540),(417,600),(420,628),(411,627),(407,560)],[(419,640),(427,640),(428,690),(424,712)]):
        z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[P(q)],255,L); z=(z/255.)[...,None]*xa[...,None]; o=o*(1-z)+np.float32([240,236,232])*np.clip(va/rx,.5,1)[...,None]*z
    A.in_truoc(o,(int(309*K),int(269*K)),(int(82*K),0),(0,int(82*K)),fl=(-.50,.04),pu=(-.66,.28),nen_xoa=False)
    blue=cv2.GaussianBlur(xa,(0,0),1)
    for tem,cx,cy,w,g in ((A.puma(),225,740,22,-4),(A.huy_hilal((248,246,244,255)),388,738,20,-3),(A.puma(),243,955,15,0),(A.puma(),420,958,15,4)):
        k=w*K/tem.shape[1]; p=tem.astype(np.float32); p[...,:3]*=p[...,3:]/255; n=max(1,int(1/k)); p=cv2.blur(p,(n,n)); M=cv2.getRotationMatrix2D((tem.shape[1]/2,tem.shape[0]/2),-g,k); M[:,2]+=np.float32([cx*K-tem.shape[1]/2,cy*K-tem.shape[0]/2]); p=cv2.warpAffine(p,M,(W,H)); a_=(p[...,3]/255*blue)[...,None]; o=o*(1-a_)+np.clip(p[...,:3]/np.maximum(p[...,3:]/255,.02),0,255)*a_
    a=cv2.GaussianBlur(al,(0,0),.8); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); a=np.clip((cv2.GaussianBlur(a,(0,0),1.5)-140)*3,0,255)
    # đầu mới có thể nhô ngoài bóng cũ
    ff=(full.min(2)<232).astype(np.float32)*255; dau=(mk[...,0]>.5)&(Y<235); a[dau]=cv2.GaussianBlur(ff,(0,0),1)[dau]
    # lấp mọi lỗ trong suốt trong đầu và cổ áo (răng, lòng trắng)
    bg=(a<200).astype(np.uint8)*255; bg=cv2.copyMakeBorder(bg,1,1,1,1,cv2.BORDER_CONSTANT,value=255); cv2.floodFill(bg,None,(0,0),128)
    lo=(bg[1:-1,1:-1]==255)&(Y<330); a[lo]=255; print('lo',int(lo.sum()))
    out=np.dstack([np.clip(o,0,255),a]).astype(np.uint8)
    ys,xs=np.nonzero(out[...,3]>20); out=out[max(ys.min()-8,0):ys.max()+9,max(xs.min()-8,0):xs.max()+9]
    D='/mnt/project-files/al-nassr-al-hilal-2027/ve/mandash/'
    for ten,h_ in ((f'khoanh-tay-{mat}-to.png',3200),(f'khoanh-tay-{mat}.png',1600)):
        cv2.imwrite(D+ten,cv2.resize(out,(round(out.shape[1]*h_/out.shape[0]),h_),interpolation=cv2.INTER_AREA if h_<out.shape[0] else cv2.INTER_LANCZOS4))
for n in sys.argv[1:]: lam(n)
