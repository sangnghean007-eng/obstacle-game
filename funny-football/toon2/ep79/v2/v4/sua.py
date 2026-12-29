"""sửa lớp móc bóng: băng đội trưởng, tay áo, đầu một khuôn mặt, Koulibaly tay rời, vụn giày"""
import cv2,numpy as np
def P(*p): return np.int32(p)
def mk(shape,poly,mo=1.):
    m=np.zeros(shape,'f4'); cv2.fillPoly(m,[P(*poly)],1.,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),mo) if mo else m
def bang(im):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); q=((h[...,0]>92)&(h[...,0]<120)&(h[...,1]>110)&(h[...,2]>105)).astype('u1'); q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((5,5))); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((25,25))) if q.any() else q
    n,l,s,_=cv2.connectedComponentsWithStats(q)
    if n<2: return im
    k=1+int(np.argmax(s[1:,4])); m=cv2.GaussianBlur((l==k).astype('f4'),(0,0),1.2)[...,None]; v=im.max(2,keepdims=True).astype('f4')/255; skin=((h[...,0]<30)|(h[...,2]<45))[...,None]
    new=np.array([92,46,22])*(.45+.75*v); return np.where(skin,im,im*(1-m)+np.clip(new,0,255)*m).astype('u1')
def giay(im,a):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); g=((h[...,0]>35)&(h[...,0]<75)&(h[...,1]>120)&(a>.5)).astype('u1'); g=cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((9,9))); near=cv2.dilate(g,np.ones((61,61)))
    al=(a>.5).astype('u1'); op=cv2.morphologyEx(al,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(11,11))); n,l,s,_=cv2.connectedComponentsWithStats(op); 
    big=np.isin(l,[i for i in range(1,n) if s[i,4]>2500]); keep=cv2.GaussianBlur(cv2.dilate(big.astype('u1'),np.ones((3,3))).astype('f4'),(0,0),.8); return np.where(near>0,np.minimum(a,keep),a)
