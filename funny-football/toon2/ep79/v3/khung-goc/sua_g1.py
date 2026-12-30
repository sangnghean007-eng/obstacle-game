# clip Gemini cu moc: bong dung mau, bo chu bia tren khan dai
import cv2,numpy as np,shutil,os
from multiprocessing import Pool
shutil.rmtree('g1s',ignore_errors=True); shutil.copytree('g1','g1s'); R=lambda n:cv2.imread(f'g1/{n:03d}.jpg')
bg=cv2.imread('bong_cot.png',-1); s=4.696
P=[(180,56,154),(182,74,153),(184,97,152),(186,122,152),(188,158,154),(189,170,157),(190,169,157),(192,157,157),(194,140,164),(196,127,167),(198,113,172),(200,98,175),(202,84,180),(204,72,186),(206,58,193),(208,46,198),(210,30,205),(212,18,211),(214,9,218),(216,2,227)]
def lam(n):
    o=R(n)
    if n<=60:
        h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); m=((h[...,0]>168)|(h[...,0]<7))&(h[...,1]>45); m[:700]=0; m[1010:]=0; m=cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8),np.ones((19,19))).astype(np.float32),(0,0),3)
        # chi ngoai nguoi: nen khong co mau vang/xanh gan ke
        ng=((h[...,0]>18)&(h[...,0]<34)&(h[...,1]>120))|((h[...,0]>100)&(h[...,0]<118)&(h[...,1]>150)); ng=cv2.morphologyEx(ng.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9))); ng=cv2.dilate(ng,np.ones((45,45))); ng[:, :]=ng; m*=cv2.GaussianBlur((1-ng).astype(np.float32),(0,0),4)
        t=cv2.inpaint(o[680:1030],(m[680:1030]>.25).astype(np.uint8)*255,5,cv2.INPAINT_TELEA); o[680:1030]=(o[680:1030]*(1-m[680:1030,:,None])+t*m[680:1030,:,None]).astype(np.uint8)
    elif 180<=n<=216:
        a=np.array(P,float); x,y=np.interp(n,a[:,0],a[:,1])*s,np.interp(n,a[:,0],a[:,2])*s; r=np.interp(n,[180,190,206,216],[58,82,88,92]); k=r/215
        M=cv2.getRotationMatrix2D((240,240),-14*(n-180),k); M[:,2]+=[x-240,y-240]; q=cv2.warpAffine(bg,M,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32); al=q[...,3:]/255
        # giu soi luoi trang truoc bong
        o=(o*(1-al)+q[...,:3]*al).clip(0,255).astype(np.uint8)
    else: return
    cv2.imwrite(f'g1s/{n:03d}.jpg',o,[1,97])
if __name__=='__main__':
    with Pool(4) as p: p.map(lam,list(range(1,61))+list(range(180,217)))
    L=[6,14,22,28,184,189,190,194,200,206,212,216]; r=[cv2.resize(cv2.imread(f'g1s/{n:03d}.jpg'),(320,569)) for n in L]; cv2.imwrite('b.png',np.vstack([np.hstack(r[:6]),np.hstack(r[6:])]))
    a=np.load('canh-K.npy',mmap_mode='r'); cv2.imwrite('b2.png',np.hstack([cv2.resize(a[i],(190,338)) for i in (0,15,30,45,57,140,145,155,165,193)]))
