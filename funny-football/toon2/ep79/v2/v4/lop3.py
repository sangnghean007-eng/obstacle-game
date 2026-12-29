"""lớp cho cú móc bóng"""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
k=1.28; K=cv2.imread('KL.png'); a=cv2.imread('a_K.png',0).astype('f4')/255; H,W=a.shape; yy,xx=np.mgrid[0:H,0:W]
def po(L,s=k):
    m=np.zeros((H,W),'u1'); cv2.fillPoly(m,[np.int32([(x*s,y*s) for x,y in L])],1); return m>0
hv=cv2.cvtColor(K,cv2.COLOR_BGR2HSV); blue=(hv[...,0]>98)&(hv[...,0]<126)&(hv[...,1]>120)
# vùng Ronaldo: đa giác thô, phần đè lên Koulibaly tách theo màu
RZ=po([(200,380),(400,380),(470,560),(560,560),(620,420),(640,300),(680,170),(700,150),(745,150),(790,250),(790,300),(730,480),(722,640),(700,690),(690,745),(815,800),(905,935),(985,1010),(980,1075),(840,1070),(760,910),(700,890),(620,960),(420,960),(420,1330),(270,1330),(240,950),(215,800),(190,500)])
XZ=po([(690,745),(700,690),(830,780),(905,930),(985,1005),(980,1075),(840,1066),(762,905),(696,890)])
g=((hv[...,0]>5)&(hv[...,0]<75)&(hv[...,1]>70)&(hv[...,2]>60))|((hv[...,1]<60)&(hv[...,2]>130)); g=g&XZ&~po([(690,690),(800,770),(812,800),(760,780),(700,745)])
q=cv2.morphologyEx(g.astype('u1'),cv2.MORPH_CLOSE,np.ones((9,9))); n,l,s,_=cv2.connectedComponentsWithStats(q); q=(l==1+np.argmax(s[1:,4])).astype('u1'); q=cv2.dilate(q,np.ones((3,3)))
qf=cv2.GaussianBlur(q.astype('f4'),(0,0),1)
elbow=po([(690,690),(770,690),(800,730),(815,775),(812,798),(760,768),(708,742),(690,735)])   # khuỷu tay Koulibaly
R=np.where(XZ,qf,a)*RZ; R[elbow]=0
ball=np.hypot(xx-879,yy-175)<95; gb=((hv[...,0]>22)&(hv[...,0]<75)&(hv[...,1]>70)); bb=cv2.morphologyEx((gb&ball).astype('u1'),cv2.MORPH_CLOSE,np.ones((7,7))); R[ball&(bb==0)]=0; n,l,s_,_=cv2.connectedComponentsWithStats((cv2.morphologyEx((R>.4).astype('u1'),cv2.MORPH_OPEN,np.ones((5,5))))); R=R*(cv2.dilate((l==1+np.argmax(s_[1:,4])).astype('u1'),np.ones((9,9))))
Kk=a*po([(690,440),(1125,400),(1125,740),(1090,850),(1022,935),(1012,990),(1012,1055),(966,1232),(915,1242),(935,1290),(968,1300),(1015,1488),(1078,1525),(1078,1600),(1062,1660),(700,1660),(690,1500),(640,1200),(680,1000),(760,900),(690,760)]); Kk[(R>.5)&~XZ]=0
hole=cv2.dilate(((q>0)&XZ).astype('u1'),np.ones((13,13))); K2=K.copy(); 
# lấp chỗ chân Ronaldo che: áo và quần xanh
sx=int(12*k); su=int(150*k); fi=K.copy(); fi[su:,:W-sx]=K[:H-su,sx:]; cut=int(1012*k); sy=int(92*k); fi[cut:H-sy]=K[cut+sy:]; fi=(fi*np.clip(.62+.38*(xx-(800*k))/(150*k),.55,1)[...,None]).astype('u1'); w=cv2.GaussianBlur(hole.astype('f4'),(0,0),3)[...,None]; K2=(K*(1-w)+fi*w).astype('u1')
body=po([(808,770),(1010,800),(1012,1040),(1008,1100),(840,1100),(748,1080),(757,1040),(776,995),(800,930),(818,860),(816,800)]); Kk[po([(690,755),(808,770),(816,800),(818,860),(800,930),(776,995),(757,1040),(690,1060)])&~elbow]=0; Kk=np.where(body&(hole>0),1.,Kk); Kk[(xx>1035*k)&(yy>850*k)&(yy<1240*k)&~blue&(hv[...,2]>70)]=0; Kk[(xx<752*k)&(yy>757*k)&(yy<990*k)]=0; Kk=cv2.GaussianBlur(Kk.astype('f4'),(0,0),.8); ye=(hv[...,0]>12)&(hv[...,0]<48)&(hv[...,1]>80)&(hv[...,2]>70)&(((yy>1120*k)&(yy<1270*k)&(xx>900*k))|((yy>735*k)&(yy<770*k)&(xx<770*k))); Kk[cv2.dilate(ye.astype('u1'),np.ones((5,5)))>0]=0; Kk[(xx<752*k)&(yy>748*k)&(yy<990*k)]=0; h2=cv2.cvtColor(K2,cv2.COLOR_BGR2HSV); sp=((h2[...,0]>18)&(h2[...,0]<88)&(h2[...,1]>50)&(yy>780*k)&(yy<1230*k)&(xx>745*k)).astype('u1'); K2=cv2.inpaint(K2,cv2.dilate(sp,np.ones((3,3))),3,cv2.INPAINT_TELEA); n,l,st_,_=cv2.connectedComponentsWithStats((Kk>.4).astype('u1')); Kk*=(l==1+np.argmax(st_[1:,4])); cv2.polylines(K2,[np.int32([(x*k,y*k) for x,y in ((812,772),(818,800),(820,860),(802,930),(778,995),(760,1038))])],False,(30,14,8),6,cv2.LINE_AA)
cv2.line(K2,(int(772*k),int(1012*k)),(int(1004*k),int(1042*k)),(48,22,8),4,cv2.LINE_AA)
# băng đội trưởng: bỏ chữ lộn ngược
K3=K.copy(); mb=po([(249,884),(282,884),(284,934),(253,938)]); K3[mb]=(118,52,14); K3=np.where(mb[...,None],cv2.GaussianBlur(K3,(0,0),1.5),K3)
def luu(n,im,al):
    y,x=np.nonzero(al>.02); b=(max(0,x.min()-3),max(0,y.min()-3),min(x.max()+4,W),y.max()+4); np.savez_compressed(f'L_{n}.npz',im=im[b[1]:b[3],b[0]:b[2]],a=(np.clip(al[b[1]:b[3],b[0]:b[2]],0,1)*255).astype('u1'),o=b[:2]); print(n,b)
