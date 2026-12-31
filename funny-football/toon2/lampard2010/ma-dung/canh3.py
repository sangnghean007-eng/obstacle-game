"""canh3.py : 2b, 2c dựng bằng hình vẽ nguyên người (day.py). Nhịp: kho/nhip-that/lampard.json"""
from canh2 import *; import canh2; from day import Day,TD
KM=['K1_1','K1_2','K1_3','K1_4','K2_1','K2_2','K2_3','K2_4']
def auto(C): 
    def f(t): Q=C.Q(t); return 'G' if max(Q['aG'][1],Q['tG'][1])>max(Q['aX'][1],Q['tX'][1]) else 'X'
    return f
LS=[(.10,'L1_1'),(.27,'L1_2'),(.43,'L1_3'),(.60,'L1_4'),(.77,'L2_1'),(.87,'L2_2'),(.95,'L2_3'),(1.02,'L2_4'),(1.20,'L3_1'),(1.36,'L3_2'),(1.54,'L3_3'),(1.66,'L3_3')]
CL=Day(LS); RL=CL.buoc(lambda t:'G' if t<.19 else 'X' if t<.50 else 'G' if t<.82 else 'X' if t<1.44 else 'G',0,1.8)
def nguoi_(O,s,cam,C,t,x,y,nh=0.,co=1.):
    """đặt người: bàn chân thấp nhất chạm cỏ; bóng đổ đi theo thân; co: chỉnh cỡ"""
    hz=C.cao(t); g=rakhung(s.p((x,y,0)),cam); pm=g[2]*co; Q=C.Q(t); xs=[Q[k][0] for k in('aG','tG','aX','tX','H')]; cx=(min(xs)+max(xs))/2; r=max(.30,(max(xs)-min(xs))/2+.08); bongde(O,g[0]+cx*pm,g[1],pm*r,pm*.095,.6/(1+nh*3)); return C.ve(O,t,pm,{'H':(g[0],g[1]-(hz+nh)*pm)})
c_={}
def c2b(t):
    s=San_('2b3',(.75,26.6,.8),(-.3,6,1.75),60); tc=SUT; r=rung(t,tc,12); q_=np.tan(np.radians(30))/np.tan(np.radians(23)); Z=lambda t:(540+KH(t,[(0,-215),(tc,0),(1.65,55)]),960+(KH(t,[(0,-15),(tc,25),(1.45,-70)]))/q_,q_*KH(t,[(0,1.04),(tc,1.2),(1.65,1.12)])); cam=cam_(s,*Z(t)); cam0=cam_(s,*Z(tc)); cam=(cam[0]+r[0],cam[1]+r[1],cam[2]); O=nen(s,t,cam,1.6)
    dat(O,s,cam,chayn('neu5_2',0,0,'X',do='Run_Backward_3',tay=.35,k=30),t,.05,KH(t,[(0,6.2),(1.65,2.6)],'t'))
    for f in PHU: f(O,s,cam,t)
    if t<tc:
        a,b=.40,.13; v=np.sqrt(2*G9*.36); B_=(KH(t,[(0,-1.25),(a,-.80),(tc,BO[0])],'t'),KH(t,[(0,17.2),(a,19.5),(tc,BO[1])],'t'),b+(1.15*(1-(t/a)**2) if t<a else 0)) if t<a else (KH(t,[(a,-.80),(tc,BO[0])],'t'),KH(t,[(a,19.5),(tc,BO[1])],'t'),b+v*(t-a)-G9/2*(t-a)**2 if t-a<2*v/G9 else b+.02)
    else: B_=bong2(t-tc); vetbay(O,s,cam,bong2,t-tc); bongx(O,s,cam,B_,(-t*14,t*5,0))
    y1=20.55; xa=.55
    if 'x' not in c_:
        g=rakhung(s.p((0,y1,0)),cam0); g1=rakhung(s.p((.1,y1,0)),cam0); b=rakhung(s.p(BO),cam0); e=(g1[0]-g[0])/.1; Q=CL.Q(tc); m=.3*Q['aG'][0]+.7*Q['tG'][0]; c_['x']=(b[0]-b[2]*.06-g[0]-m*g[2])/e; print('Lam x',round(c_['x'],2),'chân cao',round((g[1]-(CL.cao(tc)-Q['tG'][1])*g[2]-b[1])/b[2],2),flush=True)
    d=RL(tc)-RL(t); x=c_['x']+d*.92; y=y1+d*xa
    # Khedira bám sát bên trái Lampard: chạy sải ngắn dần, vai tì vào lưng
    if 'k' not in c_:
        P=lambda q:KH(q,[(0,0),(.55,.95),(1.0,1.45),(1.65,1.95)]); n=[]; ph=0; 
        import scipy.optimize as so
        for i in range(-1,18):
            try: n.append((so.brentq(lambda q:P(q)*8-i,-1,3),KM[(i+5)%8]))
            except ValueError: pass
        c_['k']=Day(n); c_['kr']=c_['k'].buoc(auto(c_['k']),0,1.8); print('Khe',[round(a,2) for a,_ in n],[round(c_['kr'](q/4),2) for q in range(7)],flush=True)
    Ck,Rk=c_['k'],c_['kr']; dk=Rk(tc)-Rk(t); xk=c_['x']+KH(tc,[(0,.62)])+dk*.92; yk=y1-.38+dk*xa; 
    xk=float(np.clip(xk,x+KH(t,[(0,.62),(tc,.56),(1.65,.60)]),x+KH(t,[(0,.80),(tc,.70),(1.65,.74)])))
    if t<tc: bongx(O,s,cam,B_,(-t*8,t*3,0))
    V=[(yk,lambda:nguoi_(O,s,cam,Ck,t,xk,yk)),(y,lambda:nguoi_(O,s,cam,CL,t,x,y))]
    for _,f in sorted(V,key=lambda q:q[0]): f()
    c_['vt']=(round(x-xk,2),round(y,2)); loe(O,t,tc,.08,.25); CH(O,'LAMPARD...',170,150,t,.1); return O
