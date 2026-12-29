"""cú móc bóng, chuyển động đo từ người thật. python3 mk3.py thu t.. | a b ra.mp4 | xuong ra.mp4 (khung xương cạnh hình)"""
import mk2; from mk2 import *; from ron import *; from xuong import *; from thu3 import mm
RO=bo(L); KO,DO,BO=bo_koul(L),bo_dong(L),bo_bounou(L,mm); DO2=bo_dong2(L,DO)
S0=.88; PPM=756*S0; GY=2180; FT=30; n0=115                                # điểm thế giới trong một mét ở chỗ Ronaldo
D={k:Do(*a) for k,a in dict(chay=('Running_4',250,True),moc=('Scissor_Kick',250),lui=('Run_Backward_3',110,True),xo=('Reaction',110),gon=('Goalkeeper_Idle_2',0,True),buoc=('Goalkeeper_Sidestep_2',0),di=('Walking',12,True),buon=('Agony',0)).items()}
KF=25; fm=lambda t:KF+(t-tK)*30.                                         # cú móc: khung đo 25 là lúc chạm bóng, đúng nhịp thật
T_R,T_C=1.34,1.56                                                        # hết chạy, bắt đầu theo cú móc
def gap_dui(g):
    """lúc tiếp đất: đùi không gập sát ngực quá mức hình vẽ cho phép (ước chừng), để luôn thấy hai ống quần; hướng ống chân giữ như đo"""
    g=dict(g); a=np.arctan2(g['than'][1],g['than'][0])
    for s,m in(('P',80.),('T',106.)):
        v=g[s+'dui']; l=np.hypot(*v); r=(np.degrees(np.arctan2(v[1],v[0])-a)+180)%360-180; r=np.deg2rad(m+5*np.log1p(np.exp((r-m)/5)) if r>-60 else r)+a; g[s+'dui']=np.array([np.cos(r),np.sin(r)])*l
    return g
def g_ron(t):
    if t<T_R: g=D['chay'].at(3+t*30); d=D['chay'].day
    elif t<T_C: w=float(ss(T_R,T_C,t)); g=tron(D['chay'].at(3+T_R*30+(t-T_R)*14),D['moc'].at(fm(t)),w)
    else: g=D['moc'].at(fm(t))
    return gap_dui(g) if t>tK else g
def bo_ron(t):
    f=fm(t)
    if t<T_C or f<17.6: return 'chay',1.
    return 'moc',.82
def bu_ron(n,f):
    if n=='moc': return dict(Ttay=float(np.interp(f,[17,24,28],[-28,-22,0])),Tkhuyu=float(np.interp(f,[17,24,28],[-45,-35,0])))
    if n=='roi': return dict(than=float(np.interp(f,[31.5,36,41],[8,26,30])),Tdui=float(np.interp(f,[33,41],[0,18])),Pdui=float(np.interp(f,[33,41],[0,10])))
    return {}
def day_(ten,f,lap): 
    d=D[ten]; k=f%(d.n-1) if lap else float(np.clip(f,0,d.n-1.001)); i=int(k); w=k-i; return max(0.,float(d.day[i]*(1-w)+d.day[i+1]*w)-.035)
def duong(goi,N,dat0,ppm,mep):
    """đặt hông từng khung: bàn chân thấp hơn đứng yên trên cỏ, bay thì theo đường đo"""
    R=[]; X=0.; cu=None
    for i in range(N):
        t=i/FT; J,dx,cao,hop=goi(t); fT,fP=[max(J[s+'c'][1]+mep*.55,J[s+'n'][1]+mep*.38) for s in 'TP']; c='T' if fT>fP else 'P'
        if cu is not None:
            Jo,co,cc=cu
            if dx is not None: X+=dx*ppm
            else: X+=Jo[cc+'c'][0]-J[cc+'c'][0]
            if hop is not None: pass
        y=-max(fT,fP)-cao*ppm if hop is None else -hop*ppm
        R.append([X,y]); cu=(J,cao,c)
    R=np.array(R); k=np.array([.25,.5,.25]); 
    for _ in range(2): R[1:-1]=np.stack([np.convolve(R[:,j],k,'valid') for j in(0,1)],1)
    return R+np.array([0,dat0])
