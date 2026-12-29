# ---- tranh Gemini: 9 dáng Ronaldo nối tiếp, 4 dáng Koulibaly (mỗi dáng một hình liền)
KR=2.1; KKs=1.341
def napG(ten,f,s,hip,k,va=()):
    d=np.load(f'/tmp/v6/G_{f}.npz'); im=d['im'].astype('f4'); a=d['a'].astype('f4')/255
    for kieu,poly in va:                                   # sửa nhỏ: băng thừa thành vải vàng, cổ tay trắng thành da
        m=np.zeros(a.shape,'u1'); cv2.fillPoly(m,[np.int32(poly)],1); h=cv2.cvtColor(d['im'],cv2.COLOR_BGR2HSV); L_=im@np.array([.114,.587,.299],'f4')
        if kieu=='vang': q=(m>0)&(h[...,0]>95)&(h[...,0]<130)&(h[...,1]>90); q=cv2.morphologyEx(q.astype('u1'),cv2.MORPH_CLOSE,np.ones((7,7),'u1'))&m; c=np.array([20,200,248],'f4')*np.clip(.62+L_/150,.5,1.05)[...,None]
        else: q=((m>0)&(h[...,1]<95)&(h[...,2]>110)).astype('u1'); q=cv2.dilate(q,np.ones((3,3),'u1'))&m; c=np.array([92,130,226],'f4')*np.clip(L_/215,.45,1.08)[...,None]
        q=cv2.GaussianBlur(q.astype('f4'),(0,0),.8)[...,None]; im=im*(1-q)+c*q
    W_,H_=int(a.shape[1]*s),int(a.shape[0]*s); a=np.clip(cv2.resize(a,(W_,H_),interpolation=cv2.INTER_CUBIC),0,1); im=cv2.resize(np.clip(im,0,255),(W_,H_),interpolation=cv2.INTER_CUBIC); im=im+.5*(im-cv2.GaussianBlur(im,(0,0),2.)); a=ss(.22,.78,a)
    y,x=np.nonzero(a>.004); KH[ten]=dict(p=np.c_[x,y].astype('f8'),C=np.clip(im[y,x],0,255),A=a[y,x],h=np.array(hip,'f8')*s,k=k)
napG('A','r21',KR,(275,390),S0); napG('B','r11',KR,(225,385),S0); napG('C','r12',KR,(290,385),S0)
napG('D','r13',KR,(215,395),S0,[('vang',[(194,200),(203,178),(225,162),(252,185),(243,224),(205,228)])])
napG('E','r22',KR,(260,395),S0); napG('F','r23',KR,(300,360),S0,[('da',[(38,240),(62,232),(80,262),(58,276),(38,262)])])
napG('G','r24',KR,(330,230),S0,[('da',[(18,290),(54,290),(54,324),(18,324)])]); napG('H','r25',KR,(290,395),S0); napG('I','r26',KR,(330,370),S0)
napG('J','m1',KR,(296,307),S0,[('da',[(46,474),(92,474),(92,503),(46,503)])]); napG('K','m2',KR,(340,400),S0,[('da',[(22,520),(66,520),(66,554),(22,554)])])      # hai dáng nối
for _n,_f in(('k1','k1'),('k2','k2'),('k3','k3'),('k4','k4')): napG(_n,_f,KKs,(300,700),SK)
def cg(n,ten,c,ngon,poly,t0,t1,s=KR): chi(n,ten,np.array(c)*s,np.array(ngon)*s,[(x*s,y*s) for x,y in poly],t0*s,t1*s)
cg('A','tay',(425,215),(400,265),[(395,215),(450,190),(470,300),(390,300)],-10,30)
cg('E','trai',(125,190),(40,330),[(150,170),(150,250),(70,400),(-10,400),(-10,250),(95,170)],-5,45); cg('E','phai',(265,185),(390,205),[(245,150),(300,140),(440,170),(440,290),(280,280),(262,240)],0,50)
cg('F','trai',(155,165),(20,275),[(170,150),(150,235),(50,310),(-10,310),(-10,230),(120,150)],-5,45); cg('F','phai',(270,150),(480,170),[(262,110),(520,110),(520,230),(312,193),(276,186)],0,50)
cg('F','goi',(360,335),(480,330),[(350,290),(500,290),(500,570),(380,570),(385,390),(355,375)],0,60)
cg('G','goi',(400,190),(450,180),[(390,140),(520,140),(520,389),(405,389),(410,250)],0,45); cg('G','phai',(215,130),(430,110),[(205,90),(300,95),(420,60),(480,60),(480,130),(400,155),(260,168),(225,165)],5,55)
cg('J','tay',(215,190),(290,20),[(190,160),(260,-5),(340,-5),(330,60),(235,215)],5,50); cg('J','trai',(65,345),(65,520),[(30,335),(100,340),(110,540),(5,540)],0,40)
cg('K','trai',(48,410),(45,560),[(15,395),(90,405),(100,590),(-10,590)],0,40); cg('K','phai',(180,275),(300,140),[(165,250),(260,100),(330,100),(320,150),(200,300)],5,50)
cg('H','da',(290,350),(350,60),[(232,335),(250,262),(262,215),(330,-5),(420,-5),(400,120),(340,300),(340,345),(300,372)],10,95); cg('H','tay',(185,340),(205,150),[(150,310),(175,70),(252,70),(244,180),(230,300),(212,345)],10,60); cg('H','duoi',(60,480),(30,650),[(30,470),(95,480),(100,730),(-5,730),(20,560)],0,45)
cg('I','da',(320,330),(355,60),[(235,300),(300,-5),(400,-5),(385,120),(335,290),(335,310)],20,110); cg('I','da2',(370,340),(560,240),[(350,320),(390,235),(560,160),(610,160),(610,290),(430,310),(400,360)],15,90)
T_N,T_G=1.88,2.413
G_=9.81*PPM
nn=lambda t,*k:float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
em=lambda t,*k:float(ek(t,k))
_h=KH['H']; HC=CH+np.array([72.,14.])-(np.array([336.,58.])*KR-_h['h'])*S0
def neo(n,src,wx,wy,rot):
    """hông ở đâu để điểm src của tranh đứng yên tại (wx,wy)"""
    d=KH[n]; return np.array([wx,wy])-Rq(rot)@((np.array(src,'f8')*KR-d['h'])*d['k'])
