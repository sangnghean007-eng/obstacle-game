"""BẢN 10: ba người và thủ môn là tranh LIỀN cả người, không cắt chân.
khung mở bản 5: chân và hông của ba người, bước đi của số 19, thủ môn theo số đo người thật"""
import sys,subprocess
from multiprocessing import Pool
from ch import *
from ghep1 import GX,GY,bong
from chu import ghi,W_,Y_
from xuong import Do,Khuc,tron,MX; from ron import bo_bounou; from thu3 import mm
import mk6 as K4
C1,C2,T=2.30,4.72,6.45
N=cv2.imread('/tmp/v4/nen1.png'); LR,LM,LP,L9,LB,LO,LBa=[lop(n) for n in ('R','M','P','19','B','O','ball')]
BG=(1-.62*bong()[...,None]).astype('f4'); rg=np.random.default_rng(3)
dots=[(int(x),int(y),float(p)) for x,y,p in zip(rg.integers(0,1440,240),rg.integers(900,1390,240),rg.random(240)*6.28)]
def nen(F,t,z,c=(720,1200)):
    """nền có khán giả lấp lánh; z phóng, về khung 1080"""
    A=np.float32([[.75*z,0,.75*c[0]*(1-z)],[0,.75*z,.75*c[1]*(1-z)]]); return cv2.warpAffine(F,A,(W,H),flags=cv2.INTER_AREA if z<1.2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def dan(I,t):
    I=I.copy()
    for x,y,p in dots:
        k=np.sin(t*7+p)
        if k>.55: cv2.circle(I,(x,y+int(3*np.sin(t*9+p))),3,(200,170,130) if p<4.5 else (110,190,230),-1,cv2.LINE_AA)
    for i in range(3):
        j=(int(t*5)*7+i*31)%240; x,y,p=dots[j]
        if (t*5)%1<.35 and y<1230: cv2.circle(I,(x,y),5,(255,250,240),-1,cv2.LINE_AA)
    return I
def den(F,t):
    k=.05*np.sin(t*2.3); b=cv2.resize(np.maximum(F-215,0),(W//8,H//8),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.GaussianBlur(b,(0,0),7),(W,H)); return F+b*(1.2+k*6)*np.array([1.2,1.,.85])
# ---- chân ba người: đùi, ống, giày cắt rời; hông và bàn chân lệch theo số đo Offensive_Idle (nhìn thẳng)
OI=np.load(MX+'Offensive_Idle.npz'); ON=[str(x).split(':')[1] for x in OI['N']]; OP=OI['P'].astype(float); oi=lambda k,f:OP[int(f)%318,ON.index(k)]*(1-f%1)+OP[(int(f)+1)%318,ON.index(k)]*(f%1)
class Chan:
    def __init__(s,lop_,h0,h1,giua,goi,co,f0,nhip,rong=.45,lech=0.):
        im,a,o=lop_; ox,oy=int(o[0]),int(o[1]); s.o=o; s.rong=rong; s.lech=lech; s.f0=f0; s.nhip=nhip; s.goi=goi; s.co=co; s.h0=h0; big=im.copy(); al=a.copy(); im=im.astype('f4').copy(); big=im.copy(); al=a.copy(); r=h0+4-oy; big[h0-124-oy:r]=im[r:r+5].mean(0)[None]*np.interp(np.arange(124+4),[90,127],[.72,1.])[:,None,None]; w1=cv2.dilate(cv2.erode((a[r:r+5].min(0)>.6).astype('u1')[None],np.ones((1,21),'u1')),np.ones((1,21),'u1'))[0]*a[r:r+5].mean(0); al[h0-124-oy:r]=np.stack([np.minimum.reduce([np.roll(w1,z) for z in range(-c_,c_+1)]) for c_ in [int(min(12,(127-j)*.28)) for j in range(128)]])      # da kéo lên khuất trong ống quần, gối giữ nguyên nét vẽ
        D=(big,al,o); P=(im,a,o); s.p={}
        gx=lambda y:float(np.interp(y,[q[1] for q in giua],[q[0] for q in giua])); ys=lambda a_,b_:[y for y in range(a_,b_,12)]+[b_]
        for c in 'PT':
            X0,X1=(ox-5,None) if c=='P' else (None,ox+a.shape[1]+5); K,C=goi[c],co[c]
            def pol(a_,b_):
                m=[(gx(y),y) for y in ys(a_,b_)]; x=X0 if c=='P' else X1; return m+[(x,b_),(x,a_)]
            s.p[c]=dict(dui=Khuc(D,(K[0],K[1]-150),K,[(x+(14 if c=='P' else -14)*(y<h0-20)*0,y) for x,y in pol(h0-90,K[1]-46)]),cang=Khuc((big,al*np.clip((np.arange(oy,oy+a.shape[0])-K[1]+92)/12.,0,1)[:,None].astype('f4'),o),K,C,pol(K[1]-94,C[1]+6)),giay=Khuc(P,C,(C[0],C[1]+80),pol(C[1]-10,2110)))
        s.L1=150.; s.ong={}; s.giua=giua[1][0]; s.up=a*np.clip((h0+26-np.arange(oy,oy+a.shape[0]))/3.,0,1)[:,None]*s.vai(im,h0-22-oy)                      # phần trên: áo quần, đầu, tay; dưới gấu quần bỏ hết da và bóng
    @staticmethod
    def vai(im,y):
        h=cv2.cvtColor(np.clip(im,0,255).astype('u1'),cv2.COLOR_BGR2HSV); m=((h[...,0]>19)&(h[...,0]<34)&(h[...,1]>120)&(h[...,2]>130)|(h[...,0]>95)&(h[...,0]<130)&(h[...,1]>120)&(h[...,2]>60)).astype('u1'); m[:y]=1; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((11,11),'u1')); n,lb,st_,_=cv2.connectedComponentsWithStats(m); m=(lb==1+int(np.argmax(st_[1:,4]))).astype('f4'); return np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),'u1')),(0,0),.8),0,1)
    def tt(s,t):
        f=s.f0+t*30*s.nhip; k=700.; kx=k*s.rong; g=s.f0; R=dict(hong=((oi('Hips',f)[0]-oi('Hips',g)[0])*kx+s.lech*t/2.3,-(oi('Hips',f)[2]-oi('Hips',g)[2])*k*.6))
        for c,n in(('P','Right'),('T','Left')): R[c]=((oi(n+'Foot',f)[0]-oi(n+'Foot',g)[0])*kx+s.lech*t/2.3,-max(0,oi(n+'Foot',f)[2]-max(.112,oi(n+'Foot',g)[2]))*k*.45)
        return R
    def quan(s,u,v,d):
        """ống quần đi theo đùi"""
        w=st(s.h0-150,s.h0,v); q=st(s.giua-25,s.giua+25,u); return d[0]-w*(s.ong['T']*q+s.ong['P']*(1-q)),d[1]
    def ve(s,F,t,S,at,nhun=0.):
        """at(x,y): điểm nguồn -> điểm hình"""
        R=s.tt(t); hx,hy=R['hong']; hy=hy+nhun
        for c in 'PT':
            fx,fy=R[c]; q=np.array(at(s.co[c][0]+fx,2045 if c=='T' else 2010)); e=np.zeros(F.shape[:2],'f4'); n=float(np.exp(fy/60)); cv2.ellipse(e,(int(q[0]-20*S),int(q[1])),(int(78*S),int(13*S)),0,0,360,.62*n,-1,cv2.LINE_AA); x0,x1,y0,y1=int(q[0]-130*S),int(q[0]+110*S),int(q[1]-45*S),int(q[1]+45*S); x0,y0=max(x0,0),max(y0,0); F[y0:y1,x0:x1]*=1-cv2.GaussianBlur(e[y0:y1,x0:x1],(0,0),7*S)[...,None]
        for c in 'PT':
            fx,fy=R[c]; K,C=np.array(s.goi[c],float),np.array(s.co[c],float); H_=np.array([K[0]+hx,K[1]-s.L1+hy]); A=C+np.array([fx,fy]); l1,l2=s.L1,np.hypot(*(C-K)); d=A-H_; q=np.hypot(*d); mx=l1+l2-.5
            d0=C-np.array([K[0],K[1]-s.L1]); q0=np.hypot(*d0); u=d/q
            if q<mx-1: g=min(q,mx); co_=(l1*l1+g*g-l2*l2)/(2*l1*g); sn=np.sqrt(max(0,1-co_*co_)); n=np.array([-u[1],u[0]]); ben=1 if c=='P' else -1; n=n if n[0]*ben<0 else -n; w=.22 if nhun<1 else .22+.12*min(1,nhun/60); G_=H_+u*l1*co_+n*l1*sn*w       # gối gập về phía trước nên nhìn thẳng chỉ lệch ít
            else: G_=H_+u*q*l1/(l1+l2)
            s.ong[c]=float((G_-H_)[0])*.92
            r=np.deg2rad(fy*.16*(1 if c=='P' else -1)); toe=A+np.array([-np.sin(r),np.cos(r)])*80; p=s.p[c]; Z=lambda v:np.array(at(*v)); p['dui'].ve(F,Z(H_-np.array([10. if c=='T' else -10.,0])),Z(G_),S); p['giay'].ve(F,Z(A),Z(toe),S); p['cang'].ve(F,Z(G_),Z(A),S)
        return hx,hy
