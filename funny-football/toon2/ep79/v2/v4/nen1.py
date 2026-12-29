"""nền sạch của khung mở"""
import cv2,numpy as np
M=cv2.imread('/tmp/v3/M1.png'); H,W=M.shape[:2]; xx=np.arange(W)
def guong(n,off=0):  # chỉ số cột gương với bề rộng n
    p=xx%(2*n); return np.where(p<n,p,2*n-1-p).astype(int)
# xóa 19 và bóng nhỏ
m=np.zeros((H,W),'u1'); a=cv2.imread('a_19.png',0); m[a>25]=255; m[1230:1300,60:102]=np.where(a[1230:1300,60:102]>0,255,0); cv2.rectangle(m,(204,1436),(250,1482),255,-1); m=cv2.dilate(m,np.ones((9,9))); m[1490:1515,60:140]=255; M=cv2.inpaint(M,m,6,cv2.INPAINT_TELEA)
O=cv2.imread('/tmp/v3/M1.png')
B=M.copy()
# khán đài trên: gương quanh trục giữa
top=slice(620,1180); B[top,720:]=M[top][:,W-1-np.arange(720,W)]
# x 560..720 phần đầu Ronaldo: đã nằm bên trái trục -> lấy từ x<560 kéo dãn
src=np.interp(np.arange(480,720),[480,719],[480,556]).astype('f4'); mx=np.tile(src,(560,1)); my=np.tile(np.arange(620,1180,dtype='f4')[:,None],(1,240)); B[top,480:720]=cv2.remap(M,mx,my,cv2.INTER_LINEAR); B[top,720:960]=B[top,480:720][:,::-1]
r=np.clip((np.arange(620,760)-620)/140,0,1)[:,None,None]; sk=np.dstack([np.interp(np.arange(620,760),[0,1],[0,0])]*3)
B[620:760,480:960]=(np.linspace(0,1,480)[None,:,None]*O[618:620].mean(0)[960][None,None]*0+cv2.GaussianBlur(np.tile(O[600:620,480:960].mean(0,keepdims=True),(140,1,1)).astype('f4'),(41,1),0)*(1-r)+B[620:760,480:960]*r).astype('u1')
# dải khán đài thấp + tường: lát cột 497..562
b2=slice(1180,1412); n=64; p=np.arange(497,W)-497; q=p%(2*n); q=np.where(q<n,q,2*n-1-q)+497; B[b2,497:]=M[b2][:,q]
M[1395:1425,60:500]=np.where(np.arange(1395,1425)[:,None,None]<1409,M[1395:1425,497:560].mean((1),keepdims=True),M[1395:1425,60:500]).astype('u1')
# cỏ: nắn vạch vôi nằm ngang, gương 540, nắn lại
sh=lambda I,s: cv2.warpAffine(I,np.float32([[1,0,0],[s,1,0]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
k=45/1440; M2=M.copy(); M2[1300:1414]=M[1414:1528][::-1]; G=sh(M2,-k); idx=guong(540); g2=G[:,idx]; idx2=guong(390); g3=G[:,idx2]; ww=np.clip((np.arange(H)-2020)/60,0,1)[:,None,None]; g=sh((g2*(1-ww)+g3*ww).astype('u1'),k)
B[1412:1424,560:]=M[1418:1430,500:560][:,np.arange(880)%60]; B[1424:]=g[1424:]; w=np.clip((xx-430)/110,0,1)[None,:,None]; lo=slice(1412,2030); B[lo]=(M[lo]*(1-w)+g[lo]*w).astype('u1'); w=np.clip((xx-250)/110,0,1)[None,:,None]; lo=slice(2030,H); B[lo]=(M[lo]*(1-w)+g[lo]*w).astype('u1')
for p,q in (((64,1252),(490,1252)),((64,1252),(64,1403)),((490,1252),(488,1403))): cv2.line(B,p,q,(226,220,214),6,cv2.LINE_AA)
for x in range(74,150,11): cv2.line(B,(x,1258),(x,1398),(120,108,98),1,cv2.LINE_AA)
for y in range(1264,1398,11): cv2.line(B,(68,y),(150,y),(120,108,98),1,cv2.LINE_AA)
cv2.imwrite('nen1.png',B); cv2.imwrite('z.jpg',cv2.resize(B,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
