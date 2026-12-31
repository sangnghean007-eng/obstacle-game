import numpy as np, cv2, khoac as K
from xuong import nap
I=K.I; D='/mnt/project-files/kho/xuong-that/ve-8-dang/lich-chan/cech-drogba/'; import os; os.makedirs(D,exist_ok=True)
C=nap('Goalkeeper_Diving_Save'); C=C*[-1,-1,1]   # quay mat ve phia nguoi sut (+y)
FC=np.arange(6,35)                      # khung phim; cham bong = 11
def cech(i):
    f=24+(i-11)/24*K.FPS; k=int(f); u=f-k; return C[k]*(1-u)+C[k+1]*u
def drog(i):
    f=K.CT+(i-11)/24*K.FPS; k=int(f); u=f-k; J=(K.A[k]*(1-u)+K.A[k+1]*u).copy()
    if i==14:   # dieu kien cu cua kiem duyet: co chan phai nam giua khung 13 va 15
        for n in ('Pco_chan','Pco','Pmui'):
            if n in I: J[I[n]]=(drog(13)[I[n]]+drog(15)[I[n]])/2
    return J
def tren_co(F,i,i0):
    J=F(i); Jp=F(max(i-1,i0)); r={}
    for n in ('Tmui','Pmui'):
        if J[I[n]][2]<.08: r[n]='ghim' if np.linalg.norm((J[I[n]]-Jp[I[n]])[:2])*24<.6 or i==i0 else 'truot/dap'
    return r
def bang(F,khung,goc,cao,ten,cot,goc0):
    may=K.May(goc,cao=cao,xa=6. if ten=='drogba' else 9.,tieu=2200,W=520,H=900,dat=.53)
    g0=np.mean([F(i)[I['hong']] for i in khung],0)*[1,1,0]+[0,0,.9]
    V=np.concatenate([may.chieu(F(i),g0)[0] for i in khung]); lo=V.min(0)-25; hi=V.max(0)+25
    W,H=(400,560) if ten=='drogba' else (640,420); s=min(W/(hi-lo)[0],(H-40)/(hi-lo)[1]); O_=[]
    for i in khung:
        J=F(i); O=np.full((H,W,3),255,np.uint8); P,_=may.chieu(J,g0)
        off=np.array([(W-(hi[0]-lo[0])*s)/2,36])-lo*s; Q=P*s+off
        G,_=may.chieu(np.array([[g0[0],g0[1],0.]]),g0); cv2.line(O,(0,int(G[0][1]*s+off[1])),(W,int(G[0][1]*s+off[1])),(180,200,180),1)
        for p,c in K.XUONG:
            n=K.TEN[c] if isinstance(c,int) else c
            col=(200,80,0) if str(n).startswith('T') else (0,0,220) if str(n).startswith('P') else (60,60,60)
            cv2.line(O,tuple(Q[p].astype(int)),tuple(Q[c].astype(int)),col,4,cv2.LINE_AA)
        cv2.circle(O,tuple(Q[I['dau']].astype(int)),max(5,int(.12*may.f/may.__dict__.get('xa',6)*s*.6)),(60,60,60),2,cv2.LINE_AA)
        t=tren_co(F,i,khung[0])
        for c,v in t.items(): cv2.circle(O,tuple(Q[I[c]].astype(int)),9,(0,0,0),-1 if v=='ghim' else 2)
        chu=', '.join(('trai' if c[0]=='T' else 'phai')+' '+v for c,v in t.items()) or 'bay'
        cv2.putText(O,f'{i}: {chu}'+('  CHAM BONG' if i==11 else ''),(8,22),0,.55,(0,0,0),1,cv2.LINE_AA); O_.append(O)
    while len(O_)%cot: O_.append(np.full_like(O_[0],255))
    cv2.imwrite(D+f'que-{ten}.png',np.vstack([np.hstack(O_[j:j+cot]) for j in range(0,len(O_),cot)]))
    md=f'\n## {ten}\n\n| khung | trên cỏ | mũi trái (ngang/sâu/cao) | mũi phải | hông |\n|---|---|---|---|---|\n'
    r=lambda J,n: f'{J[I[n]][0]-goc0[0]:+.2f} / {J[I[n]][1]-goc0[1]:+.2f} / {J[I[n]][2]:.2f}'
    for i in khung:
        J=F(i); t=tren_co(F,i,khung[0]); chu=', '.join(('trái' if c[0]=='T' else 'phải')+' '+dict(ghim='ghim').get(v,'trượt/đạp') for c,v in t.items()) or 'bay'
        md+=f'| {i} | {chu} | {r(J,"Tmui")} | {r(J,"Pmui")} | {r(J,"hong")} |\n'
    return md