from ron import bo_dong,bo_dong2
_DG=bo_dong(dict(P=LP)); D2=bo_dong2(dict(P=LP),_DG)
def tay_P(F,t,S,O,hx,w):
    """thân đã vá áo + hai tay rời; w: 0 chắp trước ngực, 1 ôm đầu (chỗ đặt tay ước chừng)"""
    lac=3.2*np.sin(t*2.6); J=D2.khop(dict(than=np.array([.02,-1.]),dau=np.array([-.14,-.99]),**{a+b:np.array([0,1.]) for a in'TP' for b in('dui','cang','ban','tay','khuyu')}),S,dict(than=lac,dau=-6*w+5*np.sin(t*5.2)))
    e=J['co_']/np.hypot(*J['co_']); a=np.array([-e[1],e[0]]); hd=J['dau']-J['co_']; k=S
    p1,p2=float(ss(0,.5,w)),float(ss(.5,1,w)); l1,l2=(205-35*p1)*k,(262-27*p1)*k
    for s_,x in (('T',1),('P',-1)):
        v=J[s_+'v']; o_=a*x; dn=-e; po=lambda q:(np.hypot(*q),np.degrees(np.arctan2(q@dn,q@o_)))
        r1,f1=po(J['co_']+(a*(-58+x*7)-e*14)*k-v); f1=f1%360 if s_=='T' or f1<0 else f1; r3,f3=po(J['co_']+hd*.80+a*(x*72+20)*k-v); f3=f3-360 if f3>60 else f3; r2,f2=.996*(l1+l2),24.
        r,f=(r1+(r2-r1)*p1,f1+(f2-f1)*p1) if w<.5 else (r2+(r3-r2)*p2,f2+(f3-f2)*p2); r=np.clip(r,abs(l1-l2)+2,(l1+l2)*.997); f=np.deg2rad(f); u=o_*np.cos(f)+dn*np.sin(f); n=o_*np.sin(f)-dn*np.cos(f)
        if w>=.5: n=-n
        c=(l1*l1+r*r-l2*l2)/(2*l1*r); J[s_+'k']=v+(u*c+n*np.sqrt(max(0,1-c*c)))*l1; J[s_+'t']=v+u*r
    tt=D2.tt; D2.tt=[q for q in tt if q[0][1:] not in('dui','cang','ban')]; D2.ve(F,J,O,S); D2.tt=tt
