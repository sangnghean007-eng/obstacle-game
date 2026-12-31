"""vá lớp thân s_than.png và tay s_tt.png của Maguire nằm sấp (chạy sau lop_sap.py)"""
import cv2,numpy as np
D=(14,10,12,255); DO=(43,41,210,255); SAM=(38,34,166,255); TR=(250,250,250,255)
def mang(o,L,c): cv2.fillPoly(o,[np.int32(np.array(L)*16)],c,cv2.LINE_AA,4)
def net(o,L,w,c=D): cv2.polylines(o,[np.int32(np.array(L)*16)],False,c,w,cv2.LINE_AA,4)
def cong(L,n=24):                                                               # đường cong mềm qua các điểm
    from scipy.interpolate import splprep,splev
    t,_=splprep(np.array(L,float).T,s=0,k=min(3,len(L)-1)); return np.stack(splev(np.linspace(0,1,n),t),1)
a=cv2.imread('s_than.png',-1); H,W=a.shape[:2]
# bụng bên trái: bỏ vạch đen ngang, nối mép bụng
j=np.zeros((H,W),np.uint8); cv2.fillPoly(j,[np.int32([(290,794),(362,776),(425,812),(480,838),(597,846),(597,880),(300,900)])],255); a[j>0]=0
mang(a,[(496,790),(545,846),(590,880),(634,905),(660,870),(598,866),(598,840),(560,832)],SAM)
net(a,cong([(488,782),(520,824),(560,858),(600,886),(640,910)]),10)
# ống tay áo trái
mang(a,[(318,770),(322,794),(362,824),(420,842),(480,844),(503,800),(490,770),(400,760),(340,750)],DO); mang(a,[(415,842),(480,844),(503,800),(490,770),(440,760)],SAM)
net(a,cong([(326,784),(364,810),(420,828),(484,830)]),12,TR); net(a,cong([(315,772),(320,795),(362,825),(420,843),(484,845),(504,800)],40),11)
# mép áo phải bụng
q=np.zeros((H,W),np.uint8); cv2.fillPoly(q,[np.int32([(905,985),(960,925),(962,985)])],255); a[q>0]=SAM; q[:]=0; cv2.fillPoly(q,[np.int32([(870,1001),(908,1001),(908,1030),(860,1030)])],255); a[q>0]=0; net(a,cong([(846,984),(900,992),(980,997),(1160,1001)]),11)
# viền trắng ống tay phải
net(a,cong([(958,806),(1040,755),(1118,730)]),13,TR)
# cổ áo
mang(a,[(744,425),(800,434),(790,520),(768,600),(744,672),(704,634),(662,650),(628,692),(622,684),(690,596),(738,520)],DO); mang(a,[(744,425),(770,428),(752,520),(700,600),(640,668),(622,684),(690,596),(738,520)],SAM)
net(a,cong([(790,470),(781,530),(762,600),(742,655)]),13,TR); net(a,cong([(779,470),(770,528),(752,596),(733,645)]),3); net(a,cong([(799,432),(791,520),(769,602),(744,673)]),9); net(a,[(744,673),(704,635)],8); net(a,cong([(704,635),(662,651),(626,694)]),7); net(a,cong([(742,440),(736,522),(690,598),(624,686)]),6)
mang(a,[(452,497),(482,494),(494,560),(516,618),(560,645),(618,690),(560,656),(540,655),(508,684),(480,600)],DO)
net(a,cong([(458,515),(480,585),(500,645),(511,672)]),12,TR); net(a,cong([(448,498),(474,590),(497,655),(506,686)]),8); net(a,[(506,686),(541,653)],8); net(a,cong([(541,653),(575,662),(624,692)]),7); net(a,cong([(482,494),(495,562),(518,618),(562,645),(622,688)]),5)
# in lại chữ Snapdragon trọn vẹn
from PIL import Image,ImageDraw,ImageFont; import sys; FO='/usr/share/fonts/opentype/inter/'
g=a[838:898,585:816]; hs=cv2.cvtColor(g[...,:3],cv2.COLOR_BGR2HSV); k=cv2.dilate(((hs[...,1]<170)&(hs[...,2]>60)).astype(np.uint8),np.ones((5,5),np.uint8)); g[...,:3]=cv2.inpaint(g[...,:3].copy(),k,4,cv2.INPAINT_TELEA)
f=ImageFont.truetype(FO+'Inter-SemiBold.otf',160); L=ImageDraw.Draw(Image.new('L',(9,9))).textbbox((0,0),'Snapdragon',font=f); z=Image.new('L',(L[2]+20,L[3]+20)); ImageDraw.Draw(z).text((10,10),'Snapdragon',font=f,fill=255); z=np.array(z)
s=213/(L[2]-L[0]); r=np.deg2rad(4.3); M=np.float32([[s*np.cos(r),-s*np.sin(r),0],[s*np.sin(r),s*np.cos(r),0]]); M[:,2]=np.array((699,873))-M[:,:2]@np.float32((L[2]/2+10,(L[1]+L[3])/2+14)); w=cv2.warpAffine(cv2.GaussianBlur(z,(0,0),.36/s),M,(W,H))[...,None]/255.*.98
a[...,:3]=(a[...,:3]*(1-w)+248*w).astype(np.uint8)
cv2.imwrite('s_than.png',a)
b=cv2.imread('s_tt.png',-1); net(b,cong([(341,814),(318,846),(294,880),(277,912)]),9); b=cv2.GaussianBlur(b,(0,0),.5); cv2.imwrite('s_tt.png',b)