luu('K6',K3,R); luu('KK',K2,Kk)
# ---- sáu dáng
f=1.5345
ft=ImageFont.truetype('/tmp/kho/ma/anton.ttf',60) if __import__('os').path.exists('/tmp/kho/ma/anton.ttf') else ImageFont.truetype('/tmp/kho/ma/bangers.ttf',60)
def ten(I,cx,cy,w,deg,sh=0):
    t=Image.new('L',(400,100),0); d=ImageDraw.Draw(t); L=d.textlength('RONALDO',font=ft); d.text((200-L/2,10),'RONALDO',font=ft,fill=255); s=w/L; A=cv2.getRotationMatrix2D((0,0),-deg,s); c=A[:,:2]@np.array([200,50.]); A[:,2]=np.array([cx,cy])-c; m=cv2.warpAffine(np.asarray(t),A,(I.shape[1],I.shape[0]),flags=cv2.INTER_AREA).astype('f4')[...,None]/255; return I*(1-m)+np.array([84,40,18])*m
S1=cv2.imread('S1.png').astype('f4'); S2=cv2.imread('S2.png').astype('f4')
def vang(I,box):  # băng thừa -> tay áo vàng
    x0,y0,x1,y1=[int(v*f) for v in box]; c=I[y0:y1,x0:x1]; h=cv2.cvtColor(c.astype('u1'),cv2.COLOR_BGR2HSV); q=((h[...,0]>95)&(h[...,0]<128)&(h[...,1]>60)&(h[...,2]>35)).astype('u1'); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((19,19))); q2=cv2.GaussianBlur(q.astype('f4'),(0,0),1.2)[...,None]; v=np.clip(cv2.GaussianBlur(c.max(2),(0,0),3)/175,.80,1.08)[...,None]; c[:]=c*(1-q2)+np.array([20,186,240])*v*q2; return q,(x0,y0)
off=2000/2  # tờ 2 bắt đầu ở y hiển thị 1000
def Y(y): return y-1000
vang(S1,(822,150,884,234)); vang(S2,(912,Y(1600),972,Y(1692))); vang(S2,(1538,Y(1504),1600,Y(1600)))
for (I,p,q) in ((S1,(852,220),(872,166)),(S2,(958,Y(1672),),(960,Y(1618))),(S2,(1556,Y(1588)),(1594,Y(1578)))):
    cv2.line(I,tuple(int(v*f) for v in p),tuple(int(v*f) for v in q),(84,40,18),9,cv2.LINE_AA)