CR=Chan(LR,1616,1650,[(783,1480),(781,1600),(783,1700),(820,1800),(830,1930),(822,2110)],dict(P=(728,1655),T=(848,1650)),dict(P=(748,1945),T=(921,1968)),52,1.0,.20)
CM=Chan(LM,1636,1668,[(1092,1480),(1090,1600),(1092,1690),(1114,1780),(1114,1960),(1112,2010),(1100,2024),(1096,2110)],dict(P=(1038,1665),T=(1143,1665)),dict(P=(1068,1942),T=(1178,1958)),34,1.15,.13,-26)
CP=Chan(LP,1614,1650,[(1356,1480),(1357,1560),(1347,1604),(1348,1618),(1357,1650),(1363,1690),(1378,1780),(1380,1950),(1380,2000),(1348,2022),(1340,2110)],dict(P=(1312,1660),T=(1406,1660)),dict(P=(1342,1938),T=(1430,1955)),250,.95,.14,16)
# ---- số 19: đi bộ đo từ người thật (Standard_Walk), chiếu phối cảnh, đi xa dần tới chấm
SW=np.load(MX+'Standard_Walk.npz'); SN=[str(x).split(':')[1] for x in SW['N']]; SP=SW['P'].astype(float)
def buoc(f):
    n=len(SP)-1; v,k=divmod(f,n); i=int(k); w=k-i; q=SP[i]*(1-w)+SP[i+1]*w; return q+(SP[-1,0]-SP[0,0])*np.array([0,1,0])*v
_y9=np.arange(L9[1].shape[0])+L9[2][1]; _x9=np.arange(L9[1].shape[1])+L9[2][0]
def s9():
    im,a,o=L9; im=im.astype('f4').copy(); ox,oy=int(o[0]),int(o[1]); y0,y1=1366-oy,1411-oy; x=np.arange(114,146); q=im[y0:y1,(224-x)-ox]; w=np.clip((x-114)/5.,0,1)[None,:,None]; im[y0:y1,114-ox:146-ox]=im[y0:y1,114-ox:146-ox]*(1-w)+q*.95*w; im[1262-oy:1272-oy,96-ox:128-ox]=im[1259-oy:1262-oy,96-ox:128-ox].mean(0); return np.clip(im,0,255).astype('u1'),a,o
L9=s9()
def c9():
    im,a,o=L9; big=im.copy(); al=a.copy(); oy=int(o[1]); S0=im[1413-oy:1427-oy]; A0=a[1413-oy:1427-oy]; big[1360-oy:1427-oy]=cv2.resize(S0,(S0.shape[1],67)); al[1360-oy:1427-oy]=cv2.resize(A0,(S0.shape[1],67)); D=(big,al,o); P=(im,a,o); m=106
    f=lambda L_,a_,b_,x0,x1,y0,y1:Khuc(L_,a_,b_,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],mem=.6)
    return dict(P=dict(dui=f(D,(130,1366),(129,1424),m+3,152,1362,1429),cang=f(P,(129,1424),(118,1478),m,150,1419,1482),giay=f(P,(118,1478),(122,1503),103.5,142,1475,1506)),T=dict(dui=f(D,(94,1366),(95,1424),70,m+2,1362,1429),cang=f(P,(95,1424),(92,1476),76,m,1419,1480),giay=f(P,(92,1476),(94,1503),76,109,1473,1506)))
C9=c9()
def s9c():
    """chân số 19: lấy chân phải sạch, bỏ mảnh giày thừa, viền xanh cỏ; chân trái = chân phải lật gương"""
    import copy
    P=C9['P']; T={}
    for k,q in P.items():
        im=q.im.astype('f4').copy(); al=q.al.astype('f4').copy(); h,w=al.shape
        if k=='giay':
            al[17:,:3+0]=0; al[17:,3]*=.5; al[8:18,18:]*=np.clip((np.arange(8,18)[:,None]-6+(18-np.arange(18,w))[None]*.9)/2,0,1)
        if k=='dui': im[:]=cv2.resize(im[6:44].copy(),(w,h),interpolation=cv2.INTER_LINEAR)
        lo=cv2.erode((al>.6).astype('u1'),np.ones((1,5),'u1')).astype('f4'); n=cv2.GaussianBlur(im*lo[...,None],(0,0),1.6); d=cv2.GaussianBlur(lo,(0,0),1.6)[...,None]; e=np.where(d>.02,n/np.maximum(d,.02),im); im=np.where((lo<.5)[...,None],e*.8,im)
        q.im=im; q.al=al; r=copy.copy(q); r.im=im[:,::-1].copy(); r.al=al[:,::-1].copy(); r.o=(-(q.o[0]+w-1),q.o[1]); r.a=np.array([-q.a[0],q.a[1]]); r.b=np.array([-q.b[0],q.b[1]]); T[k]=r
    C9['T']=T
    for c in 'PT':                                         # đùi, ống chân đầy hơn cho đúng dáng người thật
        for k,r in(('dui',1.38),('cang',1.30)):
            q=C9[c][k]; h,w=q.al.shape; W2=int(round(w*r)); x=float(q.a[0]); q.im=cv2.resize(q.im,(W2,h),interpolation=cv2.INTER_CUBIC); q.al=np.clip(cv2.resize(q.al,(W2,h),interpolation=cv2.INTER_LINEAR),0,1); q.o=(x-(x-q.o[0])*W2/w,q.o[1]); q.b=np.array([x+(q.b[0]-x)*W2/w,q.b[1]])
            if k=='dui':                                   # đùi thon dần xuống gối
                v,u=np.mgrid[0:h,0:W2].astype('f4'); e=1.03-.20*v/h; cx=x-q.o[0]; U=(cx+(u-cx)/e).astype('f4'); q.im=cv2.remap(q.im,U,v,1,borderMode=cv2.BORDER_REPLICATE); q.al=cv2.remap(q.al.astype('f4'),U,v,1)
