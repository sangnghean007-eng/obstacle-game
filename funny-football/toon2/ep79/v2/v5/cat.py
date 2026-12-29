import cv2,numpy as np,sys
def tach(f,n=5):
    """tách người khỏi nền hồng phẳng theo màu; trả danh sách BGRA"""
    I=cv2.imread(f).astype('f4'); bg=np.median(I[:40].reshape(-1,3),0); 
    b,g,r=[I[...,i] for i in range(3)]; hong=np.minimum(r,b)-g; h0=min(bg[2],bg[0])-bg[1]; a=1-np.clip(hong/h0,0,1)       # độ hồng của nền
    d=np.linalg.norm(I-bg,axis=2); a=np.where(d<38,0,a); a=np.clip((a-.12)/.76,0,1); m=(a>.5).astype('u1'); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),'u1'))
    k,l,s,c=cv2.connectedComponentsWithStats(m); o=sorted([i for i in range(1,k) if s[i,4]>20000],key=lambda i:c[i,0]); R=[]
    F=(I-bg*(1-a[...,None]))/np.maximum(a[...,None],.05); F=np.clip(F,0,255)
    for i in o[:n]:
        x,y,w,h,_=s[i]; M=cv2.dilate((l==i).astype('u1'),np.ones((9,9),'u1')); q=np.dstack([F,a*M*255])[max(y-8,0):y+h+8,max(x-8,0):x+w+8]; R.append((q.astype('u1'),(x-8,y-8)))
    return R
if __name__=='__main__':
    R=tach(sys.argv[1]); print([r[0].shape for r in R]); H=760; o=[]
    for q,_ in R:
        a=q[...,3:]/255.; c=q[...,:3]*a+np.array([90,60,30])*(1-a); s=H/1500; c=cv2.resize(c.astype('u1'),None,fx=s,fy=s,interpolation=3); t=np.full((H,400,3),(90,60,30),'u1'); hh,ww=min(H,c.shape[0]),min(400,c.shape[1]); t[:hh,:ww]=c[:hh,:ww]; o.append(t)
    cv2.imwrite(sys.argv[2],np.hstack(o))
