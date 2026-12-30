# net muc du hon cho ca phim: vien dam, mang toi dac, khoi sang toi gat, toi goc. o: BGR float/uint8 -> uint8
import cv2,numpy as np
H,W=1920,1080; _Y,_X=np.mgrid[0:H,0:W].astype(np.float32)
_v=1-.34*np.clip((np.hypot((_X-540)/760,(_Y-900)/1180)-.55)/.75,0,1)**1.5
def muc(o,k=1.):
    o=np.asarray(o,np.float32); hs=cv2.resize(o,(W//2,H//2),interpolation=cv2.INTER_AREA); L=hs.max(2)
    g=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
    lo=g(L,14); den=np.clip((lo*.62-L)/42,0,1)*np.clip((74-L)/30,0,1)          # net den manh giua mang sang
    den=cv2.dilate(den,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)))
    b1=g(L,3); b2=g(L,30); kh=np.clip((b1-b2)/255,-.5,.5)                        # khoi: gian sang toi trong mang
    up=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
    x=o/255; m=x.max(2,keepdims=True); cong=np.interp(m[...,0],[0,.12,.3,.5,.72,.9,1],[0,.05,.215,.46,.745,.955,1]).astype(np.float32)[...,None]
    y=x*(cong/np.maximum(m,1e-3)); y=y*(1+.85*up(kh)); tb=y.mean(2,keepdims=True); y=tb+(y-tb)*1.10
    y=y*(1-.88*up(den))+np.float32([.055,.03,.03])*.88*up(den); y=y*_v[...,None]
    return (((1-k)*x+k*y)*255).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    import time; a=np.load('canh-K.npy',mmap_mode='r'); F=[np.array(a[62]),np.array(a[112]),cv2.imread('t2s/230.jpg'),cv2.imread('goc/M5-C.png')]
    t=time.time(); G=[muc(f) for f in F]; print((time.time()-t)/4); z=lambda i:cv2.resize(i,(480,853),interpolation=3)
    cv2.imwrite('a.jpg',np.vstack([np.hstack([z(f) for f in F]),np.hstack([z(f) for f in G])]),[1,92])
