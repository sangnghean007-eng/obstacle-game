from nv6 import *
S=San2('6c_v2',(2.4,-2.9,1.45),(3.4,5.9,1.7),74,khan='hut',nhan=3,luoi=False); S.dongkhan(S.p((0,112,1.18))[1]-6)
CAM=np.array((2.4,-2.9)); V=np.array((1.,8.8)); V/=np.hypot(*V); R=np.array((V[1],-V[0]))
GIAY=1.25; DAU=.45; COT=.80
def lopluoi():
    f='/tmp/p1/luoi6c2.npy'
    if os.path.exists(f): return np.load(f)
    r=[]
    for v in(0,255): n=np.full_like(S.N,v); r.append(S.S.cot(S.S.luoi(n.copy(),0,lambda x,z:0.),0).astype(np.float32)[...,::-1])
    a=1-(r[1]-r[0]).mean(-1)/255; q=np.dstack([r[0],a*255]).clip(0,255).astype(np.uint8); np.save(f,q); return q
LU=lopluoi()
def loc(q):                                                                            # bỏ màn mờ trong khung thành, lưới mảnh lại cho rõ mặt người; cột xà giữ đặc
    a=q[...,3]; cot=cv2.dilate(cv2.morphologyEx((a>235).astype(np.uint8),cv2.MORPH_OPEN,np.ones((41,41))),np.ones((13,13))); L_=((a>90)&(cot==0)).astype(np.uint8); L_=cv2.erode(L_,np.ones((5,5))); w=cv2.GaussianBlur(L_.astype(np.float32),(0,0),1.2)*.62; o=np.zeros_like(q); o[...,:3]=np.array((238,240,240))*w[...,None]; o[...,3]=w*255; o[cot>0]=q[cot>0]; return o
LU=loc(LU)

a0,a1,a2=[T6(f'danh-dau-sut-sau_{i}',G=5,thu=u) for i,u in((1,'XTG'),(2,'XTG'),(3,'TXG'))]
def g0(t):                                                                             # lúc đầu còn nhún trên cỏ, gối co rồi duỗi
    u=1-float(muot(t,.0,.2)); v=float(muot(t,.6,.78)-muot(t,.8,1.0)); d=1-float(muot(t,.5,.75)); 
    return {'hG':0,'kG':-20*u-10*v,'aG':24*u+14*v,'kX':-20*u-10*v,'aX':30*u+14*v,'D':float(KH(t,[(0,2),(.34,-9),(DAU,6),(.6,2),(.95,0),(1.1,-7),(1.25,8)])),'N':float(KH(t,[(0,4),(.32,-6),(DAU,5),(.62,0),(.95,0),(1.25,6)])),'eX':float(KH(t,[(.9,0),(1.1,-5),(1.25,0)])),'eG':float(KH(t,[(.9,0),(1.1,5),(1.25,0)]))}
CM=Chuoi([(0,a0),(.33,a0),(DAU,a1,'n',.45),(.56,a1),(.86,a2,'m',.5),(2,a2)],them=g0)
f2,f3,f4=[T6(f'sunderland-canh6_{i}',G=5,thu='XTG') for i in(2,3,4)]                 # hậu vệ: một người bật theo rồi tiếp đất, Reinildo đứng nhìn theo bóng; không ai ôm đầu
C3=Chuoi([(0,f3),(.12,f3),(.32,f2,'m',.5),(.56,f2),(.76,f3,'m',.5),(3,f3)],them=lambda t:{'kX':float(KH(t,[(0,-10),(.14,-22),(.32,0),(.62,0),(.78,-10),(1.0,0)])),'kG':float(KH(t,[(0,8),(.14,18),(.32,0),(.62,0),(.78,10),(1.0,0)])),'N':float(KH(t,[(.8,0),(1.2,5)])),'eG':float(KH(t,[(.8,0),(1.15,-22)])),'D':float(KH(t,[(.7,0),(1.0,7)]))})
C4=Chuoi([(0,f4),(3,f4)],them=lambda t:{'N':float(KH(t,[(0,-5),(.45,-2),(.9,6)])),'D':float(KH(t,[(0,-12),(.45,-4),(.85,8)])),'eX':float(KH(t,[(0,0),(.5,6),(.95,24)])),'eG':float(KH(t,[(0,0),(.5,-6),(.95,-26)])),'kX':float(KH(t,[(0,0),(.4,-9),(.8,0)])),'kG':float(KH(t,[(0,0),(.4,7),(.8,0)]))})
ro=T6('roefs-do_1',G=5,thu='TXG')
CK=Chuoi([(0,ro),(3,ro)],them=lambda t:{'N':float(KH(t,[(0,-3),(.5,0),(.8,12)])),'eG':float(KH(t,[(.45,0),(.75,14),(1.25,20)])),'wG':float(KH(t,[(.45,0),(.75,10)])),'gG':float(KH(t,[(.45,0),(.75,10)])),'eX':float(KH(t,[(0,6),(.4,-6),(.8,20)])),'D':float(KH(t,[(0,-8),(.45,-2),(.75,10)]))})
PM_=np.array((2.62,2.75)); CH=np.array((3.66,.10,1.62))
def pM(t): return np.array(KH(t,[(0,(2.42,3.15)),(.33,(2.58,2.8)),(.62,(2.68,2.66)),(.95,(2.72,2.6)),(9,(2.72,2.6))],'t'),float)
def cao(t): z,_=dung_dat(CM,t); h=.62*max(0,1-((t-.36)/.30)**2) if .06<t<.66 else 0; return z+h
def tran():                                                                            # chỗ trán lúc chạm bóng
    Q=dungxuong(CM.xuong(DAU)[1],(0,0),1.,CM.them(DAU)); p=Q['D']*.45+Q['N']*.55; P=pM(DAU); return np.array((*(P+R*(p[0]+.235)-V*.05),cao(DAU)-p[1]+.02))
