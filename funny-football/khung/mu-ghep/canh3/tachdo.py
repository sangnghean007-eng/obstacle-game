"""x_do (Maguire đứng) → thân sạch + hai cánh tay cả tay áo thành lớp riêng, dùng khi tay vung rộng"""
import cv2,numpy as np
def P(p,h,w,mo=.8):
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32(np.array(p)*16)],255,cv2.LINE_AA,4); return cv2.GaussianBlur(m,(0,0),mo).astype(np.float32)[...,None]/255
TX=[(-60,430),(178,488),(205,520),(222,590),(222,690),(214,760),(213,840),(213,880),(207,930),(210,1010),(175,1130),(178,1370),(-60,1380)]
TG=[(1000,430),(762,488),(715,520),(668,600),(660,690),(684,780),(696,828),(722,905),(728,1000),(742,1140),(700,1212),(684,1260),(686,1320),(700,1400),(1000,1400)]
BX=[(185,486),(163,530),(160,600),(178,690),(205,775),(214,860),(231,945),(233,1010),(228,1050),(216,1138),(224,1150),(207,1300),(195,1400)]
BG=[(752,486),(735,530),(722,600),(712,690),(704,780),(693,840),(645,925),(640,1000),(643,1060),(655,1130),(652,1140),(680,1290),(698,1400)]
def _lop(T,than,A_,B_):
    h,w=T.h,T.w; im=T.im
    R=[]
    for anh,giu in ((than,(0,1,8,9,10,11,12,13)),(A_,(5,6,7)),(B_,(2,3,4))):
        q=T.__class__.__new__(T.__class__); q.__dict__=dict(T.__dict__); q.im=anh.astype(np.float32); W=T.W.copy(); W[...,[i for i in range(14) if i not in giu]]=0; s=W.sum(-1,keepdims=True); W=np.where(s>1e-7,W/np.maximum(s,1e-7),np.eye(14,dtype=np.float32)[giu[0]]); q.W=W.astype(np.float32)
        al=cv2.dilate((q.im[...,3]>2).astype(np.uint8),np.ones((13,13),np.uint8)); on=al[np.clip(T.P[...,1],0,h-1).astype(int),np.clip(T.P[...,0],0,w-1).astype(int)].ravel()>0; TT=T.T[on[T.T].any(1)]
        g=((11,12,13),(8,9,10),(0,1)) if giu[0]==0 else (giu,); wt=q.W.reshape(-1,14)[TT].sum(1); L=np.argmax(np.stack([wt[:,list(x)].sum(1) for x in g],1),1); q.L=[TT[L==i] for i in range(len(g))]; q.T=TT; R.append(q)
    T.phu=[R[1],R[0],R[2]] if A_ is not None and T.K['sX'][0]<300 else [R[1],R[2],R[0]]; return T
KR=dict(sX=(322,612),sG=(792,630))
RTX=[(-80,-80),(440,-80),(440,300),(330,500),(352,540),(378,590),(372,660),(345,712),(300,712),(200,700),(-80,700)]
RTG=[(1300,-80),(780,-80),(780,400),(765,535),(742,570),(735,640),(742,700),(775,752),(850,752),(1000,760),(1300,760)]
RBX=[(352,528),(338,552),(332,600),(328,690),(334,760),(334,950)]; RBG=[(760,548),(772,566),(782,620),(784,700),(780,756),(752,830)]
def tachr(T):
    return tach(T,RTX,RTG,RBX,RBG,(520,860),(330,790),(64,46,34),(58,40,28),[(440,522),(440,-80),(735,-80)],(334,950),(752,830))
def tach(T,TX=TX,TG=TG,BX=BX,BG=BG,yv=None,xv=None,c1=None,c2=None,dau=None,d1=None,d2=None):
    if yv: return _tachr(T,TX,TG,BX,BG,dau)
    return _tach(T)
def _tachr(T,TX,TG,BX,BG,dau):
    h,w=T.h,T.w; im=T.im; le=np.array((T.le,T.le)); S_=lambda L:[tuple(np.array(p)+le) for p in L]
    trong=P(S_(BX[::-1]+[(440,522),(440,-80),(735,-80)]+BG+[(752,830),(1400,830),(1400,3000),(-80,3000),(-80,950)]),h,w); than=im*trong; net=np.zeros((h,w),np.uint8)
    for L in (BX,BG): cv2.polylines(net,[np.int32(np.array(S_(L))*16)],False,255,9,cv2.LINE_AA,4)
    k=cv2.GaussianBlur(net,(0,0),.7).astype(np.float32)[...,None]/255; than=than*(1-k)+np.array((14,10,10,255),np.float32)*k
    return _lop(T,than,im*P(S_(TX),h,w),im*P(S_(TG),h,w))
def _tach(T):
    le=T.le; im=T.im; h,w=T.h,T.w; o=np.array((le,le),float); a=[]
    tren=[(185,486),(470,300),(752,486)]
    bien=np.array(BX[::-1]+BG[1:],float)+o
    trong=P(list(bien)+[(w,1400+le),(w,h),(0,h),(0,1400+le)]+[],h,w)      # phần dưới giữ nguyên
    trong=P(BX[::-1]+[(185,-60),(752,-60)]+BG+[(1000,1400),(1000,h),(-60,h),(-60,1400)],h,w) if le==0 else trong
    than=im.copy(); hsv=cv2.cvtColor(im[...,:3].clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV)
    Y,X=np.mgrid[0:h,0:w]; vung=(Y>486)&(Y<1140)&((X<240)|(X>640))&(trong[...,0]>.02)
    do=(hsv[...,1]>150)&((hsv[...,0]<8)|(hsv[...,0]>170))&(hsv[...,2]>120)&(im[...,3]>250)
    xau=vung&~do; than[xau&(X<400)]=(40,36,205,255); than[xau&(X>400)]=(36,30,165,255)
    than*=trong
    net=np.zeros((h,w),np.uint8)
    for L in (BX,BG): cv2.polylines(net,[np.int32(np.array(L)*16)],False,255,11,cv2.LINE_AA,4)
    k=cv2.GaussianBlur(net,(0,0),.7).astype(np.float32)[...,None]/255; than=than*(1-k)+np.array((12,8,10,255),np.float32)*k
    return _lop(T,than,im*P(TX,h,w),im*P(TG,h,w))