def dau(L,n,co,go,k,deg,C6=(205,618)):
    """đặt đầu của dáng đá (K6) lên dáng n; co: tâm cổ áo; go: đa giác đầu cũ; tọa độ lớp"""
    im,a,o=L[n]; I6,a6,_=L['K6']; pad=90; im=cv2.copyMakeBorder(im,pad,0,pad,0,cv2.BORDER_REPLICATE).astype('f4'); a=cv2.copyMakeBorder(a,pad,0,pad,0,cv2.BORDER_CONSTANT); h,w=a.shape; go=[(x+pad,y+pad) for x,y in go]
    a=a*(1-mk((h,w),go,.8)); m6=a6*mk(a6.shape,[(0,280),(240,280),(345,500),(330,560),(300,572),(290,600),(200,690),(130,690),(112,664),(0,560)],.8)
    A=cv2.getRotationMatrix2D(C6,deg,k); A[:,2]+=np.array(co)+pad-np.array(C6); H=cv2.warpAffine(I6,A,(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype('f4'); ah=cv2.warpAffine(m6,A,(w,h)); A_=a+ah*(1-a); c=(im*a[...,None]+H*(ah*(1-a))[...,None])/np.maximum(A_,1e-4)[...,None]; im=np.where(A_[...,None]>.01,c,im); L[n]=(np.clip(im,0,255).astype('u1'),A_.astype('f4'),np.float32([o[0]-pad,o[1]-pad]))
def tay6(L):
    """dáng đá: phần da cũ thành đùi, quần kéo tới gần gối; tay phải mới vung xuống, đủ bàn tay"""
    im,a,o=L['K6']; f=im.astype('f4').copy(); a=a.copy(); h,w=a.shape
    a*=1-mk((h,w),[(690,915),(722,915),(735,955),(775,1002),(740,1015),(690,960)],.6)
    I5=L['K5'][0]; tx=cv2.resize(I5[655:850,760:890],(230,260),interpolation=cv2.INTER_CUBIC).astype('f4'); T=np.zeros_like(f); T[670:930,480:710]=tx
    q=[(560,676),(620,745),(668,778),(664,840),(645,915),(612,905),(560,868),(505,785),(484,762)]; m=mk((h,w),q,1.)[...,None]; f=f*(1-m)+T*m
    cv2.polylines(f,[P((668,778),(666,840),(646,915))],False,(16,20,30),4,cv2.LINE_AA); cv2.polylines(f,[P((658,776),(656,838),(637,908))],False,(84,40,18),5,cv2.LINE_AA)
    sh=mk((h,w),[(668,780),(690,795),(672,905),(646,915)],5)[...,None]; f*=1-.35*sh
    I2,a2,_=L['K2']; k=1.18; arm=a2*mk(a2.shape,[(470,60),(612,60),(612,335),(528,376),(503,370),(525,284),(508,250),(470,200)],.8)
    A=np.float32([[1,0,0],[0,-1,650],[0,0,1]]); R=np.vstack([cv2.getRotationMatrix2D((512,325),-24,k),[0,0,1]]); Tt=np.float32([[1,0,527-512],[0,1,718-325],[0,0,1]]); M=(Tt@R@A)[:2]
    pad=0; H=cv2.warpAffine(I2,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype('f4'); ah=cv2.warpAffine(arm,M,(w,h))
    ah=ah*mk((h,w),[(556,680),(900,600),(984,1480),(300,1480),(300,900),(490,764)],.8); s_=cv2.GaussianBlur(ah,(0,0),9)[...,None]*.4; s_=np.roll(s_,(8,10),(0,1)); f=f*(1-s_); f=f*(1-ah[...,None])+H*ah[...,None]; a=np.maximum(a,ah)
    cv2.line(f,(551,684),(490,760),(84,40,18),15,cv2.LINE_AA); L['K6']=(np.clip(f,0,255).astype('u1'),a.astype('f4'),o)
def sua(L):
    im,a,o=L['K6']; q=(a<.5).astype('u1'); n,l,s,_=cv2.connectedComponentsWithStats(q)
    for i in range(1,n):
        if s[i,4]<1500: m=(l==i).astype('u1'); m=cv2.dilate(m,np.ones((7,7))); im=cv2.inpaint(im,m,4,cv2.INPAINT_TELEA); a=np.where(m>0,1,a).astype('f4')
    L['K6']=(im,a,o)
    for n in ('K1','K2','K3','K4','K5','K6','K7'): im,a,o=L[n]; L[n]=(bang(im),giay(im,a),o)
    tay6(L)
    # tay áo phải lúc ngồi
    im,a,o=L['K7']; im=im.copy(); m=mk(a.shape,[(463,262),(500,258),(532,256),(552,300),(552,345),(545,352),(476,378),(470,330)],1.2); src=np.roll(im,(6,62),(0,1)); im=(im*(1-m[...,None])+src*m[...,None]).astype('u1'); cv2.line(im,(537,262),(549,340),(84,40,18),13,cv2.LINE_AA); a=a*(1-mk(a.shape,[(470,379),(546,353),(548,362),(470,388)],.8)); L['K7']=(im,a.astype('f4'),o)
    dau(L,'K2',(262,340),[(80,100),(350,100),(350,272),(318,300),(303,306),(224,362),(205,350),(80,330)],.80,4)
    dau(L,'K4',(250,775),[(60,540),(330,540),(330,715),(298,742),(214,800),(195,790),(60,760)],.79,2)
    dau(L,'K5',(384,742),[(170,500),(455,500),(455,650),(428,700),(420,706),(362,762),(340,755),(170,740)],.80,2)
    # Koulibaly: cẳng tay rời, khuỷu tròn, bỏ vụn ở giày
    im,a,o=L['KK']; im=im.copy(); a=a*(1-mk(a.shape,[(350,1445),(392,1450),(392,1500),(350,1500)],.8)); po=[(225,20),(358,20),(352,110),(338,140),(326,150),(310,190),(280,212),(245,225),(222,275),(196,300),(160,318),(150,350),(120,440),(20,440),(40,360)]; m=mk(a.shape,po,.8); ta=a*m; er=cv2.erode((a>.5).astype('u1'),np.ones((3,3)))
    base=a*(1-m); base=base*(1-mk(a.shape,[(225,300),(212,268),(240,220),(330,130),(338,150),(322,170),(306,215),(262,226),(232,255)],.8)); d=np.zeros(a.shape,'f4'); cv2.ellipse(d,(104,392),(46,40),0,0,360,1.,-1,cv2.LINE_AA)
    I2=im.astype('f4'); y,x=np.mgrid[0:a.shape[0],0:a.shape[1]]; sk=np.array([42,66,112])*(1.15-.55*np.clip((np.hypot(x-92,y-380))/52,0,1))[...,None]; ed=np.hypot((x-104)/46,(y-392)/40)>.93; sk[ed]=(16,18,26); u=((a<.6)&(d>0)); I2[u]=sk[u]; I2=I2.astype('u1'); L['KK']=(I2,np.maximum(base,d*(x<170)*np.maximum(a,(d>.02)*1.)).astype('f4'),o); L['KT']=(cv2.copyMakeBorder(I2,0,250,420,0,cv2.BORDER_REPLICATE),cv2.copyMakeBorder(ta.astype('f4'),0,250,420,0,cv2.BORDER_CONSTANT),np.float32([o[0]-420,o[1]]))
    for n in ('K2','K4','K5','K6','K7'):
        im,a,o=L[n]; L[n]=(cv2.copyMakeBorder(im,260,260,260,260,cv2.BORDER_REPLICATE),cv2.copyMakeBorder(a.astype('f4'),260,260,260,260,cv2.BORDER_CONSTANT),np.float32([o[0]-260,o[1]-260]))
