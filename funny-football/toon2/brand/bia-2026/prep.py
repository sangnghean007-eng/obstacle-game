# cutouts from the store (kho/dang) -> clean edge (fringe eaten) + cream sticker outline
import cv2,numpy as np,sys
K=sys.argv[1]
def cut(src,out,s):
    im=cv2.imread(f'{K}/dang/{src}.png',-1); b,a=im[...,:3].astype(np.float32),im[...,3]
    m=(a>128).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+st[1:,4].argmax()).astype(np.uint8)
    p=60; m=cv2.copyMakeBorder(m,p,p,p,p,cv2.BORDER_CONSTANT); b=cv2.copyMakeBorder(b,p,p,p,p,cv2.BORDER_REPLICATE)
    m[-p:]=m[-p-1]                                   # the body goes on below the cut, no outline there
    e=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    f=cv2.GaussianBlur(cv2.erode(m,e(5)).astype(np.float32),(0,0),2.2); f=np.clip((f-.3)/.4,0,1)
    o=cv2.GaussianBlur(cv2.dilate(m,e(15)).astype(np.float32),(0,0),4); o=np.clip((o-.35)/.3,0,1)
    ink=cv2.GaussianBlur(cv2.dilate(m,e(3)).astype(np.float32),(0,0),2); ink=np.clip((ink-.3)/.4,0,1)
    c=np.full_like(b,0)+np.array([240,250,255]); c=c*(1-ink[...,None])+np.array([17,17,17])*ink[...,None]
    c=c*(1-f[...,None])+b*f[...,None]
    r=np.dstack([c*o[...,None],o*255])[:-p]; r=cv2.resize(r,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    A=r[...,3:]/255; r[...,:3]/=np.maximum(A,1e-3); cv2.imwrite(out,np.clip(r,0,255).astype(np.uint8))
    print(out,r.shape,'offset',p*s)
cut('wink-S2_2','ronaldo.png',.52); cut('wink-S4_6','rooney.png',.63)
bg=cv2.resize(cv2.imread(f'{K}/san/berlin-2006.jpg'),(2880,1440),interpolation=cv2.INTER_AREA)[:,160:2720]
cv2.imwrite('san.jpg',bg,[1,92])