s9c()
def ve19(F,t,X):
    f=4+t*30; Q=buoc(f); Q0=buoc(4.); hz=971.; fo=2160.; cam=.953; d0=10.; x_=lambda P_:(P_[0],)      # hình sau lưng: người đi ra xa, trục y đo âm
    di=lambda P_:d0-(P_[1]-Q0[0,1]); a0,a1=88.,150.; p=t/2.3; cx=a0+(a1-a0)*p; R={}
    pt=lambda k:(lambda P_:np.array([cx+(-(P_[0]-Q[0,0]))*fo/di(P_),hz+fo*(cam-P_[2])/di(P_)]))(Q[SN.index(k)])
    s=fo/di(Q[0])/178.; ph=float(np.interp(t,[0,.001],[1,1])); Hq=pt('Hips'); g=hz+fo*cam/di(Q[0])
    e=np.zeros(F.shape[:2],'f4'); cv2.ellipse(e,(int(cx),int(g)),(int(46*s),int(7*s)),0,0,360,.6,-1,cv2.LINE_AA); F*=1-cv2.GaussianBlur(e,(0,0),4)[...,None]
    thu=sorted((('T','Left'),('P','Right')),key=lambda c:Q[SN.index(c[1]+'Foot')][1])                  # chân ở xa vẽ trước
    for c,n in thu:
        A,B,C_,T_=pt(n+'UpLeg'),pt(n+'Leg'),pt(n+'Foot'),pt(n+'ToeBase'); u=C_-B; u=u/np.hypot(*u); q=C9[c]; toe=C_+np.array([(T_-C_)[0]*.5,max(19.*s,(T_-C_)[1]*1.+12)*1.]); q['dui'].ve(F,A+np.array([0,-10*s]),B,s); q['giay'].ve(F,C_,toe,s); q['cang'].ve(F,B,C_,s)
    im,a,o=L9; up=a*np.clip((1412.5-_y9)/2.,0,1)[:,None].astype('f4'); vx=lambda k:(Q[SN.index(k)][1]-Q[0,1]); tl,tr=-vx('LeftHand'),-vx('RightHand'); sw=(pt('LeftShoulder')[1]-pt('RightShoulder')[1])
    def b(u,v): L_,R_=st(84,74,u)*st(1290,1350,v),st(136,146,u)*st(1290,1350,v); return 0*u,(tl*L_+tr*R_)*34+st(1330,1250,v)*(u-112)*sw*.004
    lac=(pt('Neck')[0]-Hq[0]); dat(F,im,up,o,s,(112,1372),(Hq[0]+lac*.2,Hq[1]),lambda u,v:(lambda q:(q[0]-lac/s*st(1370,1270,v),q[1]))(b(u,v)))
    import sua_lop; k=4; T_=np.zeros((int(26*s*k),int(100*s*k),3),'f4'); c=(Hq[0]+lac*1.0+ (112-112)*s, Hq[1]+(1267-1372)*s); wd=int(54*s); x0,y0=int(c[0]-wd/2-4),int(c[1]-8*s); f_=sua_lop.ImageFont.truetype('/tmp/v4/chu.ttf',64); I=sua_lop.Image.new('L',(420,72)); d_=sua_lop.ImageDraw.Draw(I); b_=f_.getbbox('AL-HASSAN'); d_.text((4-b_[0],6-b_[1]),'AL-HASSAN',font=f_,fill=255); A_=np.array(I).astype('f4')[:b_[3]-b_[1]+12,:b_[2]-b_[0]+8]/255; A_=cv2.warpAffine(cv2.GaussianBlur(A_,(0,0),2.2),np.float32([[wd/A_.shape[1],0,c[0]-wd/2-x0],[0,11.5*s/A_.shape[0],c[1]-5.7*s-y0]]),(wd+10,int(17*s)),flags=cv2.INTER_AREA)[...,None]; R_=F[y0:y0+A_.shape[0],x0:x0+A_.shape[1]]; R_+=(np.array([74,34,14],'f4')-R_)*A_*.95
# ---- số 19: tám nhịp của một chu kỳ đi, mỗi nhịp một hình liền cả người (Gemini)
def _h19():
    R=[]
    def lay(k,g):
        d=np.load(f'/tmp/v6/G_h{k}.npz'); im,a=d['im'].astype('f4'),d['a'].astype('f4')/255; h,w=a.shape
        co=np.nonzero(a[600]>.5)[0]; cx={1:158,2:190,3:187,4:196,5:200,6:200}[k]
        if g:                                              # nửa chu kỳ kia: lật gương, rồi trả lại tên và số cho đúng chiều
            (x0,x1),y0,y1={4:(95,322),5:(93,321),2:(73,299),6:(89,315)}[k],206,500; o_=im[y0:y1,x0:x1].copy(); ma=cv2.erode((a[y0:y1,x0:x1]>.95).astype('f4'),np.ones((17,17))); im=im[:,::-1].copy(); a=a[:,::-1].copy(); X=w-x1; m=np.zeros((y1-y0,x1-x0),'f4'); m[8:-8,8:-8]=1; m*=ma; m=cv2.GaussianBlur(m,(0,0),3.)[...,None]; im[y0:y1,X:X+x1-x0]=im[y0:y1,X:X+x1-x0]*(1-m)+o_*m; cx=w-1-cx
        return im,a,cx
    for k,g in((4,0),(5,0),(2,0),(6,0),(4,1),(5,1),(2,1),(6,1)): R.append(lay(k,g))
    return R
