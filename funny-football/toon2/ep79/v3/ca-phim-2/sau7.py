# lop cho goc sau khung thanh ban 2: nen (san+khung, khong nguoi), Bounou sua toc/gang/lung, cot
import sys; sys.path.insert(0,'/tmp/v4')
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from sam import Sam
W,H=1080,1920; k=1.875
g=cv2.imread('goc/K6-7.png')
bm,_=Sam(g,(0,1020,660,1900)).cat([(265,1140),(200,1420),(330,1500),(420,1540),(140,1650),(300,1690)],[(600,1200),(60,1250),(420,1250),(500,1800)])
bm=cv2.morphologyEx(bm,cv2.MORPH_CLOSE,np.ones((7,7))); bm[:1095]=0
# nguoi nam (y 1000..1062, x 430..640)
src=g[1002:1062,130:390].copy(); al=cv2.GaussianBlur(np.pad(np.ones((40,220),np.float32),((10,10),(20,20))),(0,0),5)[...,None]; g[1002:1062,408:668]=(g[1002:1062,408:668]*(1-al)+src*al).astype(np.uint8)
# --- xoa nguoi xa: chep co/bang tu cot sach ben trai (x 385..600) theo hang nghieng
y0,y1=890,1062; src=g[y0:y1,395:600].copy(); w=src.shape[1]; tile=np.hstack([src,src[:,::-1]]*4)
x0=600; band=tile[:,w:w+(828-x0)]; al=np.ones((y1-y0,828-x0,1),np.float32); al[:,:24]*=np.linspace(0,1,24)[None,:,None]; al[-14:]*=np.linspace(1,0,14)[:,None,None]; al[:8]*=np.linspace(0,1,8)[:,None,None]
g[y0:y1,x0:828]=(g[y0:y1,x0:828]*(1-al)+band*al).astype(np.uint8)
band=tile[:,2*w:2*w+(W-912)]; r=g[y0:y1,912:]; al=np.ones((y1-y0,W-912,1),np.float32); al[-14:]*=np.linspace(1,0,14)[:,None,None]; al[:8]*=np.linspace(0,1,8)[:,None,None]; g[y0:y1,912:]=(r*(1-al)+band*al).astype(np.uint8)
for xa,xb in ((395,828),(912,W)): # lop co sach tu ngay duoi
    al=np.zeros((66,xb-xa),np.float32); al[8:-8]=1; al=cv2.GaussianBlur(al,(1,0+15),0)[...,None]; al[:,:16]*=np.linspace(0,1,16)[None,:,None] if xa==395 else 1; g[998:1064,xa:xb]=(g[998:1064,xa:xb]*(1-al)+g[1068:1134,xa:xb]*al).astype(np.uint8)
for cx in (650,792,1022): # dau nguoi xa nho tren mep bang
    r=(slice(836,904),slice(cx-60,min(W,cx+60))); _a=np.zeros((68,120),np.float32); _a[14:-3,26:-26]=1; _a=cv2.GaussianBlur(_a,(0,0),6)[:, :r[1].stop-r[1].start,None]; _a[46:]=np.where(_a[46:]>.5,1,0); g[r]=(g[r]*(1-_a)+g[836:904,440:440+(r[1].stop-r[1].start)]*_a).astype(np.uint8)