TR=tran()
def pB(t):
    if t<=DAU: k=t/DAU; A=np.array((-1.6,6.4,4.6)); P=A+(TR-A)*k; P[2]+=.9*np.sin(np.pi*k)*(1-k*.4); return P
    if t<=COT: k=(t-DAU)/(COT-DAU); P=TR+(CH-TR)*k; P[2]+=.18*np.sin(np.pi*k); return P
    d=t-COT; return CH+np.array((3.4*d,3.8*d,.8*d-4.9*d*d))
def cam(t):
    z=float(KH(t,[(0,1.32),(DAU,1.40),(COT,1.58),(1.25,1.52)])); x1=S.p((3.66,0,1.5))[0]; xm=S.p((*pM(t),1))[0]
    cx=float(KH(t,[(0,535),(DAU,560),(COT,(x1+xm)/2-8),(1.25,(x1+xm)/2-14)])); cx=float(np.clip(cx,541/z,1080-541/z)); cy=float(KH(t,[(0,1130),(DAU,1080),(COT,1090),(1.25,1100)]))
    s=float(np.exp(-(t-COT)*9))*(t>=COT)*17; return cx+s*np.sin((t-COT)*75+1.2),cy+s*.8*np.cos((t-COT)*62),z
def bchan(O,c,Q,P,hz):
    for a in 'GX':
        x=Q['t'+a][0]*.4+Q['a'+a][0]*.6; lo=max(0,hz-Q['a'+a][1]-.10); g=rakhung(S.p((*(P+R*x),0)),c); bongde(O,g[0],g[1],g[2]*.21,g[2]*.045,.75/(1+lo*6))
    g=rakhung(S.p((*P,0)),c); bongde(O,g[0],g[1],g[2]*.42,g[2]*.075,.32)
def tia(O,x,y,s,t):                                                                    # vạch va chạm kiểu truyện tranh
    k=(t-COT)/.2
    if not 0<=k<1: return
    for i in range(9):
        a=i*2*np.pi/9+.2; r0,r1=s*(.32+.5*k),s*(.55+.75*k)*(1 if i%2 else 1.25); p0=(int(x+r0*np.cos(a)),int(y+r0*np.sin(a))); p1=(int(x+r1*np.cos(a)),int(y+r1*np.sin(a))); w=max(2,int(15*(1-k)))
        cv2.line(O,p0,p1,(18,16,22),w+9,cv2.LINE_AA); cv2.line(O,p0,p1,(60,232,255),w,cv2.LINE_AA)
def F(t):
    c=cam(t); O=S.khung(S.nen(t,nhun=.5+1.4*float(muot(t,.4,.75))),c); B=pB(t); q=(.4,t*16,.3) if t<DAU else (.2,-t*22,.4)
    def ng(C,P,b=None):
        P=np.array(P,float); z,Q=dung_dat(C,t); z=z if b is None else b; bchan(O,c,Q,P,z); nguoi(O,S,c,C,t,{'H':(*P,z)})
    if B[1]>4.9: bong(O,S,c,B,q)
    ng(C4,(4.75,4.9))
    ng(C3,(1.45,4.4),None if not .14<t<.74 else dung_dat(C3,t)[0]+.34*max(0,1-((t-.44)/.30)**2))
    if 2.9<B[1]<=4.9: bong(O,S,c,B,q)
    ng(CM,pM(t),cao(t))
    if B[1]<=2.9: bong(O,S,c,B,q)
    ng(CK,(1.5-.75*float(muot(t,.40,.66)),1.25))
    rung=9*float(np.exp(-(t-COT)*7))*np.sin((t-COT)*85)*(t>=COT)                        # khung gỗ rung
    f=c[2]/S.q; M=np.float32([[f,0,W/2-c[0]*c[2]+rung],[0,f,H/2-c[1]*c[2]]]); m=cv2.warpAffine(LU,M,(W,H),flags=cv2.INTER_LINEAR).astype(np.float32); O[:]=O*(1-m[...,3:]/255)+m[...,:3]
    g=rakhung(S.p(CH),c); O=np.ascontiguousarray(O); tia(O,g[0]+g[2]*.05,g[1],g[2]*.55,t); return O
if __name__=='__main__':
    a=sys.argv[1]
    if a=='b': bang(F,[float(x) for x in sys.argv[2:]] or [k*GIAY/20 for k in range(21)],'/tmp/c6/z.jpg',cot=7,rong=285)
    else: i,n=map(int,a.split('/')); xuat(F,GIAY,'6c',i,n)
