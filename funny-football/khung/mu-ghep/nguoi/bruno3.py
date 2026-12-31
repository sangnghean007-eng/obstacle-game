import sys; sys.path.insert(0,'/tmp/mau'); import sua; from sua import *
t=cv2.imread('/tmp/n2/than.png',-1); m=cv2.imread('/tmp/n2/mat.png',-1); H,W=t.shape[:2]; sua.H,sua.W=H,W
def phang(q): a=q[...,3:]/255.; return (q[...,:3]*a+np.array((241,230,192))*(1-a)).astype(np.uint8)
# --- đầu lớn, nét hơn, đặt khít lên đầu cũ
A,B=phang(m),phang(t)[:640]; s0=.44; A2=cv2.resize(A,None,fx=s0,fy=s0,interpolation=cv2.INTER_AREA); sf=cv2.SIFT_create(4000,contrastThreshold=.02); ka,da=sf.detectAndCompute(cv2.cvtColor(A2,6),None); kb,db=sf.detectAndCompute(cv2.cvtColor(B,6),None)
g=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.8*q.distance]; M,inl=cv2.estimateAffinePartial2D(np.float32([ka[p.queryIdx].pt for p in g]),np.float32([kb[p.trainIdx].pt for p in g]),ransacReprojThreshold=5); print(len(g),inl.sum(),M)
M=M@np.array([[s0,0,0],[0,s0,0],[0,0,1]]); np.save('M.npy',M); pm=np.dstack([m[...,:3]*(m[...,3:]/255.),m[...,3]]).astype(np.float32); s=np.hypot(M[0,0],M[1,0]); pm=cv2.GaussianBlur(pm,(0,0),.35/s); hd=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_LINEAR)
P=lambda x,y:((x)*2.048,(y)*2.048)
# vùng đầu (theo ảnh đầu lớn): tới giữa cổ
C=[(x,y) for x,y in [(0,0),(1190,0),(1190,900),(960,930),(880,1150),(800,1330),(420,1330),(380,1240),(200,1100),(0,900)]]; C=[tuple(M@np.array([x,y,1.])) for x,y in C]
k=mat(C,blur=2.5)[...,None]; tp=np.dstack([t[...,:3]*(t[...,3:]/255.),t[...,3]]).astype(np.float32); out=tp*(1-k)+hd*k
al=out[...,3].clip(0,255); rgb=(out[...,:3]/np.maximum(al/255,.004)[...,None]).clip(0,255)[...,::-1].copy()   # RGB
xb=(rgb[...,2]-rgb[...,0]>25)&(np.mgrid[0:H,0:W][0]<2550)&(rgb[...,1]>120); al[cv2.dilate(xb.astype(np.uint8),np.ones((3,3)))>0]*=0
o=rgb.astype(np.float32); INK=(18,14,16); L=lambda Q:[P(*q) for q in Q]
def vung_do(): h=hsv(o); return mem(do(h)&(h[...,2]>110),1)
def vung_trang(): h=hsv(o); return mem((h[...,1]<45)&(h[...,2]>150),1)
R=vung_do(); T=vung_trang()
# tóc, râu gần đen; cằm dày hơn má
h=hsv(o); Y,X=np.mgrid[0:H,0:W]; toc=mem((h[...,2]<150)&(h[...,1]<150)&(h[...,0]<25)&(Y<620)&~((X>285)&(X<450)&(Y>315)&(Y<370))&~((X>510)&(Y>300)&(Y<460)),1.2)
# bỏ vùng da: chỉ lấy điểm tối hơn da nhiều
sk=np.clip((165-h[...,2])/45,0,1)*toc; o[:]=o*(1-sk[...,None])+(o*np.array((.50,.50,.56),np.float32)+np.array((3,2,3),np.float32))*sk[...,None]
cam=mat([(300,500),(330,520),(385,520),(420,470),(470,470),(440,560),(395,605),(330,600),(295,555)],blur=8)*mem((o.max(2)<205)&(o.max(2)>25),1.5)*np.clip((185-hsv(o)[...,2])/40,0,1); to(o,cam,(34,27,27),.6)
# áo
nep=mat(L([(148,488),(214,488),(256,512),(256,528),(200,522),(148,508)]),blur=2)*mem(o[...,0]<205,2.5)[...]; red=np.median(o[960:985,330:420].reshape(-1,3),0); nep=cv2.dilate(nep,np.ones((5,5)))*mat(L([(148,486),(262,486),(262,530),(148,530)]),blur=3); to(o,nep,red); to(o,mat([(262,1008),(585,1008),(592,1030),(592,1072),(262,1072)],blur=3)*(np.abs(o-red).max(2)<75),red)
dan(o,snap(),*P(196,470),86,1,R); dan(o,chu('Snapdragon',TR,F+'Inter-SemiBold.otf'),*P(196,508),292,1.5,R,xien=0); dan(o,adi(TR),*P(141,424),62,3,R); dan(o,huy(),*P(256,420),84,4,R); dan(o,phu(),*P(82,430),36,8,al/255.)
dan(o,chu('sumup',TR),*P(327,412),40,76,R)
# cổ tay: vạch trắng đen trắng
for Q,sg in (([(46,731),(64,736),(83,733)],1),([(338,741),(360,747),(381,744)],1)):
    c=mem((hsv(o)[...,1]>90)&(hsv(o)[...,2]>80),1)
    for d,col,w in ((0,TR,5),(7,(24,20,22),4),(14,TR,4)): ve(o,[(x*2.048,y*2.048+d) for x,y in Q],col,w,ma=c)
