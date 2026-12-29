"""cú móc bóng bản 2, 6,9 giây; toạ độ thế giới theo khung 1440x2560"""
import sys,subprocess
from multiprocessing import Pool
from ch import *
from chu import ghi,W_,Y_
T=6.9; tK,tP,tL,cA,cB=2.17,2.85,2.56,3.78,5.10; I0,I1=2.70,3.36
L={n:lop(n) for n in ('K1','K2','K3','K4','K5','K6','K7','KK','B','P','ball','O')}
for n in ('K1','K2','K3','K4','K5','K7'):
    im,a,o=L[n]; h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); q=((h[...,0]>150)|(h[...,0]<4))&(h[...,1]>60); h[...,0][q]=9; h[...,1][q]=np.minimum(h[...,1][q],150); L[n]=(cv2.cvtColor(h,cv2.COLOR_HSV2BGR),a,o)
from sua import sua; sua(L)
N=cv2.imread('nen1.png'); M1=cv2.imread('/tmp/v3/M1.png'); rg=np.random.default_rng(5)
def nenK():
    B=np.zeros((2560,1640,3),'f4'); c=N[0:1412].copy(); c[:,:720]=c[:,:719:-1]; c=cv2.resize(c,None,fx=1.42,fy=1.42,interpolation=cv2.INTER_CUBIC); x0=(c.shape[1]-1640)//2; B[:2005]=cv2.GaussianBlur(c[:2005,x0:x0+1640],(0,0),2.2)
    p=M1[170:660,0:520].astype('f4'); p=np.clip(p-np.array([62,36,14]),0,None); p=cv2.resize(p,None,fx=1.25,fy=1.25); h,w=p.shape[:2]; m=np.clip((w-np.arange(w))/160,0,1)[None,:,None]*np.clip((h-np.arange(h))/120,0,1)[:,None,None]; p=p*m; B[40:40+h,70:70+w]+=p; B[40:40+h,1640-70-w:1640-70]+=p[:,::-1]
    g=N[1990:2559,30:900]; g=np.hstack([g[:,::-1],g]); g=cv2.resize(g,(2000,655))[:,180:1820]; g2=cv2.resize(N[1440:1700,0:540],(1640,200)); B[2003:2560]=g[98:655]; w=np.clip((np.arange(2003,2150)-2003)/147,0,1)[:,None,None]; B[2003:2150]=cv2.GaussianBlur(g2,(0,0),1.5)[:147]*(1-w)+B[2003:2150]*w; return np.clip(B,0,255)