PHU=[]
LN=[(.0,'N1_1'),(.10,'N1_1'),(.20,'N1_2'),(.29,'N1_3'),(.42,'N1_4'),(.57,'N2_1'),(.70,'N2_2'),(.92,'N2_2'),(1.12,'N3_1'),(1.34,'N3_2'),(1.52,'N3_3'),(1.68,'N4_1'),(1.83,'N4_2'),(1.98,'N4_3'),(2.14,'N5_1'),(2.27,'N5_2'),(2.40,'N5_3'),(2.53,'N5_4'),(2.66,'N5_1'),(2.8,'N5_2')]
CN=Day(LN)
def _hong(t):
    # hông: (ngang, cao) theo mét; bật lùi chéo, hông chạm cỏ trước, rồi bò dậy
    xH=float(KH(t,[(0,-1.15),(.20,-1.02),(.42,-.52),(.68,-.12),(1.34,.02),(1.83,.10),(2.10,.12),(2.8,.55)])); yH=float(KH(t,[(0,1.7),(.20,1.15),(.42,.80),(.70,.50),(2.10,.62),(2.8,2.6)]))
    dat_=CN.cao(t); bay=.0 if t<.22 else float(KH(t,[(.22,0),(.40,.40),(.50,.34),(.62,.10),(.70,0)])) if t<.70 else .03*np.sin(np.clip((t-.70)/.14,0,1)*np.pi)
    hz=float(KH(t,[(.70,.20),(.92,.20),(1.12,.33),(1.34,.60),(1.52,.72)])) if .70<=t<1.00 else (dat_+bay if t<.42 else dat_+(.20-dat_)*float(muot(t,.42,.70))+bay*(1-float(muot(t,.42,.70)))) if t<.70 else dat_
    if 1.00<=t<2.10: hz=.21+(dat_-.21)*float(muot(t,1.0,1.16))+.09*max(0,1-((t-1.84)/.13)**2)
    return xH,yH,hz
