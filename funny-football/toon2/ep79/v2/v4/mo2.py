"""khung mở bản 3: ba góc máy, 6,45 giây"""
import sys,subprocess
from multiprocessing import Pool
from ch import *
from ghep1 import GX,GY,bong
from chu import ghi,W_,Y_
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
# ---- góc 1
MR=dict(U=[(755,803),(765,796),(778,794),(787,798),(792,806)],L=[(757,806),(767,811),(780,811),(792,808)]); MR2=dict(U=[(701,800),(709,796),(717,797),(723,803)],L=[(702,806),(709,811),(717,810),(723,804)])
MM=dict(U=[(1042,902),(1048,889),(1060,885),(1072,891),(1078,904)],L=[(1043,908),(1052,918),(1064,921),(1078,907)]); MM2=dict(U=[(1002,900),(1007,890),(1015,889),(1021,897)],L=[(1003,908),(1011,914),(1021,906)])
def g1(t):
    p=t/2.3; I=dan(N,t).astype('f4')*BG; F=nen(I,t,1.02+.03*p).astype('f4')
    z=1.0+.055*p; S=1.225*.75*z; X=lambda x,y:(800+(x*.75-800)*z,1000+(y*.75-1000)*z)
    # 19 bước về phía bóng
    k=t*1.9*6.283; im,a,o=L9; z9=1.0-.10*p; q=X(118,1570); sb=F.shape; e=np.zeros((60,300),'f4'); 
    def b9(u,v):
        l=st(1412,1445,v); lf=np.where(u<115,max(0,np.sin(k)),max(0,-np.sin(k))); dv=l*lf*13*np.clip((v-1412)/60,0,1)+0; return 1.6*np.sin(k)*st(1420,1240,v)-0*u,dv+1.2*abs(np.cos(k))-1.2
    cv2.ellipse(sh:=np.zeros((H,W),'f4'),(int(q[0]+26*p),int(q[1]-22*p)),(62,8),0,0,360,.55,-1); F*=1-cv2.GaussianBlur(sh,(0,0),4)[...,None]
    bx=X(262,1500); dat(F,*LBa,.085*z,(0,0),(bx[0],bx[1]-6)); dat(F,im,a,o,1.62*.75*z*z9,(112,1505),(q[0]+26*p,q[1]-22*p),b9)
    # P: chắp tay lắc, gập ra trước ngửa ra sau
    im,a,o=LP; pr=20*np.sin(t*2.2*6.283); hd=ek(t,((0,0),(.3,13),(.75,-12),(1.2,14),(1.65,-11),(2.05,12),(2.3,4))); sw=ek(t,((0,0),(.35,30),(.8,-24),(1.25,32),(1.7,-22),(2.1,28),(2.3,10)))
    def bP(u,v):
        d1=quay(u,v,(1385,1000),hd,st(1010,945,v)*(1-G(u,v,1300,1000,62,75)*.55)); w=G(u,v,1300,1050,75,95); return -sw*st(2040,1000,v)+d1[0],w*pr+d1[1]-10*abs(sw)/30*st(2040,1500,v)
    dat(F,im,a,o,S,(GX,GY),X(850,2140),bP)
    # M: run bần bật, mắt đảo
    im,a,o=LM; im=im.copy(); g=ek(t,((0,0),(.35,0),(.5,1),(.85,1),(1.0,0),(1.5,0),(1.62,1),(1.9,1),(2.02,0),(2.3,0))); mat(im,o,**MM,c=(1050+17*g,903),r=8.5,da=(75,125,185)); mat(im,o,**MM2,c=(1006+8*g,902),r=6.5,da=(75,125,185)); j=5.5*np.sin(t*9*6.283)*(.6+.4*np.sin(t*5)); du=30*ek(t,((0,0),(.35,0),(.6,1),(.95,1),(1.15,.1),(1.5,.1),(1.7,1.15),(2.0,1.15),(2.3,.4))); hm=ek(t,((0,-3),(.35,-3),(.55,14),(.9,14),(1.1,-7),(1.5,-7),(1.65,15),(1.95,15),(2.1,-2),(2.3,-2)))
    def bM(u,v):
        d1=quay(u,v,(1125,1050),hm,st(1060,975,v)*(1-.7*G(u,v,1020,1030,50,60))); w=st(1290,1000,v); kn=11*np.sin(t*5*6.283)*G(u,v,1090,1760,400,110); return j*w+d1[0]+kn,4*np.cos(t*9*6.283)*G(u,v,1010,1040,70,90)+d1[1]-du*st(1990,1560,v)
    dat(F,im,a,o,S,(GX,GY),X(850,2140),bM)
    # R: liếc người xem, rồi quay sang số 19, rồi liếc lại
    im,a,o=LR; im=im.copy(); g=ek(t,((0,1),(.45,1),(.62,0),(1.45,0),(1.62,1),(2.3,1))); n=ek(t,((0,.12),(1.42,.12),(1.5,.8),(1.6,.12),(2.3,.2))) if 1.42<t<1.6 else .10
    mat(im,o,**MR,c=(765+19*g,804),r=8,nham=n,da=(80,130,195)); mat(im,o,**MR2,c=(706+12*g,805),r=6.5,nham=n,da=(80,130,195)); hd=ek(t,((0,6),(.4,6),(.72,-9),(1.35,-9),(1.62,8),(2.3,7))); br=7*np.sin(t*4.2); nh=ek(t,((0,0),(.35,0),(.5,-16),(.72,0),(1.38,0),(1.55,-20),(1.85,-14),(2.05,0),(2.3,0))); lg=ek(t,((0,0),(.5,-14),(1.2,-14),(1.6,16),(2.3,14)))
    def bR(u,v):
        d1=quay(u,v,(812,985),hd,st(1010,925,v)); w=st(1420,1250,v)*st(1000,1060,v); return d1[0]-lg*st(2040,1000,v),d1[1]+br*st(1450,1150,v)-nh*st(1330,1080,v)-5*G(u,v,790,785,60,14)*(1-g)
    dat(F,im,a,o,S,(GX,GY),X(850,2140),bR)
    F=den(F,t); ghi(F,(('WOULD YOU BET',W_),('AGAINST THEM?',Y_)),104,44,1.); return F
# ---- góc 2: sau bóng, thủ môn chờ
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
    e=np.zeros(I.shape[:2],'f4'); [cv2.ellipse(e,(int(750+dx*.8),1356),(70,10),0,0,360,.7,-1) for dx in (-215,215)]; I*=1-cv2.GaussianBlur(e,(0,0),6)[...,None]
    bounou(I,t,750,1356,.745,0,sw*.10,(arm,arm),-14+.7*cr,hd,nham=n,sway=sw*.55)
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
