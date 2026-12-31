import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import splprep,splev
W,H=1080,1920
F='/usr/share/fonts/opentype/inter/'; 
def doc(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB).astype(np.float32)
def ghi(p,o): cv2.imwrite(p,cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
def cong(P,n=80,kin=False):
    P=np.array(P,float); 
    if len(P)<3: return np.linspace(P[0],P[1],n)
    t,_=splprep(P.T,s=0,k=min(3,len(P)-1),per=kin); return np.array(splev(np.linspace(0,1,n),t)).T
def mat(P,w=0,blur=0,tru=False):
    z=np.zeros((H*2,W*2),np.uint8); Q=[np.int32(np.array(P)*2*16)]
    if w: cv2.polylines(z,Q,tru,255,max(1,int(round(w*2))),cv2.LINE_AA,4)
    else: cv2.fillPoly(z,Q,255,cv2.LINE_AA,4)
    a=cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    return cv2.GaussianBlur(a,(0,0),blur) if blur else a
def to(o,a,c,k=1.): a=a[...,None]*k; o[:]=o*(1-a)+np.array(c,np.float32)*a
def ve(o,P,c,w=0,s=True,k=1.,ma=None):
    a=mat(cong(P) if s and w else P,w); to(o,a if ma is None else a*ma,c,k)
def hsv(o): return cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32)
def mem(m,b=.7): return cv2.GaussianBlur(m.astype(np.float32),(0,0),b)
def ladoi(o,P,chon,ramp,b=.8):                                               # đổi màu trong vùng, giữ sáng tối và nét viền: ramp [(V,(r,g,b))]
    h=hsv(o); m=chon(h)*(mat(P)>.5); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); v=h[...,2]; x=[r[0] for r in ramp]
    n=np.stack([np.interp(v,x,[r[1][i] for r in ramp]) for i in range(3)],-1); a=mem(m,b)[...,None]; o[:]=o*(1-a)+n*a
do=lambda h:((h[...,0]<9)|(h[...,0]>168))&(h[...,1]>120)&(h[...,2]>45)
def aodo(o): return mem(cv2.morphologyEx((do(hsv(o))&(hsv(o)[...,2]>95)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)),.6)
def dan(o,art,x,y,w,goc=0,ma=None,k=.97,xien=0):
    h0,w0=art.shape[:2]; s=w/w0; c,n=np.cos(np.deg2rad(goc)),np.sin(np.deg2rad(goc)); pre=cv2.GaussianBlur(art,(0,0),max(.01,.4/s)) if s<.6 else art
    A=np.array([[c*s,-n*s+xien*s,0],[n*s,c*s,0]],np.float32); A[:,2]=np.array([x,y])-A[:,:2]@np.array([w0/2,h0/2]); p=cv2.warpAffine(pre,A,(W,H),flags=cv2.INTER_LINEAR); a=p[...,3]/255*k
    if ma is not None: a=a*ma
    ref=o.max(2); r=np.percentile(ref[a>.5],85) if (a>.5).any() else 255; g=np.clip(ref/r,.72,1.03); g=cv2.GaussianBlur(g,(0,0),2)
    o[:]=o*(1-a[...,None])+p[...,:3]*g[...,None]*a[...,None]
def chu(s,col,f=F+'Inter-Bold.otf',z=160,sp=0):
    t=ImageFont.truetype(f,z); b=t.getbbox(s); im=Image.new('RGBA',(b[2]-b[0]+20,b[3]-b[1]+20),(*col,0)); ImageDraw.Draw(im).text((10-b[0],10-b[1]),s,font=t,fill=(*col,255)); return np.asarray(im).astype(np.float32)
def adi(col):
    im=Image.new('RGBA',(300,220),(*col,0)); d=ImageDraw.Draw(im)
    for x,h in ((20,70),(100,130),(180,200)): d.polygon([(x,232-h),(x+52,202-h),(x+52+h*.42,210),(x+h*.42-6,210)],fill=(*col,255))
    return np.asarray(im).astype(np.float32)
