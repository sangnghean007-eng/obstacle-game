"""Cảnh 3c (1,5 giây): trọng tài hạ tay chỉ chấm, khán đài bật dậy, Reinildo dang tay "tôi á?" rồi ôm mặt, máy đẩy vào anh. python3 canh3c.py anh 0 .5 | i/n"""
import sys,os; L='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/'; sys.path[:0]=['/tmp/c3','/tmp/cd',L+'nen']; os.environ['KHAN']=L+'nen/khan-gia/khan-vui.png'; os.environ['BIEN']='0'
from ghep import *; from san3 import San; import xuong as X_
C='/tmp/c3/'; FPS=24; GIAY=1.5; HOR,CAO=1157,.8; Q=1.5
K_R3=dict(N=(598,576),D=(606,376),sX=(322,612),eX=(106,576),wX=(142,288),gX=(195,155),sG=(792,630),eG=(1036,620),wG=(983,332),gG=(947,199),hX=(372,1284),hG=(637,1284),kX=(359,1638),kG=(704,1638),aX=(359,2036),aG=(757,2058),tX=(239,2169),tG=(784,2249))
K_OM=dict(N=(306,430),D=(306,200),sX=(148,525),eX=(100,803),wX=(247,525),gX=(247,330),sG=(625,508),eG=(592,820),wG=(411,541),gG=(355,345),hX=(235,1180),hG=(540,1180),kX=(273,1606),kG=(592,1606),aX=(273,2033),aG=(635,2050),tX=(197,2213),tG=(635,2279))
K_TT=dict(N=(199,185),D=(206,78),sX=(149,256),eX=(235,299),wX=(363,309),gX=(434,303),sG=(280,263),eG=(306,363),wG=(370,470),gG=(398,527),hX=(142,555),hG=(228,555),kX=(142,712),aX=(50,890),tX=(78,968),kG=(235,719),aG=(270,926),tG=(356,976))
import tachdo; R3=tachdo.tachr(X_.Tranh(C+'x_r3.png',K_R3,2230/1.8,thutu=((11,12,13),(8,9,10),(0,1),(5,6,7),(2,3,4)),cung=12)); OM=X_.Tranh(C+'x_om.png',K_OM,1345.); TT=X_.Tranh(C+'tt_than.png',K_TT,1010/1.85,G=3,bk={2:.12,3:.001,4:.001}); TAY=cv2.imread(C+'tt_tay.png',-1).astype('f4'); TAY=np.dstack([TAY[...,:3]*TAY[...,3:]/255,TAY[...,3]])
nay=lambda x: 0 if x<=0 else 1-np.exp(-6*x)*np.cos(10*x)
def bong_(O,x,y,rx,k=.45):
    z=np.zeros((960,540),np.float32); cv2.ellipse(z,(int(x/2),int(y/2)),(max(1,int(rx/2)),max(1,int(rx*.12/2))),0,0,360,1.,-1); m=cv2.resize(cv2.GaussianBlur(z,(0,0),5),(1080,1920))[...,None]*k; O[:]=O*(1-m)+O*np.array((.3,.36,.28),np.float32)*m
def mh(cam,x,y): return (x-cam[0])*cam[2]+540,(y-cam[1])*cam[2]+960
def dat(O,T,G,th,cam,X,sm,neo,day=.10):                                      # đặt giữa hai cổ chân ở X, cỏ đúng cỡ sm (px một mét)
    pm=sm*cam[2]; Q_=X_.dungxuong(G,(0,0),pm,th); x,y=mh(cam,X,HOR+CAO*sm); a=(Q_['aX']+Q_['aG'])/2 if neo=='2' else Q_[neo]; d=np.array((x,y-day*pm))-a; bong_(O,x,y,.5*pm); Q_={k:v+d for k,v in Q_.items()}; X_.ve(O,T,Q_,pm); return Q_
CHI=.33                                                                      # tiếng còi, tay chỉ dứt khoát
def trongtai(O,t,cam):
    lui=float(muot(t,.70,1.15)); ha=float(muot(t,.78,1.02))
    k=nay((t-CHI+.13)/.30); b=float(muot(t,0,.34)); g=-105*(1-k)+20*k; rung=2.5*np.sin(t*30)*float(muot(t,.4,.6))
    th=dict(N=(3*(1-b)+2*k,1.),D=(6*k+1.5*np.sin(t*9),1.),eG=(-14*(1-b)+6*np.sin(t*7),1.),wG=(-10*(1-b),1.),kX=(6*(1-b),1.),aX=(10*(1-b),1.))
    Q_=dat(O,TT,TT.goc(),th,cam,196+14*b-95*lui,500,'aG',.115)
    f=500*cam[2]/TT.pm; r=np.deg2rad(-46*(1-k)+17*k+rung+62*ha); vx=np.array((192,286.))-K_TT['sX']; p=Q_['sX']+vx*f; M=np.float32([[np.cos(r)*f,-np.sin(r)*f,0],[np.sin(r)*f,np.cos(r)*f,0]]); M[:,2]=p-M[:,:2]@np.float32((192,286)); w=cv2.warpAffine(TAY,M,(1080,1920),flags=cv2.INTER_AREA if f<.6 else cv2.INTER_LINEAR); O[:]=O*(1-w[...,3:]/255)+w[...,:3]