# băng đội trưởng: hoa văn navy
b=vung_trang()*mat(L([(318,478),(396,462),(402,522),(326,532)])); N=(34,46,110)
for i in range(5):
    x=336+i*12.4; y=505.5-i*1.9; ve(o,L([(x,y-6),(x+4,y),(x,y+6),(x-4,y),(x,y-6)]),N,3.6,s=False,ma=b); ve(o,L([(x,y-.4),(x,y+.4)]),N,5,ma=b)
for d in (-11.5,11.5): ve(o,L([(330,506.5+d),(392,497+d)]),N,2.6,ma=b)
# quần
h=hsv(o); q=mem((h[...,1]<40)&(h[...,2]>130),1)
for Q in ([(88,936),(120,945),(160,950),(212,942)],[(218,944),(260,953),(300,950),(352,930)]):
    Q=np.array(Q,float)
    for d,c,w in ((-3.5,(200,40,42),7.5),(-9,(28,26,30),5)): ve(o,L(Q+(0,d)),c,w,ma=q)
dan(o,huy(),*P(122,893),70,-2,q); dan(o,chu('8',DEN),*P(290,893),58,3,q)
# tất: vạch trắng dưới khoanh đỏ, MUFC, đoạn cổ chân trắng
h=hsv(o); tt=mem((h[...,2]>30)|(h[...,1]>120),1)*(al/255)
for Q in ([(118,1081),(135,1085),(162,1086),(190,1080)],[(279,1087),(300,1092),(330,1091),(356,1084)]): ve(o,L(Q),TR,7)
den=(h[...,2]<95)&(h[...,1]<70)&(h[...,2]>30)
for Q in ([(124,1232),(150,1238),(184,1232),(184,1275),(124,1275)],[(300,1240),(328,1246),(358,1240),(358,1282),(300,1282)]):
    a=mem(cv2.morphologyEx((den&(mat(L(Q))>.5)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))),1); to(o,a,(247,245,241)); ve(o,L(Q[:3]),INK,5,ma=(al/255)*mat(L([(110,1200),(362,1200),(362,1290),(110,1290)])))
for Q in ([(1192,1116),(1205,1140),(1220,1158),(1250,1162),(1272,1142),(1280,1126)],[(1540,1180),(1562,1158),(1590,1149),(1613,1157),(1628,1180)],[(1172,1092),(1169,1118)],[(1268,1092),(1274,1128)],[(1536,1106),(1533,1180)],[(1623,1106),(1632,1182)]): ve(o,[(x-906,y+1440) for x,y in Q],INK,6.5)
for x,y,g in ((150,1190,2),(326,1196,-2)): dan(o,chu('MUFC',TR),*P(x,y),44,g,al/255.); dan(o,adi(TR),*P(x+1,y+15),32,g,al/255.)
out=np.dstack([o[...,::-1],al]).clip(0,255).astype(np.uint8); cv2.imwrite('bruno3.png',out)
v=phang(out); v[out[...,3]<2]=(120,180,120); cv2.imwrite('v.png',v)
