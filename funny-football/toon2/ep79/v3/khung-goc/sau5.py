"""K6-5: sửa sau xuất (toạ độ khung 1080x1920)"""
import cv2,numpy as np,sua_goc2 as s
from sua_goc import poly,mat
from sua_goc2 import net
s.k5(); g=cv2.imread('goc/K6-5.png')[...,::-1].astype(np.float32); H,W=g.shape[:2]; g0=g.copy(); rs=np.random.RandomState(4)
def tron(a,b,m): return a*(1-m[...,None])+b*m[...,None]
# khán giả góc phải: thay mảng soi gương bằng người khác trong dãy
m=np.zeros((H,W),np.float32); m[:66,823:]=1; m[66:145,855:]=1; m=cv2.GaussianBlur(m,(0,0),1.); m[145:]=0; g=tron(g,np.roll(g0,463,1),m)
# cỏ quanh Koulibaly
Y0,Y1,X0=985,1310,600; R=g[Y0:Y1,X0:]; h=R.shape
nen=g0[1330:1330+h[0],X0:]; hp=nen-cv2.GaussianBlur(nen,(0,0),18)
row=np.median(g0[Y0:Y1,640:900],1); yy=np.arange(Y0,Y1); ok=(yy<1040)|(yy>1215); row=np.stack([np.interp(yy,yy[ok],row[ok,i]) for i in range(3)],1); row=cv2.GaussianBlur(row[None],(0,0),14)[0]
co=row[:,None]+hp; YY,XX=np.mgrid[Y0:Y1,X0:W].astype(np.float32)
rang=cv2.GaussianBlur(rs.rand(1,h[1]).astype(np.float32),(0,0),1.2)[0]; rang=(rang-rang.mean())/rang.std()
def bong(m,k): 
    global co; m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.9)[...,None]; co=co*(1-m*k)
bong(np.abs(YY-(1160+(XX-1000)*.02))<(9+rang[None]*2.2)*np.clip((XX-925)/60,0,1),.26)
lam=(R[...,1]>R[...,0]+4)&(R[...,1]>R[...,2]+38)&(R[...,0]>R[...,2]+20); ng=(~lam).astype(np.uint8); ng[:,:300]=0; n,l,st,_=cv2.connectedComponentsWithStats(ng); ng=(l==1+np.argmax(st[1:,4])).astype(np.uint8); ng=cv2.morphologyEx(ng,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); ng=np.clip(cv2.GaussianBlur(ng.astype(np.float32),(0,0),.8)*1.1,0,1)
R2=co*(1-ng[...,None])+R*ng[...,None]
vao=np.clip((XX-655)/75,0,1); vao=np.where(np.abs(YY-1128)<32,np.clip((XX-(640+4.2*np.abs(YY-1128)*-1+80)-rang[None]*5)/14,0,1),vao); vao=cv2.GaussianBlur(vao.astype(np.float32),(0,0),1.2)
k=vao*np.clip((YY-Y0)/45,0,1)*np.clip((Y1-YY)/70,0,1); g[Y0:Y1,X0:]=tron(R,R2,k)
# tóc gáy Ronaldo
T=lambda dx,dy:(280+(dx-887)/4,760+dy/4); C=np.array(T(1010,270))
mep=np.array([T(*p) for p in[(1165,205),(1168,262),(1172,300),(1200,322),(1224,362),(1230,400),(1218,440),(1190,478)]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(mep,axis=0).T))]
for t in np.arange(1,d[-1]-1,1.25):
    p=np.array([np.interp(t,d,mep[:,0]),np.interp(t,d,mep[:,1])]); v=(p-C)/np.hypot(*(p-C)); 
    if 14<t<24: continue
    n=np.array([-v[1],v[0]]); a=p-v*rs.uniform(2,6); b=p+v*rs.uniform(.2,2.6)+n*rs.uniform(-.6,.6); g=net(g,[(tuple(a),tuple(b))],1.,(34,26,24))
    if rs.rand()<.4: g=net(g,[(tuple(p-v*rs.uniform(1,4)),tuple(p+v*.8))],.7,(150,104,80))
for i in range(46):
    a=rs.uniform(-1.9,2.3); u=np.array([np.cos(a),np.sin(a)]); q=C+u*rs.uniform(6,34)*np.array([1,1.15]); w_=np.array([u[0]*.9-u[1]*.45,u[1]*.9+u[0]*.45]); e=q+w_*rs.uniform(5,10)
    if e[0]>348-abs(e[1]-835)*.25 or e[0]<295 or not 803<e[1]<878: continue
    m_=(q+e)/2+np.array([-u[1],u[0]])*1.2; g=net(g,[(tuple(q),tuple(m_)),(tuple(m_),tuple(e))],.8,(50,43,41) if i%2 else (14,11,11))
