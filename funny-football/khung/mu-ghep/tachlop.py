import cv2,numpy as np
a=cv2.imread('/tmp/cd/u2.png'); H,W=a.shape[:2]; v=a.max(2); ink=(v<90).astype(np.uint8)
def poly(P): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.array(P)*2)],1); return m
PB=[(420,600),(560,470),(590,400),(660,350),(760,335),(860,360),(925,440),(1075,590),(1065,690),(960,800),(945,1100),(950,1370),(950,1500),(965,1760),(975,1845),(850,1850),(855,1760),(815,1550),(790,1390),(755,1380),(748,1560),(745,1790),(520,1830),(520,1720),(610,1660),(600,1500),(595,1370),(585,1330),(615,1060),(620,800),(480,720)]
PR=[(162,920),(172,880),(200,840),(310,840),(320,1010),(420,1060),(430,1170),(480,1250),(530,1300),(596,1290),(596,1400),(500,1420),(420,1340),(400,1440),(300,1450),(210,1370),(90,1370),(80,1050),(150,1012),(172,1000),(160,960)]
def lop(P,lo,k,them=[]):
    p=poly(P); d=cv2.dilate(ink,np.ones((k,k),np.uint8)); free=((d==0)|(p==0)).astype(np.uint8); n,lb=cv2.connectedComponents(free,connectivity=4)
    out=np.isin(lb,[lb[5,5]]+[lb[y*2,x*2] for x,y in lo]).astype(np.uint8); out=cv2.dilate(out,np.ones((k,k),np.uint8))&((ink==0)|(p==0)); f=1-out
    for t in them: f=f|poly(t)
    g=cv2.morphologyEx(f.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(13,13))); f=f.astype(np.uint8)&cv2.dilate(g,cv2.getStructuringElement(2,(11,11)))
    n,lb,st,_=cv2.connectedComponentsWithStats(f.astype(np.uint8)); f=(lb==1+np.argmax(st[1:,4])).astype(np.float32); return cv2.GaussianBlur(f,(0,0),1.1)
def luu(ten,P,lo,k,box,them=[]):
    f=lop(P,lo,k,them); f=np.clip((f-.35)/.5,0,1); x0,y0,x1,y1=[2*b for b in box]; q=np.dstack([a,(f*255).astype(np.uint8)])[y0:y1,x0:x1]; cv2.imwrite(ten,q); return q
b=luu('bruno.png',PB,[(600,600),(630,610),(880,600),(850,620)],7,(400,330,1080,1860)); r=luu('roefs.png',PR,[],5,(60,830,620,1460),[[(166,985),(164,915),(180,885),(200,868),(212,852),(240,846),(262,848),(281,880),(278,930),(206,985)],[(494,1300),(530,1290),(596,1294),(594,1310),(560,1345),(515,1372),(500,1365),(490,1330)]])
for n,q in(('B',b),('R',r)):
    A=q[...,3:]/255.; cv2.imwrite(f'm{n}.png',(q[...,:3]*A+np.array((255,0,255))*(1-A)).astype(np.uint8))
x,y=cv2.imread('mB.png'),cv2.imread('mR.png'); y=cv2.copyMakeBorder(y,0,x.shape[0]-y.shape[0],0,0,0); cv2.imwrite('z.png',np.hstack([x,y]))