DAT=GY-14; R_N=-22
MUI=float(HC[0]-25-neo('F',(255,652),0,DAT,R_N)[0]); X1=MUI-960
T1,T2,T3,T4,T5,T6,T7,T8=.89,.98,1.10,1.18,1.33,1.58,1.955,2.12      # đổi tranh
TJ,TK=2.05,2.36
def tu(t):
    """(tranh, hông, xoay, chi)"""
    if t<T1: r=nn(t,(.80,-6),(T1,7)); return 'A',neo('A',(362,668),X1,DAT,r),r,dict(tay=nn(t,(.8,8),(T1,-8)))
    if t<T2: r=nn(t,(T1,-5),(T2,3)); return 'B',neo('B',(55,697),X1,DAT,r),r,{}
    a=neo('C',(45,661),X1,DAT,1); b=neo('D',(315,672),MUI,DAT,5)
    if t<1.04: r=nn(t,(T2,-3),(1.04,1)); return 'C',neo('C',(45,661),X1,DAT,r),r,{}
    if t<T4:
        p=(t-1.04)/(T4-1.04); h=a+(b-a)*p+np.array([0,-150*p*(1-p)*1.]); return ('C',h,1-3*p,{}) if t<T3 else ('D',h,nn(t,(T3,9),(T4,5)),{})
    if t<T5: r=nn(t,(T4,5),(T5,-9)); sy=nn(t,(T4,1),(1.27,.97),(T5,.975)); h=neo('D',(315,672),MUI,DAT,r); return 'D',np.array([h[0],DAT-(DAT-h[1])*sy]),r,dict(_sy=sy)
    if t<T6: r=em(t,(T5,7),(1.46,0),(T6,-7)); sy=em(t,(T5,.975),(1.46,.93),(T6,1.)); h=neo('E',(318,627),MUI,DAT,r); return 'E',np.array([h[0],DAT-(DAT-h[1])*sy]),r,dict(_sy=sy,trai=em(t,(T5,-16),(1.46,0),(T6,24)),phai=em(t,(T5,20),(1.46,6),(T6,-14)))
    if t<T7:
        r=em(t,(T6,3),(1.74,-7),(T_N,R_N),(T7,-27),(2.1,-33)); g=dict(trai=em(t,(T6,-16),(T7,10)),phai=em(t,(T6,14),(1.8,-6),(T7,-14)),goi=em(t,(T6,16),(T_N,-6),(T7,-10)))
        return 'F',(neo('F',(255,652),MUI,DAT,r) if t<T_N else bay(t)),r,g
    if TJ<=t<T8: return 'J',bay(t),nn(t,(TJ,3),(T8,-3)),dict(tay=nn(t,(TJ,12),(T8,-6)),trai=nn(t,(TJ,6),(T8,0)))
    if t<T8: return 'G',bay(t),nn(t,(T7,8),(T8,-9)),dict(goi=nn(t,(T7,14),(T8,-6)))
    if TK<=t<T_G: return 'K',bay(t),nn(t,(TK,-7),(T_G,-22)),dict(trai=nn(t,(TK,40),(T_G,62)),phai=nn(t,(TK,-8),(T_G,10)))
    if t<T_G: r=nn(t,(T8,7),(tK,0),(T_G,-7)); return 'H',bay(t),r,dict(da=em(t,(T8,9),(tK-.01,0),(2.28,-10),(T_G,-5)),tay=em(t,(T8,-8),(tK,0),(T_G,16)),duoi=em(t,(T8,-10),(tK,0),(2.28,24),(T_G,52)))
    r=em(t,(T_G,8),(2.50,-2),(2.60,3),(2.75,2)); q=em(t,(T_G,0),(2.47,15),(2.55,-5),(2.64,0),(2.75,0)); return 'I',HD+np.array([em(t,(T_G,0),(2.75,30)),q]),r,dict(da=em(t,(T_G,-16),(2.55,8),(2.75,20)),da2=em(t,(T_G,-14),(2.55,2),(2.75,12)))