H19=_h19()
def ve19(F,t,X):
    f=4+t*30; Q=buoc(f); Q0=buoc(4.); hz=971.; fo=2160.; cam=.953; d0=10.; di=d0-(Q[0,1]-Q0[0,1]); cx=88.+62.*t/2.3; g=hz+fo*cam/di; s=fo*1.83/di/1222.
    T=1.08; p=(t/T*8+.5)%8; i=int(p); im,a,c=H19[i]; q=p-i; bob=-7*np.sin(np.pi*((p%4)/4)); lac=9*np.sin(2*np.pi*(p-1.5)/8)*(-1)
    e=np.zeros(F.shape[:2],'f4'); cv2.ellipse(e,(int(cx),int(g)),(int(190*s),int(24*s)),0,0,360,.6,-1,cv2.LINE_AA); F*=1-cv2.GaussianBlur(e,(0,0),4)[...,None]
    A=np.float32([[s,.012*np.sin(2*np.pi*p/8)*s,cx-(c-lac)*s],[0,s*(1+bob/1222*.6),g+5-1230*s*(1+bob/1222*.6)]]); x0,y0=int(cx-260*s),int(g-1290*s); w,h=int(520*s),int(1330*s); A2=A.copy(); A2[0,2]-=x0; A2[1,2]-=y0
    k=3; B=A2*k; Z=lambda z:cv2.resize(cv2.warpAffine(z,B,(w*k,h*k),flags=cv2.INTER_LINEAR),(w,h),interpolation=cv2.INTER_AREA); al=Z(a); pm=Z(im*a[...,None])
    X0,Y0=max(0,-x0),max(0,-y0); R_=F[y0+Y0:y0+h,x0+X0:x0+w]; al=al[Y0:Y0+R_.shape[0],X0:X0+R_.shape[1]]; pm=pm[Y0:Y0+R_.shape[0],X0:X0+R_.shape[1]]; R_[:]=R_*(1-al[...,None])+pm*.93
# ---- chỉnh tỉ lệ cho đúng dáng người: chân dài thêm, thân và cổ ngắn bớt, một phép biến đổi mượt trên cả tranh
def _tl(ks,kt):
    y=np.arange(500,2300.); src=np.interp(y,kt,ks); g=np.exp(-(np.arange(-40,41)/16.)**2); g/=g.sum(); return y,np.convolve(np.pad(src,40,'reflect',reflect_type='odd'),g,'valid')
TL=dict(R=_tl([500,935,995,1430,1950,2300],[492,927,963,1360,1950,2300]),M=_tl([500,1000,1440,1945,2300],[466,966,1378,1945,2300]),P=_tl([500,925,1000,1410,1945,2300],[494,919,968,1346,1945,2300]))
def lien(F,n,im,a,o,S,q,b,t,nhip):
    """vẽ nguyên người; b: chuyển động nửa trên như cũ; hông đưa nhẹ, bàn chân đứng yên"""
    y,sr=TL[n]
    def w(u,v):
        v0=np.interp(v,y,sr); d=b(u,v0); h=(9*np.sin(t*2.1+nhip)+4*np.sin(t*4.7+nhip*2))*st(1960,1430,v0); return d[0]-h,v0+d[1]-v
    e=np.zeros(F.shape[:2],'f4'); co=np.nonzero(a[int(1990-o[1]):int(2060-o[1])].max(0)>.5)[0]+o[0]; c=q[0]+(co.mean()-GX)*S; r=np.ptp(co)*.55*S; cv2.ellipse(e,(int(c),int(q[1]+(2062-GY)*S)),(int(r),int(24*S)),0,0,360,.55,-1,cv2.LINE_AA); y0=int(q[1]-200); F[y0:]*=1-cv2.GaussianBlur(e[y0:],(0,0),7)[...,None]
    dat(F,im,a,o,S,(GX,GY),(q[0],q[1]),w)
