import cv2,numpy as np
I=cv2.imread('khung-sach.png')
def gc(name,fgpoly,box,bgpolys=(),it=6):
    x0,y0,x1,y1=box; s=I[y0:y1,x0:x1]; m=np.full(s.shape[:2],cv2.GC_PR_BGD,'u1')
    P=np.int32(fgpoly)-[x0,y0]; big=np.zeros_like(m); cv2.fillPoly(big,[P],1)
    k=cv2.getStructuringElement(2,(41,41)); m[cv2.dilate(big,k)==0]=cv2.GC_BGD; m[(cv2.dilate(big,k)>0)]=cv2.GC_PR_BGD; m[big>0]=cv2.GC_PR_FGD; m[cv2.erode(big,k)>0]=cv2.GC_FGD
    for q in bgpolys: cv2.fillPoly(m,[np.int32(q)-[x0,y0]],cv2.GC_BGD)
    a=np.zeros((1,65));b=np.zeros((1,65)); cv2.grabCut(s,m,None,a,b,it,cv2.GC_INIT_WITH_MASK)
    r=np.zeros(I.shape[:2],'u1'); r[y0:y1,x0:x1]=np.where((m==1)|(m==3),255,0); return r
FG=[(395,1920),(395,1800),(425,1690),(425,1500),(395,1370),(400,1310),(375,1280),(372,1235),(415,1165),(470,1130),(450,1040),(360,1040),(350,1010),(372,975),(385,890),(420,830),(480,800),(560,740),(640,720),(690,760),(680,700),(665,690),(690,620),(690,600),(730,520),(730,480),(790,435),(900,440),(1000,470),(1050,560),(1050,680),(1060,790),(1080,830),(1080,1920)]
m=gc('fg',FG,(300,400,1080,1920))
n,l,st,_=cv2.connectedComponentsWithStats(m); m=np.where(l==1+st[1:,4].argmax(),255,0).astype('u1')
inv=255-m; n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,4]<6000: m[l==i]=255
cv2.imwrite('m_fg.png',m)
o=I.copy(); o[m==0]=(o[m==0]*.25+np.array([200,0,200])*.75).astype('u1'); a=cv2.resize(o[400:1920,300:1080],None,fx=.9,fy=.9)
b=cv2.resize(I[430:1300,360:1080],None,fx=1368/870,fy=1368/870)
cv2.imwrite('/tmp/a.jpg',np.hstack([a,b]))
