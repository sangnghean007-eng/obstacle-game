"""Tách Maguire nằm sấp thành lớp: thân (không đầu, không tay trần), tay phải ảnh (đập cỏ), tay trái ảnh (ôm cổ), đầu khóc, đầu hé mắt."""
import cv2,numpy as np
K=3                                                                            # phóng 1.5 lần cho nét: toạ độ gốc * Z
Z=1.5
a=cv2.imread('x_sap.png',-1).astype(np.float32); b,g,r=[a[...,i] for i in range(3)]; m=((b>r+12)&(g>r+8)&(g>140)); m[:600]=0; m=cv2.dilate(m.astype('u1'),np.ones((3,3))); a[...,3]*=1-np.clip(cv2.GaussianBlur(m.astype('f4'),(0,0),.6)*1.3,0,1); cv2.imwrite('x_sap.png',a.clip(0,255).astype('u1'))
H,W=a.shape[:2]; h=cv2.cvtColor(a[...,:3].astype('u1'),cv2.COLOR_BGR2HSV); Y,X=np.mgrid[0:H,0:W]
P=lambda L,k=.7: cv2.GaussianBlur((lambda z:(cv2.fillPoly(z,[np.int32(np.array(L)*16)],255,cv2.LINE_AA,4),z)[1])(np.zeros((H,W),np.uint8)).astype('f4')/255,(0,0),k)
da=((h[...,0]<22)&(h[...,1]>45)&(h[...,1]<165)&(h[...,2]>120)&(a[...,3]>80)).astype(np.uint8)
def tay(vung):
    v=P(vung,.3)>.5; d=cv2.morphologyEx(da*v,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(d); d=(l==1+np.argmax(st[1:,4])).astype(np.uint8); d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); f=np.pad(d,1); mk=np.zeros((H+4,W+4),np.uint8); cv2.floodFill(f,mk,(0,0),1); d=d|(1-f[1:-1,1:-1])
    x=cv2.dilate(d,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))*v; den=(a[...,:3].max(2)<85); return ((d>0)|((x>0)&den)).astype(np.uint8)
tp=tay([(625,560),(700,510),(752,495),(800,560),(805,640),(700,740),(600,800),(430,800),(410,700),(560,690),(640,650)]); tt=tay([(236,535),(300,560),(400,572),(425,560),(300,740),(90,760),(80,690),(190,600)])
def lay(m): o=a.copy(); o[...,3]*=cv2.GaussianBlur(m.astype('f4'),(0,0),.6); return o
TP,TT_=lay(tp),lay(tt); than=a.copy(); mm=cv2.dilate(np.maximum(tp,tt),np.ones((3,3),np.uint8))
# phần áo bị tay phải che: đỏ sậm, kẻ lại mép bụng
bung=P([(600,500),(790,480),(800,640),(775,672),(700,672),(600,664),(560,640)],.3)>.5; than[(mm>0)&~bung]=0; f=(mm>0)&bung; than[f]=(38,34,166,255); o=than[...,:3].copy(); 
def net(o,L,w,c=(14,10,12)): cv2.polylines(o,[np.int32(np.array(L)*16)],False,(*c,255),w,cv2.LINE_AA,4)
t=than.astype(np.uint8).copy(); net(t,[(560,656),(610,664),(680,668),(730,672),(775,669)],7); net(t,[(638,556),(690,520),(745,496)],7); net(t,[(236,533),(270,558),(330,570),(395,571)],7); than=t.astype(np.float32)
v=(P([(180,560),(232,541),(268,566),(330,578),(412,578),(420,600),(300,760),(60,780),(60,600)],.3)>.5); than[v]=0; v=(X<244)&(Y>530); than[v]=0; than[(Y>672)&(X<790)]=0; n,l,st,_=cv2.connectedComponentsWithStats((than[...,3]>40).astype(np.uint8)); than[~np.isin(l,[i for i in range(1,n) if st[i,4]>4000])]=0
t=than.astype(np.uint8).copy(); net(t,[(243,524),(262,545),(290,560),(330,569),(396,571)],7); than=t.astype(np.float32)
# bỏ đầu cũ, vá cổ
dau=P([(262,50),(560,50),(562,250),(541,300),(507,330),(502,398),(494,420),(440,442),(395,440),(338,400),(322,378),(303,300),(262,200)],.3)>.5; than[dau]=0
t=than.astype(np.uint8).copy(); cv2.fillPoly(t,[np.int32(np.array([(318,350),(330,250),(500,250),(507,340),(506,398),(492,420),(478,440),(432,436),(414,455),(392,440),(350,415)])*16)],(104,134,196,255),cv2.LINE_AA,4); cv2.fillPoly(t,[np.int32(np.array([(296,338),(320,330),(345,420),(342,452),(330,420)])*16)],(36,32,190,255),cv2.LINE_AA,4); net(t,[(290,334),(305,341)],7); than=t.astype(np.float32); n,l,st,_=cv2.connectedComponentsWithStats((than[...,3]>40).astype(np.uint8)); than[~np.isin(l,[i for i in range(1,n) if st[i,4]>4000])]=0
g_=P([(300,330),(520,330),(520,470),(420,500),(330,460)],.3)>.5; g_&=than[...,3]<250; than[g_]=than[g_]*(than[g_][:,3:]/255)+np.array((24,20,120,255.))*(1-than[g_][:,3:]/255); than[...,3][g_]=255
def luu(o,f,z=Z): o=o.copy(); o[...,:3]*=o[...,3:]/255; q=cv2.resize(o,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); q[...,:3]/=np.maximum(q[...,3:]/255,.01); cv2.imwrite(f,q.clip(0,255).astype(np.uint8))
luu(than,'s_than.png'); luu(TP,'s_tp.png'); luu(TT_,'s_tt.png')
for f in('meu','he'):
    q=cv2.imread(f+'.png',-1).astype(np.float32); z=np.zeros(q.shape[:2],np.uint8); cv2.fillPoly(z,[np.int32([(40,0),(1000,0),(1000,560),(835,560),(805,690),(742,735),(722,880),(640,960),(520,1050),(345,1060),(262,1022),(215,960),(185,860),(150,600),(40,420)])],255,cv2.LINE_AA); q[...,3]*=cv2.GaussianBlur(z.astype('f4')/255,(0,0),1.); cv2.imwrite('s_'+f+'.png',q[:1100].astype(np.uint8))