# ---- góc 1
MR=dict(U=[(755,803),(765,796),(778,794),(787,798),(792,806)],L=[(757,806),(767,811),(780,811),(792,808)]); MR2=dict(U=[(701,800),(709,796),(717,797),(723,803)],L=[(702,806),(709,811),(717,810),(723,804)])
MM=dict(U=[(1042,902),(1048,889),(1060,885),(1072,891),(1078,904)],L=[(1043,908),(1052,918),(1064,921),(1078,907)]); MM2=dict(U=[(1002,900),(1007,890),(1015,889),(1021,897)],L=[(1003,908),(1011,914),(1021,906)])
def g1(t):
    p=t/2.3; I=dan(N,t).astype('f4')*BG; F=nen(I,t,1.02+.03*p).astype('f4')
    z=1.0+.055*p; S=1.225*.75*z; X=lambda x,y:(800+(x*.75-800)*z,1000+(y*.75-1000)*z)
    bx=X(262,1500); dat(F,*LBa,.085*z,(0,0),(bx[0],bx[1]-6)); ve19(F,t,X); at=lambda x,y:(lambda c:(c[0]+(x-GX)*S,c[1]+(y-GY)*S))(X(818,2140))
    # P: chắp tay lắc, gập ra trước ngửa ra sau
    im,a,o=LP; pr=20*np.sin(t*2.2*6.283); hd=ek(t,((0,0),(.3,13),(.75,-12),(1.2,14),(1.65,-11),(2.05,12),(2.3,4))); sw=.6*ek(t,((0,0),(.35,30),(.8,-24),(1.25,32),(1.7,-22),(2.1,28),(2.3,10)))
    def bP(u,v):
        d1=quay(u,v,(1385,1000),hd,st(1010,945,v)*(1-G(u,v,1300,1000,62,75)*.55)); w=G(u,v,1300,1050,75,95); return -sw*st(1600,1000,v)+d1[0],w*pr+d1[1]-10*abs(sw)/30*st(1600,1200,v)
    q=X(818,2140)
    lien(F,'P',im,a,o,S,q,bP,t,0.)
    # M: run bần bật, mắt đảo
    im,a,o=LM; im=im.copy(); g=ek(t,((0,0),(.35,0),(.5,1),(.85,1),(1.0,0),(1.5,0),(1.62,1),(1.9,1),(2.02,0),(2.3,0))); mat(im,o,**MM,c=(1050+17*g,903),r=8.5,da=(75,125,185)); mat(im,o,**MM2,c=(1006+8*g,902),r=6.5,da=(75,125,185)); j=5.5*np.sin(t*9*6.283)*(.6+.4*np.sin(t*5)); du=30*ek(t,((0,0),(.35,0),(.6,1),(.95,1),(1.15,.1),(1.5,.1),(1.7,1.15),(2.0,1.15),(2.3,.4))); hm=ek(t,((0,-3),(.35,-3),(.55,14),(.9,14),(1.1,-7),(1.5,-7),(1.65,15),(1.95,15),(2.1,-2),(2.3,-2)))
    def bM(u,v):
        d1=quay(u,v,(1125,1050),hm,st(1060,975,v)*(1-.7*G(u,v,1020,1030,50,60))); w=st(1290,1000,v); kn=0; return j*w+d1[0]+kn,4*np.cos(t*9*6.283)*G(u,v,1010,1040,70,90)+d1[1]-du*.45*st(1610,1300,v)
    q=X(818,2140); lien(F,'M',im,a,o,S,q,bM,t,2.0)
    # R: liếc người xem, rồi quay sang số 19, rồi liếc lại
    im,a,o=LR; im=im.copy(); g=ek(t,((0,1),(.45,1),(.62,0),(1.45,0),(1.62,1),(2.3,1))); n=ek(t,((0,.12),(1.42,.12),(1.5,.8),(1.6,.12),(2.3,.2))) if 1.42<t<1.6 else .10
    mat(im,o,**MR,c=(765+19*g,804),r=8,nham=n,da=(80,130,195)); mat(im,o,**MR2,c=(706+12*g,805),r=6.5,nham=n,da=(80,130,195)); hd=ek(t,((0,6),(.4,6),(.72,-9),(1.35,-9),(1.62,8),(2.3,7))); br=7*np.sin(t*4.2); nh=ek(t,((0,0),(.35,0),(.5,-16),(.72,0),(1.38,0),(1.55,-20),(1.85,-14),(2.05,0),(2.3,0))); lg=ek(t,((0,0),(.5,-14),(1.2,-14),(1.6,16),(2.3,14)))
    def bR(u,v):
        d1=quay(u,v,(812,985),hd,st(1010,925,v)); w=st(1420,1250,v)*st(1000,1060,v); return d1[0]-lg*st(1600,1000,v),d1[1]+br*st(1450,1150,v)-nh*st(1330,1080,v)-5*G(u,v,790,785,60,14)*(1-g)
    q=X(818,2140); lien(F,'R',im,a,o,S,q,bR,t,4.0)
    F=den(F,t); ghi(F,(('WOULD YOU BET',W_),('AGAINST THEM?',Y_)),96,34,1.); return F
# ---- góc 2: sau bóng, thủ môn chờ. Goalkeeper_Idle_2 (nhún), Goalkeeper_Sidestep (bước ngang), Goalkeeper_Idle (đổi trọng tâm)
BO=bo_bounou(dict(B=LB),mm); G1,G2,G3,G4=Do('Goalkeeper_Idle_2',0,True),Do('Goalkeeper_Sidestep_2',0),Do('Goalkeeper_Sidestep',0),Do('Goalkeeper_Idle',0,True); SB=.745; TA,TB=.50,1.32
def g_b(t):
    nh=lambda t,a:.55*a*(.5-.5*np.cos(t*2.3*6.283)); A=lambda t:tron(G1.at(6+t*30*1.25),G2.at(0),nh(t,1.))
    B=lambda t:G2.at((t-TA)*26); C=lambda t:G3.at((t-TB)*26); I=lambda t:tron(G4.at(20+t*30),G3.at(0),nh(t-2.,float(ss(2.,2.08,t)))) if t>2. else G4.at(20+t*30)
    D_=[(0,A),(TA,B),(TA+.58,I),(TB,C),(TB+.62,I)]; k=max(i for i,(a,_) in enumerate(D_) if t>=a); w=float(ss(D_[k][0],D_[k][0]+.16,t)) if k else 1.; return D_[k][1](t) if w>=1 else tron(D_[k-1][1](t),D_[k][1](t),w)
def vo(t):
    """vỗ găng hai cái: tay ước chừng"""
    return 0.
def kh_b(t):
    J=BO.khop(g_b(t),SB,dict(dau=5*np.sin(t*2.2))); w=vo(t)
    if w>.01:
        th=J['co_']; e=th/np.hypot(*th); a=np.array([-e[1],e[0]])
        for c,x in(('T',1),('P',-1)):
            v=J[c+'v']; d=th-e*95*SB+a*x*(10+26*(1-w))*SB; g=J[c+'t']*(1-min(1,w*1.6))+d*min(1,w*1.6); l1=l2=110*SB; q=g-v; r=np.clip(np.hypot(*q),12,l1+l2-1); u=q/np.hypot(*q); n=np.array([-u[1],u[0]]); n=n if n@a*x>0 else -n; J[c+'k']=v+u*r/2+n*np.sqrt(max(0,l1*l1-r*r/4)); J[c+'t']=v+u*r
    return J
