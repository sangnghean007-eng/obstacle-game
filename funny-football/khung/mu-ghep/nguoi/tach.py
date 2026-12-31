import sys,cv2,numpy as np; sys.path.insert(0,'/tmp/khop'); sys.argv=['x']; import tach as T
V='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nhan-vat/'; BG=np.array([241,230,192],np.float32)
def khoa(u):
    f=u.astype(np.float32); bg=np.median(f[2:12].reshape(-1,3),0); d=np.abs(f-bg).max(2); nen=(d<16).astype(np.uint8); nen=cv2.morphologyEx(nen,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(nen); nen=np.isin(l,[i for i in range(1,n) if st[i,4]>250]).astype(np.uint8)
    gan=cv2.dilate(nen,cv2.getStructuringElement(2,(13,13)))>0; al=np.ones(d.shape,np.float32); lb=bg.max(); v=f.max(2)
    # mép: trộn giữa mực và nền
    a=np.clip((lb-v)/(lb-45),0,1); xanh=(f[...,0]-f[...,2]>12)|(d<70); al[gan&xanh]=a[gan&xanh]; al[nen>0]=0
    c=f.copy(); m=gan&xanh; c[m]=np.clip((f[m]-(1-al[m][:,None])*bg)/np.maximum(al[m][:,None],.15),0,60)
    return np.dstack([c,al*255]).clip(0,255).astype(np.uint8)
def lam(f,box,ten,k=2):
    a=cv2.imread(V+f); x0,y0,x1,y1=[int(v*1.68) for v in box]; u=T.phong(a[y0:y1,x0:x1]); u=cv2.resize(u,None,fx=k/4,fy=k/4,interpolation=cv2.INTER_AREA); q=khoa(u); cv2.imwrite(ten,q); print(ten,q.shape)
def lam2(f,box,ten,k=2):
    a=cv2.imread(f); x0,y0,x1,y1=box; u=T.phong(a[y0:y1,x0:x1]); u=cv2.resize(u,None,fx=k/4,fy=k/4,interpolation=cv2.INTER_AREA); q=khoa(u); cv2.imwrite(ten,q); print(ten,q.shape)
if __name__=='__main__': lam2(V+'roefs-2.jpg',(83,283,800,1213),'/tmp/n2/roefs2.png')
