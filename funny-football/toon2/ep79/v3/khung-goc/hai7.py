# hai dong doi 2 va 25 ban ve lai (hai7a, 832x1472): in bo ao that, bang Mojaz, mau K6 -> goc/K6-8.png. Toa do theo 832x1472
import cv2,numpy as np,os,subprocess
from PIL import Image,ImageDraw,ImageFont
K=2; o=cv2.imread('/tmp/w/hai7a.png'); 
def lau(b,r=4):
    global o
    m=np.zeros(o.shape[:2],np.uint8); x0,y0,x1,y1=b; m[y0:y1,x0:x1]=255; o=cv2.inpaint(o,m,r,cv2.INPAINT_TELEA)
def chep(b,dx,dy):
    global o
    x0,y0,x1,y1=b; m=np.zeros(o.shape[:2],np.float32); m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]; o=(o*(1-m)+np.roll(o,(-dy,-dx),(0,1))*m).astype(np.uint8)
chep((702,765,718,787),-1,-32); chep((722,943,736,970),-2,-36)
for b in ((599,440,611,455),(590,432,599,440),(355,832,376,896),(472,654,526,678),(240,850,250,858)): lau(b)
H,W=1472*K,832*K; o=cv2.resize(o,(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(o,(0,0),1.6); o=np.clip(o*1.4-b*.4,0,255).astype(np.uint8)
def vung(ds,mo=1.5):
    m=np.zeros((H,W),np.float32)
    for q in ds: cv2.fillPoly(m,[np.int32(np.array(q)*K*16)],1.,cv2.LINE_AA,4)
    return cv2.GaussianBlur(m,(0,0),mo) if mo else m
hs=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); v=o.astype(np.float32)
# quan lot den -> da dui
for q,da in (([(136,1096),(220,1112),(218,1136),(138,1126)],(172,1150)),([(312,1112),(404,1100),(404,1130),(314,1140)],(365,1155)),([(520,996),(600,1000),(598,1014),(522,1012)],(560,1022)),([(650,994),(722,992),(722,1006),(652,1010)],(690,1020))):
    m=vung([q],0)*(o.max(2)<70); m=cv2.morphologyEx(m.astype(np.float32),cv2.MORPH_OPEN,np.ones((7,7))); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),1.2)[...,None]; x,y=da; c=np.median(o[y*K-12:y*K+12,x*K-12:x*K+12].reshape(-1,3),0)*.6; v=v*(1-m)+c*m
# mau vang keo ve K6
t=cv2.imread('goc/K6-2.png'); th=cv2.cvtColor(t,cv2.COLOR_BGR2HSV); tv=(th[...,0]>18)&(th[...,0]<30)&(th[...,1]>150)&(th[...,2]>120); T=cv2.cvtColor(t,cv2.COLOR_BGR2LAB)[tv].astype(np.float32); vg=((hs[...,0]>18)&(hs[...,0]<32)&(hs[...,1]>140)&(hs[...,2]>110)); L=cv2.cvtColor(v.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32); d=np.median(T,0)-np.median(L[vg],0); print('lech vang',d); f=cv2.GaussianBlur(vg.astype(np.float32),(0,0),1.2)[...,None]; v=cv2.cvtColor((L+d*f*np.float32([.3,.9,.9])).clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
G=v.copy(); nen_=cv2.GaussianBlur(v,(0,0),16).max(2)+1
def dat(a,cx,cy,w,goc=0,cong=0,al_=.94):
    """in duoi net muc va duoi bong nep; cong: uon theo than"""
    global v; h_,w_=a.shape[:2]; s=w*K/w_; M=cv2.getRotationMatrix2D((w_/2,h_/2),goc,s); M[0,2]+=cx*K-w_/2; M[1,2]+=cy*K-h_/2; q=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),max(.01,.4/s)),M,(W,H),flags=cv2.INTER_LINEAR)
    lu=G.max(2); mx=np.percentile(lu[int((cy-w*.3)*K):int((cy+w*.3)*K),max(0,int((cx-w*.4)*K)):int((cx+w*.4)*K)],80); sh=np.clip(cv2.GaussianBlur(lu,(0,0),1)/mx,.3,1.05)[...,None]; al=q[...,3:]*al_*np.clip((sh-.42)/.2,0,1); c=q[...,:3]/np.maximum(q[...,3:],1e-3)*255; v=v*(1-al)+c*sh*al