# nắm tay 96: lấy đúng nắm tay của anh ở K6-3
g[729:746,258:281]=np.median(g0[729:746,282:291],1)[:,None]+(g0[1000:1017,600:623]-g0[1000:1017,600:623].mean((0,1)))
a=cv2.imread('goc/K6-3.png')[650:770,290:420][:,::-1,::-1].astype(np.float32)
P=np.array([(265,113),(345,113),(412,135),(425,163),(410,213),(350,293),(330,330),(270,323),(230,293),(223,230),(235,165)])/4.
M=np.zeros((480,520),np.uint8); cv2.fillPoly(M,[np.int32(P*4)],255); M=cv2.GaussianBlur(cv2.resize(M,(130,120),interpolation=cv2.INTER_AREA),(0,0),.6).astype(np.float32)/255
k=.60; A=np.float32([[k,0,272-k*80],[0,k,716-k*55]]); z=(W,H); q=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.5),A,z,flags=cv2.INTER_CUBIC); m=cv2.warpAffine(M,A,z,flags=cv2.INTER_LINEAR); g=tron(g,q,m)
g=poly(g,[[(254,726),(260,724),(264,731),(258,735)]],(190,130,100)); g=net(g,[((250,735.5),(258,735)),((258,735),(265,731))],2.6,(14,11,11)); 
# nền lưới, mép bảng cạnh hai bàn tay, rồi găng thủ môn lấy từ K5-5
D=lambda L:[(200+(x-572)/3.714,620+y/3.714) for x,y in L]
F=D([(742,150),(1008,150),(985,212),(980,224),(1046,238),(1040,300),(1062,420),(1058,520),(745,520),(745,442),(765,440),(805,432),(857,420),(896,362),(902,322),(882,306),(812,295),(797,303),(777,283),(755,245)])
b=g.copy(); y=np.arange(H); tr=np.median(g[648:656,262:285].reshape(-1,3),0); xa=np.array([118,152,58.]); vung=g[716:724,288:293]; lu=g0[700:706,560:600]
gr=np.median(g0[757:762,262:290].reshape(-1,3),0); gr2=np.median(g0[722:740,282:291].reshape(-1,3),0); hat=g0[1330:1470,600:760]; hat=hat-cv2.GaussianBlur(hat,(0,0),12)
b[655:687,236:340]=tr; b[687:765,236:340]=gr2+hat[:78,:104]*.8
def hang(y0,y1,c): 
    global b; b=net(b,[((236,(y0+y1)/2),(340,(y0+y1)/2))],y1-y0,c)
luoi=[[(808,105),(862,140)],[(925,105),(862,140)],[(862,140),(862,205)],[(862,205),(925,240)],[(862,205),(808,240)],[(745,205),(808,240)],[(925,240),(985,205)]]
b=net(b,[D(l) for l in luoi],1.5,(168,181,198))
b=net(b,[D(l) for l in[[(808,240),(808,300)],[(808,300),(745,332)],[(808,300),(862,332)],[(925,240),(925,300)],[(925,300),(862,332)],[(925,300),(985,332)],[(1040,240),(1040,300)],[(1040,300),(985,332)]]],1.2,(214,226,216))
hang(686.6,688.8,(20,28,20)); hang(708.2,711.2,(226,234,232)); hang(711.4,713.8,(20,28,20)); b[742:765,236:340]=np.median(g0[742:765,206:226],1)[:,None]+hat[:23,:104]*.6; e_=np.clip((np.arange(742,752)-742)/9,0,1)[:,None,None]; b[742:752,236:340]=b[742:752,236:340]*e_+(gr2+hat[55:65,:104]*.8)*(1-e_)*1. if 0 else b[742:752,236:340]
m=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(m,[np.int32(np.array(F)*4)],255); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; m[:655]*=np.clip((np.arange(655)-650)/5,0,1)[:,None]; g=tron(g,b,m)
g=net(g,[((315.9,657),(314.3,667.5)),((314.3,667.5),(310.8,678))],2.8,(14,11,11))
p=cv2.imread('/mnt/project-files/al-hilal/v8/khung-goc/K5-5.png')[...,::-1].astype(np.float32)
G=np.array([(341,117),(375,122),(408,140),(403,175),(398,205),(414,288),(402,307),(376,302),(352,262),(342,255),(337,300),(324,365),(296,372),(267,357),(244,296),(248,245),(283,200),(323,165)])/2.6+[340,590]
M=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(M,[np.int32(G*4)],255); M=cv2.GaussianBlur(cv2.resize(M,(W,H),interpolation=cv2.INTER_AREA),(0,0),.6).astype(np.float32)/255
k,t=.76,np.radians(-19); R_=k*np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]); c=np.array([375/2.6+340,132/2.6+590]); A=np.float32(np.c_[R_,np.array([319.5,677])-R_@c])
q=cv2.warpAffine(cv2.GaussianBlur(p,(0,0),.45),A,(W,H),flags=cv2.INTER_CUBIC); m=cv2.warpAffine(M,A,(W,H)); g=tron(g,q,m)
np.save("m5.npy",g); cv2.imwrite('goc/K6-5.png',np.clip(g,0,255).astype(np.uint8)[...,::-1])
