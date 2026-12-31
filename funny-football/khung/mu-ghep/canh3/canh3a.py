"""Cảnh 3a (2,3 giây): Reinildo quàng cổ, siết, buông; Maguire bật thẳng, chững, đổ như cây, nằm sấp. python3 canh3a.py anh 0 .5 | i/n"""
import sys,os; L='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/'; sys.path[:0]=['/tmp/c3','/tmp/cd',L+'nen']; os.environ['KHAN']=L+'nen/khan-gia/khan-lo.png'; os.environ['BIEN']='0'
from ghep import *; from san3 import San
C='/tmp/c3/'; FPS=24; GIAY=2.3; HOR,CAO=960,1.3; SM=521; F0=SM/1108.; PW,Q=2340,1.5            # nền rộng PW, vẽ gấp Q
def tranh(f): a=cv2.imread(C+f+'.png',-1).astype(np.float32); return np.dstack([a[...,:3]*a[...,3:]/255,a[...,3]])
A1,A1k,TAY,A2,DO_,R3,SAP=[tranh(f) for f in ('x_c1','x_c1khong','x_c1tay','x_c2','x_do','x_r3','x_sap')]
px=lambda *P: np.float32([[x/.42,y/.42] for x,y in P]); px2=lambda *P: np.float32([[(x-555)/.42,y/.42] for x,y in P])
# điểm khớp chung hai dáng: 24 điểm Maguire rồi 21 điểm Reinildo
K1=px((185,20),(170,168),(139,107),(237,108),(222,226),(50,250),(36,325),(335,235),(355,325),(22,395),(355,390),(45,565),(285,575),(85,470),(268,470),(68,622),(165,540),(285,620),(122,680),(235,680),(115,860),(248,862),(30,910),(258,935), (92,165),(200,270),(365,30),(365,187),(410,118),(313,90),(370,208),(495,215),(522,312),(532,380),(490,565),(463,465),(485,608),(378,540),(300,620),(445,660),(330,660),(480,840),(340,840),(485,930),(285,905))
K2=px2((925,20),(910,170),(872,90),(966,122),(940,215),(740,200),(712,245),(1015,225),(1032,330),(655,350),(1025,400),(645,485),(930,565),(735,415),(915,458),(676,545),(795,510),(905,598),(712,610),(830,640),(660,780),(787,810),(580,845),(805,885), (812,130),(935,258),(1095,40),(1060,200),(1127,140),(1030,95),(1080,208),(1195,225),(1215,290),(1245,365),(1250,515),(1128,435),(1165,572),(1040,520),(925,575),(1145,625),(955,625),(1185,795),(958,795),(1210,880),(880,862))
O1,O2,OD,OR=np.float32([614,2226]),np.float32([655,2107]),np.float32([620,2221]),np.float32([788-905,2262])
W1,W2=K1-O1,K2-O2; iR=np.arange(24,45)
def ha(W,k=.945):                                                          # hạ Reinildo còn đúng chiều cao, giữ tay quàng
    W=W.copy(); g=W[iR]; g2=g.copy(); g2[:,1]=-20+(g[:,1]+20)*k; g2[:2]=g[:2]; W[iR]=g2; return W
W1,W2=ha(W1),ha(W2)
def tps(P,V):                                                              # V(P) nội suy trơn
    n=len(P); r=lambda a,b:np.linalg.norm(a[:,None]-b[None],axis=2); U=lambda d:d*d*np.log(d+1e-6); K=U(r(P,P)/1000)+np.eye(n)*2e-3; X=np.c_[np.ones(n),P/1000]; Z=np.zeros((3,3)); S=np.linalg.solve(np.block([[K,X],[X.T,Z]]),np.r_[V,np.zeros((3,2))]); return lambda q:(U(r(q,P)/1000)@S[:n]+np.c_[np.ones(len(q)),q/1000]@S[n:])
