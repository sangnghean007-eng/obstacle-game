# sua7.py: sửa bốn khung theo người duyệt (logo, tên áo, cỏ, Koulibaly, Bounou quay lưng)
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
IN='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def g(d,i): return np.asarray(Image.open(f'{d}/goc{i}.png').convert('RGB')).astype(np.float32)
def chu(a,s,x,y,h,col,goc=0,sx=.8,vai=None,toi=False,al=.96,font=IN,shear=0.):
    S=8; F=ImageFont.truetype(font,int(h*S/.727)); w=int(F.getlength(s))+40; hh=int(h*S*1.7); im=Image.new('L',(w,hh)); ImageDraw.Draw(im).text((w/2,hh/2),s,font=F,fill=255,anchor='mm')
    m=np.asarray(im).astype(np.float32)/255; m=cv2.GaussianBlur(m,(0,0),S*.35); c,sn=np.cos(np.radians(goc)),np.sin(np.radians(goc)); k=1/S
    A=np.float32([[c*k*sx,-sn*k+c*k*shear,0],[sn*k*sx,c*k+sn*k*shear,0]]); A[:,2]=[x,y]-A[:,:2]@np.array([w/2,hh/2]); m=cv2.warpAffine(m,A,(a.shape[1],a.shape[0]),flags=cv2.INTER_AREA)
    L=a.mean(2); med=np.median(L[m>.5]); sh=np.clip(L/med,.55,1.12)[...,None]; giu=np.clip((L/med-.45)/.25,0,1)
    if vai is not None: giu=giu*vai(a)
    giu=np.ones_like(giu) if toi else giu; sh=np.clip(sh,.86,1.03) if toi else sh; m=(m*giu*al)[...,None]; return a*(1-m)+np.array(col,np.float32)*sh*m
def swoosh(a,x,y,w,col):
    p=np.array([(0,.30),(.10,.62),(.24,.70),(.45,.62),(1,.30),(.42,.52),(.22,.56),(.10,.50),(.08,.36),(.14,.12)])*w+[x,y-w*.4]; m=np.zeros((a.shape[0]*4,a.shape[1]*4),np.uint8); cv2.fillPoly(m,[np.int32(p*4)],255); m=cv2.resize(m,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; return a*(1-m)+np.array(col,np.float32)*m
def va(a,z,r=3):
    m=np.zeros(a.shape[:2],np.uint8); 
    for x0,y0,x1,y1 in z: m[y0:y1,x0:x1]=1
    return cv2.inpaint(np.clip(a,0,255).astype(np.uint8),m,r,cv2.INPAINT_TELEA).astype(np.float32)
XAM=(38,58,62)
def ra(a,n,x0,y0,w):
    h=int(w*16/9); im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).crop((x0,y0,x0+w,y0+h)).resize((1080,1920),3).filter(ImageFilter.UnsharpMask(2,60,2)); im.save(f'khung/K-{n}.png'); return im
def tachden(a,P,trang=()):
    """tách thủ môn áo đen trong đa giác P"""
    m=np.full(a.shape[:2],cv2.GC_BGD,np.uint8); poly=np.zeros_like(m); cv2.fillPoly(poly,[np.int32(P)],1); u=a.astype(np.uint8); hsv=cv2.cvtColor(u,cv2.COLOR_RGB2HSV)
    m[poly>0]=cv2.GC_PR_FGD; xd=u[...,2].astype(int)-u[...,0]; m[(hsv[...,2]<62)&(poly>0)&(abs(xd)<14)]=cv2.GC_FGD; m[(xd>20)&(hsv[...,2]<200)]=cv2.GC_BGD; m[(hsv[...,0]>33)&(hsv[...,0]<70)&(hsv[...,1]>90)&(hsv[...,2]>70)]=cv2.GC_BGD
    for x0,y0,x1,y1 in trang:
        q=np.zeros_like(m); q[y0:y1,x0:x1]=((u.min(2)>120)&(u.max(2).astype(int)-u.min(2)<38))[y0:y1,x0:x1]; q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((3,3))); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((9,9))); m[(cv2.dilate(q,np.ones((5,5)))>0)&(poly>0)]=cv2.GC_FGD
    cv2.grabCut(cv2.cvtColor(u,cv2.COLOR_RGB2BGR),m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); M=((m==1)|(m==3)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(M); return cv2.morphologyEx((l==1+np.argmax(s[1:,4])).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))