HN=neo('F',(255,652),MUI,DAT,R_N)
def bay(t):
    """rơi tự do qua điểm chạm bóng"""
    T=tK-T_N; vy=(HC[1]-HN[1]-.5*G_*T*T)/T; u=t-T_N; return np.array([HN[0]+(HC[0]-HN[0])*u/T,HN[1]+vy*u+.5*G_*u*u])
HD=np.array([bay(T_G)[0]+10,GY-8-S0*(KR*493-KH['I']['h'][1])])
def ron5(t): return tu(max(t,T0))
def ve_ron5(F,t):
    if t>=2.72: return _cu(F,t)
    n,h,r,g=ron5(t); g=dict(g); sy=g.pop('_sy',1.); O=h+np.array([troi(t,1.),0]); d=KH[n]; q=(d['p'][::7]-d['h'])*d['k']@Rq(r).T+O; y=q[:,1].max(); c=max(0,(GY-y)/PPM); bongdo(F,O[0]+(q[:,0].mean()-O[0])*.5,GY+4,190+40*c,25,.62*np.exp(-c*.7)); lo=q[q[:,1]>y-60]
    if c<.12: bongdo(F,lo[:,0].mean(),GY+2,60+np.ptp(lo[:,0])*.5,13,.5*np.exp(-c*12))
    dat5(F,n,O,r,g,1.,sy)
_cu=mk3.ve_ron
# máy quay theo hông mới
_c=np.array([ron5(min(i/30,2.70))[1][0] for i in range(207)]); _i0=int(T0*30); _v=_c[_i0+8]-_c[_i0]; _c[:_i0]=_c[_i0]-(_i0-np.arange(_i0))*_v/8; _c[iK:]=_c[iK]; _k=np.hanning(23); _k/=_k.sum(); _C=np.convolve(np.pad(_c,11,'edge'),_k,'valid'); _C-=_C[iK]; _C[iK:]=0; mk3.CAM=_C
# ---- ba người còn lại cũng là tranh liền cả người
from ron import tron_khuyu
def nap2(n,lop,k,hip,sua=None):
    im,a,o=lop; y,x=np.nonzero(a>.004); p=np.c_[x,y].astype('f8')+np.array(o); C=np.asarray(im)[y,x].astype('f4'); p=sua(p) if sua else p; KH[n]=dict(p=p,C=C,A=np.asarray(a,'f4')[y,x],h=np.array(hip,'f8'),k=k)
def beo(p):
    """đùi, ống chân đồng đội đầy hơn, cổ ngắn lại cho đúng dáng người"""
    x,y=p[:,0].copy(),p[:,1].copy(); w=ss(1590,1640,y)*(1-ss(1930,1990,y)); e=.30*(1-ss(1690,1740,y))+.13
    for c0,l in((1312,x<1351),(1406,x>=1351)): cc=np.interp(y,[1600,1660,1750,1950],[c0,c0,c0+8,c0+28]); x=np.where(l,cc+(x-cc)*(1+e*w)-(7*w if c0<1351 else -7*w),x)
    y=y+38*(1-ss(880,975,y)); return np.c_[x,y]