# băng cho dáng chạy, tay trái
P=np.int32([(v[0]*f,v[1]*f) for v in ((139,306),(178,352),(197,322),(163,284))]); m=np.zeros(S1.shape[:2],'f4'); cv2.fillPoly(m,[P],1.); m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]; key=(abs(S1-np.array([90,8,191])).sum(2)>90)[...,None]; m=m*key; v=np.clip(S1.max(2,keepdims=True)/225,.35,1.05); S1=S1*(1-m)+np.array([190,92,20])*v*m
S1=ten(S1,290*f,263*f,88*f,3); S1=ten(S1,704*f,244*f,84*f,-21); S1=ten(S1,1252*f,368*f,92*f,-31); S2=ten(S2,203*f,Y(1515)*f,88*f,-31); S2=ten(S2,797*f,Y(1702)*f,90*f,-31); S2=ten(S2,1378*f,Y(1562)*f,100*f,6)
def dang(I,box,neck,r,sc,n,mirror=False):
    """cắt một dáng, phóng đầu quanh cổ, tách nền hồng"""
    x0,y0,x1,y1=[int(v*f) for v in box]; p=60; c=cv2.copyMakeBorder(np.clip(I[max(0,y0):y1,x0:x1],0,255).astype('u1'),p,p,p,p,cv2.BORDER_CONSTANT,value=(90,8,191)); h,w=c.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype('f4')
    nx,ny=neck[0]*f-x0+p,neck[1]*f-max(0,y0)+p; hx,hy=r[0]*f-x0+p,r[1]*f-max(0,y0)+p; R0=r[2]*f
    d=np.hypot(xx-hx,yy-hy); w0=np.clip(1-(d-R0)/(R0*.75),0,1); w0=w0*w0*(3-2*w0); ax=np.array([hx-nx,hy-ny]); L=np.hypot(*ax); t=((xx-nx)*ax[0]+(yy-ny)*ax[1])/L; w0*=np.clip((t+2)/28,0,1); fac=1-(1-1/sc)*w0
    c=cv2.remap(c,nx+(xx-nx)*fac,ny+(yy-ny)*fac,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    v=np.minimum(c[...,2].astype('f4'),2.1*c[...,0])-c[...,1]; al=1-np.clip((v-72)/80,0,1); hh=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); b=cv2.connectedComponentsWithStats((v>150).astype('u1')); bg=np.zeros(v.shape,'u1')
    for i in range(1,b[0]):
        if b[2][i,4]>110 and v[b[1]==i].mean()>163: bg[b[1]==i]=1
    al=np.where(cv2.dilate(bg,np.ones((11,11)))==0,1,al).astype('f4')
    al[(hh[...,0]>163)&(hh[...,0]<176)&(hh[...,1]>165)&(hh[...,2]>70)]=0
    al[(np.abs(c.astype('f4')-np.array([91,9,191])).sum(2)<70)]=0
    al[(hh[...,0]>160)&(hh[...,1]>200)&(hh[...,2]>90)&(cv2.dilate(bg,np.ones((11,11)))>0)]=0
    n0,l,s,_=cv2.connectedComponentsWithStats((al>.4).astype('u1')); al=al*(l==1+np.argmax(s[1:,4])); al=cv2.erode(al.astype('f4'),np.ones((2,2)))
    sp=np.clip(v-20,0,None)*(al<.98)*(cv2.erode((al>.9).astype('u1'),np.ones((5,5)))==0); c=c.astype('f4'); c[...,2]-=sp*.8; c[...,0]-=sp*.35
    np.savez_compressed(f'L_{n}.npz',im=np.clip(c,0,255).astype('u1'),a=(np.clip(al,0,1)*255).astype('u1'),o=(x0-p,max(0,y0)-p)); print(n,(x0-p,max(0,y0)-p),c.shape)
dang(S1,(0,100,590,962),(318,222),(300,165,62),1.25,'K1'); dang(S1,(575,20,1082,962),(705,195),(680,140,62),1.25,'K2'); dang(S1,(1095,190,1770,805),(1190,320),(1172,255,66),1.25,'K3')
dang(S2,(45,Y(1015),620,Y(1900)),(160,Y(1490)),(135,Y(1425),66),1.25,'K4'); dang(S2,(560,Y(1220),1245,Y(1875)),(755,Y(1660)),(725,Y(1608),68),1.25,'K5'); dang(S2,(1285,Y(1390),1773,Y(1870)),(1425,Y(1520)),(1440,Y(1455),70),1.2,'K7')
if __name__=='__main__':
    T=[]
    for n in ('K1','K2','K3','K6','KK','K4','K5','K7'):
        z=np.load(f'L_{n}.npz'); a=z['a'][...,None]/255.; F=z['im']*a+np.array([90,120,60])*(1-a); s=min(760/F.shape[0],520/F.shape[1]); F=cv2.resize(F.astype('u1'),None,fx=s,fy=s,interpolation=cv2.INTER_AREA); c=np.zeros((760,520,3),'u1'); c[:F.shape[0],:F.shape[1]]=F; T.append(c)
    cv2.imwrite('z.jpg',np.vstack([np.hstack(T[:4]),np.hstack(T[4:])]))