def goi_ron(t):
    n,q=bo_ron(t); f=fm(t); J=RO[n].khop(g_ron(t),S0*q,bu_ron(n,f)); dx=None; hop=None; cao=0.
    if t<T_R: 
        F=3+t*30; cao=day_('chay',F,True); 
        d=D['chay']; dx=(d.at(F)['x']-d.at(F-1)['x']) if cao>.02 else None
    elif t<T_C: dx=None
    else:
        d=D['moc']; cao=day_('moc',f,False); dx=(d.at(f)['x']-d.at(f-1)['x']) if cao>.02 else None
        if f>=18:
            h=d.at(f)['h']; hop=h*1.0
    return J,dx,cao,hop
NR=int(2.75*30)+1
PR=duong(goi_ron,NR,GY,PPM,72*S0)
# nối mượt từ luật bàn chân sang độ cao hông đo được
def _noi():
    i0=int(np.ceil((tK+(18-KF)/30)*30)); d=PR[i0-1,1]+(PR[i0-1,1]-PR[i0-2,1])-PR[i0,1]
    for i in range(i0,NR): PR[i,1]+=d*max(0,1-(i-i0)/16)
_noi()
for i in range(NR): PR[i,1]-=78*float(ss(30.5,36.5,fm(i/30)))      # lưng nằm trên cỏ, không lún
iK=round(tK*30); PR[:,0]+=640+OX0-PR[iK,0]
def ron_at(t): x=np.clip(t*30,0,NR-1.001); i=int(x); w=x-i; return PR[i]*(1-w)+PR[i+1]*w
def khop_ron(t):
    n,q=bo_ron(t); J=RO[n].khop(g_ron(t),S0*q,bu_ron(n,fm(t)))
    if n=='chay':                                                          # tay gần luôn ở bên phải lưng áo, không quét ngang tên và số
        k=S0*q; e=J['co_']/np.hypot(*J['co_']); a=np.array([-e[1],e[0]]); u,f=J['Pk']-J['Pv'],J['Pt']-J['Pk']; L_=205*k; sp=lambda x,m,s:m+s*np.log1p(np.exp((x-m)/s)); ua,ue=sp(u@a,.16*L_,.10*L_),-sp(-(u@e),.62*L_,.10*L_); fa=sp(f@a,-.10*L_,.12*L_); J['Pk']=J['Pv']+a*ua+e*ue; J['Pt']=J['Pk']+a*fa+e*(f@e)
        if t>1.40:                                                         # tay xa vung ra bên trái rồi lên, khớp đúng thế tay lúc bật (ước chừng), không biến mất sau lưng
            w=float(ss(1.40,1.93,t)); g0=RO['chay'].khop(g_ron(1.40),k,{}); t1=1.934; n1,q1=bo_ron(t1); g1_=RO[n1].khop(g_ron(t1),S0*q1,bu_ron(n1,fm(t1)))
            def huong(x,y,l):
                a0,a1=[np.degrees(np.arctan2(*(G_[y]-G_[x])[::-1]))%360 for G_ in(g0,g1_)]; a1=a1+360 if a1<a0 else a1; r=np.deg2rad(a0+(a1-a0)*w); return np.array([np.cos(r),np.sin(r)])*l*k
            J['Tk']=J['Tv']+huong('Tv','Tk',205); J['Tt']=J['Tk']+huong('Tk','Tt',170+35*w)
    return n,q,J