D0,O0,O1=.36,.96,1.10                                                         # dang tay; thu tay về cằm; úp mặt
SPR=dict(eX=(-14,1.),wX=(-44,1.),gX=(-40,1.),eG=(14,1.),wG=(44,1.),gG=(40,1.))
GIUA=dict(eX=(-30,1.),wX=(40,.94),gX=(22,1.),eG=(12,1.),wG=(-42,.94),gG=(-30,1.),N=(-5,.97),D=(-7,.9))   # dáng chuyển: hai tay ngang cằm, đầu cúi
def rein(O,t,cam):
    k=float(np.clip(nay((t-D0)/.30),0,1.08)); m=float(muot(t,O0,O1)); s=np.sin(t*24)*float(muot(t,.55,.65))*(1-float(muot(t,.88,.96)))
    if t<O1+.10:
        G=R3.goc(); th={}
        for c in set(SPR)|set(GIUA): a,_=SPR.get(c,(0,1.)); b,f=GIUA.get(c,(0,1.)); th[c]=(a*k*(1-m)+b*m,1+(f-1)*m)
        e=float(np.clip((t-O1)/.10,0,1)); th['wX']=(th['wX'][0]+7*e,th['wX'][1]); th['wG']=(th['wG'][0]-7*e,th['wG'][1]); th['D']=(th['D'][0]+7*s+(1-m)*2*np.sin(t*8)-9*e,th['D'][1]); th['N']=(th['N'][0]+(1-m)*1.2*np.sin(t*6),th['N'][1]-.05*e); th['eX']=(th['eX'][0]+4*s,1.); th['eG']=(th['eG'][0]-4*s,1.)
        R3.phu=(R3.phu_ if m<.35 else [R3.phu_[2],R3.phu_[1],R3.phu_[0]]); dat(O,R3,G,th,cam,RX,RS,'2'); return
    u=t-O1-.10; g=float(muot(t,1.22,1.45)); q=float(muot(u,-.02,.13)); dat(O,OM,OM.goc(),dict(D=(2.5*np.sin(u*17)*g+7*(1-q),1.),N=(0,.93+.055*q-.03*g)),cam,RX+22-14*(1-q),RS*(.94+.06*q),'2')
RX,RS=795,520; R3.phu_=list(R3.phu)
PL=C+'nen3c.png'; S=San((5,13,.8),(-2,4,1.7),42,W=int(1080*Q),H=int(1920*Q),ss=1)
if not os.path.exists(PL): cv2.imwrite(PL,S.ve(khung=False)[...,::-1]); cv2.imwrite(PL[:-4]+'g.png',S.ve()[...,::-1])
N=cv2.imread(PL); NG=cv2.imread(PL[:-4]+'g.png'); GM=(np.abs(NG.astype(int)-N).max(2)>1)[...,None]; hh,ww=N.shape[:2]; r_=np.random.default_rng(3)
lu=lambda lo,hi,c=88: cv2.resize(r_.uniform(lo,hi,(hh//c+2,ww//c+2)).astype('f4'),(ww,hh),interpolation=cv2.INTER_CUBIC); PH,TS,BD=lu(0,6.28),lu(13,19),lu(4,9); UX,VY=np.meshgrid(np.arange(ww,dtype='f4'),np.arange(hh,dtype='f4'))
# khán đài dưới: giữa mép ban công (chéo) và biển quảng cáo
MEP=(np.clip((1085*Q-VY)/40,0,1)*np.clip((VY-(300+330*UX/ww)*Q)/90,0,1)).astype('f4')
for x0,y0,x1,y1 in ((86,560,112,1090),(896,600,922,1090)): z=np.zeros((hh,ww),np.uint8); cv2.line(z,(int((x0+14)*Q),int(y0*Q)),(int((x1+14)*Q),int(y1*Q)),255,int(70*Q)); MEP*=1-cv2.GaussianBlur(z,(0,0),12).astype('f4')/255          # lối đi đứng yên
def nen(t):
    h=float(muot(t,CHI-.02,CHI+.12)); y=VY+MEP*(BD*(.12+.88*h)*np.sin(TS*t+PH)); return np.where(GM,NG,cv2.remap(N,UX,y.astype('f4'),1,borderMode=cv2.BORDER_REPLICATE)).astype('f4')
SAP=Nguoi(C+'x_sap.png',(900,700),1470,1.83,lambda t:dict(dau=3*np.sin(t*15)*(1-float(muot(t,.4,.5)))-9*float(muot(t,.42,.6)),dua=0,vai=0),dau=dict(tam=(440,430),hop=(270,30,520,450),mep=40),dua=(900,700,560,640))
def camera(t):
    k=float(muot(t,.60,1.30)); z=1.0+.02*t+.42*k; cx=540+(790-540)*k; cy=960+(958-960)*k; u=t-CHI
    if u>0: cy+=9*np.exp(-u*14)*np.cos(u*55)
    return (max(540/z+1,min(1080-540/z-1,cx)),max(960/z+1,min(1920-960/z-1,cy)),z)
def F(t):
    cam=camera(t); g=nen(t); U,V=np.meshgrid(np.arange(1080,dtype='f4'),np.arange(1920,dtype='f4')); O=cv2.remap(g,(((U-540)/cam[2]+cam[0])*Q).astype('f4'),(((V-960)/cam[2]+cam[1])*Q).astype('f4'),1,borderMode=cv2.BORDER_REPLICATE)
    trongtai(O,t,cam); rein(O,t,cam)
    return O.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='anh': cv2.imwrite('z.jpg',np.hstack([cv2.resize(F(float(x)),None,fx=.5,fy=.5,interpolation=3) for x in sys.argv[2:]]))
    else:
        i,n=map(int,sys.argv[1].split('/')); os.makedirs('f3c',exist_ok=True)
        for k in range(i,round(GIAY*FPS),n): cv2.imwrite(f'f3c/{k:04d}.png',F(k/FPS))