def ik(S,H,a,b,pole):
    d=H-S; L=np.linalg.norm(d); u=d/L; L=np.clip(L,abs(a-b)+.01,a+b-.002); H2=S+u*L
    x=(a*a-b*b+L*L)/(2*L); h=np.sqrt(max(a*a-x*x,0)); p=np.array(pole,float); p-=u*np.dot(p,u); p/=max(np.linalg.norm(p),1e-6)
    return S+u*x+p*h, H2
def dai(J,a,b): return np.linalg.norm(J[I[a]]-J[I[b]])
n_=lambda v:np.array(v,float)/np.linalg.norm(v)
# ---- Drogba: tay trai gap ngang truoc bung tu khung 11 (bang that), dau cui nhin bong
drog0=drog
def drog(i):
    J=drog0(i).copy(); w=float(np.clip((i-7)/4,0,1)); w=w*w*(3-2*w)
    if w>0:
        S=J[I['Tvai']]; a=dai(J,'Tvai','Tkhuyu'); b=dai(J,'Tkhuyu','Ttay')
        phai=n_((J[I['Pvai']]-J[I['Tvai']])*[1,1,0]); truoc=np.array([0,-1.,0])
        dich=J[I['lung']]+truoc*.22+phai*.08+[0,0,-.03]
        H=J[I['Ttay']]*(1-w)+dich*w; pole=n_((J[I['Tkhuyu']]-S)*(1-w)+(-phai+[0,0,-.4])*w)
        J[I['Tkhuyu']],J[I['Ttay']]=ik(S,H,a,b,pole)
        for t,f in (('dau','co'),('dinh','dau')):
            v=J0[I[t]]-J0[I[f]] if False else J[I[t]]-J[I[f]]; L=np.linalg.norm(v)
            J[I[t]]=J[I[f]]+n_(n_(v)+w*np.array([0,-.35,-.15]))*L
    return J
# ---- Cech: tu khung 15 dung theo cu do quay cham (do set, tay cham co canh cot); giu chieu dai xuong
C14=None
def khoa():
    J=cech0(14); g=lambda n:J[I[n]]
    sp=g('co')-g('hong')
    k14=dict(hong=g('hong'),goc=np.degrees(np.arctan2(sp[2],sp[0])),Ptay=g('Ptay'),Ttay=g('Ttay'),Pco=g('Pco'),Tco=g('Tco'))
    def K_(hx,hz,goc,Pt,Tt,Pc,Tc):
        y=k14['hong'][1]
        return dict(hong=np.array([hx,y,hz]),goc=goc,Ptay=np.array([Pt[0],y+.15,Pt[1]]),Ttay=np.array([Tt[0],y+.2,Tt[1]]),
                    Pco=np.array([Pc[0],y,Pc[1]]),Tco=np.array([Tc[0],y+.05,Tc[1]]))
    return {14:k14,
      18:K_(1.10,.62,38,(2.15,.55),(2.00,.75),(.72,.10),(.14,.05)),
      21:K_(1.75,.48,12,(2.95,.28),(2.85,.45),(1.00,.14),(.72,.22)),
      22:K_(1.92,.38,7,(3.08,.08),(3.00,.09),(1.12,.14),(.90,.24)),
      24:K_(2.08,.23,4,(3.22,.07),(3.10,.10),(1.25,.15),(1.12,.28)),
      26:K_(2.17,.21,5,(3.28,.06),(3.16,.10),(1.58,.32),(1.48,.46))}
cech0=cech
KH_=khoa(); ts=sorted(KH_)
def noi(i,n):
    j=max(k for k in range(len(ts)-1) if ts[k]<=i); t0,t1=ts[j],ts[j+1]; u=(i-t0)/(t1-t0)
    def doc(k):
        a=max(k-1,0); b=min(k+1,len(ts)-1); return (np.array(KH_[ts[b]][n],float)-KH_[ts[a]][n])/(ts[b]-ts[a])
    p0=np.array(KH_[t0][n],float); p1=np.array(KH_[t1][n],float); m0=doc(j)*(t1-t0); m1=doc(j+1)*(t1-t0)
    u2=u*u; u3=u2*u
    return (2*u3-3*u2+1)*p0+(u3-2*u2+u)*m0+(-2*u3+3*u2)*p1+(u3-u2)*m1
