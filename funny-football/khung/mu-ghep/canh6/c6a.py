from nv6 import *
A=np.radians(36); CAM=(9,-2.2,.75)
S=San2('6a_v3',CAM,(9-10*np.cos(A),-2.2+10*np.sin(A),2.1),82,khan='hut',nhan=4); S.dongkhan(S.p((-41,12,1.18))[1]-14)
R=np.array((np.sin(A),np.cos(A),0)); V=np.array((-np.cos(A),np.sin(A),0))           # phải của khung, chiều nhìn
GIAY=2.35; TRA=.95; SUT=1.5; XA=1.86
def lopluoi():                                                                        # lưới, cột đè lên Roefs
    f='/tmp/p1/luoi6a3.npy'
    if os.path.exists(f): return np.load(f)
    r=[]
    for v in(0,255): n=np.full_like(S.N,v); r.append(S.S.cot(S.S.luoi(n.copy(),0,lambda x,z:0.),0).astype(np.float32)[...,::-1])
    a=1-(r[1]-r[0]).mean(-1)/255; q=np.dstack([r[0],a*255]).clip(0,255).astype(np.uint8); np.save(f,q); return q
LU=lopluoi()
kG=dict(G=5)
r1,r2,h1,h2,h3,h4=[T6('rashford-'+n,**k) for n,k in(('chay_3',dict(G=5,thu='XTG')),('chay_4',dict(G=5,thu='GTX')),('hut_1',dict(G=5,thutu=((8,9,10),(11,12,13),(0,1)))),('hut_2',dict(G=5,thu='XTG',thutu=((8,9,10),(11,12,13),(0,1)))),('hut_3L',dict(G=5,thu='TXG')),('hut_4',dict(G=5,thu='TXG')))]
m1,m3,m4,m5,m6=[T6(f'mbeumo-tat_{i}',G=5,thu='XTG') for i in(1,3,4,5,6)]; m7=T6('rashford-hut_5',G=5,thu='XTG')
def runthem(t): return {'D':3*np.sin(t*13)}
GV=lambda t:float(KH(t,[(1.33,0),(1.37,48),(1.42,34),(1.5,0)],'t'))
CR=Chuoi([(0,r2),(.2,r1,'m',.5),(.4,r2,'m',.5),(.6,r1,'m',.5),(.8,h1,'m',.45),(.915,h2,'n',.95),(1.06,h2,'c'),(1.26,h2),(1.5,h3,'m',.42),(1.86,h3),(2.06,h4,'m',.55),(3,h4)],
 them=lambda t:{'D':float(KH(t,[(1.06,0),(1.3,3),(1.55,0),(1.86,-6),(2.06,0),(2.35,5)])),'N':float(KH(t,[(2.06,0),(2.35,3)])),'gG':360*float(np.clip((t-.8)/.115,0,1))**2+GV(t),'wG':GV(t)})
CM=Chuoi([(0,m1),(.22,m3,'m',.5),(.44,m1,'m',.5),(.66,m3,'m',.5),(.88,m1,'m',.5),(1.1,m3,'m',.5),(1.36,m4,'m',.5),(SUT,m5,'n',.55),(1.62,m6,'m',.5),(1.86,m6),(1.93,m7,'c',.5),(3,m7)],them=lambda t:{**{k:v*float(KH(t,[(1.86,0),(1.93,1),(2.16,0)])) for k,v in dict(kX=-22,aX=26,kG=16,aG=-18,N=9,eX=24,eG=-22).items()},'D':float(KH(t,[(2.05,0),(2.35,-5)]))})
f3=T6('nguoi-phu_3',G=5,thu='XTG')
def chay3(t): a=np.sin(2*np.pi*t/.46); k=1-muot(t,1.55,1.8)*.8; return {'kG':16*a*k,'aG':(10*a*k),'kX':-16*a*k,'aX':-14*a*k,'eG':8*a*k,'eX':-14*a*k,'D':float(KH(t,[(1.5,0),(1.7,-16)]))}
C3=Chuoi([(0,f3),(3,f3)],them=chay3)
ro=T6('roefs-dong-tac_3',G=5,thu='TXG'); 
def rthem(t):
    s=2.5*np.sin(t*9); u=muot(t,1.52,1.72)-muot(t,1.95,2.2)
    return {'N':s*.5+float(KH(t,[(1.0,0),(1.4,5),(1.8,-4)])),'eX':s-34*0+38*u,'eG':-s-38*u,'wX':30*u,'wG':-30*u,'D':float(KH(t,[(1.55,0),(1.85,-9),(2.3,-9)]))}