_k=np.load('L_KK.npz'); _k=(_k['im'].astype('f4'),_k['a'].astype('f4')/255,_k['o'])
nap2('KK',tron_khuyu(_k),SK,(1100,1330)); nap2('P',L['P'],SD,(1345,1550),beo)
def to_bou(p):
    """thủ môn cùng mức biếm họa với Ronaldo: đầu nhỏ lại, vai rộng, tay dày"""
    p=np.asarray(p,'f8'); x,y=p[:,0].copy(),p[:,1].copy(); w=1-ss(1500,1550,y); k=1-.32*w; x=176+(x-176)*k; y=1545+(y-1545)*k
    v=ss(1500,1560,y)*(1-ss(1690,1800,y)); s=x-160; x=160+s*(1+.17*v)
    for d in(-1,1):
        q=(d*(x-160)>=85)&(y>1575); c=160+d*np.interp(y,[1575,1640,1720,1790],[133,165,195,222]); t=ss(1575,1625,y)*(1-ss(1735,1775,y))*ss(85,115,d*(x-160)); x=np.where(q,c+(x-c)*(1+.30*t),x)
    return np.c_[x,y]
for _i,_g in enumerate(np.linspace(-2.2,2.2,7)): nap2(f'B{_i}',(mm(L['B'][0].copy(),L['B'][2],_g),L['B'][1],L['B'][2]),SB,(156,1750),to_bou)
_PT=[(92,1570),(62,1690),(30,1745),(2,1800),(-5,1850),(-115,1850),(-115,1600),(40,1545)]; _PT=[tuple(v) for v in to_bou(_PT)]
chi('B0','tayP',(72,1600),(-40,1800),_PT,0,75); chi('B0','tayT',(240,1600),(352,1800),[(312-x,y) for x,y in _PT],0,75)
for _i in range(7):                                      # vụn găng cũ còn dính cạnh hông, đùi
    DB=KH[f'B{_i}']; pB=DB['p']; wB=np.maximum(nang('B0','tayP'),nang('B0','tayT')) if len(pB)==len(KH['B0']['p']) else np.zeros(len(pB)); tB=(DB['C'].min(1)>70)&(DB['C'].max(1)-DB['C'].min(1)<45)&(pB[:,1]>1690)&(pB[:,1]<1890)&(wB<.75)&(np.abs(pB[:,0]-160)>45); DB['A']=np.where(tB,0,DB['A']).astype('f4'); print(_i,tB.sum(),file=sys.stderr) if _i==3 else 0
chi('KK','tay',(920,900),(1120,640),[(1040,540),(1168,540),(1158,640),(1172,700),(1145,765),(1090,785),(1062,850),(1010,885),(900,905),(840,870),(1000,740)],10,130)
def dung(F,n,x,dat,day,nghieng,sang,goc={},rot=0.,nhun=0.,k=None,chi_={}):
    """người đứng: bàn chân yên trên cỏ, thân đổ và nhún nhẹ dần lên trên (cắt trượt), đầu quay thêm"""
    D_=KH[n]; q=D_['p']; k=k or D_['k']; m_=n if (n,'tayP') in CHI else 'B0'
    for ten,g in chi_.items(): g0=n if (n,ten) in CHI else 'B0'; c=CHI[(g0,ten)][0]; w=nang(g0,ten); a=np.deg2rad(g)*w; e=q-c; q=c+np.c_[e[:,0]*np.cos(a)-e[:,1]*np.sin(a),e[:,0]*np.sin(a)+e[:,1]*np.cos(a)]
    h=np.clip((day-q[:,1])/900,0,2); d=dict(D_); p=q.copy(); p[:,0]+=np.tan(np.deg2rad(nghieng))*900*h**1.35+sang*np.clip(h/.6,0,1); p[:,1]+=nhun*np.clip(h/.55,0,1); 
    for (c,t0,t1,g) in goc.values():
        w=ss(t0,t1,-(q[:,1]-c[1])); a=np.deg2rad(g)*w; c=np.array([c[0]+np.interp(c[1],q[::50,1][np.argsort(q[::50,1])],p[::50,0][np.argsort(q[::50,1])]-q[::50,0][np.argsort(q[::50,1])]),c[1]+nhun]); e=p-c; co,si=np.cos(a),np.sin(a); p=c+np.c_[e[:,0]*co-e[:,1]*si,e[:,0]*si+e[:,1]*co]
    rai(F,(p-np.array([D_['h'][0],day]))*k+np.array([x,dat]),D_['C'],D_['A'])