class May:                                                                 # khung hình: tâm (cx,cy) trên nền, phóng z
    def __init__(s,cx,cy,z,x0): s.c=(cx,cy,z); s.x0=x0; s.gy=HOR+CAO*SM; s.f=F0*z
    def tg(s,U,V): return ((U-540)/s.c[2]+s.c[0]-s.x0)/F0,((V-960)/s.c[2]+s.c[1]-s.gy)/F0
    def mh(s,x,y): return ((x*F0+s.x0)-s.c[0])*s.c[2]+540,((y*F0+s.gy)-s.c[1])*s.c[2]+960
def ve_lop(O,im,ham,cam,hop):
    """ham: điểm thế giới -> điểm ảnh nguồn; hop: khung bao thế giới"""
    x0,y0=cam.mh(hop[0],hop[1]); x1,y1=cam.mh(hop[2],hop[3]); x0,y0=max(0,int(x0)//8*8),max(0,int(y0)//8*8); x1,y1=min(1080,int(x1)+9),min(1920,int(y1)+9)
    if x1<=x0+8 or y1<=y0+8: return
    gx=np.arange(x0,x1+8,8); gy=np.arange(y0,y1+8,8); U,V=np.meshgrid(gx,gy); X,Y=cam.tg(U.astype(float),V.astype(float)); q=ham(np.c_[X.ravel(),Y.ravel()]).astype(np.float32); m=q.reshape(U.shape+(2,))
    u,v=np.meshgrid((np.arange(x0,x1)-x0)/8,(np.arange(y0,y1)-y0)/8); M=cv2.remap(m,u.astype('f4'),v.astype('f4'),1); s=cv2.GaussianBlur(im,(0,0),max(.01,.33/cam.f)) if cam.f<.75 else im
    p=cv2.remap(s,M[...,0],M[...,1],1,borderMode=cv2.BORDER_CONSTANT); R=O[y0:y1,x0:x1]; a=p[...,3:]/255; R[:]=R*(1-a)+p[...,:3]
def xoay(P,tam,g): r=np.deg2rad(g); d=P-tam; return tam+np.c_[d[:,0]*np.cos(r)-d[:,1]*np.sin(r),d[:,0]*np.sin(r)+d[:,1]*np.cos(r)]
nay=lambda x: 1-np.exp(-5*x)*np.cos(9*x)                                   # tới rồi vượt nhẹ
def dang(t):                                                               # điểm khớp của cặp ở thời điểm t (0,3..1,06)
    s=float(np.interp(t*24,[9.5,10,11,12,13,14,15,17,20],[0,.08,.24,.45,.70,.93,1.07,1.02,1.])); T=W1+(W2-W1)*s
    d=sum(q*np.exp(-((t-c)/.04)**2) for c,q in ((.09,16),(.25,20),(.40,24))); n_=sum(np.exp(-((t-c)/.05)**2) for c in (.0,.17,.325)); T=T.copy(); T[:9,1]+=d; T[24:27,1]+=.4*d; T[25]+=np.float32([10,-52])*n_; T[24]+=np.float32([-6,-20])*n_; T[9:11,0]+=.3*d                               # tay đập xuống, Maguire lún
    k=float(muot(t,.6,1.0)); r=np.sin(t*34)*k; h=np.clip(-T[:,1]/2100,0,1); T[:,0]+=(46*k+7*r)*h**1.4; T[[9,11]]+=np.float32([[-34,-60],[-70,-150]])*k*(1+.25*np.sin(t*21)); T[[10,12],0]+=18*k*np.sin(t*23)
    return T
import xuong as XG_
K_DO=dict(N=(463,400),D=(463,180),sX=(190,520),eX=(120,890),wX=(95,1235),gX=(95,1320),sG=(770,520),eG=(830,890),wG=(790,1235),gG=(780,1320),hX=(325,1190),hG=(585,1190),kX=(316,1580),kG=(628,1580),aX=(295,2035),aG=(684,2057),tX=(130,2140),tG=(690,2210))
Q_M=dict(N=(761,379),D=(885,185),sX=(494,494),eX=(321,802),wX=(255,1090),gX=(267,1152),sG=(1049,535),eG=(1062,905),wG=(967,1234),gG=(913,1317),hX=(494,1111),hG=(790,1152),kX=(362,1461),kG=(720,1502),aX=(288,1893),aG=(625,1934),tX=(103,2058),tG=(584,2100))
K_R3=dict(N=(598,576),D=(606,376),sX=(322,612),eX=(106,576),wX=(142,288),gX=(195,155),sG=(792,630),eG=(1036,620),wG=(983,332),gG=(947,199),hX=(372,1284),hG=(637,1284),kX=(359,1638),kG=(704,1638),aX=(359,2036),aG=(757,2058),tX=(239,2169),tG=(784,2249))
Q_R=dict(N=(1296,432),D=(1267,206),sX=(1062,452),eX=(760,430),wX=(930,640),gX=(990,700),sG=(1480,490),eG=(1625,782),wG=(1880,985),gG=(1950,1045),hX=(1049,1173),hG=(1337,1173),kX=(1008,1481),kG=(1420,1481),aX=(967,1913),aG=(1564,1934),tX=(823,2016),tG=(1584,2078))
BUONG,HET=1.0,1.21                                                         # tay rời cổ .. hai người đứng rời
def goc_(Q): Q={k:np.array(v,float) for k,v in Q.items()}; Q['H']=(Q['hG']+Q['hX'])/2; return {c:(np.arctan2(*(Q[c]-Q[p])[::-1]),np.hypot(*(Q[c]-Q[p]))) for c,p in XG_.CHA.items()}
import tachdo; TM_=XG_.Tranh(C+'x_do.png',K_DO,1000.,le=0); TR_=tachdo.tachr(XG_.Tranh(C+'x_r3.png',K_R3,1000.,le=0,cung=6)); LE_=700
def uonxuong(T,Kn,Qa,k,duong=None):                                         # ảnh T uốn từ dáng Qa (k=0) về dáng gốc (k=1), lề LE_
    A,B=goc_(Qa),goc_(Kn); G={}
    for c in A:
        kk=k[c] if c in k else k['']; d=(B[c][0]-A[c][0]+np.pi)%(2*np.pi)-np.pi
        if duong and c in duong and d*duong[c]<0: d+=2*np.pi*duong[c]
        G[c]=(A[c][0]+d*kk,(B[c][1]+(A[c][1]-B[c][1])*(1-kk)*(.9 if c in('N','D') else .3))/1000)
    Q=XG_.dungxuong(G,(0,0),1000.); d=np.array(Kn['aG'],float)-Q['aG']; O=np.zeros((T.h+300,T.w+2*LE_,4),np.float32); XG_.ve(O[...,:],T,{a:b+d+(LE_,150) for a,b in Q.items()},1000.); return O
def nghieng(t):                                                            # góc Maguire sau khi được buông (độ, âm = sang trái)
    if t<1.36: u=t-1.10; return -9*np.exp(-11*max(u,0))*np.cos(17*max(u,0))*float(muot(t,BUONG,1.12))-.6
    u=(t-1.36)/.54; return -.6-75*u**2.4
T_DOI=1.90; CHAM=2.02; TRU=np.float32([-505,-28])                            # đổi sang nằm sấp; chạm cỏ; mũi giày trái
NGA=[(1.36,{}),(1.47,dict(N=-9,sX=-9,sG=-9,D=-3,eX=34,wX=52,gX=52,eG=-30,wG=-46,gG=-46,kX=14,aX=-10,kG=12,aG=-10)),   # khuỵu gối, tay quờ
 (1.66,dict(N=-34,sX=-34,sG=-34,D=-22,eX=50,wX=66,gX=60,eG=34,wG=52,gG=52,kX=44,aX=-34,kG=38,aG=-38)),
 (1.80,dict(N=-62,sX=-62,sG=-62,D=-40,eX=22,wX=34,gX=30,eG=16,wG=30,gG=30,kX=40,aX=-66,kG=30,aG=-70,tX=-50,tG=-55)),        # gối chạm cỏ, hai tay chống
 (1.90,dict(N=-80,sX=-76,sG=-76,D=-48,eX=26,wX=50,gX=60,eG=20,wG=46,gG=56,kX=14,aX=-84,kG=4,aG=-88,tX=-70,tG=-72))]
import tachdo; TN_=tachdo.tach(XG_.Tranh(C+'x_do.png',K_DO,1000.,le=0,cung=9))
TNM_=tachdo.tach(XG_.Tranh(C+'x_do_meu.png',K_DO,1000.,le=0,cung=9))
def nga(O,cam,t):
    for (a,A),(b,B) in zip(NGA,NGA[1:]):
        if t<=b: k=(t-a)/(b-a); k=k*k*(3-2*k) if a<1.4 else k; D={c:A.get(c,0)*(1-k)+B.get(c,0)*k for c in set(A)|set(B)}; break
    else: D=NGA[-1][1]
    pm=1000*cam.f; Q=XG_.dungxuong(TN_.goc(),(0,0),pm,{c:(v,1.) for c,v in D.items()}); day=max(max(Q['aX'][1],Q['aG'][1])+.15*pm,max(Q['kX'][1],Q['kG'][1])+.085*pm,max(Q['gX'][1],Q['gG'][1])+.05*pm)
    x,y=cam.mh(K_DO['aX'][0]-OD[0],0); k=float(muot(t,1.6,1.9)); x-=k*160*cam.f; d=np.array((x-Q['aX'][0],y-day)); Q={a:b+d for a,b in Q.items()}; XG_.ve(O,TN_ if t<1.56 else TNM_,Q,pm); return Q
def maguire(O,cam,t):
    if 1.36<=t<T_DOI: nga(O,cam,t); return
    if t<T_DOI:
        g=nghieng(t); u=float(np.clip((t-1.36)/.54,0,1)); ng=1-.17*u**3; to=1+.10*u**3; tay=-16*np.sin(np.clip((t-1.1)/.26,0,1)*np.pi)-30*u**2
        tam=TRU if g<-.6 else np.float32([0,-20])
        def ham(q):
            p=xoay(q,tam,-g); p=np.c_[tam[0]+(p[:,0]-tam[0])/to,tam[1]+(p[:,1]-tam[1])/ng]
            for vx,sg in ((-540,1),(215,-1)):                               # hai tay trễ theo thân
                k=np.clip((p[:,1]+1500)/500,0,1); w=k*(1-np.clip((p[:,1]+790)/80,0,1))*np.clip((( -430-p[:,0]) if sg>0 else (p[:,0]-72))/45,0,1); p=np.c_[p[:,0]+w*tay*(3.0 if sg>0 else .8),p[:,1]]
            return p+OD
        if t<HET:
            k=float(muot(t,BUONG-.02,HET-.04)); im=uonxuong(TM_,K_DO,Q_M,{'':k,'D':min(1,k*1.2)}); ve_lop(O,im,lambda q:ham(q)+np.float32([LE_,150]),cam,(-2700,-2500,1200,240)); return
        ve_lop(O,DO_,ham,cam,(-2700,-2500,1200,240)); return
    k=1.42; g=27*(1-float(np.clip((t-T_DOI)/(CHAM-T_DOI),0,1)))**.9 if t<CHAM else 0; u=t-CHAM; y=0; dep=0
    if u>0: y=-62*np.sin(np.pi*min(u/.13,1))*(u<.13)-16*np.sin(np.pi*np.clip((u-.13)/.08,0,1)); dep=.10*np.exp(-u/.03)+.05*np.exp(-((u-.15)/.03)**2)
    tr=np.float32([1190,640]); ch=TRU+(70,30)
    gd=3.2*np.sin((t-CHAM)*15)*float(muot(t,CHAM+.05,CHAM+.15))
    def ham(q):
        p=xoay(q-(0,y),ch,-g); p=(p-ch)/k; p[:,1]/=1-dep; p[:,0]/=1+dep*.5; p=p+tr; w=(1-muot(p[:,1],395,450))*(1-muot(p[:,0],500,560)); return p+(xoay(p,np.float32([440,430]),-gd)-p)*w[:,None]
    ve_lop(O,SAP,ham,cam,(-2700,-2200,400,420))
def rein(O,cam,t):
    u=max(0,t-HET+.03); g=-3*np.exp(-9*u)*np.sin(14*u); z=.945*(1+.03*np.exp(-9*u)*np.sin(20*u)); sau=float(muot(t,1.5,2.1)); tam=np.float32([700,-20])
    def ham(q):
        p=xoay(q-(26*sau,0),tam,-g-2.5*sau); p=tam+(p-tam)/z
        w=np.clip((-1480-p[:,1])/260,0,1); return np.c_[p[:,0]+w*7*np.sin(t*19),p[:,1]]+OR
    if t<HET:
        k=float(muot(t,BUONG-.02,HET-.05)); e=float(muot(t,BUONG+.03,HET)); im=uonxuong(TR_,K_R3,Q_R,{'':k,'eX':min(1,k*1.3),'wX':e,'gX':e,'wG':e,'gG':e,'eG':e},{'wX':1,'gX':1,'wG':-1,'gG':-1}); ve_lop(O,im,lambda q:ham(q)+np.float32([LE_,150]),cam,(-900,-2600,1500,240)); return
    ve_lop(O,R3,ham,cam,(-400,-2500,1500,240))
def cap(O,cam,t):
    H=(-1200,-2500,1500,240)
    T=dang(t); a=(t*24<12.5); f=tps(T,(K1 if a else K2)); ve_lop(O,A1 if a else A2,f,cam,H)
def ghep1(lun): T=W1.copy(); T[:4,0]+=lun; return tps(T,K1)
# --- nền
PL=C+'nen3a_5.png'; S=San((10,7.6,1.3),(-9,-.6,1.3),30,W=int(PW*Q),H=int(1920*Q),ss=1)
if not os.path.exists(PL): cv2.imwrite(PL,S.ve(khung=False)[...,::-1]); cv2.imwrite(PL[:-4]+'g.png',S.ve()[...,::-1])
N=cv2.imread(PL); NG=cv2.imread(PL[:-4]+'g.png'); GM=(np.abs(NG.astype(int)-N).max(2)>1)[...,None]; YK=int(968*Q); K=N[:YK].copy(); hh,ww=K.shape[:2]
r_=np.random.default_rng(6); lu=lambda lo,hi: cv2.resize(r_.uniform(lo,hi,(YK//70+2,ww//65+2)).astype('f4'),(ww,YK),interpolation=cv2.INTER_CUBIC); PH,TS,BD=lu(0,6.28),lu(5,9),lu(2.,6.); UX,VY=np.meshgrid(np.arange(ww,dtype='f4'),np.arange(YK,dtype='f4')); MEP=(np.clip((YK-VY)/40,0,1)*np.clip((VY-505*Q)/60,0,1)).astype('f4')                               # chỉ khán đài dưới, ban công và đèn đứng yên
def nen(t): n=N.copy(); hung=.55; n[:YK]=cv2.remap(K,UX,(VY+MEP*BD*hung*np.sin(TS*t+PH)).astype('f4'),1,borderMode=cv2.BORDER_REPLICATE); return np.where(GM,NG,n).astype('f4')
def phu_(f,chan,cao,X,sm,sgn,hop,tam):
    P=Nguoi(C+f+'.png',chan,cao,1.83,lambda t:dict(dau=sgn*(3*np.sin(t*2)+13*float(muot(t,1.55,2.0))),dua=sgn*(1.5*np.sin(t*3.1)-4*float(muot(t,1.9,2.02))),vai=0),tho=(170,500,.008,1.1),dua=(chan[0],chan[1]-10,chan[1]-160,chan[1]-20),dau=dict(tam=tam,hop=hop,mep=14)); return P,X,sm
PHU=[phu_('p2',(215,1015),1000,880,300,1,(105,-20,240,160),(170,185)),phu_('p1b',(265,985),975,1215,250,-1,(150,-20,310,150),(230,175)),phu_('p3b',(270,985),975,1350+390,235,-1,(240,-20,440,170),(350,190))]
X0=1350
def camera(t):
    k=float(muot(t,1.36,1.90)); g=float(muot(t,0,1.2)); cx=1460+20*g+(800-1480)*k; cy=1140-10*g+(1046-1130)*k; z=1.24+.08*g+(1.11-1.32)*k
    if t>CHAM: u=t-CHAM; cy-=11*np.exp(-u*13)*np.cos(u*60)
    return May(cx,cy,z,X0)
CO=[(r_.uniform(-1,1),r_.uniform(.35,1),r_.uniform(11,26),r_.uniform(0,6.28),r_.uniform(-9,9),r_.integers(3)) for _ in range(64)]
def co(O,cam,t,truoc):
    u=t-CHAM
    if u<=0: return
    for i,(a,b,l,ph,w,c) in enumerate(CO):
        if (i%3>0)!=truoc: continue
        x=-1330+a*900+a*900*u; y=(110 if truoc else -40)-b*2700*u+6600*u*u
        if y>150: y=150
        p=np.array(cam.mh(x,y)); d=np.array((np.cos(ph+w*u*3),np.sin(ph+w*u*3)))*l*cam.c[2]; Pp=np.int32([p-d,p+np.array((-d[1],d[0]))*.28,p+d,p-np.array((-d[1],d[0]))*.28])
        z=np.zeros((80,80),np.uint8); o0=(p-40).astype(int)
        if o0[0]<0 or o0[1]<0 or o0[0]>999 or o0[1]>1839: continue
        cv2.fillPoly(z,[Pp-o0.astype(np.int32)],255,cv2.LINE_AA); m=z[...,None]/255.; R=O[o0[1]:o0[1]+80,o0[0]:o0[0]+80]; R[:]=R*(1-m)+np.array(((40,112,72),(56,150,98),(74,178,128))[c],np.float32)*m
def bong(O,cam,D,k=.42):
    z=np.zeros((960,540),np.float32)
    for x,y,rx in D: a=cam.mh(x,y); cv2.ellipse(z,(int(a[0]/2),int(a[1]/2)),(max(1,int(rx*cam.f/2)),max(1,int(rx*cam.f*.16/2))),0,0,360,1.,-1)
    m=cv2.resize(cv2.GaussianBlur(z,(0,0),6),(1080,1920))[...,None]*k; O[:]=O*(1-m)+O*np.array((.3,.36,.28),np.float32)*m
def F(t):
    cam=camera(t); g=nen(t); cx,cy,z=cam.c; U,V=np.meshgrid(np.arange(1080,dtype='f4'),np.arange(1920,dtype='f4')); O=cv2.remap(g,(((U-540)/z+cx)*Q).astype('f4'),(((V-960)/z+cy)*Q).astype('f4'),1,borderMode=cv2.BORDER_REPLICATE)
    for P,X,sm in sorted(PHU,key=lambda p:p[2]):
        if 0: continue                                     # bị hai người che, chỉ hiện khi họ tách ra
        P.bong_co(O,X,HOR+CAO*sm,sm,cam.c,HOR); P.dat(O,X,HOR+CAO*sm,sm,cam.c,t)
    if t<BUONG:
        T=dang(t); bong(O,cam,[(T[22,0]+90,T[22,1]+20,190),(T[23,0],T[23,1]-5,130),(T[43,0],T[43,1]-5,130),(T[44,0]+90,T[44,1]+25,170)]); cap(O,cam,t)
    else:
        bong(O,cam,[(905+20,-12,130),(480,-75,170)]); rein(O,cam,t)
        if t<T_DOI: u=float(np.clip((t-1.36)/.54,0,1)); k_=float(muot(t,1.6,1.9)); bong(O,cam,[(-420-160*k_,-20,190),(0-160*k_,-10,150)]+([(-330-780*u,20*u,300+620*u)] if u>0 else []),.42)
        else: bong(O,cam,[(-1330,30,1000),(-1500,130,560)],.5)
        co(O,cam,t,False); maguire(O,cam,t); co(O,cam,t,True)
    return O.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='anh': cv2.imwrite('z.jpg',np.hstack([cv2.resize(F(float(x)),None,fx=.5,fy=.5,interpolation=3) for x in sys.argv[2:]]))
    else:
        i,n=map(int,sys.argv[1].split('/')); os.makedirs('f3a',exist_ok=True)
        for k in range(i,round(GIAY*FPS),n): cv2.imwrite(f'f3a/{k:04d}.png',F(k/FPS))