def tay_(q):
    Q=CN.Q(q); m=(Q['gG']+Q['gX'])/2; hx,hy,hz=_hong(q); return (hx+m[0],hy+.12,hz-m[1]+.02)
def c2c(t):
    ta,tb,tl,tc=CHAM,.70,.80,1.83; cf=((-.5,-4.6,1.0),(.3,8,1.9),60); s=San_('2c',*cf,cot=False); s.ts=cf; r=rung(t,ta,20); r2=rung(t,tl,9)
    X9,Y9,_=rakhung(s.p((-.08,.6,.8)),(540,960,1.)); k=muot(t,.66,1.45); cam=cam_(s,540+(X9+45-540)*k+r[0]+r2[0],960+(Y9-40-960)*k+r[1]+r2[1],1+.30*k+.13*max(0,t-1.45)); O=nen(s,t,cam,1.8)
    for f in PHUC: f(O,s,cam,t)
    xH,yH,hz=_hong(t); dat_=CN.cao(t)
    c2c.hz=(round(hz,2),round(dat_,2))
    p0=bong2(BAY-ta+min(t,ta)); D_=(.80,-.80,.11); N2_=(1.40,.35,.11)
    if t<ta: P=p0
    elif t<tb: u=t-ta; V=(XA[2]-D_[2]-G9/2*(tb-ta)**2)/(tb-ta); P=(XA[0]+(D_[0]-XA[0])*u/(tb-ta),XA[1]+(D_[1]-XA[1])*u/(tb-ta),XA[2]-V*u-G9/2*u*u)
    elif t<1.14: P=nem(t-tb,D_,N2_,1.14-tb)
    else: P=nem(min(t,tc)-1.14,N2_,tay_(tc),tc-1.14) if t<tc else tay_(t)
    if t<ta: vetbay(O,s,cam,bong2,BAY-ta+t,.16,.5)
    b=lambda:bongx(O,s,cam,P,(t*9,t*4,0))
    X,Y,p=rakhung(s.p((xH,yH,hz)),cam); Q=CN.Q(t); xs=[Q[k][0] for k in('aG','aX','N','H')]; g=rakhung(s.p((xH,yH,0)),cam); bongde(O,g[0]+(min(xs)+max(xs))/2*p,g[1],p*max(.32,(max(xs)-min(xs))/2+.1),p*.10,.6/(1+max(0,hz-dat_)*2))
    if (P[1]>yH or t>=tc) and t<2.02: b()
    CN.ve(O,t,p,{'H':(X,Y)})
    if t<tc and P[1]<=yH: b()
    L=luoitruoc(s,'2c'); z9=cam[2]; q=cv2.warpAffine(L,np.float32([[z9,0,540-cam[0]*z9],[0,z9,960-cam[1]*z9]]),(W,H)); O[:]=O*(1-q[...,3:]/255)+q[...,:3]
    loe(O,t,ta,.12,.4)
    if ta<=t<ta+.22: x,y,_=rakhung(s.p((.45,0,2.5)),cam); tia(O,x,y,60,130+150*(t-ta))
    if t<tb+.10: CH(O,'BAR!',230,250,t,ta)
    elif t<1.55: CH(O,'DOWN!',230,250,t,tb+.10,t1=1.55)
    else: CH(O,"IT'S IN!",230,250,t,1.55,VA)
    return O
PHUC=[]
if __name__=='__main__':
    import sys; f=globals()[sys.argv[1]]; a,b,n,cot=float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); V=[]
    for i in range(n):
        t=a+(b-a)*i/max(1,n-1); o=f(t).clip(0,255).astype(np.uint8); w=int(sys.argv[6]) if len(sys.argv)>6 else 330; o=cv2.resize(o,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(o,f'{t:.2f}',(4,16),0,.5,(0,0,255),1); V.append(o); print(round(t,2),c_.get('vt') if sys.argv[1]=='c2b' else c2c.hz,end=' ')
    while len(V)%cot: V.append(V[0]*0)
    cv2.imwrite('/tmp/v2/x.jpg',np.vstack([np.hstack(V[i:i+cot]) for i in range(0,len(V),cot)]),[1,88])
