"""K6-2: dọn nền sau khi bỏ người phía xa (toạ độ khung 1080x1920)"""
import cv2,numpy as np
import sua_goc2 as s
s.k2(); g=cv2.imread('goc/K6-2.png').astype(np.float32); g0=g.copy(); H,W=g.shape[:2]; Y,X=np.mgrid[:H,:W].astype(np.float32)
# khán đài: nối dải lan can hai bên đường ghép x=183
S0=186.; fx=np.clip(1-(X-S0)/230,0,1)*(X>=S0); fy=np.clip((Y-1150)/40,0,1)*np.clip((1415-Y)/110,0,1)
w=cv2.remap(g,X,Y+(8*fx*fx+4*np.clip((X-S0)/214,0,1)*(X<401))*fy,cv2.INTER_CUBIC); w[:, :170]=g[:, :170]; k=np.clip((X-172)/12,0,1)[...,None]; k[:1215]=0; k[1418:]=0; g=g*(1-k)+w*k
fx=np.clip(1-(X-S0)/235,0,1)*(X>=S0); dy=np.interp(Y,[1205,1244.6,1280,1330],[0,8.4,-5,0]).astype(np.float32); w=cv2.remap(g,X,Y+dy*fx,cv2.INTER_CUBIC); k=(X>=S0-1).astype(np.float32)[...,None]; k[:1205]=0; k[1330:]=0; g=g*(1-k)+w*k
A=cv2.GaussianBlur(g[1215:1415,168:182].mean(1)[:,None],(0,0),2.5); B=cv2.GaussianBlur(g[1215:1415,190:204].mean(1)[:,None],(0,0),2.5); ff=np.clip(1-(np.arange(W)-S0)/160,0,1)**1.3; ff[:186]=0; g[1215:1415]+=(A-B)*ff[None,:,None]
v=np.zeros((H,W),np.float32); v[1236:1284,183:190]=1; v=cv2.GaussianBlur(v,(0,0),1.6)[...,None]; g=g*(1-v)+cv2.blur(g,(13,1))*v
from scipy.interpolate import PchipInterpolator as Pc
xs=np.arange(110,450); tr=Pc([0,100,183,300,430,600],[1227.5,1235,1242,1250,1254.4,1255.4])(xs); du=Pc([0,100,183,300,430,600],[1252,1260,1266.5,1273,1275.6,1275.8])(xs); pf=np.median(g[1251:1281,585:612],1); ty=np.arange(1251,1281)
for x,t_,d_ in zip(xs,tr,du):
    yy=np.arange(int(t_)-3,int(d_)+10); u=np.interp(yy,[t_-3,t_,d_,d_+4,d_+10],[1252.4,1255.4,1275.8,1279.5,1281]); k_=min(1,(x-110)/20,(449-x)/20); g[yy,x]=g[yy,x]*(1-k_)+np.stack([np.interp(u,ty,pf[:,i]) for i in range(3)],1)*k_
# bảng quảng cáo: một màu xám liền
b=slice(1419,1450); c=np.median(g[b,500:600],1); g[b,112:836]=c[:,None]+(g0[b,112:836]*0)
# sân: bỏ các cung thừa, chỉ giữ vạch thẳng
r=slice(1452,1545); q=np.clip(g[r],0,255).astype(np.uint8); L=q.min(2).astype(np.float32); med=cv2.medianBlur(q.min(2),21).astype(np.float32); m=(L-med>7).astype(np.uint8); yy=np.arange(1452,1545); m[(yy>1487)&(yy<1500)]=0; m[:,:100]=0; m=cv2.dilate(m,np.ones((5,5),np.uint8)); g[r]=cv2.inpaint(q,m,4,cv2.INPAINT_TELEA)
c=np.median(g[1484:1503,960:1050],1); g[1484:1503,0:1000]=c[:,None]+(cv2.GaussianBlur(g[1484:1503,0:1000],(0,0),30)-cv2.GaussianBlur(g[1484:1503,960:1050],(0,0),30).mean((0,1)))*.6
g[1450:1462,96:166]=g[1450:1462,206:276]; g[1450:1462,:96]=np.where((g[1450:1462,:96].max(2)<110)[...,None],g[1450:1462,206:302],g[1450:1462,:96])
g[1450:1464,:190]=g[1450:1464,206:396]; g[1444:1450,:200]=np.where((np.arange(200)<108)[None,:,None],g[1440:1441,:200],g[1444:1450,300:500]); g[1449:1451,:120]=g[1449:1451,300:420]
# cỏ: khớp sắc hai bên đường ghép
A=g[1452:1640,150:174].mean(1); B=g[1452:1640,196:220].mean(1); d=cv2.GaussianBlur((A-B)[:,None],(0,0),12); ff=np.clip(1-(np.arange(W)-184)/330,0,1)**1.5; ff[:184]=0; t=np.clip((1640-np.arange(1452,1640))/40,0,1)[:,None,None]; g[1452:1640]+=d*ff[None,:,None]*t
v=np.zeros((H,W),np.float32); v[1452:1640,176:194]=1; v=cv2.GaussianBlur(v,(0,0),4)[...,None]; g=g*(1-v)+cv2.blur(g,(41,1))*v
# trời sau vai: vạch mảnh, mảng xanh lạc
from sua_goc2 import poly
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([(790,593),(796,588),(825,581),(825,613),(816,610)])],1); xanh=(g[...,0]>g[...,2]+22)&(g.mean(2)<100); ke=np.zeros((H,W),np.uint8); cv2.line(ke,(794,593),(821,586),1,4); m=((m>0)&(xanh|(ke>0))).astype(np.float32); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((2,2))),(0,0),.5)[...,None]; g=g*(1-m)+np.median(g[560:578,780:812].reshape(-1,3),0)*m
# móng tay lem mực
def ng(P,q): 
    global g; m=np.zeros((H*4,W*4),np.uint8) if 0 else np.zeros((H,W),np.float32); S=4; M=np.zeros((200*S,180*S),np.uint8); cv2.fillPoly(M,[np.int32(np.array(P)/5*S)],255); M=cv2.GaussianBlur(cv2.resize(M,(180,200),interpolation=cv2.INTER_AREA),(0,0),.6)/255.; m[1080:1280,900:1080]=M; g=g*(1-m[...,None])+np.median(g[1080+q[1]//5-2:1080+q[1]//5+3,900+q[0]//5-2:900+q[0]//5+3].reshape(-1,3),0)*m[...,None]
ng([(441,338),(470,338),(478,405),(443,410)],(470,300)); ng([(688,480),(712,485),(742,550),(742,592),(716,590),(694,535)],(690,440)); ng([(812,528),(842,528),(844,594),(818,596)],(790,460))
np.save('m2.npy',g); cv2.imwrite('goc/K6-2.png',np.clip(g,0,255).astype(np.uint8))
