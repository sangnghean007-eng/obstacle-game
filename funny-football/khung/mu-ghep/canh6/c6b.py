from nv6 import *
S=San2('6b_v2',(.6,27,3.7),(-.2,3,-1.75),40,khan='lo',nhan=3); S.dongkhan(S.p((0,-7,1.3))[1]-6)
CAM=np.array((.6,27.)); V=(np.array((-.2,3.))-CAM); V/=np.hypot(*V); R=np.array((V[1],-V[0]))
GIAY=1.5; SUT=.46; CAN=1.02
bc=T6('sunderland-canh6b_5',G=5,thu='XTG',thutu=((11,12,13),(8,9,10),(0,1))); b0=T6('them-dang_4',G=5,thu='XTG'); b1=T6('bruno-phat-den_6',G=5,thu='XTG',thutu=((11,12,13),(8,9,10),(0,1))); b2,b3,b4=[T6(f'danh-dau-sut-sau_{i}',G=5,thu='XTG',thutu=((11,12,13),(8,9,10),(0,1))) for i in(4,5,6)]
CB=Chuoi([(0,b1),(.32,b1),(.43,bc,'n',.5),(.50,bc),(.64,b2,'m',.5),(.68,b2),(.86,b3,'m',.74),(1.08,b3),(1.36,b4,'m',.62),(2,b4)],them=lambda t:{'N':float(KH(t,[(0,4),(.3,0),(1.0,0),(1.15,-3),(1.36,0)])),'D':float(KH(t,[(.5,0),(.8,-4),(1.05,4),(1.3,0)])),
 'eG':float(KH(t,[(0,-42),(.27,0)])),'wG':float(KH(t,[(0,-55),(.27,0)])),'gG':float(KH(t,[(0,-50),(.27,0)])),'eX':float(KH(t,[(0,-14),(.27,0)])),'wX':float(KH(t,[(0,-30),(.27,0)])),'gX':float(KH(t,[(0,-30),(.27,0)])),'kX':float(KH(t,[(0,22),(.27,0)])),'aX':float(KH(t,[(0,85),(.27,0)])),'tX':float(KH(t,[(0,60),(.27,0)]))})
k0=T('roefs-2_2',G=5,thu='TXG'); k1=T6('cuu-thua_1',G=5,thu='XTG')
CK=Chuoi([(0,k0),(.52,k0),(.94,k1,'m',.42),(2,k1)],them=lambda t:{'H':0,'eX':5*np.sin(t*8)*(t<.55),'eG':-5*np.sin(t*8)*(t<.55),'wG':float(KH(t,[(.98,0),(1.06,-16),(1.3,0)]))})
f3=T6('sunderland-canh6_3',G=5,thu='XTG'); r1,r2,r3=[T6(q,G=5,thu='XTG') for q in('sunderland-canh6_1','sunderland-canh6b_1','sunderland-canh6_4')]
def v3(t): u=muot(t,.45,1.05); return {'eG':10*np.sin(t*5),'wG':-10*u,'kG':5*np.sin(t*8)*(1-u),'kX':-5*np.sin(t*8)*(1-u),'D':10*u,'N':4*u}
C3=Chuoi([(0,f3),(3,f3)],them=v3)
C4=Chuoi([(0,r1),(.04,r1),(.25,r2,'m',.5),(.5,r3,'m',.5),(3,r3)],them=lambda t:{'eG':float(KH(t,[(.5,0),(.7,-10),(1.0,-24),(1.3,-18)])),'eX':float(KH(t,[(.5,0),(.75,8),(1.05,20),(1.3,14)])),'N':float(KH(t,[(.5,0),(.66,5),(1.0,-3)])),'D':float(KH(t,[(.5,0),(.95,8),(1.4,2)]))})
PB=lambda t:np.array(KH(t,[(0,(.80,20.95)),(.3,(.78,20.35)),(.5,(.76,20.2)),(.8,(.72,20.05)),(9,(.72,20.05))],'t'),float)
B0=np.array((*(PB(SUT)+R*.25+V*.30),.11)); TOP=np.array((-2.55,.55,2.42))
def pB(t):
    if t<SUT: q=B0.copy(); q[:2]-=V*0; return q
    k=(t-SUT)/(CAN-SUT)
    if k<=1: P=B0+(TOP-B0)*k; P[0]+=-1.5*np.sin(np.pi*k)*(1-.25*k); P[2]=.11+(TOP[2]-.11)*(1.45*k-.45*k*k); return P
    d=t-CAN; return TOP+np.array((-1.2*d,-3.6*d,5.0*d-5*d*d))
