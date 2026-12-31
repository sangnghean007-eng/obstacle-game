from in3 import *
def co_do(o,P):
    h=hsv(o); m=((h[...,1]<60)&(h[...,2]>140)&(mat(P)>.5)).astype(np.uint8); m=cv2.erode(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))),np.ones((5,5))); to(o,mem(m,.8),(206,40,42))
o,al=doc_('nguoi-phu_1'); co_do(o,[(180,150),(300,140),(300,235),(180,235)]); M=mk(o,al)
for a,x,y,w,q in ((adi(TR),205,240,28,0),(huy(),292,242,36,0),(snap(),249,262,40,0),(chu('Snapdragon',TR,SEMI),249,305,126,0)): dan(o,a,x,y,w,q,M['R'])
dan(o,huy(),180,612,28,8,M['T']); [ve(o,Q,TR,3,ma=al) for Q in ([(112,754),(188,754)],[(364,776),(424,752)])]; dan(o,chu('18',DEN,FN),338,596,34,-10,M['T']); ghi_('p1',o,al)
o,al=doc_('nguoi-phu_2'); co_do(o,[(110,145),(230,140),(235,240),(110,240)]); M=mk(o,al)
for a,x,y,w,q in ((adi(TR),118,245,26,0),(huy(),215,245,34,0),(snap(),166,265,38,0),(chu('Snapdragon',TR,SEMI),166,305,124,0)): dan(o,a,x,y,w,q,M['R'])
dan(o,huy(),110,625,28,0,M['T']); [ve(o,Q,TR,3,ma=al) for Q in ([(60,793),(124,797)],[(202,787),(262,787)])]; dan(o,chu('37',DEN,FN),245,622,34,0,M['T']); ghi_('p2',o,al)
a=cv2.imread('nguoi-phu_3.png',-1)[:,::-1]; o,al=kich(a); W=al.shape[1]; sun(o,al,[('hum',W-235,225,26,0),('huy',W-160,225,34,0),('huy',W-290,600,26,0)]); dan(o,chu('13',TR,FN),W-165,605,34,8,mk(o,al)['N']); ghi_('p3',o,al)