def cat_(M,c):
    """bỏ mảng nền tối dính vào người: chỉ giữ phần nối với thân sau khi mở hình, và nền trên tóc"""
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)); return cv2.morphologyEx(M,cv2.MORPH_OPEN,k)
if __name__=='__main__':
    # A
    a=np.asarray(Image.open('khung/sua1b.png').convert('RGB')).astype(np.float32); n=g('k4',1); m=np.zeros(a.shape[:2],np.float32); m[600:865,296:399]=1; m=cv2.GaussianBlur(m,(0,0),2)[...,None]; a=a*(1-m)+n*m
    a=va(a,[(322,672,338,684)]); a=swoosh(a,323,679,14,XAM); a=chu(a,'KAFD',346,697,8.5,XAM,sx=1.0)
    a=chu(a,'37',193,955,36,(240,243,245),2,.78,toi=True); a=chu(a,'BOUNOU',192,990,13,(240,243,245),2,.8,toi=True)
    a=swoosh(a,0,0,0.1,XAM); A=ra(a,'A',0,340,652)
    # B: râu quai nón ngắn, giày xanh cho Koulibaly
    b=g('k4',2); np.save('b.npy',b)
    
    m=np.zeros(b.shape[:2],np.float32); cv2.polylines(m,[np.int32(np.array([(569,623),(570.5,636),(577,645),(585,647),(593,641),(597,629),(598,618)])*8)],False,1,5,cv2.LINE_AA,3); cv2.ellipse(m,(577,632),(6,2),0,180,360,1,1,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),1.1)[...,None]*.72; b=b*(1-m)+np.array([26,18,16])*m
    q=b[885:915,540:600]; w=(q.min(2)>120)&(q.max(2)-q.min(2)<40); w=cv2.GaussianBlur(w.astype(np.float32),(0,0),.7)[...,None]; b[885:915,540:600]=q*(1-w)+q*np.array([.28,.42,.85])*w
    b=chu(b,'SAVVY',587,712,10.5,(240,244,248),1.5,.92)
    B=ra(b,'B',3,210,641)
    # D
    d=g('k4',4); d=chu(d,'SAVVY',170,676,16,(242,245,248),2,.92,shear=-.1); D=ra(d,'D',3,300,650)
    # C: soi gương, dời Bounou vào 27 điểm ảnh, in 37 BOUNOU
    c=g('k4',3)[:, ::-1].copy(); H,W=c.shape[:2]
    P=[(120,560),(190,555),(235,590),(240,690),(270,740),(300,850),(355,900),(355,950),(300,945),(285,980),(320,1020),(335,1150),(385,1185),(385,1215),(275,1215),(270,1060),(210,1010),(130,1010),(75,1070),(50,1215),(4,1215),(4,1140),(20,1040),(50,980),(60,945),(4,960),(4,860),(20,770),(60,690),(115,650)]
    P=cv2.dilate(cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32(P)],1),np.ones((15,15))); P[:,:3]=0
    ct=cv2.findContours(P,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0][0][:,0]; M=tachden(c,ct,[(0,865,66,965),(290,860,360,955),(0,1140,46,1212),(275,1140,392,1216)]); np.save('Mc.npy',M); M=cat_(M,c); al=cv2.GaussianBlur(M.astype(np.float32),(0,0),.8)
    z=g('k3',3)[:, ::-1]; Dm=cv2.dilate(M,np.ones((9,9))); Dm[:,:4]|=(cv2.dilate(M,np.ones((9,41)))[:,:4])
    n=cv2.inpaint(c.astype(np.uint8),(Dm*(np.arange(W)[None]<W)).astype(np.uint8),4,cv2.INPAINT_TELEA).astype(np.float32); bad=cv2.dilate(M,np.ones((13,13)))   # nền: chép ngang từ bên phải cùng hàng
    hang=[(x,1040+int(np.argmax(c[1040:1072,x].min(1)))) for x in list(range(150,270,6))+list(range(350,372,4)) if c[1040:1072,x].min(1).max()>150 and M[1040:1072,x].max()==0]; print('vạch',hang[:3],hang[-2:]); pf=np.polyfit(*zip(*hang),1); YL=lambda x:np.polyval(pf,x)
    G=np.zeros_like(c); xx=np.arange(W)                                       # nền sạch: gấp gương phần trống giữa người và cột
    def gap(y0,y1,x0,x1,dy=0):
        w=x1-x0; k=(x1-1-xx)%(2*w); k=np.where(k<w,k,2*w-1-k); G[y0:y1]=c[y0+dy:y1+dy][:,x1-1-k]
    gap(0,700,262,412); gap(700,845,318,412); gap(845,965,366,412); gap(965,1135,338,412); gap(1040,1072,338,412,40); gap(1135,1190,338,412,-50); gap(1190,1215,338,412,-85); gap(1215,H,300,412)
    F=np.zeros((H,W),np.float32); F[Dm>0]=1; F[1168:1212,36:398]=1; vach=(c.min(2)>105)&(np.arange(H)[:,None]>1170)&(Dm==0); vach=cv2.dilate(cv2.morphologyEx(vach.astype(np.uint8),cv2.MORPH_OPEN,np.ones((4,4))),np.ones((9,9))); F[vach>0]=0
    ok=((F==0)&(xx[None]<412)).astype(np.float32); lf=lambda im,f,s_:cv2.GaussianBlur(im*f[...,None],(0,0),s_)/np.maximum(cv2.GaussianBlur(f,(0,0),s_),1e-4)[...,None]
    G=np.clip(G+np.clip(lf(c-G,ok*(vach==0),22),-22,22),0,255); w=cv2.GaussianBlur(cv2.dilate(F,np.ones((7,7))),(0,0),4)*(vach==0); w=np.maximum(np.maximum(w,cv2.GaussianBlur(F,(0,0),9)*(vach==0)),(Dm>0).astype(np.float32)*(vach==0))[...,None]; w[:,412:]=0; n=c*(1-w)+G*w
    e=np.zeros((H,W),np.float32); cv2.line(e,(0,int(YL(0)*16)),(330*16,int(YL(330)*16)),1,4,cv2.LINE_AA,4); e=cv2.GaussianBlur(e,(0,0),.8)*np.clip(w[...,0]*1.2,0,1); n=n*(1-.85*e[...,None])+np.array([222,230,212])*.85*e[...,None]
    q=np.zeros((H,W),np.float32); cv2.ellipse(q,(205,1196),(190,13),0,0,360,1,-1); cv2.ellipse(q,(320,1206),(75,12),0,0,360,1,-1); q=cv2.GaussianBlur(q,(0,0),8)[...,None]; n=n*(1-.36*q); Image.fromarray(n.astype(np.uint8)).save('nenC.png')
    T=np.float32([[1,0,27],[0,1,4]]); k=cv2.warpAffine(c*al[...,None],T,(W,H)); ka=cv2.warpAffine(al,T,(W,H))[...,None]; c=n*(1-ka)+k
    c=chu(c,'37',196,775,46,(240,243,245),2,.72,toi=True); c=chu(c,'BOUNOU',196,822,17,(240,243,245),2,.74,toi=True); C=ra(c,'C',5,262,640)
    o=Image.new('RGB',(1920,853)); [o.paste(q.resize((480,853)),(480*i,0)) for i,q in enumerate((A,B,C,D))]; o.save('khung/K-tam.jpg',quality=90)