def duong_b():
    X=0.; cu=None; R=[]
    for i in range(80):
        J=kh_b(i/30); b={c:J[c+'c'] for c in 'TP'}; c=max('TP',key=lambda q:b[q][1])
        if cu: X+=cu[0][c][0]-b[c][0]
        R.append([X,1356-max(b[q][1] for q in 'TP')-34*SB]); cu=(b,c)
    R=np.array(R); k=np.array([.25,.5,.25]); R[1:-1]=np.stack([np.convolve(R[:,j],k,'valid') for j in(0,1)],1); return R
KL=cv2.imread('/tmp/v4/KL.png'); CO=N[1990:2559,30:900]; CO=cv2.resize(np.hstack([CO,CO[:,::-1]]),None,fx=1.15,fy=1.15)
def khung():
    Hh,Ww=2400,1500; B=np.zeros((Hh,Ww,3),'f4')  # mặt phẳng khung thành, đơn vị hình 1500 rộng
    c=N[430:1410].copy(); c[:,:720]=c[:,:719:-1]; c=cv2.resize(c,(1500,1312)); B[:1312]=cv2.GaussianBlur(c,(0,0),2.2); B[:1312]*=np.linspace(.8,1,1312)[:,None,None]
    g=N[1420:1900,300:540]; g=cv2.resize(np.hstack([g[:,::-1],g,g[:,::-1]]),(1500,1090)); B[1310:2400]=g; return B
NEN2=khung(); GL,GR,GT,GB=60,1440,770,1345
for i in range(41): x=GL+(GR-GL)*i/40; xx2=GL+70+(GR-GL-140)*i/40; cv2.line(NEN2,(int(xx2),GT+30),(int(xx2),GB-34),(196,186,176),1,cv2.LINE_AA); cv2.line(NEN2,(int(x),GT),(int(xx2),GT+30),(196,186,176),1,cv2.LINE_AA)
for i in range(18): y=GT+30+(GB-64-GT)*i/17; cv2.line(NEN2,(GL+70,int(y)),(GR-70,int(y)),(196,186,176),1,cv2.LINE_AA)
for i in range(18): y=GT+(GB-GT)*i/17; y2=GT+30+(GB-64-GT)*i/17; [cv2.line(NEN2,(int(a),int(y)),(int(b),int(y2)),(170,160,150),1,cv2.LINE_AA) for a,b in ((GL,GL+70),(GR,GR-70))]
NEN2[GT+20:GB-20,GL:GR]*=.82
for (a,b) in (((GL,GT),(GR,GT)),((GL,GT),(GL,GB)),((GR,GT),(GR,GB))): cv2.line(NEN2,a,b,(150,140,135),17,cv2.LINE_AA); cv2.line(NEN2,(a[0]-2,a[1]-2),(b[0]-2,b[1]-2),(240,236,232),11,cv2.LINE_AA)
cv2.line(NEN2,(0,GB+3),(1500,GB+3),(222,236,230),8,cv2.LINE_AA)
def g2(t):
    p=t/2.42; k=t*1.75*6.283; bob=9*abs(np.sin(k/2)); z=.80+.42*ss(0,1,p*.92); I=NEN2.copy(); cam=(750,1060)
    # thủ môn: nhún, lắc, dang tay
    sw=34*np.sin(t*1.15*6.283); cr=10*np.sin(t*2.3*6.283); arm=ek(t,((0,0),(.35,16),(.6,-4),(.95,20),(1.3,2),(1.75,24),(2.1,16),(2.42,20))); hd=5*np.sin(t*1.15*6.283+.6)
    n=1. if 1.28<t<1.36 else (.55 if 1.22<t<1.42 else .12)
    gm=float(np.clip(-1.6+.9*np.sin(t*1.7),-2.2,2.2)); i_=int(round((gm+2.2)/4.4*6)); hop=abs(np.sin(t*2.3*np.pi)); xb=750+70*np.sin(t*2.6-.4); vx=np.cos(t*2.6-.4)
    e=np.zeros(I.shape[:2],'f4'); cv2.ellipse(e,(int(xb),1349),(int(150-20*hop),12),0,0,360,.65,-1,cv2.LINE_AA); I*=1-cv2.GaussianBlur(e,(0,0),6)[...,None]
    K4.dung(I,f'B{i_}',xb,1378-9*hop,2046,2.6*vx,9*np.sin(t*5.2),dict(dau=((156,1590),0,50,hd)),nhun=16*(1-hop)-4,k=SB,chi_=dict(tayP=arm-6,tayT=-(arm-6)))
    A=np.float32([[z,0,540-cam[0]*z],[0,z,905-cam[1]*z+bob*.4]]); F=cv2.warpAffine(I,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); F=cv2.GaussianBlur(F,(0,0),.8)
    # cỏ gần và bóng trên chấm
    zf=1+.55*ss(0,1,p*.92); by=1560+70*(zf-1)+bob; co=cv2.warpAffine(CO,np.float32([[zf,0,540-900*zf],[0,zf,1330+60*(zf-1)+bob]]),(W,H),borderMode=cv2.BORDER_REFLECT).astype('f4'); m=np.clip((np.arange(H)-(1330+60*(zf-1)+bob))/150,0,1)[:,None,None]; F=F*(1-m)+co*m
    r=118*zf; e=np.zeros((H,W),'f4'); cv2.ellipse(e,(540,int(by+r*.86)),(int(r*1.12),int(r*.17)),0,0,360,1.,-1,cv2.LINE_AA); wh=cv2.GaussianBlur(e,(0,0),4)[...,None]*np.clip((co.mean(2,keepdims=True)-20)/70,.15,.95); F=F*(1-wh)+np.array([225,238,232])*wh
    e=np.zeros((H,W),'f4'); cv2.ellipse(e,(552,int(by+r*.88)),(int(r*.95),int(r*.20)),0,0,360,.8,-1,cv2.LINE_AA); F*=1-cv2.GaussianBlur(e,(0,0),8)[...,None]
    dat(F,*LBa,r/92,(0,0),(540,by),kieu=cv2.INTER_CUBIC); F=den(F,t)
    if t<1.75: ghi(F,(('TEN MEN',W_),('AGAINST NINE',Y_)),138,90,(t-.1)/.13)
    else: ghi(F,(('ONE PENALTY',Y_),),150,130,(t-1.85)/.13)
    return F
