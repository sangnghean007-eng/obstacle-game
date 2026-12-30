"""Xóa bóng khỏi khung thủ môn bay (để clip cử động không có bóng, bóng vẽ sau bằng code). Vẽ lại thanh đỡ và mắt lưới sau bóng."""
import cv2,numpy as np
o=cv2.imread('mau/may-thumon-2.jpg'); x0,y0=377,184
z=cv2.resize(o[y0:y0+300,x0:x0+343],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); g=z.copy(); Q=lambda x,y:(int(x*2*16),int(y*2*16))
yt=lambda x:285-(x-280)*.435; yb=lambda x:yt(x)+27
yy,xx=np.mgrid[0:z.shape[0],0:z.shape[1]]/2.0
tren=np.array((152,140,122),float); duoi=np.array((118,104,88),float)
t=np.clip((xx-290)/220,0,1)[...,None]
# màu nền: bỏ nét lưới mảnh (mở ảnh), rồi loang màu từ vành ngoài quả bóng vào trong
def loang(giu):
    e=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((17,17),np.uint8)).astype(np.float32); w=((np.hypot(xx-400,yy-299)>134)&(np.hypot(xx-400,yy-299)<200)&giu).astype(np.float32)
    n=cv2.GaussianBlur(e*w[...,None],(0,0),70); d=cv2.GaussianBlur(w,(0,0),70)[...,None]+1e-6; return n/d
A=loang((yy<yt(xx)-12)&(yy>175+(xx-300)*.1)&(xx<470)); B=loang((yy>yb(xx)+14)&(xx<535)&~((xx>430)&(yy>455)))
g=np.where((yy<yt(xx))[...,None],A,B).astype(np.uint8).copy()
def L(a,b,c,w): cv2.line(g,Q(*a),Q(*b),c,w,cv2.LINE_AA,4)
luoi=(205,200,190)
for k in range(-2,7): L((250+k*48,300),(250+k*48+150,300-88),luoi,4)                     # mái lưới, họ chéo lên
for k in range(5): L((240,150+k*30),(560,205+k*30),luoi,4)                              # mái lưới, họ chéo xuống
P=np.array([[Q(x,yb(x)) for x in (270,560)]+[Q(560,600),Q(270,600)]],np.int32); M=np.zeros(g.shape[:2],np.uint8); cv2.fillPoly(M,P,255,cv2.LINE_AA,4)
g[M>0]=B[M>0]
for x in (272,325,378,433,485,538): L((x,yb(x)),(x,430),luoi,4)
for d in (52,118): L((270,yb(270)+d),(560,yb(560)+d+22),luoi,4)
P=np.array([[Q(270,yt(270)),Q(560,yt(560)),Q(560,yb(560)),Q(270,yb(270))]],np.int32); cv2.fillPoly(g,P,(196,190,178),cv2.LINE_AA,4)
L((270,yb(270)-8),(560,yb(560)-8),(165,156,143),14); L((270,yt(270)),(560,yt(560)),(30,26,24),6); L((270,yb(270)),(560,yb(560)),(30,26,24),6)
m=np.zeros(g.shape[:2],np.uint8); cv2.circle(m,Q(400,299),int(127*2*16),255,-1,cv2.LINE_AA,4); m=cv2.GaussianBlur(m,(0,0),6)[...,None]/255.
r=(g*m+z*(1-m)).astype(np.uint8); o[y0:y0+300,x0:x0+343]=cv2.resize(r,(343,300),interpolation=cv2.INTER_AREA)
cv2.imwrite('mau/may-thumon-2-khongbong.jpg',o,[1,95]); cv2.imwrite('/tmp/x.jpg',cv2.resize(o[y0:y0+300,x0:x0+343],None,fx=3,fy=3))