_n,_q,_J=khop_ron(tK); CH=ron_at(tK)+(_J['Pc']+_J['Pn'])/2+np.array([-6,-38])          # điểm chạm bóng
# máy quay đi theo: vị trí theo người, trễ và mượt
_c=np.array([ron_at(i/30)[0] for i in range(207)]); _c[NR-1:]=_c[NR-1]; _c[iK:]=_c[iK]; _k=np.hanning(23); _k/=_k.sum(); CAM=np.convolve(np.pad(_c,11,'edge'),_k,'valid'); CAM=CAM-CAM[iK]; CAM[iK:]=0; 
_e=np.arange(iK)/iK; CAM[:iK]=CAM[:iK]
def cam(t): x=np.clip(t*30,0,205); i=int(x); w=x-i; return float(CAM[i]*(1-w)+CAM[i+1]*w)
def troi(t,p): return -cam(t)*p                                                # lớp xa dịch ít hơn (thị sai)
PN,PG,PD=.12,.34,.55
NK3=mk2.nenK(-10)      # đèn bên phải: mép cắt của tranh nằm ngoài khung
def nen(t):
    c=cam(t); y=np.arange(2560); p=np.where(y<1960,PN,np.interp(y,[1960,2004,GY,2560],[PN,PG,1.,1.55])); E=380*(1-ss(1960,2003,y)); mx=1640*(np.arange(1640)[None]+(c*p+E)[:,None])/(1640+E[:,None]); return cv2.remap(NK3,mx.astype('f4'),np.repeat(y[:,None],1640,1).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
# Koulibaly: lùi trước mặt Ronaldo rồi né cú vung chân
SK=.715; RK=36.; T_L,T_X=1.32,1.58; T_H=1.08
def fl(t): u=min(max(t-T_H,0),.36); return 5+RK*(min(t,T_H)+u-u*u/.72)      # chạy lùi rồi hãm lại
#                                                 # Koulibaly 1,86 m, Ronaldo 1,87 m: hai người cao ngang nhau
fk=lambda t:14+(t-tK)*30.                                                 # khung 25: ngửa người né, đúng lúc bóng chạm chân
def g_koul(t):
    A=lambda t:D['lui'].at(fl(t)); B=lambda t:D['xo'].at(fk(t)) 
    if t<T_L: return A(t)
    if t<T_X: return tron(A(t),B(t),float(ss(T_L,T_X,t)))
    return B(t)
def bu_koul(t): return dict(dau=ek(t,((0,4),(.7,6),(1.1,24),(2.1,26),(2.4,22),(2.7,20),(3.8,20))))
def kh_koul(t):
    J=KO.khop(g_koul(t),SK,bu_koul(t)); th=J['co_']; hd=J['dau']-th; g=np.degrees(np.arctan2(hd[0],-hd[1])-np.arctan2(th[0],-th[1])); g2=float(np.clip(g,-14,ek(t,((0,24),(1.6,24),(2.1,10),(9,10))))); r=np.deg2rad(g2)+np.arctan2(th[0],-th[1]); J['dau']=th+np.array([np.sin(r),-np.cos(r)])*np.hypot(*hd)
    w=float(ss(T_L,T_X,t)); a,b=J['Pk']-J['Pv'],J['Pt']-J['Pk']; J['Pv']=J['Pv']+np.array([-46.,64.])*SK*w; k1=np.array([.12,.99])*150*SK; k2=np.array([-.75,-.55])*190*SK; J['Pk']=J['Pv']+a*(1-w)+k1*w; J['Pt']=J['Pk']+b*(1-w)+k2*w; return J      # tay xa gập trước ngực, khuất sau lưng áo
def goi_koul(t):
    J=kh_koul(t)
    if t<T_L: F=fl(t); cao=day_('lui',F,True); d=D['lui']; return J,(d.at(F)['x']-d.at(fl(t-1/30))['x'] if cao>.02 else None),cao,None
    if t<T_X: return J,.065*(1-float(ss(T_L,T_X,t))),0.,None
    f=fk(t); cao=day_('xo',f,False); d=D['xo']; return J,((d.at(f)['x']-d.at(f-1)['x'])*.25 if cao>.02 else None),cao,None
PK=duong(goi_koul,130,2140,PPM,62*SK); PK[:,0]+=1450+34+OX0-100-PK[iK,0]
# Bounou: nhún chờ, rồi bước ngang về phía bóng tới cột
SB=.84; T_B=tK+.13
def g_bou(t):
    A=lambda t:D['gon'].at(5+t*30); B=lambda t:D['buoc'].at((t-T_B)*22)
    if t<T_B-.1: return A(t)
    if t<T_B+.1: return tron(A(t),B(t),float(ss(T_B-.1,T_B+.1,t)))
    if t<T_B+.62: return B(t)
    return tron(B(T_B+.62),D['gon'].at(30+t*30),float(ss(T_B+.62,T_B+.95,t)))
PB=duong(lambda t:(BO.khop(g_bou(t),SB),None,0.,None),130,2012,300,30*SB); PB[:,0]+=430+OX0-PB[iK,0]
# đồng đội phía sau: đi lên chờ bóng, rồi gục đầu khi bóng dội cột
SD=.56; T_D=tP+.02
def g_dong(t):
    A=lambda t:D['di'].at(4+t*30); B=lambda t:D['buon'].at(min(14,max(0,(t-T_D+.1)*30))+max(0,(t-T_D-.4)*8))
    _B=B; dung=D['di'].at(4+T_D*30); B=lambda t:{**_B(t),**{k_:dung[k_] for k_ in dung if k_=='dau' or k_[1:] in('dui','cang','ban')}}      # chân đứng yên, không giạng
    return A(t) if t<T_D-.25 else (tron(A(t),B(t),float(ss(T_D-.25,T_D+.05,t))) if t<T_D+.05 else B(t))
def bu_dong(t): return dict(dau=ek(t,((0,-4),(.9,-2),(1.3,12),(2.1,15),(2.5,2),(2.8,-6),(9,-6))),than=1.6*np.sin(t*2.1*6.283)+ek(t,((0,0),(1.7,0),(2.1,-5),(2.35,4),(2.7,2),(9,2))))
PD_=duong(lambda t:(DO.khop(g_dong(t),SD,bu_dong(t)),None,0.,None),130,2086,300,26*SD); PD_[:,0]+=985+OX0-PD_[iK,0]
def tai(P,t): x=np.clip(t*30,0,len(P)-1.001); i=int(x); w=x-i; return P[i]*(1-w)+P[i+1]*w
def bong(t):
    """quả tạt bay vào từ phải, rơi đúng điểm chạm; rồi bay tới cột trái"""
    t0=.35
    if t<t0: return None
    x1,y1=CH
    if t<tK:                                                               # quả tạt từ phải, bay từ xa lại gần (phối cảnh); đường bóng là ước chừng
        u=(tK-t)/(tK-t0); k=1/(1+2.6*u); e=1480; H_=(e-y1)+2700*u-2500*u*u; return x1+2750*u*k, e-H_*k, 84*k, -u*900
    if t<tP: p=(t-tK)/(tP-tK); return x1+(96+OX0-x1)*p, y1+(1415-y1)*p-120*4*p*(1-p), 84+(31-84)*p**.7,-p*900
    q=bongpos(t); return q[0]+OX0,q[1],q[2],q[3]
def ve_bong(F,t):
    q=bong(t)
    if q is None: return
    x,y,r,ro=q; im,a,o=L['ball']
    if t<tK: pass
    elif y>1900: bongdo(F,x,2062,r*1.1,8,.6)
    dat(F,im,a,o,r/92,(0,0),(x,y),lambda u,v:quay(u,v,(0,0),ro,1.),kieu=cv2.INTER_AREA if r<45 else cv2.INTER_LINEAR)
def bong_chan(F,J,O,k,g,r=70):
    for s in 'TP': y=O[1]+J[s+'c'][1]; h=max(0,g-y-40*k)/PPM; bongdo(F,O[0]+J[s+'n'][0]*.6+J[s+'c'][0]*.4,g,r*k*1.7*(1+.4*h),15*k,.62*np.exp(-h*2.2))
def ve_ron(F,t):
    if t<2.72:
        n,q,J=khop_ron(t); O=ron_at(t)+np.array([troi(t,1.),0]);  h=max(0,(GY-O[1])/PPM-.25); bongdo(F,O[0]-10,GY+6,170+60*h,26,.60*np.exp(-h*.55)); bong_chan(F,J,O,S0,GY+4); g_=RO[n]; tt=g_.tt; g_.tt=[x for x in tt ]; g_.ve(F,J,O,S0*q); g_.tt=tt; return
    hx=CX+110; im,a,o=L['K7']; p=t-3.3; br=np.sin(t*5.2); rot=ek(p,((0,-9),(.22,3),(.4,0),(.8,1.5)))+.8*br; bongdo(F,hx+30,2196,340,36,.72); sh=6*np.sin(t*1.9*6.283); dat(F,im,a,o,1.12,HIP['K7'],(hx,2096+ek(p,((0,-14),(.2,6),(.35,0),(1,0)))),xoay('K7',rot,lambda u,v:quay(u,v,(1425*f,540*f),sh*.5+ek(p,((0,8),(.35,-3),(.8,2))),st(560*f,500*f,v))))
CX=float(PR[-1,0])
def nga_koul(t,J):
    """ngả người ra sau né giày (1,85-2,40): xoay nửa trên quanh hông, chân giữ nguyên"""
    g=np.deg2rad(ek(t,((0,0),(1.80,0),(2.06,24),(2.30,16),(2.52,0),(9,0))))
    sh=float(ss(1.75,2.2,t)); d_=np.array([10.,30.])*SK*sh; J=dict(J); J['cd']=J['co_']+d_; J['dau']=J['dau']+d_
    r=np.deg2rad(ek(t,((0,0),(1.82,0),(2.0,50),(2.08,50),(2.18,14),(2.36,14),(2.62,0),(9,0)))); J['Tt']=J['Tk']+np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])@(J['Tt']-J['Tk'])      # rụt tay khỏi giày (ước chừng)
    if abs(g)<1e-4: return J
    R=np.array([[np.cos(g),-np.sin(g)],[np.sin(g),np.cos(g)]]); return {k:(R@v if k in('co_','dau','cd') or k[1:] in('v','k','t') else v) for k,v in J.items()}
