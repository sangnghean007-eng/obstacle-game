"""tách khung mở thành lớp: nền sạch, 19, ba người (đã bù phần bị mép cắt)"""
import cv2,numpy as np
M=cv2.imread('/tmp/v3/M1.png'); H,W=M.shape[:2]; a=cv2.imread('a_trio.png',0).astype('f4')/255
yy,xx=np.mgrid[0:H,0:W].astype('f4')
def li(P): P=np.array(P,float); return np.interp(np.arange(H),P[:,0],P[:,1])[:,None]
L1=li([(700,945),(1060,946),(1110,941),(1240,905),(1300,890),(1400,930),(1600,935),(1750,955),(1960,950),(1987,958),(2006,963),(2024,966),(2100,985)])
L2=li([(700,1222),(1000,1224),(1055,1225.5),(1086,1233),(1128,1229.4),(1151,1223),(1172,1214),(1216,1201),(1233,1195.6),(1300,1190),(1500,1218),(1800,1222),(1960,1211),(1993,1213.3),(2017,1216),(2100,1225)])
sg=lambda d: np.clip(d+.5,0,1)
R=a*sg(L1-xx); Mi=a*sg(xx-L1)*sg(L2-xx); P=a*sg(xx-L2)
P[(yy<1000)&(xx<1236)&(yy>800)&(yy<860)]=0
# bù người thứ ba
E=70; W2=W+E; I=cv2.copyMakeBorder(M,0,0,0,E,cv2.BORDER_CONSTANT); PA=cv2.copyMakeBorder(P,0,0,0,E,cv2.BORDER_CONSTANT)
y2,x2=np.mgrid[0:H,0:W2].astype('f4')
dy=np.interp(np.arange(H),[950,1040,1130,1420,1640,1730,1960,2060],[-40,-39,-34,-27,-27,-20,-6,2])[:,None]; dx=np.interp(np.arange(H),[980,1150,1400,1640,1750,2060],[252,254,258,258,258,238])[:,None]
s=cv2.remap(M,(x2-dx).astype('f4'),(y2-dy).astype('f4'),cv2.INTER_LINEAR); sa=cv2.remap(Mi,(x2-dx).astype('f4'),(y2-dy).astype('f4'),cv2.INTER_LINEAR)
h=cv2.cvtColor(s,cv2.COLOR_BGR2HSV); bo=(y2>1940)&(h[...,0]>75)&(h[...,0]<128)&(h[...,1]>22); h[...,0][bo]=9; h[...,1][bo]=np.clip(h[...,1][bo]*1.45+45,0,255); h[...,2][bo]=np.clip(h[...,2][bo]*1.15,0,255); s=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
dd=cv2.distanceTransform((sa>.5).astype('u1'),cv2.DIST_L2,5)
for ya,yb,sl in ((1604,1652,0.),(1652,1745,.42)):
    q=(y2>=ya)&(y2<yb)&(x2>1424); s2=cv2.remap(M,np.full_like(x2,1424)-(x2%3),(y2+sl*(x2-1424)).astype('f4'),cv2.INTER_LINEAR); s2=cv2.GaussianBlur(s2,(5,3),0); s2=s2*np.clip(.25+dd/5,0,1)[...,None]; s[q]=s2[q]
c0=1428; w=np.clip((x2-c0)/8,0,1); low=y2<985; w[low]=(x2>=W-2)[low]*0
hair=(y2<985)&(x2>=W-2); 
I=(I*(1-w[...,None])+s*w[...,None]).astype('u1'); PA=PA*(1-w)+sa*w; PA[hair]=0
ex=np.interp(np.arange(H),[714,735,760,790,815,835,870],[1395,1418,1431,1437,1436,1431,1440])[:,None]; PA=np.where(y2<870,PA*np.clip(ex-x2+.5,0,1),PA)
PA[(y2>970)&(y2<1005)&(x2>1425)&(y2<np.interp(np.arange(H),[0,1],[0,0])[:,None])]=0
# mép tóc: bo tròn theo cung
def luu(n,im,al):
    y,x=np.nonzero(al>.02); b=(x.min()-3,y.min()-3,min(x.max()+4,im.shape[1]),y.max()+4); b=[max(0,int(v)) for v in b]
    np.savez_compressed(f'L_{n}.npz',im=im[b[1]:b[3],b[0]:b[2]],a=(al[b[1]:b[3],b[0]:b[2]]*255).astype('u1'),o=b[:2]); print(n,b)
luu('R',M,R); luu('M',M,Mi); luu('P',I,PA)
F=np.full((H,W2,3),(200,0,200),'f4'); F=F*(1-PA[...,None])+I*PA[...,None]; cv2.imwrite('z.jpg',cv2.resize(F[700:2100,1180:].astype('u1'),None,fx=1.4,fy=1.4))
