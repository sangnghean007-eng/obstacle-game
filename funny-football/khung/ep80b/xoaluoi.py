# xoaluoi.py: bỏ lưới thưa cũ khỏi may-hull-1, ra hull-1-sach.jpg (lưới thật vẽ bằng luoi.py sau khi cử động)
from luoi import *
from PIL import Image
a=np.asarray(Image.open('mau/may-hull-1.jpg').resize((1080,1920),3))
h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); band=mask(30)>0
g=(h[...,1]<62)&(h[...,2]>95)
g[330:1395,430:995]=False; g[640:1330,985:1060]&=(np.abs(np.arange(985,1060)-1005)<14)[None]
g[330:480,700:830]=False
m=(band&g).astype(np.uint8)*255
# rope thấy rõ trong vùng loại trừ
z=np.zeros_like(m); 
for (p,q,w) in [((543,330),(537,700),20),((430,503),(560,497),18),((430,722),(548,709),18),((770,240),(771,335),20),((560,497),(1005,450),16),((430,943),(545,946),14),((500,1168),(545,1170),14),((540,690),(541,745),14),((524,1160),(525,1400),20),((690,481),(850,468),20),((420,1184),(500,1172),20),((985,1180),(1079,1184),18)]: cv2.line(z,p,q,255,w)
z[330:458,700:830]=0; z[1230:1330,440:530]&=z[1230:1330,440:530]
m|=z
m=cv2.dilate(m,np.ones((5,5),np.uint8))
c=cv2.inpaint(a,m,4,cv2.INPAINT_NS); pass
n=luoi(c.astype(np.float32)).astype(np.uint8); M=np.repeat(m[...,None],3,2)
Image.fromarray(c).save('mau/hull-1-sach.jpg',quality=95)
