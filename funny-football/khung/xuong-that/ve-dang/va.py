from PIL import Image
import numpy as np,cv2
VUNG=dict(n000=[],n008=[],n015=[],n030=[],**{'n-030':[]},
 l020=[],l005=[],l033=[])
for n,V in VUNG.items():
    f=np.array(Image.open(f'f/{n}.png')).astype(np.float32); h,w=f.shape[:2]; s=min(1,672/h)
    sw,sh=int(round(w*s)),int(round(h*s)); H,W=[(v+56+15)//16*16 for v in (sh,sw)]; y,x=(H-sh)//2,(W-sw)//2
    g=np.array(Image.open(f'r/{n}.png').convert('RGB')).astype(np.float32)[y:y+sh,x:x+sw]; g=cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC)
    g=cv2.addWeighted(g,1.3,cv2.GaussianBlur(g,(0,0),1.2),-.3,0)
    M=np.zeros((h,w),np.uint8)
    for x0,y0,x1,y1 in V: M[y0:y1,x0:x1]=1
    nen=np.median(np.concatenate([g[:5].reshape(-1,3),g[:,:5].reshape(-1,3)]),0)
    ag=cv2.GaussianBlur((np.abs(g-nen).max(-1)>22).astype(np.float32),(0,0),.8)
    A=f[...,:3]; tot=((M==0)&(f[...,3]>240)&(ag>.9)&(np.abs(g-A).max(-1)<80)).astype(np.float32)
    ff=lambda z:np.concatenate([np.ones(z.shape[:-1]+(1,)),z/255,(z/255)**2,(z/255)*np.roll(z,1,-1)/255],-1)
    sel=tot>0; gb=cv2.GaussianBlur(g,(0,0),1); Ab=cv2.GaussianBlur(A,(0,0),1); X=ff(gb[sel]); Y=Ab[sel]; C=np.linalg.lstsq(X,Y,rcond=None)[0]
    for _ in range(3):
        e=np.abs(X@C-Y).max(-1); k=e<max(8,np.percentile(e,80)); C=np.linalg.lstsq(X[k],Y[k],rcond=None)[0]
    g2=(ff(g)@C).clip(0,255)
    m=cv2.GaussianBlur(M.astype(np.float32),(0,0),2.5)[...,None]
    al=f[...,3]*(1-m[...,0])+ag*255*m[...,0]
    pa=(f[...,3:]/255)*(1-m); pb=ag[...,None]*m
    c=(A*pa+g2*pb)/np.maximum(pa+pb,1e-4)
    Image.fromarray(np.dstack([c.clip(0,255),al.clip(0,255)]).astype(np.uint8)).save(f'ra/{n}.png')
def xem(ns,out):
    ims=[]
    for n in ns:
        a=np.array(Image.open(f'ra/{n}.png')).astype(float); al=a[...,3:]/255
        ims.append(Image.fromarray((np.array((190,196,190.))*(1-al)+a[...,:3]*al).astype(np.uint8)))
    S=Image.new('RGB',(sum(i.width+10 for i in ims),max(i.height for i in ims)),'white');x=0
    for i in ims: S.paste(i,(x,0)); x+=i.width+10
    S.save(out)
xem(['n000','n008','n015','n030'],'g.png'); xem(['n-030','l020','l005','l033'],'h.png')
