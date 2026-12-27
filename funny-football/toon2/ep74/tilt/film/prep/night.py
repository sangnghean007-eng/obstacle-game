import cv2,numpy as np
a=cv2.imread('wide.jpg'); h,w=a.shape[:2]; hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(np.float32); H,S,V=cv2.split(hsv)
roof=np.interp(np.arange(w),np.array([0,160,400,580,760,960,1160,1400,1600,1760,1920])*2,np.array([96,138,208,258,294,318,322,300,256,214,158])*2)
Y,X=np.mgrid[:h,:w].astype(np.float32); st=(Y>roof[None]+2)&(Y<1400)
blue=np.clip(1-np.abs(H-113)/18,0,1)*np.clip((S-90)/60,0,1)*st; blue=np.maximum(blue,(np.abs(H-100)<9)*(S>90)*st)
red=np.maximum(np.clip((H-138)/10,0,1)*np.clip((S-60)/40,0,1),(H<7)*np.clip((S-150)/30,0,1))*st
r=np.random.default_rng(5).random((h//26+1,w//20+1)).astype(np.float32); rr=cv2.resize(r,(w,h),interpolation=0)
f=a.astype(np.float32); v=np.clip(V*1.22+34,0,250)[...,None]/255
def col(b,g,q): return v*np.float32([b,g,q])
flag=((cv2.boxFilter(np.maximum(blue,red),-1,(61,61))>.62)&(cv2.blur(S,(41,41))>150)|(Y>1296)|(Y<roof[None]+70))[...,None]
yel=col(24,196,246); grn=col(70,150,34); blu=col(190,92,28); wht=col(214,222,226)
B=np.where((rr>.94)[...,None],wht,np.where((rr>.88)[...,None],blu,yel)); Rr=np.where((rr>.8)[...,None],grn,yel)
B=np.where(flag,yel,B); Rr=np.where(flag,grn,Rr)
f=f*(1-blue[...,None])+B*blue[...,None]; f=f*(1-red[...,None])+Rr*red[...,None]
m=(st&(S>40)).astype(np.float32)[...,None]; f=np.clip(f,0,255).astype(np.uint8); bd=((Y>1300)&(Y<1412)&((blue>.15)|(red>.15)|(S>120)&(H>8)&(H<35))).astype(np.uint8); bd=cv2.morphologyEx(cv2.morphologyEx(bd,cv2.MORPH_CLOSE,np.ones((25,25))),cv2.MORPH_OPEN,np.ones((45,21))); bd[:1300]=0; b=cv2.GaussianBlur(bd.astype(np.float32),(0,0),1.5)[...,None]
gy=cv2.GaussianBlur(f.astype(np.float32).max(2),(0,0),6)[...,None]/255; f=(f*(1-b)+b*(np.float32([58,96,22])*(.75+.5*gy))).clip(0,255).astype(np.uint8)
cv2.imwrite('m/night.jpg',f,[1,93]); cv2.imwrite('night_s.jpg',cv2.resize(f,(1600,800),interpolation=3))