CK=Chuoi([(0,ro),(3,ro)],them=rthem)
def Lp(t,P): return np.array(KH(t,P,'t'),float)
def pR(t): return Lp(t,[(0,(5.6,4.4)),(.8,(4.62,1.5)),(1.06,(4.45,1.2)),(1.35,(4.27,.98)),(9,(4.27,.98))])
def pM(t): return Lp(t,[(0,(3.9,7.9)),(1.36,(2.2,4.75)),(1.62,(1.98,4.35)),(1.9,(1.92,4.2)),(9,(1.92,4.2))])
def p3(t): return np.array(KH(t,[(0,(-5,1.4)),(1.6,(-1.4,2.9)),(2.35,(-1.0,3.05))],'t'),float)
def nhay(t,L): return sum(h*float(np.sin(np.pi*np.clip((t-a)/(c-a),0,1))) for a,c,h in L)
BR=[(.02+.2*i,.18+.2*i,.06) for i in range(4)]; BM=[(.02+.22*i,.2+.22*i,.05) for i in range(5)]
BONG0=np.array((*(pR(TRA)+R[:2]*-.02-V[:2]*.30),.11)); BONG1=np.array((*(pM(SUT)-R[:2]*.44-V[:2]*.05),.11)); BONG2=np.array((2.45,0,3.0))
def pB(t):
    if t<TRA:                                                                        # dẫn bóng: mỗi nhịp chân phải đẩy một lần, bóng chạy trước rồi chậm lại
        q=KH(t,[(0,(5.25,3.55)),(.2,(5.1,3.15)),(.42,(4.86,2.45)),(.62,(4.74,1.85)),(.8,(BONG0[0]+.02,BONG0[1]+.12)),(TRA,BONG0[:2])]); return np.array((*q,.11))
    if t<SUT: k=(t-TRA)/(SUT-TRA); P=BONG0+(BONG1-BONG0)*k; P[2]=.11+.16*np.sin(np.pi*min(1,k*1.6))*(k<.625); return P
    k=(t-SUT)/(XA-SUT); P=BONG1+(BONG2-BONG1)*k; P[2]=.11+(BONG2[2]-.11)*(1.25*k-.25*k*k); return P
def ang(P): return S.p(P)
def cam(t):
    Z=[(0,2.75),(.95,2.6),(1.40,2.3),(1.86,1.88),(2.35,2.12)]; z=float(KH(t,Z)); r=S.p((*pR(t),.95)); x0=S.p((3.66,0,2.44))[0]
    cx=KH(t,[(0,r[0]-60),(.95,r[0]+70),(1.45,r[0]+70),(1.86,x0+165),(2.35,x0+172)]); cx=min(cx,1080-541/z)
    y0=S.p((3.66,0,2.44))[1]; cy=KH(t,[(0,1060),(1.45,1050),(1.86,y0+170),(2.35,y0+215)])
    s=float(np.clip(1-(t-SUT)/.12,0,1))*(t>=SUT)*5; return (float(cx)+s*np.sin(t*90),float(cy)+s*np.cos(t*70),z)
def bchan(O,c,Q,P,hz):
    for a in 'GX':
        x=Q['t'+a][0]*.4+Q['a'+a][0]*.6; lo=max(0,hz-Q['a'+a][1]-.10); g=rakhung(S.p((*(P+R[:2]*x),0)),c); bongde(O,g[0],g[1],g[2]*.21,g[2]*.045,.75/(1+lo*6))
    g=rakhung(S.p((*P,0)),c); bongde(O,g[0],g[1],g[2]*.42,g[2]*.075,.32)
def F(t):
    c=cam(t); O=S.khung(S.nen(t,nhun=.5+1.6*float(muot(t,1.5,1.9)-muot(t,2.0,2.3))),c)
    def ng(C,P,b=()):
        z,Q=dung_dat(C,t); z+=nhay(t,b); bchan(O,c,Q,P,z); nguoi(O,S,c,C,t,{'H':(*P,z)})
    q=np.float32([[c[2]/S.q,0,W/2-c[0]*c[2]],[0,c[2]/S.q,H/2-c[1]*c[2]]])
    # xa trước, gần sau
    B=pB(t); quay=(.5,.3,-t*14) if t<SUT else (.4,-t*20,.3)
    ng(C3,p3(t),[(.05+.23*i,.2+.23*i,.05) for i in range(7)])
    if B[1]>pM(t)[1]: bong(O,S,c,B,quay)
    ng(CM,pM(t),BM)
    K=np.array((1.25+.12*np.sin(t*3),.75)); ng(CK,K)
    m=cv2.warpAffine(LU,q,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR).astype(np.float32); O[:]=O*(1-m[...,3:]/255)+m[...,:3]
    if B[1]<=pM(t)[1] and B[1]>pR(t)[1]: bong(O,S,c,B,quay)
    if not(B[1]>pR(t)[1]) and t>SUT: bong(O,S,c,B,quay)
    ng(CR,pR(t),BR)
    if not(B[1]>pR(t)[1]) and t<=SUT: bong(O,S,c,B,quay)
    return O
if __name__=='__main__':
    a=sys.argv[1]
    if a=='b': bang(F,[float(x) for x in sys.argv[2:]] or [k*GIAY/20 for k in range(21)],'/tmp/c6/z.jpg',cot=7,rong=285)
    else: i,n=map(int,a.split('/')); xuat(F,GIAY,'6a',i,n)
