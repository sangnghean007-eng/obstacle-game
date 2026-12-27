import cv2, numpy as np, os
os.makedirs('m',exist_ok=True)
S=cv2.imread('sheet.png'); H,W=S.shape[:2]
# alpha: flood the cyan from the borders, then closed cyan holes
lab=cv2.cvtColor(S,cv2.COLOR_BGR2LAB).astype(np.float32); bgc=np.median(lab[1000:1040,900:1100].reshape(-1,3),0)
d=np.linalg.norm((lab-bgc)*[.7,1.3,1.3],axis=2)
near=(d<17).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(near,connectivity=4)
bg=np.zeros((H,W),bool)
for i in range(1,n):
    if st[i,4]>220: bg|=l==i
a=np.clip((d-10)/26,0,1); band=cv2.dilate(bg.astype(np.uint8),np.ones((5,5)))>0
A=np.where(bg,0,np.where(band,a,1)).astype(np.float32)
# un-mix cyan from the soft edge
B=np.median(S[1000:1040,900:1100].reshape(-1,3),0).astype(np.float32); C=S.astype(np.float32); e=(A>0)&(A<1)
C[e]=((C[e]-B*(1-A[e][:,None]))/np.maximum(A[e][:,None],.12)).clip(0,255)
R=np.dstack([C,A*255]).astype(np.uint8); cv2.imwrite('rgba.png',R)
def norm(name,a):
    cv2.imwrite(f'm/{name}.png',a); z=cv2.GaussianBlur(a[...,3].astype(np.float32)/255,(0,0),22); gx=cv2.Sobel(z,5,1,0)*8; gy=cv2.Sobel(z,5,0,1)*8
    N=np.dstack([-gx,-gy,np.ones_like(z)]); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite(f'm/{name}_n.jpg',((N*.5+.5)*255).astype(np.uint8)[...,::-1])
if __name__=='__main__':
    n,l,st,c=cv2.connectedComponentsWithStats((R[...,3]>40).astype(np.uint8))
    for i in range(1,n):
        if st[i,4]>3000: print(i,st[i])
    g=np.full((H,W,3),(60,170,40),np.uint8); al=R[...,3:]/255.; v=(R[...,:3]*al+g*(1-al)).astype(np.uint8); cv2.imwrite('v.jpg',cv2.resize(v,(1400,1400),interpolation=3))