XKK=float(tai(PK,2.3)[0]); XPP=float(tai(PD_,2.3)[0]); XBB=float(tai(PB,2.0)[0])
KB=[('k1',1.70,(130,1146),-150),('k2',tK+.0,(160,1168),-150),('k3',9.58,(300,1136),None),('k4',99,(320,1200),None)]
XK2=float((330-160)*KKs*SK)                              # khoảng cách hai giày ở dáng 2
def ve_koul5(F,t):
    """lùi, khựng, né, ngoái: mỗi lần đổi dáng có một giày đứng yên"""
    if t>3.3: return
    n,_,c,dx=next(k for k in KB if t<k[1]); x0=XKK+troi(t,1.)-235; x=x0+(dx if dx is not None else dx_()); KH[n]['h']=np.array(c,'f8')*KKs; day=c[1]*KKs
    mid={'k1':(290,60),'k2':(245,20),'k3':(190,0),'k4':(220,0)}[n]; xm=x+(mid[0]-c[0])*KKs*SK; bongdo(F,xm,2146,190,22,.6); bongdo(F,xm-10,2143,95,12,.5)
    ng=dict(k1=em(t,(0,3),(1.3,1),(1.70,-4),(9,-4)),k2=em(t,(1.70,5),(tK,-3),(9,-3)),k3=em(t,(0,-4),(tK,-4),(2.32,4),(2.58,-1),(9,-1)),k4=em(t,(0,4),(2.58,4),(2.85,-1),(9,-1)))[n]
    nh=dict(k1=8*np.sin(t*9)*(t<1.6),k2=em(t,(1.7,0),(2.0,20),(9,20)),k3=em(t,(0,26),(tK,26),(2.4,4),(9,4)),k4=em(t,(0,14),(2.58,14),(2.8,0),(9,0)))[n]
    dung(F,n,x,2144,day,ng+.6*np.sin(t*4.1),3*np.sin(t*4.1+.6),{},nhun=nh)
def dx_(): return -150+XK2
def ve_dong5(F,t):
    x=XPP+troi(t,PD)+(290 if t>3.3 else 0); bongdo(F,x,2090,88,13,.6)
    dung(F,'P',x,2090,2060,em(t,(0,-1),(1.9,-2),(tK,1),(T_D,2),(T_D+.25,-3),(9,-3))+1.0*np.sin(t*3.3),5*np.sin(t*3.3+.5),dict(dau=((1345,1010),-10,70,em(t,(0,-5),(1.9,-6),(tK,4),(T_D,2),(T_D+.2,17),(9,15))+1.5*np.sin(t*4))),nhun=em(t,(0,0),(tK,-5),(T_D,0),(T_D+.2,24),(9,20))+3*np.sin(t*6))
def ve_bou5(F,t):
    O=np.array([XBB+troi(t,PG)-150*float(ss(1.99,2.42,t)),0]); b=bong(t); g=float(np.clip(((b[0]-O[0])/330) if b else 1.6,-2.2,2.2)); i=int(round((g+2.2)/4.4*6)); u=ss(1.99,2.42,t); buoc=np.sin(np.pi*2*u)*(0<u<1); bongdo(F,O[0],2006,125,13,.6)
    dung(F,f'B{i}',O[0],2014-abs(buoc)*9,2046,-5*np.sin(np.pi*u)+1.2*np.sin(t*4.6),7*np.sin(t*4.6),dict(dau=((156,1590),0,50,float(np.clip(g*3,-6,6)))),nhun=9+7*np.sin(t*9.2)*(1-u)+10*u,chi_=dict(tayP=em(t,(0,4),(1.9,8),(2.3,34),(2.8,26),(3.5,0),(9,0))+4*np.sin(t*5),tayT=-em(t,(0,4),(1.9,8),(2.3,34),(2.8,26),(3.5,0),(9,0))+4*np.sin(t*5)))
mk3.ve_koul,mk3.ve_dong,mk3.ve_bou=ve_koul5,ve_dong5,ve_bou5
