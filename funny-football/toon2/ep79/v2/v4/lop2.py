"""lớp phụ: bóng, 19, hai người khung cận, logo thủ môn"""
import cv2,numpy as np
from ghep1 import so19
im,a,o=so19(); np.savez_compressed('L_19.npz',im=np.clip(im,0,255).astype('u1'),a=(np.clip(a,0,1)*255).astype('u1'),o=o)
M=cv2.imread('/tmp/v3/M1.png'); c=M[1434:1486,200:254]; h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); y,x=np.mgrid[0:52,0:54]; 
K=cv2.imread('KL.png'); cx,cy,r=879,175,92
g=cv2.cvtColor(K[60:300,760:1000],cv2.COLOR_BGR2GRAY); 
# bóng: phần giày che lấy từ phía đối diện
b=K[cy-r-6:cy+r+7,cx-r-6:cx+r+7].copy(); n=b.shape[0]; yy,xx=np.mgrid[0:n,0:n]-n//2; hv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); q=((hv[...,0]>22)&(hv[...,0]<80)&(hv[...,1]>60)).astype('u1'); q|=((xx>5)&(yy>18)&(xx<75)).astype('u1'); q=cv2.dilate(q,np.ones((9,9))); f=b[::-1,::-1]; w=cv2.GaussianBlur(q.astype('f4'),(0,0),2.5)[...,None]; b2=b*(1-w)+f*w
sh=1-.38*np.clip((yy+xx*.2+10)/r,0,1)[...,None]; b2=np.clip(b2*sh*1.05,0,255).astype('u1'); al=np.clip(r-2-np.hypot(xx,yy)+.5,0,1); np.savez_compressed('L_ball.npz',im=b2,a=(al*255).astype('u1'),o=(-(n//2),-(n//2)))
# thủ môn: bỏ dấu phẩy, thay huy hiệu
z=dict(np.load('L_B.npz')); B=z['im'].copy(); s=1/1.6
def P(x,y): return int(x*s),int(y*s)
m=np.zeros(B.shape[:2],'u1'); 
for (x0,y0,x1,y1) in ((372,486,430,516),(165,950,208,975),(680,950,716,975)): cv2.rectangle(m,P(x0,y0),P(x1,y1),255,-1)
B=cv2.inpaint(B,m,4,cv2.INPAINT_TELEA)
big=cv2.resize(B,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); T=lambda L:np.int32([(x*s*4,y*s*4) for x,y in L])
cv2.fillPoly(big,[T([(512,484),(534,479),(556,484),(554,516),(534,536),(514,516)])],(150,70,20),16); cv2.polylines(big,[T([(512,484),(534,479),(556,484),(554,516),(534,536),(514,516)])],True,(235,235,235),4,16); cv2.ellipse(big,tuple(T([(534,504)])[0]),(17,17),0,20,200,(240,240,240),9,16)
cv2.fillPoly(big,[T([(380,505),(392,497),(405,496),(420,486),(424,490),(414,501),(408,511),(404,504),(394,505),(386,512)])],(238,238,238),16)
B=cv2.resize(big,(B.shape[1],B.shape[0]),interpolation=cv2.INTER_AREA); np.savez_compressed('L_B.npz',im=B,a=z['a'],o=z['o'])
# khung cận: bỏ bàn tay thừa
O=cv2.imread('OL.png'); a=cv2.imread('a_O.png',0)
pt=O[1122:1202,900:1005].copy(); pt=np.hstack([pt,pt[:,::-1]]); m=np.zeros(O.shape[:2],'f4'); cv2.fillPoly(m,[np.int32([(768,1096),(790,1084),(812,1090),(838,1094),(852,1102),(850,1135),(812,1152),(796,1162),(778,1158)])],1.); m=cv2.GaussianBlur(m,(0,0),3.5)[...,None]; t=np.zeros_like(O); t[1082:1162,745:955]=pt; O=(O*(1-m)+t*m).astype('u1')
a=a.copy(); f=O.astype('f4')
def lap(poly,src,mo=1.2):
    global f
    m=np.zeros(O.shape[:2],'f4'); cv2.fillPoly(m,[np.int32(poly)],1.,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),mo)[...,None]; f=f*(1-m)+src*m
CO_=[(733,970),(741,1005),(749,1040),(754,1075),(757,1105),(758,1128)]   # mép gáy
lap([(690,1078),(752,1062),(757,1105),(758,1128),(735,1135),(700,1150),(688,1130)],np.roll(f,(78,14),(0,1)),2.)
nav=np.zeros_like(f); nav[:]=(78,44,24); lap([(700,1146),(728,1132),(757,1122),(768,1134),(772,1152),(745,1158),(712,1176),(690,1190)],nav)
cv2.polylines(f,[np.int32([(690,1150),(728,1130),(757,1121),(769,1134),(773,1152)])],False,(18,16,22),4,cv2.LINE_AA); cv2.polylines(f,[np.int32(CO_)],False,(225,235,240),4,cv2.LINE_AA); cv2.polylines(f,[np.int32([(x+4,y) for x,y in CO_])],False,(18,18,26),3,cv2.LINE_AA)
rau=np.zeros_like(f); ptt=O[1130:1200,850:950]; rau[1030:1170,740:940]=np.vstack([np.hstack([ptt,ptt[:,::-1]]),np.hstack([ptt[::-1],ptt[::-1,::-1]])]); lap([(794,1050),(787,1064),(783,1088),(784,1118),(792,1150),(815,1160),(828,1120),(812,1086),(806,1068)],rau,1.5)
bg=np.zeros(O.shape[:2],'f4'); cv2.fillPoly(bg,[np.int32([(761,1040),(796,1040),(790,1052),(784,1066),(780,1088),(781,1118),(788,1148),(774,1150),(770,1134),(761,1122),(760,1100),(758,1075)])],1.,cv2.LINE_AA); a=(a*(1-bg)).astype('u1'); O=np.clip(f,0,255).astype('u1'); a[1190:1230,880:950]=np.maximum(a[1190:1230,880:950],255); 
hm=np.zeros(O.shape[:2],'u1'); hm[1195:1225,884:936]=((cv2.imread('a_O.png',0)[1195:1225,884:936]<200)*255); O=cv2.inpaint(O,cv2.dilate(hm,np.ones((7,7))),5,cv2.INPAINT_TELEA)
np.savez_compressed('L_O.npz',im=O[440:2060,300:1440],a=a[440:2060,300:1440],o=(300,440)); F=O*(a[...,None]/255.)+np.array([90,60,30])*(1-a[...,None]/255.); q=np.zeros((900,900,3),'u1'); q[:]=cv2.resize(F[1000:1300,650:950].astype('u1'),(900,900)); w=(b2*al[...,None]).astype('u1'); q2=np.zeros((900,1400,3),'u1'); q2[:n*3,:n*3]=cv2.resize(w,None,fx=3,fy=3); e=z['a'][...,None]/255.; q2[:760,600:600+B.shape[1]]=B*e+(1-e)*np.array([90,120,60]); cv2.imwrite('z.jpg',np.hstack([q,q2]))
