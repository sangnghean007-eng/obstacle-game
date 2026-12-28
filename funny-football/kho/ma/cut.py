import cv2, numpy as np, sys, os
from scipy import ndimage as nd
os.makedirs('cut',exist_ok=True)
def matte(im):
    bgc=np.median(im[:60].reshape(-1,3),0).astype(int)   # upscaled sheet RGB
    d=np.abs(im.astype(np.int16)-bgc.astype(np.int16)).max(2)
    m=(d<26).astype('u1'); n,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
    keep=np.zeros(n,bool); keep[1:]=st[1:,4]>900
    b=keep[l].astype('u1')
    # ink edge: within 7 px of the background the pixel is ink over sky
    near=cv2.dilate(b,np.ones((9,9),'u1'))
    t=np.clip((im.astype('f4')/bgc).min(2),0,1)
    ink=t<.45                                    # reached solid ink: stop there
    far=cv2.distanceTransform((1-b),cv2.DIST_L2,3)
    # only pixels reachable from sky before solid ink
    reach=cv2.morphologyEx(b,cv2.MORPH_DILATE,np.ones((3,3),'u1'))
    cur=b.copy(); block=ink.astype('u1')
    for _ in range(5): cur=np.where(block>0,cur,cv2.dilate(cur,np.ones((3,3),'u1')))
    band=(cur>0)&(b==0); skin=band&(d>=26)
    a=np.where(b>0,0,255).astype('u1'); a[band]=np.clip((1-t[band])*1.25*255,0,255).astype('u1')
    o=im.copy(); o[band]=(np.clip((im[band].astype('f4')-t[band][:,None]*bgc)/np.maximum(1-t[band][:,None],.15),0,255)).astype('u1')
    return np.dstack([o,a]),b
def figs(k):
    im=cv2.imread(f'up/{k}.png')[...,::-1]; r,b=matte(np.ascontiguousarray(im))
    n,l,st,_=cv2.connectedComponentsWithStats(1-b,connectivity=8); out=[]
    for i in range(1,n):
        x,y,w,h,A=st[i]
        if A<60000: continue
        c=r[y:y+h,x:x+w].copy(); c[...,3][l[y:y+h,x:x+w]!=i]=0; out.append((x,y,w,h,c))
    return out
if __name__=='__main__':
    for k in sys.argv[1:]:
        F=figs(k); ys=sorted(F,key=lambda f:(f[1]+f[3]//2>1480 and k!='S5',f[0]))
        th=[]
        for i,(x,y,w,h,c) in enumerate(ys):
            cv2.imwrite(f'cut/{k}_{i+1}.png',c[...,[2,1,0,3]],[cv2.IMWRITE_PNG_COMPRESSION,1]); print(k,i+1,x,y,w,h)
            np.save(f'cut/{k}_{i+1}.npy',np.array([x,y]))