def ve_koul(F,t): 
    O=tai(PK,t)+np.array([troi(t,1.)+(1500 if t>3.3 else 0),0]); J=nga_koul(t,kh_koul(t)); bongdo(F,O[0],2146,190,22,.6); J.setdefault('cd',J['co_']); bong_chan(F,J,O,SK,2144); tt=KO.tt; KO.tt=[x for x in tt if not(t>T_X-.04 and not callable(x) and x[0] in('Ptay','Pkhuyu'))]; KO.ve(F,J,O,SK); KO.tt=tt
def ve_bou(F,t):
    O=tai(PB,t)+np.array([troi(t,PG)-175*float(ss(1.95,2.42,t)),0]); b=bong(t); g=float(np.clip(((b[0]-O[0])/330) if b else 1.6,-2.2,2.2)); BO.bo=BO.mat[int(round((g+2.2)/4.4*6))]; J=BO.khop(g_bou(t),SB); bong_chan(F,J,O,.62,2014,55); BO.ve(F,J,O,SB)
def dong2(w,t,k=None):
    """hai tay từ trước ngực vụt lên ôm đầu; nhịp theo số đo Agony khung 0-12, chỗ đặt tay là ước chừng theo hình vẽ"""
    k=k or .66; J=DO2.khop(g_dong(t),k,dict(than=2.,dau=-10.+3*np.sin(t*5))); e=J['co_']/np.hypot(*J['co_']); a=np.array([-e[1],e[0]]); hd=J['dau']-J['co_']
    for s_,x in (('T',1),('P',-1)):
        v=J[s_+'v']; d1=J['co_']+(a*(x*10)-e*70)*k; d2=J['co_']+hd*.80+a*(x*72+20)*k; g=d1*(1-w)+d2*w+a*x*150*k*np.sin(np.pi*w)*.6; l1,l2=170*k,235*k; d=g-v; q=np.clip(np.hypot(*d),abs(l1-l2)+2,l1+l2-2); u=d/np.hypot(*d); c=(l1*l1+q*q-l2*l2)/(2*l1*q); s1=np.sqrt(max(0,1-c*c)); n=np.array([-u[1],u[0]]); n=n if n@a*x>0 else -n; J[s_+'k']=v+(u*c+n*s1)*l1; J[s_+'t']=v+u*q
    return J
