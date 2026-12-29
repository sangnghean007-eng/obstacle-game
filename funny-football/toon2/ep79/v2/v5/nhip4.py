chi('R1','ong',(385,1130),(250,1100),[(400,1070),(400,1190),(330,1250),(20,1290),(20,970),(300,1010)],-10,70)
for _n,_dx in(('R1',0),('R2',0),('R3',0),('R4',0)): 
    _x,_y={'R1':(400,430),'R2':(400,440),'R3':(400,440),'R4':(400,430)}[_n]
chi('R1','tay',(370,430),(170,560),[(390,360),(330,560),(250,700),(200,860),(20,860),(20,600),(200,380)],-10,90)
chi('R2','tay',(430,440),(260,560),[(440,370),(400,560),(330,700),(320,890),(180,890),(180,560),(300,390)],-10,90)
chi('R5','tay',(520,490),(300,760),[(600,420),(590,575),(470,610),(330,880),(130,890),(130,690),(400,440)],0,110)
chi('K2','taytrai',(1290,320),(1370,240),[(1270,230),(1290,390),(1440,360),(1460,30),(1300,20)],-25,95)
chi('K2','goi',(1330,600),(1600,640),[(1330,400),(1390,640),(1440,1000),(1700,1000),(1700,420),(1500,400)],10,150)
chi('K2','tru',(1290,820),(1200,1200),[(1190,780),(1400,700),(1400,900),(1300,1500),(1000,1500),(1100,1150)],0,170)
chi('K4','da',(620,790),(740,200),[(480,700),(500,560),(640,20),(860,20),(860,260),(740,560),(700,680),(620,720)],60,230)
chi('K4','tay',(190,960),(150,1300),[(120,950),(270,1000),(260,1400),(60,1400)],0,90)
chi('K5','da',(1560,1040),(1700,520),[(1440,900),(1450,700),(1640,320),(1830,330),(1800,600),(1640,830),(1600,900)],80,260)
chi('K5','da2',(1640,960),(1840,740),[(1630,860),(1840,600),(1960,600),(1960,840),(1700,960)],20,160); SAU.add(('K5','da2'))
_h5=cv2.cvtColor(np.clip(KH['R5']['C'],0,255).astype('u1')[None],cv2.COLOR_BGR2HSV)[0]; _q=KH['R5']['p']; nang('R5','tay')[~(((_h5[:,0]<17)&(_h5[:,1]>70))|((_h5[:,0]>98)&(_h5[:,0]<125)&(_h5[:,1]>120)))&(_q[:,1]>555)&(_q[:,0]>370)]=0
T_N,T_G=1.88,2.413                                        # bật lên, chạm đất
G_=9.81*PPM
nn=lambda t,*k:float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
em=lambda t,*k:float(ek(t,k))
_h=KH['K4']; HC=CH-(np.array([722.,120.])-_h['h'])*S0                      # hông lúc chạm bóng
MUI=float(HC[0]+30)                                      # mũi chân trụ lúc bật
def neo(n,src,wx,wy,rot):
    """hông ở đâu để điểm src của tranh đứng yên tại (wx,wy)"""
    d=KH[n]; return np.array([wx,wy])-Rq(rot)@((np.array(src,'f8')-d['h'])*d['k'])
DAT=GY-14
# chân chạm cỏ: R2,R3 mũi trái; R1 cả bàn phải; R5 bàn trước
def tu(t):
    """(tranh, hông, xoay, chi)"""
    if t<1.36:
        X5=neo('R5',(830,1555),MUI,DAT,-4)[0]
        if t<1.0:                                         # đẩy chân sau
            A=X1-1045
            if t<.90: r=nn(t,(.80,-3),(.90,2)); return 'R2',neo('R2',(150,1590),A,DAT,r),r,dict(tay=nn(t,(.80,8),(.90,2)))
            r=nn(t,(.90,-2),(1.0,3)); return 'R3',neo('R3',(110,1605),A,DAT,r),r,{}
        if t<1.14:                                        # bay
            a=neo('R4',(110,1560),X1-1045,DAT,2); b=neo('R1',(420,1575),X1,DAT,-7); p=(t-1.0)/.14; return 'R4',a+(b-a)*p*.95+np.array([0,-190*p*(1-p)]),2-5*p,{}
        r=nn(t,(1.14,-7),(1.30,9)); h=neo('R1',(420,1575),X1,DAT,r)
        if t>1.29: p=(t-1.29)/.07; h=h+np.array([130*p,-14*np.sin(np.pi*p)]); r=9-8*p
        return 'R1',h,r,dict(ong=nn(t,(1.14,-14),(1.36,24)),tay=nn(t,(1.14,10),(1.36,-18)))
    if t<1.70:
        p=(t-1.36)/.34; r=em(t,(1.36,-5),(1.52,2),(1.70,5)); sy=em(t,(1.36,1.),(1.54,.955),(1.70,1.)); h=neo('R5',(830,1555),MUI,DAT,r); d=KH['R5']; h=np.array([h[0],DAT-(DAT-h[1])*sy]); return 'R5',h,r,dict(tay=em(t,(1.36,14),(1.52,18),(1.70,-22)),_sy=sy)
    if t<1.985:
        r=em(t,(1.70,-4),(1.88,-14),(1.985,-32),(2.1,-36))
        g=dict(taytrai=em(t,(1.70,34),(1.86,6),(1.95,0)),goi=em(t,(1.70,26),(1.88,2),(1.985,-4)),tru=em(t,(1.70,0),(1.88,0),(1.985,-26)))
        return 'K2',(neo('K2',(1130,1462),MUI,DAT,r) if t<T_N else bay(t)),r,g
    if t<2.09: return 'K3',bay(t),nn(t,(1.985,5),(2.09,-5)),{}
    if t<T_G: r=nn(t,(2.09,6),(tK,0),(T_G,-5)); return 'K4',bay(t),r,dict(da=em(t,(2.09,30),(tK-.01,0),(2.28,-10),(T_G,-4)),tay=em(t,(2.09,0),(2.2,4),(T_G,38)))
    r=em(t,(T_G,-10),(2.52,-3),(2.62,3),(2.75,2)); q=em(t,(T_G,0),(2.47,16),(2.55,-6),(2.64,0),(2.75,0)); return 'K5',HD+np.array([em(t,(T_G,0),(2.75,30)),q]),r,dict(da=em(t,(T_G,-14),(2.55,4),(2.75,16)),da2=em(t,(T_G,-8),(2.55,3),(2.75,12)))