def cech(i):
    if i<=14: return cech0(i)
    B=cech0(14); J=B.copy(); hip=noi(i,'hong'); goc=np.radians(float(noi(i,'goc')))
    u=np.array([np.cos(goc),0,np.sin(goc)]); ben=np.array([-u[2],0,u[0]])   # truc than, va huong "tren" cua than
    w=float(np.clip((i-14)/5,0,1)); v14=lambda t,f:B[I[t]]-B[I[f]]
    J[I['hong']]=hip
    J[I['lung']]=hip+n_(n_(v14('lung','hong'))*(1-w)+u*w)*dai(B,'lung','hong')
    J[I['co']]=J[I['lung']]+n_(n_(v14('co','lung'))*(1-w)+u*w)*dai(B,'co','lung')
    mat=n_([1,0,.25])
    J[I['dau']]=J[I['co']]+n_(n_(v14('dau','co'))*(1-w)+n_(u+[0,.3,.15])*w)*dai(B,'dau','co')
    J[I['dinh']]=J[I['dau']]+n_(n_(v14('dinh','dau'))*(1-w)+n_(u+[0,0,.1])*w)*dai(B,'dinh','dau')
    for s,d in (('P',-1),('T',1)):
        # vai: hai vai chong len nhau khi nam nghieng, vai P o duoi
        vai=J[I['co']]+n_(n_(v14(s+'vai','co'))*(1-w)+n_(ben*d*(1-.7*np.clip((i-20)/2,0,1))+[0,.25+.6*np.clip((i-20)/2,0,1),0])*w)*dai(B,s+'vai','co'); J[I[s+'vai']]=vai
        J[I[s+'khuyu']],J[I[s+'tay']]=ik(vai,noi(i,s+'tay'),dai(B,s+'vai',s+'khuyu'),dai(B,s+'khuyu',s+'tay'),(0,.6,-.8))
        hg=hip+n_(n_(v14(s+'hang','hong'))*(1-w)+n_(ben*d+[0,.2,0])*w)*dai(B,s+'hang','hong'); J[I[s+'hang']]=hg
        J[I[s+'goi']],J[I[s+'co']]=ik(hg,noi(i,s+'co'),dai(B,s+'hang',s+'goi'),dai(B,s+'goi',s+'co'),(.3,1.,.2))
        J[I[s+'mui']]=J[I[s+'co']]+n_(n_(v14(s+'mui',s+'co'))*(1-w)+n_([-.6,.7,-.3])*w)*dai(B,s+'mui',s+'co')
        J[I[s+'mui']][2]=max(J[I[s+'mui']][2],.02)
        if s=='P' and i<=21:   # chan dap: ghim mui tai cho khung 14-18, roi moi keo theo nguoi
            q=float(np.clip((i-18)/3,0,1)); q=q*q*(3-2*q)
            mui=B[I['Pmui']]*(1-q)+J[I['Pmui']]*q
            co=(B[I['Pco']])*(1-q)+J[I['Pco']]*q
            J[I['Pgoi']],J[I['Pco']]=ik(hg,co,dai(B,'Phang','Pgoi'),dai(B,'Pgoi','Pco'),(.3,1.,.2))
            J[I['Pmui']]=J[I['Pco']]+n_(mui-J[I['Pco']])*dai(B,'Pmui','Pco')
    return J
FC=np.arange(6,27)
md='# Lịch chân Cech và Drogba (24 khung/giây, chạm bóng = khung 11), đo từ mocap, không dò giờ\n\nDrogba: cùng động tác diễn viên với Neuer, máy -94 độ, khung 14 sửa cổ chân phải như đã dặn. Mét so với bóng.\nCech: khung 6-14 là mocap Goalkeeper_Diving_Save, khung 15-26 dựng theo cú đổ thật quay chậm: 18 thân chéo thấp, 21 nằm ngang hông 0,5 m, 22 tay chạm cỏ cạnh cột, 24 ngực nằm cỏ, 26 co chân. Nhìn từ sau người sút, Cech đổ về trái màn hình. Mét so với chỗ đứng ban đầu.\n'
md+=bang(drog,range(17),-94,1.9,'drogba',6,K.BONG)
FC=np.arange(6,27); md+=bang(cech,FC,-90,1.9,'cech',6,np.array([0,0,0.]))
open(D+'lich-chan.md','w').write(md)