def ve_dong(F,t):
    O=tai(PD_,t)+np.array([troi(t,PD)+(290 if t>3.3 else 0),0]); bongdo(F,O[0],2090,88,13,.6)
    g=dict(g_dong(t)); w=float(ss(T_D-.25,T_D+.1,t)); d_=D['di'].at(4+t*30 if t<T_D else 4+T_D*30)['dau']; g['dau']=g['dau']*(1-w)+d_*w; DO.ve(F,DO.khop(g,SD,bu_dong(t)),O,SD,sang=.86)
def canh1(t):
    F=nen(t).copy(); s1=troi(t,PN)
    for i in range(170):
        r=np.random.default_rng(i+90); x,y,p=int(r.integers(-100,2300)+s1),int(r.integers(1300,1960)),r.random()*6.28; ex=ek(t,((0,0),(2.0,3),(2.9,14),(3.3,2),(6,2)))
        if np.sin(t*8+p)>.45: cv2.circle(F,(x,y-int(ex*abs(np.sin(t*9+p)))),5,(190,165,130) if p<4 else (110,195,235),-1,cv2.LINE_AA)
    ru=0 if t<tP else 13*np.exp(-(t-tP)*4.5)*np.cos((t-tP)*75); PX=PXW+troi(t,PG); F=F[:,::-1].copy(); 
    ve_khung(F,int(1640-PX),1290,2004,ru); F=F[:,::-1].copy()
    ve_bou(F,t); ve_dong(F,t)
    if t>=tK or t<tK-.35: ve_bong(F,t)
    if t>=tP and t-tP<.22:
        p=(t-tP)/.22
        for i in range(9): an=-1.2+i*.32; a0,a1=26+70*p,46+130*p; cv2.line(F,(int(PXW+np.cos(an)*a0),int(1412+np.sin(an)*a0)),(int(PXW+np.cos(an)*a1),int(1412+np.sin(an)*a1)),(255,255,255),max(1,int(9*(1-p))),cv2.LINE_AA)
    ve_koul(F,t); ve_ron(F,t)
    if tK-.35<=t<tK: ve_bong(F,t)
    if 0<=t-tK<.14:
        p=(t-tK)/.14
        for i in range(12): an=i*.5236+.2; a0,a1=95+90*p,125+190*p; cv2.line(F,(int(CH[0]+np.cos(an)*a0),int(CH[1]+np.sin(an)*a0)),(int(CH[0]+np.cos(an)*a1),int(CH[1]+np.sin(an)*a1)),(255,250,235),max(1,int(11*(1-p))),cv2.LINE_AA)
    z=ek(t,((0,.98),(1.4,1.0),(1.95,.985),(2.15,.985),(2.45,1.03),(2.8,1.03),(3.7,1.08))); cx=ek(t,((0,850),(1.3,860),(1.6,872),(1.98,965),(2.1,965),(2.4,880),(2.6,852),(2.8,750),(3.7,830))); cy=ek(t,((0,1480),(1.35,1440),(2.05,1180),(2.3,1220),(2.7,1480),(3.7,1540))); k=0
    for tt,am in ((tK,13),(tP,9),(2.49,8)):
        if t>=tt: k+=am*np.exp(-(t-tt)*13)*np.cos((t-tt)*88)
    s=.75*z; cx=np.clip(cx+OX0-100,540/s,1640-540/s); cy=np.clip(cy,960/s,2560-960/s); A=np.float32([[s,0,540-cx*s+k*.5],[0,s,960-cy*s+k]]); return cv2.warpAffine(F,A,(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
mk2.canh1=canh1; from mk2 import anh
def truot():
    """bàn chân trụ trượt bao nhiêu mm mỗi khung"""
    v=[]
    for i in range(1,int(1.9*30)):
        A,B=[(khop_ron(j/30)[2],ron_at(j/30)) for j in(i-1,i)]; fT,fP=[max(B[0][s+'c'][1],B[0][s+'n'][1]) for s in 'TP']; s='T' if fT>fP else 'P'; k=s+('c' if B[0][s+'c'][1]>B[0][s+'n'][1] else 'n'); cao=(GY-20-(B[1][1]+max(fT,fP)))/PPM; v.append((i,s,round((B[1][0]+B[0][s+'c'][0]-A[1][0]-A[0][s+'c'][0])/PPM*1000),round(cao,2)))
    return v
if __name__=='__main__':
    if sys.argv[1]=='thu':
        ts=[float(x) for x in sys.argv[2:]]
        with Pool(4) as p: Q=p.map(anh,[round(x*30) for x in ts],chunksize=1)
        n=8; Q=[cv2.resize(x,(324,576),interpolation=cv2.INTER_AREA) for x in Q]; Q+=[np.zeros_like(Q[0])]*(-len(Q)%n); cv2.imwrite('z.jpg',np.vstack([np.hstack(Q[i:i+n]) for i in range(0,len(Q),n)]))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        with Pool(4) as p:
            P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p {o}'.split(),stdin=-1)
            for fr in p.imap(anh,range(a,b),chunksize=2): P.stdin.write(fr.tobytes())
            P.stdin.close(); P.wait()