# ---- góc 3: cận mặt
E1=dict(U=[(528,702),(544,690),(570,685),(592,692),(610,714)],L=[(530,708),(550,721),(576,724),(597,720),(610,716)]); E2=dict(U=[(417,705),(434,694),(452,690),(464,695)],L=[(419,717),(431,724),(446,721),(464,704)])
E3=dict(U=[(882,905),(893,886),(910,882),(926,890),(934,910)],L=[(884,915),(898,932),(915,934),(934,914)]); E4=dict(U=[(804,905),(812,892),(824,888),(836,896)],L=[(805,918),(814,925),(828,919),(836,904)])
NB=cv2.GaussianBlur(cv2.resize(N[480:2000],None,fx=1.6,fy=1.6),(0,0),9)
def g3(t):
    p=t/1.73; z=1.16+.10*ss(0,1.73,t); F=cv2.warpAffine(NB,np.float32([[1,0,-560-30*p],[0,1,-20]]),(W,H),borderMode=cv2.BORDER_REFLECT).astype('f4')
    for i in range(14):
        x=(i*173+int(40*np.sin(t*2+i)))%W; y=930+(i*97)%420; cv2.circle(F,(x,int(y)),5+i%4,(235,215,190) if np.sin(t*9+i*2)>.3 else (120,95,70),-1,cv2.LINE_AA)
    F=cv2.GaussianBlur(F,(0,0),3); im,a,o=LO; im=im.copy(); g=ek(t,((0,1),(.38,1),(.55,0),(1.73,0))); n=.10
    if .92<t<1.16: n=float(np.interp(t,[.92,1.0,1.06,1.16],[.1,1,1,.05]))
    if t>=1.16: n=.0
    mat(im,o,**E1,c=(551+34*g,705),r=15,nham=n,da=(85,140,205),k=3); mat(im,o,**E2,c=(429+20*g,707),r=12,nham=n,da=(80,130,195),k=3)
    gm=ek(t,((0,0),(.2,0),(.28,1),(.5,1),(.58,0),(1.05,0),(1.13,1),(1.35,1),(1.43,0),(1.73,0))); mat(im,o,**E3,c=(894+26*gm,908),r=15,da=(75,125,185),k=3); mat(im,o,**E4,c=(812+13*gm,907),r=11,da=(75,125,185),k=3)
    ch=6*abs(np.sin(t*9*6.283)); sl=ek(t,((0,0),(1.02,0),(1.2,-26),(1.42,0),(1.73,0))); fr=ek(t,((0,0),(.45,0),(.8,1),(1.73,1.2))); hd=ek(t,((0,1.2),(.4,1.2),(.75,-1.2),(1.05,-1.2),(1.2,.6),(1.45,-.8),(1.73,-.8))); bw=ek(t,((0,0),(.5,0),(.75,1),(1.73,1.3))); jx=1.8*np.sin(t*12*6.283)
    def bO(u,v):
        d=quay(u,v,(640,1200),hd,st(1160,900,v)*st(790,740,u)); A=G(u,v,545,1085,55,55); du=d[0]; dv=d[1]-sl*A
        dv=dv-fr*17*G(u,v,508,826,46,26)+bw*9*G(u,v,590,655,60,30)-bw*6*G(u,v,520,672,40,24)
        wm=st(800,850,u)*st(1230,1120,v); du=du+jx*wm; dv=dv-ch*G(u,v,850,1120,70,45); return du,dv
    c=(648,1030); dat(F,im,a,o,z,c,(540,1010),bO,kieu=cv2.INTER_CUBIC)
    # giọt mồ hôi thái dương
    if t>.55:
        y=640+ (t-.55)*150; x=655+6*np.sin(y*.03); q=(540+(x-c[0])*z,1010+(y-c[1])*z); d=np.zeros((H,W),'f4'); cv2.ellipse(d,(int(q[0]),int(q[1])),(9,14),0,0,360,1.,-1,cv2.LINE_AA); cv2.fillPoly(d,[np.int32([(q[0]-7,q[1]-5),(q[0]+7,q[1]-5),(q[0],q[1]-26)])],1.,cv2.LINE_AA); d=d[...,None]; F[:]=F*(1-.75*d)+np.array([250,240,225])*.75*d; cv2.circle(F,(int(q[0]-3),int(q[1]+3)),3,(255,255,255),-1,cv2.LINE_AA)
    F=den(F,t); g=np.clip((np.arange(H)-1450)/470,0,1)[:,None,None]; F*=1-.45*g; ghi(F,(('TO WIN THE CUP',Y_),),150,1330,(t-.44)/.13); return F
def anh(i):
    t=i/30.
    F=g1(t) if t<C1-1e-6 else g2(t-C1) if t<C2-1e-6 else g3(t-C2)
    return np.clip(F,0,255).astype('u1')
def loi(t): return None
if __name__=='__main__':
    if sys.argv[1]=='thu':
        ts=[float(x) for x in sys.argv[2:]]; 
        with Pool(4) as p: L=p.map(anh,[round(x*30) for x in ts])
        cv2.imwrite('z.jpg',np.hstack([cv2.resize(x,(648,1152),interpolation=cv2.INTER_AREA) for x in L]))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        with Pool(4) as p:
            P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p {o}'.split(),stdin=-1)
            for f in p.imap(anh,range(a,b),chunksize=2): P.stdin.write(f.tobytes())
            P.stdin.close(); P.wait()