HN=neo('K2',(1130,1462),MUI,DAT,-14)                       # hông lúc rời đất
def bay(t):
    """rơi tự do qua điểm chạm bóng"""
    T=tK-T_N; vy=(HC[1]-HN[1]-.5*G_*T*T)/T; u=t-T_N; return np.array([HN[0]+(HC[0]-HN[0])*u/T,HN[1]+vy*u+.5*G_*u*u])
HD=np.array([bay(T_G)[0]+10,GY-6-KH['K5']['k']*(1312-KH['K5']['h'][1])])
X1=float(neo('R5',(830,1555),MUI,DAT,-5)[0]-255-(neo('R1',(420,1575),0,DAT,9)[0]))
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
def ve_koul5(F,t):
    if t>3.3: return
    x=XKK+troi(t,1.)-235; bongdo(F,x+10,2146,190,22,.6); bongdo(F,x-20,2143,95,12,.5)
    dung(F,'KK',x,2144,2100,em(t,(0,-6),(1.55,-6),(1.85,0),(tK,7),(2.4,4),(2.7,5.5),(9,1))+.7*np.sin(t*4.1),4*np.sin(t*4.1+.6),dict(dau=((1200,800),-10,60,em(t,(0,4),(1.7,3),(tK,-7),(2.6,-10),(9,-6)))),nhun=em(t,(0,0),(1.7,0),(tK,34),(2.45,8),(9,0))+3*np.sin(t*5),chi_=dict(tay=em(t,(0,-4.5),(1.5,-4.5),(1.85,-2),(tK,0),(2.4,-1),(2.7,-4.5),(9,0))))
def ve_dong5(F,t):
    x=XPP+troi(t,PD)+(290 if t>3.3 else 0); bongdo(F,x,2090,88,13,.6)
    dung(F,'P',x,2090,2060,em(t,(0,-1),(1.9,-2),(tK,1),(T_D,2),(T_D+.25,-3),(9,-3))+1.0*np.sin(t*3.3),5*np.sin(t*3.3+.5),dict(dau=((1345,1010),-10,70,em(t,(0,-5),(1.9,-6),(tK,4),(T_D,2),(T_D+.2,17),(9,15))+1.5*np.sin(t*4))),nhun=em(t,(0,0),(tK,-5),(T_D,0),(T_D+.2,24),(9,20))+3*np.sin(t*6))
def ve_bou5(F,t):
    O=np.array([XBB+troi(t,PG)-150*float(ss(1.99,2.42,t)),0]); b=bong(t); g=float(np.clip(((b[0]-O[0])/330) if b else 1.6,-2.2,2.2)); i=int(round((g+2.2)/4.4*6)); u=ss(1.99,2.42,t); buoc=np.sin(np.pi*2*u)*(0<u<1); bongdo(F,O[0],2006,125,13,.6)
    dung(F,f'B{i}',O[0],2014-abs(buoc)*9,2046,-5*np.sin(np.pi*u)+1.2*np.sin(t*4.6),7*np.sin(t*4.6),dict(dau=((156,1590),0,50,float(np.clip(g*3,-6,6)))),nhun=9+7*np.sin(t*9.2)*(1-u)+10*u,chi_=dict(tayP=em(t,(0,4),(1.9,8),(2.3,34),(2.8,26),(3.5,0),(9,0))+4*np.sin(t*5),tayT=-em(t,(0,4),(1.9,8),(2.3,34),(2.8,26),(3.5,0),(9,0))+4*np.sin(t*5)))
mk3.ve_koul,mk3.ve_dong,mk3.ve_bou=ve_koul5,ve_dong5,ve_bou5
