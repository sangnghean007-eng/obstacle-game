from inchung import *
s=Tam('m9moi.jpg'); d=s.dat; N=lambda t,m=W:chuanh(t,90,m); XB=(30,70,150); V='vang'; X='xanh'; L='luc'
def dc(P):
    m=np.zeros(s.h.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(np.float32(P)*s.K)],1); return m
def sangda(P,mau=(128,168,218),ref=128):
    m=((s.h[...,0]<19)|(s.h[...,0]>174))&(s.h[...,1]>55)&(s.h[...,2]>62)&(dc(P)>0); m=cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3))).astype(np.float32),(0,0),.7)[...,None]; g=np.clip(s.G.max(2,keepdims=True)/ref,.45,1.1); s.o=s.o*(1-m)+np.float32(mau)*g*m
def co_(P):      # thay vet ve chuyen dong bang co ben canh
    m=dc(P); q=cv2.inpaint(s.o.clip(0,255).astype(np.uint8)[s.vung(590,262,672,340)],(cv2.dilate(m,np.ones((3,3)))[s.vung(590,262,672,340)]),5,cv2.INPAINT_TELEA); s.o[s.vung(590,262,672,340)]=q
# A: ao trang nga, dai xanh do
d(N('7',(240,240,240)),163,489,27,0); D_=NK.astype(np.float32).copy(); D_[...,:3]=(70,40,34); d(D_,178,420,26,-4); d(N('7',(70,40,34)),292,768,13,0)
# huy hieu bo dao nha: chu thap do tham, khien trang nam cham
t=np.zeros((240,220,4),np.float32); R_=(48,28,140,255); P=[(84,14),(136,14),(128,60),(150,78),(206,70),(206,128),(152,122),(136,146),(144,226),(76,226),(84,146),(68,122),(14,128),(14,70),(70,78),(92,60)]
cv2.fillPoly(t,[np.int32(P)],R_,cv2.LINE_AA); cv2.fillPoly(t,[np.int32([(70,72),(150,72),(150,120),(110,164),(70,120)])],(240,240,240,255),cv2.LINE_AA); cv2.polylines(t,[np.int32([(70,72),(150,72),(150,120),(110,164),(70,120)])],True,(36,80,30,255),6,cv2.LINE_AA)
for x,y in ((92,92),(128,92),(110,108),(96,124),(124,124)): cv2.circle(t,(x,y),8,(130,50,30,255),-1,cv2.LINE_AA)
d(t,262,422,21,3)
# B: Mitrovic da sang, rau quai non
sangda([(640,310),(775,310),(775,470),(640,470)])
co_([(603,284),(660,284),(660,318),(640,322),(603,322)]); d(BG,623,302,31)
d(N('SAVVY'),694,356,26,-14,X); d(N('9'),716,418,6,-8,X); d(KF,608,425,24,6,V); d(HH,631,411,7,6,V); d(N('26',XB),518,405,10,0,L); d(N('15',XB),567,512,17,4,V)
# toc den Mitrovic
m=(dc([(657,331),(656,318),(668,312),(682,317),(685,331),(677,333),(672,327),(662,325)])>0)&(s.G.max(2)>40)&((s.h[...,0]<22)|(s.h[...,0]>170)); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]*.88; s.o=s.o*(1-m)+np.float32([26,30,38])*m
# C
d(BG,981,642,31); d(N('77'),1048,561,22,6,X); d(N('MALCOM'),1046,541,27,8,X); d(KF,1118,485,20,8,V); d(HH,1128,472,6,8,V); d(N('26',XB),905,453,11,0,L)
# D
d(BG,1342,506,31); d(KF,1477,403,25,0,V); d(HH,1489,391,6,0,V); d(KF,1410,510,25,4,V); d(HH,1423,497,6,4,V); d(KF,1453,538,25,4,V); d(HH,1467,525,6,4,V); d(N('SAVVY'),1500,552,24,6,X); d(H,1511,539,6,6,X); d(N('SAVVY'),1533,464,24,4,X); d(H,1545,451,6,4,X); d(N('SAVVY'),1330,366,22,0,'den'); d(N('2',XB),1254,672,16,4,V); d(N('AL-GHANNAM',XB),1256,655,32,4,V)
if __name__=='__main__':
    s.xuat([(33,395,190),(419,788,150),(812,1182,150),(1206,1567,190)],['M9-A','M9-B','M9-C','M9-D'])