def snap(col=(255,255,255)):                                                  # hình tròn có nét ngọn lửa
    im=Image.new('RGBA',(420,420),(*col,0)); d=ImageDraw.Draw(im); d.ellipse((20,20,400,400),fill=(*col,255))
    P=np.r_[cong([(250,60),(150,130),(170,205),(255,250),(250,320),(165,372)]),cong([(165,372),(320,330),(330,235),(245,180),(225,130),(250,60)])]; d.polygon([tuple(p) for p in P],fill=(*col,0)); return np.asarray(im).astype(np.float32)
def huy():                                                                    # huy hiệu MU vẽ giản lược
    im=Image.new('RGBA',(440,480),(120,20,20,0)); d=ImageDraw.Draw(im); Y=(247,200,46,255); R=(205,28,34,255); K=(40,18,18,255)
    d.ellipse((30,40,410,440),fill=K); d.ellipse((42,52,398,428),fill=Y); d.ellipse((58,68,382,412),fill=R)
    f=ImageFont.truetype(F+'Inter-Bold.otf',46)
    for s,y in (('MANCHESTER',84),('UNITED',350)): b=d.textlength(s,font=ImageFont.truetype(F+'Inter-Bold.otf',30)); d.text((220-b/2,y+8),s,font=ImageFont.truetype(F+'Inter-Bold.otf',30),fill=Y)
    d.polygon([(130,135),(310,135),(310,250),(285,310),(220,345),(155,310),(130,250)],fill=K); d.polygon([(138,143),(302,143),(302,248),(279,303),(220,335),(161,303),(138,248)],fill=Y); d.polygon([(150,205),(290,205),(290,247),(270,295),(220,322),(170,295),(150,247)],fill=R)
    d.ellipse((205,212,235,242),fill=Y); d.polygon([(205,242),(235,242),(246,300),(220,290),(194,300)],fill=Y); d.line([(255,215),(255,300)],fill=Y,width=7); d.line([(150,172),(290,172)],fill=K,width=16)
    return np.asarray(im).astype(np.float32)
def phu():                                                                    # phù hiệu giải tay áo
    im=Image.new('RGBA',(300,300),(40,30,80,0)); d=ImageDraw.Draw(im); d.ellipse((10,10,290,290),fill=(245,245,250,255)); d.ellipse((24,24,276,276),fill=(44,32,92,255)); d.polygon([(100,95),(125,60),(145,90),(175,60),(195,95),(215,150),(190,215),(150,240),(110,205),(90,150)],fill=(245,245,250,255)); d.ellipse((125,135,143,153),fill=(44,32,92,255)); d.ellipse((165,135,183,153),fill=(44,32,92,255)); return np.asarray(im).astype(np.float32)
TR=(252,251,248); DEN=(26,25,29); DO,DOT=(206,48,46),(150,32,34)
def tuyet(o,x,y,r,k,A):                                                       # bông tuyết vào mặt nạ chữ biển
    for i in range(6):
        a=i*np.pi/3+.1; e=(x+r*np.cos(a),y+r*np.sin(a)); A[:]=np.maximum(A,mat([(x,y),e],r*.1))
        for f in (.5,.75):
            for s in (-1,1): p=(x+r*f*np.cos(a),y+r*f*np.sin(a)); A[:]=np.maximum(A,mat([p,(p[0]+r*.26*np.cos(a+s*.9),p[1]+r*.26*np.sin(a+s*.9))],r*.08))
def bien(o,vung,nen,chon,vecto):                                             # biển sau lưới: đổi nền sang đỏ, chữ nằm SAU sợi lưới
    B=np.array(nen,np.float32); al=np.clip((o[...,0]-B[0])/(250-B[0]),0,1); sh=np.clip(o[...,2]/B[2],.55,1.12); m=mem(chon(o)*(mat(vung)>.5),.7)[...,None]
    R=np.array((196,36,42),np.float32)*(1-vecto[...,None])+np.array((246,240,236),np.float32)*vecto[...,None]; n=R*np.where(al>.12,1,sh)[...,None]*(1-al[...,None])+np.array((250,250,250),np.float32)*al[...,None]; o[:]=o*(1-m)+n*m
def chumat(L):                                                                 # [(chuỗi, x, y, cỡ)] -> mặt nạ
    im=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(im)
    for s,x,y,z in L: d.text((x*2,y*2),s,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',z*2),fill=255)
    return np.asarray(im.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