# --- co ve tong K6: keo trung binh/lech chuan theo Lab
t=cv2.imread('goc/K6-2.png'); t=cv2.resize(t,(W,H)) if t.shape[1]!=W else t; T=cv2.cvtColor(t[1480:1900],cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32); L=cv2.cvtColor(g,cv2.COLOR_BGR2LAB).astype(np.float32); hs=cv2.cvtColor(g,cv2.COLOR_BGR2HSV)
co=((hs[...,0]>28)&(hs[...,0]<80)&(hs[...,1]>60)); co[:880]=False; co[bm>0]=False
mu,sd=L[co].mean(0),L[co].std(0); L2=(L-mu)*np.minimum(1,T.std(0)/sd*1.1)+T.mean(0); g2=cv2.cvtColor(L2.clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
vung=np.zeros((H,W),np.float32); vung[930:]=1; trang=(g.min(2)>150); net_=cv2.dilate(trang.astype(np.uint8),np.ones((5,5))); xam=np.zeros_like(net_); cv2.fillPoly(xam,[np.array([(int(x*k),int(y*k)) for x,y in [(441,86),(486,86),(486,914),(441,914)]],np.int32)],1)
vung*=(1-np.maximum(net_,xam)); vung=cv2.GaussianBlur(vung,(0,0),1.5)[...,None]; nen=(g*(1-vung)+g2*vung)
# net den trong co diu lai
lum=nen.max(2); bl=cv2.GaussianBlur(cv2.medianBlur(nen.clip(0,255).astype(np.uint8),51),(0,0),8); d=np.clip((95-lum)/60,0,1)*vung[...,0]; d[:1070]=0; nen=nen*(1-.62*d[...,None])+bl*.62*d[...,None]
# --- Bounou
b=g.astype(np.float32).copy(); hs=cv2.cvtColor(g,cv2.COLOR_BGR2HSV); do=((hs[...,0]<8)|(hs[...,0]>172))&(hs[...,1]>170)&(hs[...,2]>90); do[:1450]=False; do=cv2.GaussianBlur(cv2.dilate(do.astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),.8)[...,None]
v=b.max(2,keepdims=True)/255; b=b*(1-do)+(np.array([52,46,44])*(.45+.75*v**2))*do
q=np.array([(393,1476),(423,1462),(428,1472),(398,1487)],np.int32); mr=np.zeros((H,W),np.uint8); cv2.fillPoly(mr,[q],1,cv2.LINE_AA); b[mr>0]=(40,34,190)                                        # soc do o co tay
# toc gon song: lam tron vien xoan, them soi luon
toc=((g.max(2)<110)&(bm>0)).astype(np.uint8); toc[1200:]=0; toc=cv2.GaussianBlur(cv2.morphologyEx(toc,cv2.MORPH_CLOSE,np.ones((15,15))).astype(np.float32),(0,0),6); toc=np.clip((toc-.42)/.16,0,1); toc[1186:]*=0; toc[1172:1186]*=np.linspace(1,0,14)[:,None]
cu=(bm>0)&(np.arange(H)[:,None]<1190)&(g.max(2)<110); mk=np.maximum(toc,0)[...,None]
bm2=bm.astype(np.float32)/255; bo=cv2.dilate(cu.astype(np.uint8),np.ones((5,5)))*(toc<.02); bm2[bo>0]=0; bm2=np.maximum(bm2,toc)
b=b*(1-mk)+np.array([20,15,14])*mk; S=np.zeros((H,W,3),np.float32); 
for i in range(9):
    x=262+i*10.5; p=[(x+7*np.sin(u*5+i*.9)+(x-300)*.25*u,1106+abs(x-303)*.28+u*66) for u in np.linspace(0,1,24)]; cv2.polylines(S,[np.int32(np.array(p)*16)],False,(62,56,54),3,cv2.LINE_AA,4)
b=np.maximum(b,cv2.GaussianBlur(S,(0,0),.7)*cv2.erode(toc,np.ones((9,9)))[...,None])
# lung ao: chu A Rap tren, so giua, ten duoi
lum=b.min(2); R=(slice(1205,1440),slice(150,370)); m=((lum[R]>60)).astype(np.uint8); m[:, :0]=0; m=cv2.dilate(m,np.ones((5,5))); sod=np.clip((g[R].min(2).astype(np.float32)-60)/130,0,1); nl,lb,st,ce=cv2.connectedComponentsWithStats(((g[R].min(2)>90)&((g[R].max(2).astype(int)-g[R].min(2))<30)).astype(np.uint8)); so=np.isin(lb,[j for j in range(1,nl) if st[j,4]>900]); so=sod*cv2.dilate(so.astype(np.uint8),np.ones((5,5)))
chu=np.isin(lb,[j for j in range(1,nl) if ce[j,1]<200 and st[j,0]>10]).astype(np.uint8); chu=cv2.dilate(chu,np.ones((9,9))); xanh=(cv2.cvtColor(g[R],cv2.COLOR_BGR2HSV)[...,0]>90)&(cv2.cvtColor(g[R],cv2.COLOR_BGR2HSV)[...,1]>60)&(np.arange(220)[None]<166)&(g[R].max(2)>40); chu=np.maximum(chu,cv2.dilate(xanh.astype(np.uint8),np.ones((7,7))))[...,None]; b[R]=b[R]*(1-chu)+np.array([6,5,5])*chu
def dat(a,cx,cy,w,goc,mau=244):
    global b; h_,w_=a.shape; M=cv2.getRotationMatrix2D((w_/2,h_/2),goc,w/w_); M[0,2]+=cx-w_/2; M[1,2]+=cy-h_/2; q=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),max(.01,.4*w_/w)),M,(W,H))[...,None]; b=b*(1-q)+np.array([mau]*3)*q