Q={n:cv2.imread('/tmp/v8/in-ao/%s.png'%n,-1).astype(np.float32)/255 for n in ('huy-hieu','aroya','kafd','nike','kings-cup')}
for t in Q.values(): t[...,:3]*=t[...,3:]
BO='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def chu(s,co,w,h,mau=(150,62,24),font=BO):
    i=Image.new('L',(w,h)); ImageDraw.Draw(i).text((w//2,h//2),s,font=ImageFont.truetype(font,co),fill=255,anchor='mm'); a=np.array(i).astype(np.float32)/255; return np.dstack([a*c/255 for c in mau]+[a])
def so2():
    a=chu('2',420,320,420); return cv2.resize(a[40:380],(230,350))
# soc xanh manh dut doan
def soc(ds):
    global v
    L=np.zeros((H,W),np.float32); d=np.array(ds,float); n=int(sum(np.hypot(*(b-a)) for a,b in zip(d,d[1:]))/11); tt=np.linspace(0,1,len(d)); g=lambda u:np.array([np.interp(u,tt,d[:,0]),np.interp(u,tt,d[:,1])])
    for j in range(n):
        a,b=g(j/n),g((j+.7)/n); cv2.line(L,tuple(np.int32(a*K*16)),tuple(np.int32(b*K*16)),1.,2,cv2.LINE_AA,4)
    lu=np.clip(G.max(2)/230,.3,1); L=(cv2.GaussianBlur(L,(0,0),.7)*.55*np.clip((lu-.42)/.2,0,1))[...,None]; v=v*(1-L)+np.float32([150,72,34])*lu[...,None]*L
soc([(207,482),(200,620),(196,760),(192,900)]); soc([(330,482),(340,620),(342,760),(346,898)]); soc([(588,520),(582,640),(577,800)]); soc([(668,518),(670,640),(673,800)])
# 25 nguc
dat(Q['nike'],584,532,24,-3); dat(Q['huy-hieu'],668,532,31,2); dat(Q['aroya'],627,548,36,0); dat(Q['kafd'],627,586,96,0); 
dat(Q['kings-cup'],742,512,16,14)
# 25 quan: phai so 25 + huy hieu, trai Nike
dat(chu('25',120,200,140),548,928,23,2); dat(Q['huy-hieu'],547,956,19,2); dat(Q['nike'],706,978,15,-3)
# 2 lung: ten tren so
dat(chu('AL-GHANNAM',100,760,140),266,556,124,0); dat(so2(),268,662,100,0)
dat(chu('2',120,140,140),160,1060,18,4)
# bang quang cao
FA=BO; a=chu('موجز',150,460,215,(62,26,150)); 
bg=vung([[(0,645),(832,644),(832,694),(0,699)]],0)*(np.abs(G-G.mean(2,keepdims=True)).max(2)<26)*(G.min(2)>150); bg=cv2.erode(bg.astype(np.float32),np.ones((5,5))); v1=v.copy()
for x in range(36,800,104): dat(a,x,668,92,0)
v=v1*(1-bg[...,None])+cv2.GaussianBlur(v,(0,0),1.6)*bg[...,None]
z=1.05; o=cv2.warpAffine(v.clip(0,255).astype(np.uint8),np.float32([[1080/W*z,0,-.5*(z-1)*1080],[0,1920/H*z,0]]),(1080,1920),flags=cv2.INTER_AREA)
cv2.imwrite('goc/K6-8.png',o); cv2.imwrite('z.jpg',np.hstack([o,np.vstack([cv2.resize(o[420:900,600:1080],(960,960)),cv2.resize(o[1000:1600,420:1020],(960,960))])]))