def cam(t):
    z=float(KH(t,[(0,1.02),(.45,1.04),(1.0,1.14),(1.5,1.12)])); cy=float(KH(t,[(0,980),(.45,975),(1.0,935),(1.5,940)])); cx=float(KH(t,[(0,540),(.45,541),(1.02,562),(1.5,560)])); s=max(0,1-(t-CAN)/.14)*(t>=CAN)*5; return cx+s*np.sin(t*90),cy+s*np.cos(t*70),z
def bchan(O,c,Q,P,hz):
    for a in 'GX':
        x=Q['t'+a][0]*.4+Q['a'+a][0]*.6; lo=max(0,hz-Q['a'+a][1]-.10); g=rakhung(S.p((*(P+R*x),0)),c); bongde(O,g[0],g[1],g[2]*.21,g[2]*.07,.75/(1+lo*6))
    g=rakhung(S.p((*P,0)),c); bongde(O,g[0],g[1],g[2]*.42,g[2]*.12,.32)
def vanach(O,c,t,nh):                                                               # miếng vải nách lót dưới lớp người, che chỗ hở khi tay đổi dáng
    if not(.73<t<.77 or 1.24<t<1.31): return
    z,_=dung_dat(CB,t); x,y,s=rakhung(S.p((*PB(t),z+nh)),c); G=CB.xuong(t)[1]; Q=dungxuong(G,(x,y),s,CB.them(t))
    for a in 'GX':
        sh,el=Q['s'+a],Q['e'+a]; d=Q['H']-Q['N']; v=np.array([sh+(Q['N']-sh)*.3,sh+(el-sh)*.32+d*.03,sh+(el-sh)*.2+d*.14,sh+(Q['N']-sh)*.18+d*.38,sh+(Q['N']-sh)*.45+d*.5]).astype(np.int32)
        m=np.zeros(O.shape[:2],np.uint8); cv2.fillPoly(m,[v],255); m=cv2.GaussianBlur(m,(0,0),5); m=np.where(m>127,255,0).astype(np.uint8); e=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),1.)[...,None]/255.; i=cv2.GaussianBlur(m,(0,0),1.)[...,None]/255.
        O[:]=O*(1-e)+np.array((22,16,18))*e; O[:]=O*(1-i)+np.array((44,40,214))*i
def F(t):
    c=cam(t); O=S.khung(S.nen(t,nhun=.5+1.5*float(muot(t,.5,.95))),c); B=pB(t); q=(.4,t*22,.3)
    def ng(C,P,b=0.): z,Q=dung_dat(C,t); z+=b; bchan(O,c,Q,np.array(P,float),z); nguoi(O,S,c,C,t,{'H':(*P,z)})
    # thủ môn: chạy đà rồi bay sang phải khung
    u=float(muot(t,.55,CAN)); K=(-1.74*u-.12*muot(t,CAN,1.3),.75); zK,Q=dung_dat(CK,t); zf=float(KH(t,[(.55,zK),(.8,1.22),(CAN,1.46),(1.2,1.05),(1.44,.36)])) if t>.55 else zK
    g=rakhung(S.p((K[0]-.1,K[1],0)),c); bongde(O,g[0],g[1],g[2]*(.45+.35*u),g[2]*.12,.45)
    if t>CAN: bong(O,S,c,B,q)
    nguoi(O,S,c,CK,t,{'H':(*K,zf)})
    ng(C3,(2.75-.3*float(muot(t,0,.7)),12.6)); ng(C4,(-1.35+1.0*float(KH(t,[(0,0),(.25,.5),(.5,.95),(.62,1)],'t')),13.6),.05*float(np.sin(np.pi*np.clip((t-.25)/.25,0,1))))
    if SUT<t<=CAN: bong(O,S,c,B,q)
    if t<=SUT+.0: pass
    nh=.05*float(np.sin(np.pi*np.clip((t-.02)/.2,0,1)))+.04*float(np.sin(np.pi*np.clip((t-.66)/.24,0,1)))
    if t<=SUT+.09: bong(O,S,c,B,(.3,.4,.2))
    vanach(O,c,t,nh); ng(CB,PB(t),nh); return O
if __name__=='__main__':
    a=sys.argv[1]
    if a=='b': bang(F,[float(x) for x in sys.argv[2:]] or [k*GIAY/20 for k in range(21)],'/tmp/c6/z.jpg',cot=7,rong=285)
    else: i,n=map(int,a.split('/')); xuat(F,GIAY,'6b',i,n)