dat(so,264,1306,186,0)
ar=cv2.imread('/tmp/v8/k6f/146.png')[1558:1622,755:935].astype(np.float32).min(2); ar=np.clip((ar-95)/90,0,1); dat(ar,283,1234,88,-12)
i=Image.new('L',(560,130)); ImageDraw.Draw(i).text((280,65),'BOUNOU',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',110),fill=255,anchor='mm'); dat(np.array(i).astype(np.float32)/255,250,1400,84,-13)
for p in ([(176,1300),(196,1352),(238,1392)],[(352,1262),(330,1300),(322,1356)],[(338,1340),(318,1384),(292,1398)],[(206,1240),(188,1270)]):
    F=np.zeros((H,W),np.float32); cv2.polylines(F,[np.int32(p)*16],False,1.,3,cv2.LINE_AA,4); F=cv2.GaussianBlur(F,(0,0),1.1)[...,None]*.8; b=b*(1-F)+np.array([92,72,58])*F
# nen sach sau lung Bounou: chep co tu ben phai, truot theo do doc cua vach
Y,X=np.mgrid[0:H,0:W].astype(np.float32); do_=np.interp(Y[:,0],[1100,1325,1610],[.02,.066,.14]).astype(np.float32)[:,None]; q=cv2.remap(nen.astype(np.float32),X+330,Y+330*do_,1); km=cv2.dilate(bm,np.ones((25,25))); cv2.fillPoly(km,[np.array([(40,1560),(480,1580),(480,1725),(40,1725)],np.int32)],255); km[1740:]=0; km=cv2.GaussianBlur(km.astype(np.float32)/255,(0,0),6); ph=np.clip((X-160)/16,0,1)[...,None]; nen=nen*(1-km[...,None]*ph)+q*km[...,None]*ph; q=cv2.remap(nen.astype(np.float32),X+330,Y+330*do_,1); nen=nen*(1-km[...,None]*(1-ph))+q*km[...,None]*(1-ph)
q=nen[1068:1108,960:].copy(); _a=np.zeros((60,W-920),np.float32); _a[14:46,40:]=1; _a=cv2.GaussianBlur(_a,(0,0),9)[...,None]; nen[1030:1090,920:]=nen[1030:1090,920:]*(1-_a)+nen[1092:1152,920:]*_a
cv2.imwrite('goc/nen7.png',nen.clip(0,255).astype(np.uint8)); cv2.imwrite('goc/bn7.png',np.dstack([b.clip(0,255),cv2.GaussianBlur(bm2,(0,0),.9)*255]).astype(np.uint8))
o=nen*(1-bm2[...,None])+b*bm2[...,None]; cv2.imwrite('z.jpg',np.hstack([cv2.resize(nen.clip(0,255).astype(np.uint8),(563,1000),interpolation=3),cv2.resize(o[1030:1700,60:520].clip(0,255).astype(np.uint8),(687,1000))]))
