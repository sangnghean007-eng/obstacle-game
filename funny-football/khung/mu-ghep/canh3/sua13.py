"""O'Nien 13: tóc đen dày, tay áo dài navy, giày trắng (ảnh klGYoPd_CyM maxres2)."""
import sys; sys.argv=['x']; from in3 import *
a=cv2.imread('p3.png',-1).astype(np.float32); H,W=a.shape[:2]; h=hsv(a[...,2::-1]); Y,X=np.mgrid[0:H,0:W]; A=a[...,3]>80
da=((h[...,0]<24)&(h[...,1]>40)&(h[...,2]>95)&A); mau=lambda m,k=.8: cv2.GaussianBlur(m.astype(np.float32),(0,0),k)[...,None]
v=a[...,:3].max(2,keepdims=True)/255.
hand=((X+(Y-160)*.25<103)&(Y<215))|((X>W-95)&(Y+(X-560)*.12>478))                                    # hai bàn tay giữ da
tay=da&~hand&(((Y>100)&(Y<290)&(X<268)&~((X>262)))|((X>W-130)&(Y>270)&(Y<520)))
tay=cv2.morphologyEx(tay.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0
m=mau(tay); navy=np.array((92,54,33.)); a[...,:3]=a[...,:3]*(1-m)+np.clip(navy*(.35+.72*v),0,255)*m
toc=((h[...,0]<22)&(h[...,1]>60)&(h[...,2]<150)&(h[...,2]>45)&A&(Y<112)&(X>250)); m=mau(toc,.7); a[...,:3]=a[...,:3]*(1-m)+(np.array((34,27,26.))*(.55+1.1*v))*m
gi=((h[...,0]>24)&(h[...,0]<48)&(h[...,1]>90)&A&(Y>880)); m=mau(gi,.7); a[...,:3]=a[...,:3]*(1-m)+np.clip(np.array((240,240,238.))*(.25+.85*v),0,250)*m
cv2.imwrite('p3b.png',a.clip(0,255).astype(np.uint8)); k=a[...,3:]/255; b=(a[...,:3]*k+np.array((120,180,120))*(1-k)).clip(0,255).astype(np.uint8); c=cv2.imread('p3.png'); cv2.imwrite('w1.png',np.hstack([c,b]))