def ve_khung(B,PX,top,gy,rung=0,day=True):
    """cột phải của khung thành ở PX, xà chạy sang trái"""
    F=B; bk=PX-95; 
    for i in range(34): x=bk-i*26; cv2.line(F,(x,top+40),(x,gy-42),(190,178,166),1,cv2.LINE_AA); cv2.line(F,(PX-int(i*27.5),top),(x,top+40),(190,178,166),1,cv2.LINE_AA)
    for i in range(27): y=top+40+i*24; y=min(y,gy-42); cv2.line(F,(0,y),(bk,y),(190,178,166),1,cv2.LINE_AA); y2=top+int(i*(gy-top)/26); cv2.line(F,(PX,y2),(bk,min(top+40+int(i*(gy-top-82)/26),gy-42)),(180,168,156),1,cv2.LINE_AA)
    r=int(rung); 
    for a,b in (((0,top),(PX,top)),)+(((PX,top),(PX,gy)),)*(r==0)+(((PX,top),(PX+r,(top+gy)//2)),((PX+r,(top+gy)//2),(PX,gy)))*(r!=0): cv2.line(F,a,b,(120,108,100),27,cv2.LINE_AA); cv2.line(F,(a[0]-3,a[1]-2),(b[0]-3,b[1]),(214,206,200),20,cv2.LINE_AA); cv2.line(F,(a[0]-6,a[1]-3),(b[0]-6,b[1]),(250,248,246),9,cv2.LINE_AA)
NK=nenK(); OX0=100; PXW=90+OX0
def bongdo(F,x,y,w,h,k): 
    x0,x1,y0,y1=[int(v) for v in (max(0,x-w*1.6),min(F.shape[1],x+w*1.6),max(0,y-h*2.5),min(F.shape[0],y+h*2.5))]
    if x1>x0 and y1>y0: v,u=np.mgrid[y0:y1,x0:x1]; m=np.clip(1.25-np.hypot((u-x)/w,(v-y)/h),0,1); m=m*m*(3-2*m); F[y0:y1,x0:x1]*=1-k*m[...,None]
f=1.5345; HIP=dict(K1=(284*f,470*f),K2=(812*f,425*f),K3=(1440*f,440*f),K4=(385*f,560*f),K5=(1040*f,720*f),K6=(883,1024),K7=(1390*f,810*f))
def xoay(n,deg,them=None):
    c=HIP[n]
    def b(u,v):
        d=quay(u,v,c,deg,1.); 
        if them: e=them(u+d[0],v+d[1]); return d[0]+e[0],d[1]+e[1]
        return d
    return b
def tach(n,poly,giu=None):
    """cắt một khúc (đa giác theo tọa độ tờ hình) thành lớp riêng"""
    im,a,o=L[n]; m=np.zeros(a.shape,'f4'); cv2.fillPoly(m,[np.int32([(x*f-o[0],y*f-o[1]) for x,y in poly])],1.); mm=cv2.GaussianBlur(m,(0,0),1.); m2=mm.copy()
    if giu: c=np.zeros(a.shape,'f4'); cv2.circle(c,(int(giu[0]*f-o[0]),int(giu[1]*f-o[1])),int(giu[2]*f),1.,-1,cv2.LINE_AA); base=a*np.clip(1-mm+c,0,1); m2=np.clip(mm+c*0,0,1)
    else: base=a*(1-mm)
    return (im,base,o),(im,a*m2,o)
K1T,K1C=tach('K1',[(296,628),(300,668),(262,706),(205,742),(180,850),(60,850),(60,660),(170,668),(232,618),(282,622)],(276,655,22))
def goi():
    im,a,o=L['K1']; y,x=np.mgrid[0:a.shape[0],0:a.shape[1]]; x=(x+o[0])/f; y=(y+o[1])/f; kx,ky=262,646; d=np.hypot(x-kx,y-ky); al=((x-kx)*(-.82)+(y-ky)*.57); R=40
    c=np.clip((R-d)*1.2,0,1); q=np.clip(al*1.2,0,1); hh=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); da=cv2.GaussianBlur(((hh[...,0]<16)|(hh[...,2]<60)).astype('f4'),(0,0),1); base=np.maximum(K1T[1],a*c*da); calf=K1C[1]*np.maximum(q,c); return (im,base,o),(im,calf,o)
K1T,K1C=goi()
K2T,K2C=tach('K2',[(966,318),(1030,305),(1100,420),(1100,600),(970,600),(962,420)],(1004,318,30))
def chay(F,ph,s,h):
    """dáng chạy nhìn từ sau; bước lẻ lật phần dưới thắt lưng. chân nhấc: gập rồi duỗi quanh gối"""
    fl=ph%2>=1; q=ph%1; sg=-1 if fl else 1; cx=284*f; up=np.sin(np.pi*np.clip(.12+q*.88,0,1)); rr=-50*(1-up); hy=474*f
    lac=8*np.sin(np.pi*q)*sg; ar=8*np.sin(np.pi*(q-.5))*sg
    def duoi(kn=None,r=0):
        def b(u,v):
            uu=cx+sg*(u-cx); d=quay(uu,v,(kn[0]*f,kn[1]*f),r,1.) if kn else (0*u,0*v); return uu+d[0]-u,d[1]
        return b
    im,a,o=K1T; yy=np.mgrid[0:a.shape[0],0:a.shape[1]][0]+o[1]; xx=np.mgrid[0:a.shape[0],0:a.shape[1]][1]+o[0]; tay=((xx<185*f)&(yy<590*f)).astype('f4'); lo=a*np.clip((yy-hy+8)/8,0,1)*(1-tay); hi=L['K1'][1]*np.maximum(np.clip((hy+10-yy)/8,0,1),tay)
    dat(F,im,lo,o,s,HIP['K1'],h,duoi()); dat(F,*K1C,s,HIP['K1'],h,duoi((276,652),rr))
    def tren(u,v):
        d1=quay(u,v,(165*f,300*f),ar*1.5,st(185*f,140*f,u)); d2=quay(u,v,(410*f,300*f),ar*1.5,st(400*f,440*f,u)*st(560*f,500*f,v)); return lac*st(480*f,300*f,v)+d1[0]+d2[0],d1[1]+d2[1]
    dat(F,im,hi,o,s,HIP['K1'],h,tren)
def bongpos(t):
    C=(640,1186-773)
    if t<.5: return None
    if t<tK: p=(t-.5)/(tK-.5); return 1620+(C[0]-1620)*p, 700+(C[1]-700)*p-300*4*p*(1-p)*.55, 60+24*p,p*420
    if t<tP: p=(t-tK)/(tP-tK); return C[0]+(96-C[0])*p, C[1]+(1415-C[1])*p**1.15, 84+(31-84)*p**.7,420-p*900
    p=t-tP; x=96-420*p; y=1415-190*p+900*p*p
    g=2030
    if y>g: tt=(190+np.sqrt(190**2+4*900*(g-1415)))/1800; q=p-tt; y=g-abs(np.sin(min(q,1.2)*5.2))*70*np.exp(-q*2.2); 
    return x,y-31,31+5*p,-480+p*500
def rmau(t):
    """Ronaldo: (dáng, hông x, hông y, phóng, xoay, bóng đổ)"""
def ronaldo(F,t):
    x0=OX0
    if t<1.22:
        p=t/1.22; ph=t*4.1; q=ph%1; s=1.17-.05*p; fy=2290-110*p; hy=fy-480*f*s-20*np.sin(np.pi*q)*s; hx=545+95*p; bongdo(F,hx-20+x0,fy,150*s,24,.72); k=1.05
        chay(F,ph,s,(hx+x0,hy)); return
    if t<1.88:
        p=t-1.22; s=1.12; rot=ek(p,((0,13),(.22,10),(.42,-4),(.66,-27))); dip=ek(p,((0,0),(.2,34),(.45,-6),(.66,-70))); hx=640+ek(p,((0,0),(.66,26))); fy=2180; hy=fy-528*f*s+dip+14; bongdo(F,hx-60+x0,fy+4,140,22,.72 if p<.5 else .5); kg=ek(p,((0,16),(.2,14),(.45,0),(.66,-16)))
        dat(F,*K2T,s,HIP['K2'],(hx+x0,hy),xoay('K2',rot))
        dat(F,*K2C,s,HIP['K2'],(hx+x0,hy),xoay('K2',rot,lambda u,v:quay(u,v,(1004*f,318*f),kg,1.))); return
    if t<2.32: 
        p=t-2.02; n,s=('K6',.91); rot=float(np.interp(p,[-.14,-.07,0,.08,.15,.30],[-62,-48,-28,-9,0,13]))*-1; hx=640; hy=1158+28*(max(p,0)/.15 if p<.15 else 1+(p-.15)*8)
    elif t<2.42: p=(t-2.32)/.10; n,s,rot,hx,hy=('K4',1.14,-14-12*p,660+50*p,1250+230*p)
    elif t<3.44:
        p=t-2.42; n,s=('K5',1.09); rot=ek(p,((0,26),(.14,0),(.24,-6),(.36,0),(1.1,9))); hy=ek(p,((0,1610),(.14,1958),(.21,1930),(.30,1960),(1.1,1960))); hx=ek(p,((0,745),(.2,838),(1.1,838)))
    else: p=t-3.44; n,s=('K7',1.2); rot=ek(p,((0,-24),(.16,5),(.3,0),(.8,3))); hx=800; hy=2088
    g=np.clip(1-(2060-hy)/1100,.25,1); bongdo(F,hx+x0+(30 if n in('K5','K7') else 0),2196,230+120*g,34,.42+.33*g)
    im,a,o=L[n]; them=None
    if n=='K5':
        hq=ek(t-2.42,((0,0),(.2,0),(.42,-9),(.6,-9))); lg=ek(t-2.42,((0,0),(.6,0))); them=lambda u,v:tuple(np.add(quay(u,v,(760*f,665*f),hq,st(800*f,770*f,u)*st(690*f,650*f,v)),quay(u,v,(1010*f,600*f),lg,st(1000*f,1040*f,u)*st(610*f,560*f,v))))
    if n=='K7': sh=7*np.sin(t*2.2*6.283); them=lambda u,v:quay(u,v,(1425*f,540*f),sh,st(560*f,500*f,v))
    if n=='K6':
        im=im.copy()
    dat(F,im,a,o,s,HIP[n],(hx+x0,hy),xoay(n,rot,them))
    if n=='K5' and t<2.95:   # cỏ bắn
        p=t-tL
        if p>0:
            for i in range(26): r=np.random.default_rng(i); vx,vy=r.uniform(-420,420),r.uniform(-620,-160); x=hx-160+x0+r.uniform(-90,90)+vx*p; y=2180+vy*p+1500*p*p; 
            for i in range(26):
                r=np.random.default_rng(i); vx,vy=r.uniform(-420,420),r.uniform(-620,-160); x=hx-160+x0+r.uniform(-90,90)+vx*p; y=2180+vy*p+1500*p*p
                if y<2230: cv2.line(F,(int(x),int(y)),(int(x+vx*.03),int(y+vy*.03+10)),(40,150+int(r.uniform(-30,40)),90),5,cv2.LINE_AA)
import ch
def bounou(*a,**k): ch.bounou(*a,bong=bongdo,**k)
def koul(F,t):
    im,a,o=L['KK']; ln=ek(t,((0,-2),(.6,2),(1.2,-3),(1.7,0),(2.05,0),(2.2,2),(2.5,2),(2.9,0),(3.3,-3),(3.8,0))); du=ek(t,((0,0),(1.9,0),(2.12,26),(2.45,20),(2.8,0),(3.8,0))); hd=ek(t,((0,8),(.4,12),(.8,5),(1.7,3),(2.1,-9),(2.5,4),(2.85,12),(3.8,9))); mv=16*(1-ss(0,1.4,t))+6*np.sin(t*7)*(t<1.6); stp=max(0,np.sin(t*2.4*6.283))*(t<1.5)
    def b(u,v):
        d=quay(u,v,(1220,2080),ln,st(2060,1500,v)); h=quay(u,v,(1240,760),hd,st(790,720,v)*st(1130,1165,u)); return d[0]+h[0],d[1]+h[1]-du*st(1900,1300,v)+stp*16*st(1900,1990,v)*st(1200,1190,-0*u+u)*0
    X=1400-(1429-1220)*.9+mv-16*(ss(2.0,2.2,t)-ss(2.6,2.9,t))+OX0; bongdo(F,X-40,2118,200,24,.72); dat(F,im,a,o,.9,(1220,2107),(X,2125),b); I,A,O=L['KT']; tr=ek(t,((0,0),(.4,-9),(.9,4),(1.5,-6),(2.12,8),(2.22,8),(2.45,-128),(2.58,-112),(2.9,-120),(3.4,-138),(3.8,-134))); pv=(O[0]+524,O[1]+392)
    def bt(u,v): d=b(np.zeros_like(u)+pv[0],np.zeros_like(v)+pv[1]); q=quay(u+d[0],v+d[1],pv,tr,1.); return d[0]+q[0],d[1]+q[1]
    dat(F,I,A,O,.9,(1220,2107),(X,2125),bt)
def dongdoi(F,t):
    im,a,o=L['P']; pr=17*np.sin(t*2.6*6.283)*(t<2.9); hd=ek(t,((0,6),(1.0,4),(2.1,8),(2.6,8),(2.95,-20),(3.8,-17))); dr=ek(t,((0,0),(2.85,0),(3.1,34),(3.8,30)))-16*abs(np.sin(t*1.7*6.283))*(t<2.2); j=9*np.sin(t*1.7*3.1416)
    def b(u,v): d=quay(u,v,(1385,1000),hd,st(1010,945,v)*(1-G(u,v,1300,1000,62,75)*.55)); w=G(u,v,1300,1050,75,95); return d[0]+j*st(2040,1000,v),d[1]+w*pr-dr*st(1990,1050,v)
    bongdo(F,845+OX0,2078,95,13,.65); dat(F,im,a,o,.56,(1330,2060),(845+OX0,2078),b,sang=.86)
def bongve(F,t):
    q=bongpos(t)
    if q is None: return
    x,y,r,ro=q; im,a,o=L['ball']
    if y>1900: bongdo(F,x+OX0,2062,r*1.1,8,.6)
    dat(F,im,a,o,r/92,(0,0),(x+OX0,y),lambda u,v:quay(u,v,(0,0),ro,1.) if abs(t-tK)>.05 else (0*u,0*v),kieu=cv2.INTER_AREA if r<45 else cv2.INTER_LINEAR)
def canh1(t):
    F=NK.copy()
    for i in range(130):
        r=np.random.default_rng(i+90); x,y,p=int(r.integers(0,1640)),int(r.integers(1300,1960)),r.random()*6.28; ex=ek(t,((0,0),(2.0,3),(2.9,14),(3.3,2),(6,2)))
        if np.sin(t*8+p)>.45: cv2.circle(F,(x,y-int(ex*abs(np.sin(t*9+p)))),5,(190,165,130) if p<4 else (110,195,235),-1,cv2.LINE_AA)
    ru=0 if t<tP else 13*np.exp(-(t-tP)*4.5)*np.cos((t-tP)*75); F=F[:,::-1].copy(); ve_khung(F,1640-PXW,1290,2004,ru); F=F[:,::-1].copy()
    # vết và tia ở cột
    behind=t>=tK
    bx=255+OX0+ek(t,((0,-14),(.7,12),(1.4,-10),(2.1,10),(2.5,10),(2.82,-42),(3.2,-30),(3.8,-34))); lean=ek(t,((0,-3),(.7,3),(1.4,-3),(2.1,1),(2.45,-3),(2.82,-14),(3.1,-10),(3.4,5),(3.8,9))); ar=ek(t,((0,6),(.5,20),(1.0,4),(1.6,18),(2.3,10),(2.8,58),(3.15,50),(3.5,2),(3.8,-6))); cr=ek(t,((0,-12),(1.9,-12),(2.3,16),(2.8,-34),(3.3,10),(3.8,30))); hd=ek(t,((0,3),(1.6,6),(2.6,-6),(2.95,-14),(3.8,-9)))
    bounou(F,t,bx,2008,.9,1. if t<2.2 else ek(t,((2.2,1),(2.5,-1.8),(3.8,-1.8))),lean,(ar*.5,ar),cr,hd)
    dongdoi(F,t)
    if behind: bongve(F,t)
    if t>=tP and t-tP<.22:
        p=(t-tP)/.22
        for i in range(9): an=-1.2+i*.32; a0,a1=26+70*p,46+130*p; cv2.line(F,(int(PXW+0+np.cos(an)*a0),int(1412+np.sin(an)*a0)),(int(PXW+0+np.cos(an)*a1),int(1412+np.sin(an)*a1)),(255,255,255),max(1,int(9*(1-p))),cv2.LINE_AA)
    koul(F,t); 
    if tK<=t<tK+.0: pass
    ronaldo(F,t)
    if not behind: bongve(F,t)
    if 0<=t-tK<.14:
        p=(t-tK)/.14; cx,cy=640+OX0,1186-700
        for i in range(12): an=i*.5236+.2; a0,a1=95+90*p,125+190*p; cv2.line(F,(int(cx+np.cos(an)*a0),int(cy-70+np.sin(an)*a0)),(int(cx+np.cos(an)*a1),int(cy-70+np.sin(an)*a1)),(255,250,235),max(1,int(11*(1-p))),cv2.LINE_AA)
    z=ek(t,((0,1.0),(1.3,1.0),(2.1,1.03),(2.8,1.03),(3.7,1.06))); cx=ek(t,((0,720),(2.35,720),(2.8,705),(3.7,700))); cy=ek(t,((0,1330),(1.3,1290),(2.1,1200),(2.35,1230),(2.8,1480),(3.7,1540)))
    k=0
    for tt,am in ((tK,13),(tP,9),(tL,7)):
        if t>=tt: k+=am*np.exp(-(t-tt)*13)*np.cos((t-tt)*88)
    s=.75*z; cx=np.clip(cx+OX0,540/s,1640-540/s); cy=np.clip(cy,960/s,2560-960/s); A=np.float32([[s,0,540-cx*s+k*.5],[0,s,960-cy*s+k]]); F=cv2.warpAffine(F,A,(W,H),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return F
FLAG=None
def trongtai(F,t,x,y,s):
    """trọng tài biên ngoài nét, giơ cờ"""
    im,a,o=L['P']; h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); q=((h[...,0]>17)&(h[...,0]<36)&(h[...,1]>90))[...,None]; v=im.max(2,keepdims=True).astype('f4'); im=np.where(q,np.clip((v-40)*.30,0,80)*np.array([1.05,1.,.95]),im).astype('u1'); im=im.copy(); [cv2.fillPoly(im,[np.int32([(X-o[0],Y-o[1]) for X,Y in P])],(58,55,52),cv2.LINE_AA) for P in ([(1262,1000),(1300,985),(1352,990),(1360,1100),(1440,1150),(1440,1290),(1385,1290),(1320,1190),(1262,1120)],)]; cv2.fillPoly(im,[np.int32([(X-o[0],Y-o[1]) for X,Y in ((1262,925),(1330,925),(1335,975),(1300,985),(1262,1000))])],(92,58,34)); im[:]=im
    dat(F,im,a,o,s,(1330,2060),(x,y),lambda u,v:quay(u,v,(1385,1000),-6,st(1010,945,v)))
    sx,sy=x+(1450-1330)*s,y+(1020-2060)*s; up=ek(t,((0,0),(.18,1),(9,1))); an=-1.25*up+.9*(1-up); L1=250*s; ex,ey=sx+np.cos(an)*L1,sy+np.sin(an)*L1; an2=an-.25; hx,hy=ex+np.cos(an2)*L1*.9,ey+np.sin(an2)*L1*.9
    cv2.line(F,(int(sx),int(sy)),(int((sx+ex)/2),int((sy+ey)/2)),(34,30,28),int(74*s),cv2.LINE_AA); cv2.line(F,(int((sx+ex)/2),int((sy+ey)/2)),(int(hx),int(hy)),(40,62,105),int(46*s),cv2.LINE_AA); cv2.circle(F,(int(hx),int(hy)),int(34*s),(46,70,118),-1,cv2.LINE_AA)
    a3=an2-.05; px,py=hx+np.cos(a3)*330*s,hy+np.sin(a3)*330*s; cv2.line(F,(int(hx-np.cos(a3)*50*s),int(hy-np.sin(a3)*50*s)),(int(px),int(py)),(70,90,110),max(3,int(13*s)),cv2.LINE_AA)
    n=16; top=[];bot=[]
    for i in range(n+1):
        k=i/n; wv=26*s*np.sin(k*5.5-t*17)*k; top.append((px+k*250*s,py+wv)); bot.append((px-np.cos(a3)*200*s+k*250*s,py-np.sin(a3)*200*s+wv))
    for i in range(n):
        for j in range(2):
            m=lambda P,Q,w:(P[0]*(1-w)+Q[0]*w,P[1]*(1-w)+Q[1]*w); q=[m(top[i],bot[i],j*.5),m(top[i+1],bot[i+1],j*.5),m(top[i+1],bot[i+1],j*.5+.5),m(top[i],bot[i],j*.5+.5)]; c=((30,215,250) if (i<n/2)==(j==0) else (40,40,225)); sh=.82+.18*np.cos(i/n*5.5-t*17); cv2.fillPoly(F,[np.int32(q)],tuple(float(v*sh) for v in c),cv2.LINE_AA)
def canhco(t):
    """cận cờ việt vị: cánh tay áo đen giơ cờ, cờ phất"""
    F=cv2.GaussianBlur(cv2.warpAffine(NK,np.float32([[1.1,0,-420-30*t],[0,1.1,-560]]),(W,H),borderMode=cv2.BORDER_REFLECT),(0,0),8); C=np.zeros((H,W,3),'f4'); C[:]=F
    an=np.deg2rad(ek(t,((0,-17),(.12,6),(.19,-3),(.26,0),(.7,1)))); pv=np.array([430.,2080]); c,s=np.cos(an),np.sin(an); R=lambda pts:np.int32([((pv+np.array([c*x-s*y,s*x+c*y]))*8) for x,y in pts])
    fp=lambda pts,col:cv2.fillPoly(C,[R(pts)],col,cv2.LINE_AA,3); pl=lambda pts,col,w,cl=False:cv2.polylines(C,[R(pts)],cl,col,w,cv2.LINE_AA,3); ink=(22,20,24)
    st0,st1=(12,-1010),(30,-1700); fp([(st0[0]-15,-760),(st0[0]+17,-760),(st1[0]+13,st1[1]),(st1[0]-13,st1[1])],(60,86,112)); fp([(st0[0]-13,-760),(st0[0]-2,-760),(st1[0]-1,st1[1]),(st1[0]-11,st1[1])],(120,160,190)); pl([(st0[0]-15,-760),(st0[0]+17,-760),(st1[0]+13,st1[1]),(st1[0]-13,st1[1])],ink,5,True)
    n=26; top=[];bot=[]
    for i in range(n+1): k=i/n; wv=46*np.sin(k*6-t*19)*k**.8; top.append((32+k*520,-1690+wv+18*k)); bot.append((22+k*520,-1240+wv*1.1+18*k))
    m=lambda A,B,w:(A[0]*(1-w)+B[0]*w,A[1]*(1-w)+B[1]*w)
    for i in range(n):
        sh=.80+.24*np.cos((i+.5)/n*6-t*19+.6)
        for j in (0,1): q=[m(top[i],bot[i],j*.5),m(top[i+1],bot[i+1],j*.5),m(top[i+1],bot[i+1],j*.5+.5),m(top[i],bot[i],j*.5+.5)]; col=(28,208,250) if (i<n/2)==(j==0) else (40,36,222); fp(q,tuple(min(255,v*sh) for v in col))
    pl(top+bot[::-1],ink,7,True); pl(top[2:-3],(235,245,250),3)
    da=np.array([78,118,178.]); arm=[(-98,-250),(-104,-420),(-92,-560),(-66,-700),(-60,-800),(62,-800),(68,-700),(96,-540),(106,-400),(100,-250)]; fp(arm,tuple(da)); 
    fp([(-98,-250),(-104,-420),(-92,-560),(-66,-700),(-60,-800),(-30,-800),(-34,-690),(-52,-540),(-58,-250)],tuple(da*1.28)); fp([(100,-250),(106,-400),(96,-540),(68,-700),(62,-800),(34,-800),(40,-680),(60,-520),(62,-250)],tuple(da*.66)); fp([(-10,-300),(-16,-470),(6,-640),(18,-640),(14,-470),(18,-300)],tuple(da*.86)); pl([(-20,-560),(-8,-650),(4,-720)],tuple(da*.5),5); pl([(30,-420),(38,-540),(30,-640)],tuple(da*.5),5); pl(arm,ink,8)
    slv=[(-150,300),(-156,-120),(-136,-290),(-60,-318),(60,-318),(138,-286),(160,-110),(156,300)]; fp(slv,(46,40,38)); fp([(-150,300),(-156,-120),(-136,-290),(-96,-304),(-108,-110),(-100,300)],(104,92,84)); fp([(-138,-262),(-134,-292),(-60,-320),(60,-320),(136,-290),(142,-258),(60,-288),(-60,-288)],(40,205,240)); pl([(20,-240),(40,-120),(30,40)],(24,20,20),8); pl([(-40,-230),(-60,-60)],(24,20,20),6); pl(slv,ink,9)
    fp([(-68,-742),(66,-742),(68,-704),(-70,-704)],(34,30,32)); pl([(-68,-742),(66,-742),(68,-704),(-70,-704)],ink,4,True); fp([(-34,-764),(26,-764),(30,-686),(-38,-686)],(60,56,60)); fp([(-24,-754),(18,-754),(20,-698),(-28,-698)],(200,214,210)); pl([(-34,-764),(26,-764),(30,-686),(-38,-686)],ink,5,True)
    fp([(-62,-795),(-96,-850),(-104,-960),(-80,-1030),(70,-1036),(98,-960),(84,-850),(60,-795)],tuple(da)); pl([(-62,-795),(-96,-850),(-104,-960),(-80,-1030)],ink,8); pl([(98,-960),(84,-850),(60,-795)],ink,8)
    for i in range(4):
        y=-1040+i*52; x0,x1=-70+i*4,104-i*7; f_=[(x0,y+8),(x0+16,y-3),(x1-26,y-6),(x1,y+8),(x1+4,y+28),(x1-14,y+48),(x0+14,y+50),(x0-4,y+30)]; fp(f_,tuple(da*(1.06-.05*i))); fp([(x0+4,y+9),(x0+18,y),(x1-30,y-2),(x1-14,y+8),(x0+10,y+18)],tuple(np.minimum(da*1.38,255))); fp([(x1-44,y+30),(x1-6,y+22),(x1-14,y+46),(x0+20,y+48),(x0+30,y+40)],tuple(da*.72)); pl(f_,ink,6,True); pl([(x1-52,y+4),(x1-46,y+20)],tuple(da*.5),4)
    th=[(-104,-940),(-86,-1000),(-54,-1010),(-28,-984),(10,-930),(28,-892),(10,-868),(-20,-880),(-60,-900)]; fp(th,tuple(da*1.1)); fp([(-96,-945),(-82,-990),(-56,-1000),(-34,-980),(-50,-968),(-74,-958)],tuple(np.minimum(da*1.4,255))); pl(th+[(-104,-880)],ink,7); fp([(2,-912),(16,-906),(22,-890),(8,-876),(-4,-888)],(170,190,225))
    z=1+.05*t; return cv2.warpAffine(C,np.float32([[z,0,540*(1-z)],[0,z,900*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def canh2(t):
    """Ronaldo ngồi ôm đầu, trọng tài biên giơ cờ phía sau"""
    p=t/1.32; z=1.0+.05*p; F=cv2.warpAffine(NK,np.float32([[.82,0,-150-20*p],[0,.82,-760]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    F=cv2.GaussianBlur(F,(0,0),4.2)
    A=np.float32([[z,0,540*(1-z)],[0,z,1300*(1-z)]]); F=cv2.warpAffine(F,A,(W,H),borderMode=cv2.BORDER_REFLECT)
    g=N[1990:2559,30:900]; g=cv2.resize(np.hstack([g,g[:,::-1]]),None,fx=1.3,fy=1.3)[40:].astype('f4'); y0=1235; gg=g[:H-y0,200:200+W]; w=np.clip((np.arange(H-y0))/170,0,1)[:,None,None]; F[y0:]=F[y0:]*(1-w)+gg*w
    sh=9*np.sin(t*2.1*6.283); br=3*np.sin(t*6); bongdo(F,560,1555,400,52,.75); im,a,o=L['K7']; dat(F,im,a,o,1.15*z,(1390*f,865*f),(440,1560),lambda u,v:tuple(np.add(quay(u,v,(1425*f,540*f),sh,st(560*f,500*f,v)),quay(u,v,(1390*f,850*f),2.2*np.sin(t*3),st(840*f,700*f,v)))),kieu=cv2.INTER_CUBIC); return F
def canh3(t,dap=False):
    """cận cột: vết bóng, Bounou ngoái nhìn"""
    th=t-(tP-I0); ru=0.
    p=t/1.8; z=1+.22*ss(0,1.8,t) if not dap else 1+.05*t+.05*np.exp(-max(th,0)*9)*(th>=0); F=cv2.GaussianBlur(cv2.warpAffine(NK,np.float32([[1.25,0,-420],[0,1.25,-1500]]),(W,H),borderMode=cv2.BORDER_REFLECT),(0,0),7)
    ov=F.copy(); 
    for i in range(24): x=690-i*46; cv2.line(ov,(x,0),(x-10,H),(205,196,186),3,cv2.LINE_AA)
    for i in range(44): cv2.line(ov,(0,i*46),(700,i*46),(205,196,186),3,cv2.LINE_AA)
    F=F*.45+cv2.GaussianBlur(ov,(0,0),1.6)*.55
    hd=ek(t,((0,-3),(.2,-3),(.45,11),(1.0,10),(1.25,-2),(1.8,-3))); g=ek(t,((0,-.6),(.2,-.6),(.36,2.),(1.0,2.),(1.12,-.6),(1.8,-.6))); 
    F=np.ascontiguousarray(F[:,::-1])
    if not dap: bounou(F,t,705,2290,2.15,g,-3-1.5*np.sin(t*2.4),(6,4),-6+4*np.sin(t*4),-hd,lat=True)
    else:
        q=max(th,0); re=np.exp(-q*3.2)*(1-np.exp(-q*38)) if th>=0 else 0; bounou(F,t,705+60*(1-ss(0,.15,t))+14*re,2290,2.15,1.9,-4+7*re,(2+26*re,12+74*re),-14+70*re,-8+30*re,nham=-.02,lat=True)
        ru=15*np.exp(-q*5)*np.cos(q*80) if th>=0 else 0
    F=np.ascontiguousarray(F[:,::-1])
    x=int(775+ru); w=96
    for i in range(-w,w):
        k=(i+w)/(2*w); c=np.interp(k,[0,.08,.3,.55,.85,1],[120,205,252,238,170,96]); cv2.line(F,(x+i,0),(x+i,H),(float(c),float(c*.985),float(c*.97)),1)
    rm=np.random.default_rng(2); m=np.zeros((H,W),'f4'); cv2.ellipse(m,(x-18,900),(66,82),12,0,360,.55,-1,cv2.LINE_AA); 
    for i in range(16): a=rm.random()*6.28; r=rm.uniform(30,86); cv2.ellipse(m,(int(x-18+np.cos(a)*r*.7),int(900+np.sin(a)*r)),(int(rm.uniform(5,14)),int(rm.uniform(4,10))),rm.uniform(0,180),0,360,.5,-1,cv2.LINE_AA)
    h=np.zeros((H,W),'f4')
    for an in range(0,360,60): cv2.ellipse(h,(int(x-18+np.cos(np.deg2rad(an))*40),int(900+np.sin(np.deg2rad(an))*50)),(15,17),0,0,360,.12,-1,cv2.LINE_AA)
    if dap and th<.05: m*=0; h*=0
    m=np.clip(cv2.GaussianBlur(m,(0,0),3)-cv2.GaussianBlur(h,(0,0),2),0,1); m[:,:x-w]=0; m[:,x+w:]=0; F=F*(1-m[...,None])+np.array([52,84,70])*m[...,None]
    cv2.line(F,(x-w,0),(x-w,H),(40,34,30),4,cv2.LINE_AA); cv2.line(F,(x+w,0),(x+w,H),(30,26,24),5,cv2.LINE_AA)
    if dap:
        im,a,o=L['ball']
        if th<0: k=np.clip(t/(tP-I0),0,1); bx,by,br=1330+(822-1330)*k,-190+(880+190)*k,190-72*k
        else: bx,by,br=822+1150*th,880-260*th+1500*th*th,118+75*th
        sq=1-.24*np.exp(-(th/.03)**2)
        A=np.float32([[br/92*sq,0,bx],[0,br/92/sq**.5,by]]); A[:,2]+=A[:,:2]@o; R=cv2.getRotationMatrix2D((94,94),th*500,1); A=np.vstack([A,[0,0,1]])@np.vstack([R,[0,0,1]]); b=cv2.warpAffine(np.dstack([im*a[...,None],a]).astype('f4'),A[:2].astype('f4'),(W,H),flags=cv2.INTER_CUBIC); F=F*(1-b[...,3:])+np.clip(b[...,:3],0,255); F=np.ascontiguousarray(F)
        if 0<=th<.17:
            k=th/.17
            for i in range(14): an=i*.4488+.1; a0,a1=130+150*k,190+300*k; cv2.line(F,(int(800+np.cos(an)*a0),int(890+np.sin(an)*a0)),(int(800+np.cos(an)*a1),int(890+np.sin(an)*a1)),(255,252,240),max(1,int(20*(1-k))),cv2.LINE_AA)
        if th>=0:
            for i in range(20):
                r=np.random.default_rng(i); vx,vy=r.uniform(-500,700),r.uniform(-700,100); X,Y=800+vx*th,890+vy*th+1500*th*th; cv2.circle(F,(int(X),int(Y)),int(r.uniform(4,9)),(235,238,240),-1,cv2.LINE_AA)
    F=np.ascontiguousarray(F[:,::-1])
    return cv2.warpAffine(F,np.float32([[z,0,480*(1-z)],[0,z,900*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def den(F,t):
    b=cv2.resize(np.maximum(F-218,0),(W//8,H//8),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.GaussianBlur(b,(0,0),7),(W,H)); return F+b*1.1*np.array([1.2,1.,.85])
def anh(i):
    t=i/30.
    if I0-1e-6<=t<I1-1e-6: F=canh3(t-I0,True)
    elif t<cA-1e-6: F=canh1(t)
    elif t<4.42-1e-6: F=canhco(t-cA)
    elif t<cB-1e-6: F=canh2(t-cA)
    else: F=canh3(t-cB)
    F=np.ascontiguousarray(np.clip(den(F,t),0,255).astype('f4'))
    if 1.75<=t<I0: ghi(F,(('OVERHEAD KICK...',W_),),118,1590,(t-1.75)/.13)
    elif tP<=t<cA: ghi(F,(('THE POST!',Y_),),190,1500 if t<I1 else 1560,(t-tP)/.13)
    elif cA+.15<=t<cB: ghi(F,(('OFFSIDE ANYWAY',W_),),138,1640,(t-cA-.15)/.13)
    elif t>=cB+.1: ghi(F,(('REMEMBER',W_),('THE POST',Y_)),158,1440,(t-cB-.1)/.13)
    return np.clip(F,0,255).astype('u1')
if __name__=='__main__':
    if sys.argv[1]=='thu':
        ts=[float(x) for x in sys.argv[2:]]
        with Pool(4) as p: Q=p.map(anh,[round(x*30) for x in ts],chunksize=1)
        n=6; Q=[cv2.resize(x,(432,768),interpolation=cv2.INTER_AREA) for x in Q]; Q+=[np.zeros_like(Q[0])]*(-len(Q)%n); cv2.imwrite('z.jpg',np.vstack([np.hstack(Q[i:i+n]) for i in range(0,len(Q),n)]))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        with Pool(4) as p:
            P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p {o}'.split(),stdin=-1)
            for fr in p.imap(anh,range(a,b),chunksize=2): P.stdin.write(fr.tobytes())
            P.stdin.close(); P.wait()
