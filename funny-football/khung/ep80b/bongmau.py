# bongmau.py: in đúng mẫu bóng Premier League 2026-27 lên quả bóng trắng đã vẽ. dong=True: bóng mùa đông vàng (từ 21/11/2026), False: bóng trắng hồng xanh tím
import numpy as np,cv2
from PIL import Image
def tinh(g,cx,cy,r,d=9):                                                    # khớp vòng viền đen quanh bóng
    A=np.linspace(0,6.283,72,endpoint=False); best=(1e9,cx,cy,r); H,W=g.shape
    for R in np.arange(r-d,r+d+1,1.5):
        for X in np.arange(cx-d,cx+d+1,2):
            for Y in np.arange(cy-d,cy+d+1,2):
                x=(X+R*np.cos(A)).round().astype(int); y=(Y+R*np.sin(A)).round().astype(int); k=(x>=0)&(x<W)&(y>=0)&(y<H)
                if k.sum()<12: continue
                s=np.minimum(g[y[k],x[k]],150).mean()
                if s<best[0]: best=(s,X,Y,R)
    return best[1:]
def ve(a,cx,cy,r,dong,q=0.,tren=()):
    H,W=a.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); u=(X-cx)/r; v=(Y-cy)/r; d=np.hypot(u,v); c,s=np.cos(q),np.sin(q); p,t=u*c+v*s,-u*s+v*c
    z=np.sqrt(np.clip(1-d*d,.05,1)); p,t=p/(.55+.45*z),t/(.55+.45*z)          # cong theo mặt cầu
    m=np.clip((.985-d)*r,0,1)
    for x,y,k in tren: m=m*(np.hypot(X-x,Y-y)>k)
    B=np.array([255,226,30] if dong else [255,255,255],np.float32)/255*(1.05 if dong else 1); C=np.broadcast_to(B,a.shape).copy()
    band=lambda f,w,taper:np.clip((w*np.clip(1-(p/taper)**2,0,1)-np.abs(t-f))*r/1.5,0,1)[...,None]
    L=[(.30*np.sin(2.6*p+.4)+.28,.13,1.05,(225,40,50)),(.30*np.sin(2.6*p+.9)-.02,.09,.9,(110,40,150)),(.28*np.sin(2.4*p-.4)-.50,.10,.8,(225,40,50))] if dong else [(.30*np.sin(2.6*p+.4)+.30,.11,1.05,(240,70,150)),(.30*np.sin(2.6*p+.8)+.04,.09,.95,(30,175,180)),(.28*np.sin(2.4*p-.2)-.26,.08,.85,(40,90,210)),(.26*np.sin(2.4*p-.5)-.55,.08,.7,(85,40,130))]
    for f,w,k,col in L: g=band(f,w,k); C=C*(1-g)+np.array(col,np.float32)/255*g
    lum=a.mean(2,keepdims=True)/255; o=np.clip(lum*1.06,0,1)*C*255; return a*(1-m[...,None])+o*m[...,None]
