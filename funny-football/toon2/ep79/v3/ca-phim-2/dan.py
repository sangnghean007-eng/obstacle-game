# dan.py: khung dựng phim từ tranh nguyên người + phông nền. Mỗi khung hình là hàm của thời gian; xem canh.py
import numpy as np, cv2, json, os, functools
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
W,H=1080,1920; S='/mnt/project-files/mu-sunderland/'; CAT=S+'sau-tran/cat/'; NEN=S+'hinh/gemini-sau-tran/nen-'; FONT='/tmp/bangers.ttf'
HERE=os.path.dirname(os.path.abspath(__file__))
clip=lambda x,a=0.,b=1.: max(a,min(b,x))
def ease(u): u=clip(u); return u*u*(3-2*u)
def out(u): u=clip(u); return 1-(1-u)**3
def seg(t,a,b): return clip((t-a)/(b-a))
def spring(t,f=3.2,d=7): return 0. if t<0 else np.exp(-d*t)*np.cos(6.283*f*t)     # 1 -> 0, nảy
def font(z): return ImageFont.truetype(FONT,int(z))
# ---------- nền
@functools.lru_cache(None)
def nen(n,blur=1.4,dark=1.):
    im=cv2.cvtColor(cv2.imread(NEN+n+'.jpg'),cv2.COLOR_BGR2RGB)
    k=max(1300/im.shape[1],2311/im.shape[0]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
    if blur: im=cv2.GaussianBlur(im,(0,0),blur)
    return np.clip(im.astype(np.float32)*dark,0,255)
class Cam:
    def __init__(s,z=1.,x=540,y=960,par=.55): s.z,s.x,s.y,s.par=z,x,y,par
    def pt(s,x,y): return (x-s.x)*s.z+540,(y-s.y)*s.z+960
def back(name,c,zoom=1.,fx=.5,fy=.5,blur=1.4,dark=1.,bulge=()):
    """zoom: phóng nền thêm; fx,fy: điểm của nền nằm giữa khung; bulge: (x,y,r,k) lưới phồng, toạ độ khung"""
    im=nen(name,blur,dark); h,w=im.shape[:2]; z=1+(c.z-1)*c.par; k=W/w*zoom*z
    k=max(k,H/h*z)
    cx=clip(fx*w+(c.x-540)*c.par/k, W/2/k, w-W/2/k); cy=clip(fy*h+(c.y-960)*c.par/k, H/2/k, h-H/2/k)
    M=np.array([[1/k,0,cx-540/k],[0,1/k,cy-960/k]],np.float32)
    f=lambda X,Y:((X-cx*0-0)*1,(Y))
    o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    pos=lambda u,v:((u*w-cx)*k+540,(v*h-cy)*k+960)
    for x,y,r,q in bulge:
        if q<=.01: continue
        x0,x1,y0,y1=[int(v) for v in(max(0,x-r),min(W,x+r),max(0,y-r),min(H,y+r))]
        if x1<=x0 or y1<=y0: continue
        Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=np.sqrt((X-x)**2+(Y-y)**2)/r; g=np.clip(1-d*d,0,1)**2*q
        o[y0:y1,x0:x1]=cv2.remap(o,(x+(X-x)*(1-g)).astype(np.float32),(y+(Y-y)*(1-g)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return o,pos
# ---------- người
STAMP={}
@functools.lru_cache(None)
def spr(n):
    im=np.asarray(Image.open(CAT+n+'.png').convert('RGBA')).astype(np.float32)
    for f in STAMP.get(n,()): im=f(im.copy())
    q=((im[...,1]>im[...,0]+45)&(im[...,2]>im[...,0]+30)); q=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0 if q.sum()>150 else q; im[...,3][q]=0         # nền còn kẹt trong khe
    q=(np.minimum(im[...,1],im[...,2])>im[...,0]+14)&(im[...,:3].max(2)<150); im[...,:3][q]*=.25                    # viền còn ám xanh ngọc
    al=im[...,3]; im[...,3]=np.minimum(al,cv2.GaussianBlur(cv2.erode((al>127).astype(np.float32)*255,np.ones((3,3))),(0,0),1.1)*1.0)              # viền mượt
    im[...,:3]*=im[...,3:]/255
    im=cv2.copyMakeBorder(im,4,4,4,4,cv2.BORDER_CONSTANT,value=0)
    h=im.shape[0]; b=im[int(h*.95):,:,3].sum(0); ax=(np.nonzero(b>b.max()*.1)[0][[0,-1]]).mean()
    im=cv2.resize(im,None,fx=1,fy=1) ; return im,float(ax)
def blend(o,p,x0,y0,al=1.):
    h,w=p.shape[:2]; a=p[...,3:]*(al/255); r=o[y0:y0+h,x0:x0+w]; r*=1-a; r+=p[...,:3]*al
_G=[None]
@functools.lru_cache(None)
def feet(n):                                                              # từng bàn chân gần mặt đất: (giữa, rộng, cách đáy), theo px ảnh gốc
    a=spr(n)[0][...,3]>120; h=a.shape[0]; b=a[int(h*.925):]; col=b.any(0); x=np.flatnonzero(np.diff(np.r_[0,col.astype(int),0])); out_=[]
    for p,q in zip(x[::2],x[1::2]):
        if q-p>h*.02: r=np.nonzero(b[:,p:q].any(1))[0].max(); out_.append(((p+q)/2,q-p,b.shape[0]-1-r))
    return out_
def shadow(o,c,x,y,w,k=.5):
    _G[0]=y; k*=.62; y-=6
    X,Y=c.pt(x,y); w*=c.z; ov=np.zeros((int(w*.5)|1,int(w*1.3)|1),np.float32); h_,w_=ov.shape
    cv2.ellipse(ov,(w_//2,h_//2),(int(w*.48),int(w*.075)),0,0,360,1,-1); ov=cv2.GaussianBlur(ov,(0,0),max(2,w*.03))*k
    x0,y0=int(X-w_/2),int(Y-h_/2); a,b,c_,d=max(0,-x0),max(0,-y0),min(w_,W-x0),min(h_,H-y0)
    if c_>a and d>b: o[y0+b:y0+d,x0+a:x0+c_]*=1-ov[b:d,a:c_,None]
def fig(o,c,n,x,y,h,rot=0,sx=1.,sy=1.,sway=0.,flip=False,al=1.,tint=None,full=None,mid=False,img=None,ax=None,nod=0.):
    """x,y: chỗ bàn chân (mid=True: tâm ảnh); h: cao; sway: thân trên đưa ngang; nod: đầu cúi (phần trên 25%)"""
    im,a0=spr(n) if img is None else (img,img.shape[1]/2); hh,ww=im.shape[:2]; a0=a0 if ax is None else ax
    if mid: a0=ww/2
    s=h/(full or hh)
    if img is None and not mid and _G[0] is not None:
        lift=max(0,_G[0]-y); f_=clip(1-lift/110)
        for fx,fw,fb in (feet(n) if f_>.05 else ()):
            X,Y=c.pt(x+(fx-a0)*s*sx*(-1 if flip else 1),_G[0]-fb*s-5); w_=fw*s*c.z*.62; m=int(w_*1.6); x0,y0=int(X-m),int(Y-m*.4); ov=np.zeros((int(m*.8)|1,2*m|1),np.float32); cv2.ellipse(ov,(m,ov.shape[0]//2),(int(w_),int(max(5,w_*.17))),0,0,360,1,-1); ov=cv2.GaussianBlur(ov,(0,0),max(2,w_*.07))*.72*f_*al
            p_,q_,u_,v_=max(0,-x0),max(0,-y0),min(ov.shape[1],W-x0),min(ov.shape[0],H-y0)
            if u_>p_ and v_>q_: o[y0+q_:y0+v_,x0+p_:x0+u_]*=1-ov[q_:v_,p_:u_,None]
    R=max(ww,hh)*s*1.25*max(sx,sy)
    X,Y=c.pt(x,y); z=c.z; up=R*z if not mid else R*z*.75
    x0,x1=int(max(0,X-R*z)),int(min(W,X+R*z)); y0,y1=int(max(0,Y-up)),int(min(H,Y+(R*z*.35 if not mid else up)))
    if x1-x0<2 or y1-y0<2: return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); xx=(xx-X)/z; yy=(yy-Y)/z
    if rot: q=np.deg2rad(rot); C,D=np.cos(q),np.sin(q); xx,yy=xx*C+yy*D,-xx*D+yy*C
    yy=yy/(s*sy); u=np.clip(-yy/hh,0,1.2) if not mid else 0
    if sway: xx=xx-sway*h*u*u
    if nod: g=np.clip((u-.72)/.2,0,1); g=g*g*(3-2*g); xx=xx-nod*h*g; 
    xx=xx/(s*sx)*(-1 if flip else 1)
    k=s*z; src=im
    if k<.7: src=mip(n if img is None else id(img),im,k)
    f=src.shape[1]/ww; p=cv2.remap(src,((a0+xx)*f).astype(np.float32),(((hh if not mid else hh/2)+yy)*f).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    if tint is not None: p[...,:3]*=np.array(tint,np.float32)
    blend(o,p,x0,y0,al)
_m={}
def mip(key,im,k):
    q=.5 if k>.35 else .25
    if (key,q) not in _m: _m[key,q]=cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
    return _m[key,q]
def poses(t,L):
    """L: [(giây, tên, ...)]; trả về mục đang hiện, tuổi của nó, và độ co giãn lúc đổi dáng"""
    i=max(k for k,q in enumerate(L) if q[0]<=t or k==0); age=t-L[i][0]; nx=L[i+1][0]-t if i+1<len(L) else 9
    sq=.05*spring(age,3.4,9)*(i>0)-.045*ease(1-nx/.12)*(nx<.12)
    return L[i],age,1+sq,1-sq*.7
# ---------- chữ, số, dấu
@functools.lru_cache(400)
def word(s,z,col,stroke=.085,rot=0,edge=(12,12,16)):
    f=font(z); st=int(z*stroke); b=f.getbbox(s,stroke_width=st); m=int(z*.12)
    im=Image.new('RGBA',(b[2]-b[0]+2*m,b[3]-b[1]+2*m),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((m-b[0]+z*.03,m-b[1]+z*.045),s,font=f,fill=(0,0,0,150),stroke_width=st,stroke_fill=(0,0,0,150))
    d.text((m-b[0],m-b[1]),s,font=f,fill=col,stroke_width=st,stroke_fill=edge)
    if rot: im=im.rotate(rot,expand=True,resample=Image.BICUBIC)
    a=np.asarray(im).astype(np.float32).copy(); a[...,:3]*=a[...,3:]/255; return a
def put(o,p,x,y,k=1.,al=1.,rot=0):
    fig(o,Cam(),None,x,y,p.shape[0]*k,mid=True,img=p,al=al,rot=rot)
YEL,WHI,RED=(255,212,40),(255,255,255),(235,40,45)
def caption(o,t,CAP):
    cur=[c for c in CAP if c['at']<=t]
    if not cur: return
    c=cur[-1]; nx=[d['at'] for d in CAP if d['at']>c['at']]
    if t>min(c['at']+c['b']+c['hold']+.02,nx[0] if nx else 99): return
    lines=[[]]
    for w,s in c['words']:
        if w[0]=='\n': lines.append([]); w=w[1:]
        lines[-1].append((w.lstrip('*'),YEL if w[0]=='*' else WHI,s))
    y=c['y']
    for L in lines:
        z=c['size']; wd=lambda z:sum(font(z).getlength(w) for w,_,_ in L)+z*.24*(len(L)-1)
        z=min(z,z*c.get('w',930)/wd(z)); x=c.get('x',540)-wd(z)/2
        for w,col,s in L:
            a=t-c['at']-s; l=font(z).getlength(w)
            if a>=0: put(o,word(w,round(z),col),x+l/2,y+z*.5,1+.28*spring(a,3,11)*(a<.5),min(1,a/.05+.4))
            x+=l+z*.24
        y+=z*1.04
@functools.lru_cache(None)
def tag(s,z=58):
    f=font(z); l=f.getlength(s); w,h=int(l+z*1.1),int(z*1.45); im=Image.new('RGBA',(w+16,h+16),(0,0,0,0)); d=ImageDraw.Draw(im); k=z*.25
    q=lambda e:[(8+k-e,8-e),(8+w+e,8-e),(8+w-k+e,8+h+e),(8-e,8+h+e)]
    d.polygon(q(5),fill=(12,12,16,255)); d.polygon(q(0),fill=(200,16,30,255)); b=f.getbbox(s); d.text((8+w/2-l/2,8+h/2-(b[1]+b[3])/2),s,font=f,fill='white')
    a=np.asarray(im).astype(np.float32).copy(); a[...,:3]*=a[...,3:]/255; return a
def name(o,t,a,s,x,y,b=99,z=58):
    if a<=t<b: put(o,tag(s,z),x,y,1+.35*spring(t-a,3,11)*(t-a<.5),min(1,(t-a)/.06+.3))
# ---------- in hình lên tranh gốc (chỉ chỗ đúng màu vải, để tay che chữ)
def art_text(s,col,z=200):
    f=font(z); b=f.getbbox(s); im=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8),(*col,0)); ImageDraw.Draw(im).text((4-b[0],4-b[1]),s,font=f,fill=col); return np.asarray(im).astype(np.float32)
def art_sans(s,col,z=200):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z); b=f.getbbox(s); im=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8),(*col,0)); ImageDraw.Draw(im).text((4-b[0],4-b[1]),s,font=f,fill=col); return np.asarray(im).astype(np.float32)
def art_crest():
    im=Image.new('RGBA',(400,440),(255,210,40,0)); d=ImageDraw.Draw(im); Y=(250,200,30,255); R=(200,16,30,255); K=(20,16,20,255)
    sh=lambda e:[(40+e,60+e),(200,30+e),(360-e,60+e),(350-e,260),(290-e*.6,360-e*.5),(200,420-e),(110+e*.6,360-e*.5),(50+e,260)]
    d.polygon(sh(0),fill=K); d.polygon(sh(12),fill=Y); d.polygon(sh(44),fill=R)
    d.ellipse((150,140,250,250),fill=Y); d.polygon([(130,130),(170,150),(160,180)],fill=Y); d.polygon([(270,130),(230,150),(240,180)],fill=Y); d.polygon([(170,230),(230,230),(250,330),(200,300),(150,330)],fill=Y); d.line([(275,170),(275,330)],fill=Y,width=12)
    return np.asarray(im).astype(np.float32)
def stamp(art,quad,ok,al=.95):
    def f(im):
        h,w=art.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
        a=art.copy(); a[...,:3]*=a[...,3:]/255; k=np.linalg.norm(np.subtract(quad[1],quad[0]))/w
        if k<.6: a=cv2.GaussianBlur(a,(0,0),.35/k)
        p=cv2.warpPerspective(a,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_LINEAR)
        m=cv2.GaussianBlur(cv2.morphologyEx(ok(im).astype(np.float32),cv2.MORPH_CLOSE,np.ones((9,9))),(0,0),1.); sh=im[...,:3].max(2,keepdims=True); ref=np.percentile(sh[(p[...,3]>60)&(m>.5)],80) if ((p[...,3]>60)&(m>.5)).any() else 255
        g=np.clip(sh/ref,.45,1.05); g=cv2.GaussianBlur(g,(0,0),1.2)[...,None]; q=p[...,3:]/255*m[...,None]*al
        im[...,:3]=im[...,:3]*(1-q)+p[...,:3]*m[...,None]*al*g; return im
    return f
red=lambda i:(i[...,0]>110)&(i[...,1]<80)&(i[...,2]<85); ivory=lambda i:(i[...,0]>170)&(i[...,1]>160)&(i[...,2]>120); dark=lambda i:(i[...,:3].max(2)<75)&(i[...,:3].max(2)-i[...,:3].min(2)<22); yellow=lambda i:(i[...,0]>150)&(i[...,1]>120)&(i[...,2]<130)
def box(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
# ---------- hạt
RNG=np.random.default_rng(5); P=RNG.random((400,5)).astype(np.float32)
def snow(o,t,n=90,k=1.):
    for a,b,c,d,e in P[:n]:
        s=.4+c*1.3; x=(a*1200+40*np.sin(t*1.5+d*9)+t*30*s)%1200-60; y=(b*2000+t*210*s)%2000-40
        cv2.circle(o,(int(x*8),int(y*8)),int((1.5+3.2*s)*8),(235,240,250),-1,cv2.LINE_AA,3) if s>1.2 or e<.6 else None
def rain(o,t,n=130):
    l=np.zeros((H,W),np.float32)
    for a,b,c,d,e in P[:n]:
        s=.6+c; x=(a*1400+t*-520*s)%1400-100; y=(b*2300+t*2900*s)%2300-150; cv2.line(l,(int(x),int(y)),(int(x-16*s),int(y+90*s)),float(.18+.2*s),1+int(s>1.1),cv2.LINE_AA)
    o+=(l[...,None])*(np.array([200,215,235],np.float32)-o)
def confetti(o,t,n=120,cols=((220,20,40),(255,255,255),(255,205,40))):
    for i,(a,b,c,d,e) in enumerate(P[:n]):
        x=540+(a-.5)*1500*out(t/.8)+30*np.sin(t*5+d*9); y=1000-(900+900*b)*(t*1.7-t*t*(1.1+c*.5)); r=9+10*c; q=t*(6+8*d)+e*6
        pts=np.array([[x+r*np.cos(q),y+r*np.sin(q)],[x-r*.5*np.sin(q)*np.cos(t*9+d*6),y+r*.5*np.cos(q)],[x-r*np.cos(q),y-r*np.sin(q)],[x+r*.5*np.sin(q)*np.cos(t*9+d*6),y-r*.5*np.cos(q)]]); cv2.fillConvexPoly(o,np.int32(pts*8),cols[i%len(cols)],cv2.LINE_AA,3)
def firework(o,t,x,y,col,r=330,seed=0):
    if t<0 or t>1.5: return
    g=np.zeros((H,W,3),np.uint8); u=out(t/.75); f=clip(1.5-t); rg=np.random.default_rng(seed)
    for i in range(96):
        q=6.283*i/96+rg.random()*.1; m=r*(.55+.45*rg.random()); a=(x+m*u*np.cos(q),y+m*u*np.sin(q)+90*t*t); v=max(0,u-.16); b=(x+m*v*np.cos(q),y+m*v*np.sin(q)+80*t*t); cv2.line(g,(int(b[0]*8),int(b[1]*8)),(int(a[0]*8),int(a[1]*8)),[c*f for c in col],3,cv2.LINE_AA,3)
    g=g.astype(np.float32); s_=cv2.GaussianBlur(cv2.resize(g,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),5); o+=g+1.6*cv2.resize(s_,(W,H))
    if t<.35: o+=np.array(col,np.float32)*.10*(1-t/.35)
def ball(o,c,x,y,d,q=0,trail=None):
    im=BALL(); 
    if trail:
        for i in range(4,0,-1): fig(o,c,None,x+trail[0]*i*.25,y+trail[1]*i*.25,d*(1-.05*i),mid=True,img=im,al=.16)
    fig(o,c,None,x,y,d,mid=True,img=im,rot=q)
@functools.lru_cache(None)
def BALL():
    a=np.asarray(Image.open(CAT+'bong.png').convert('RGBA')).astype(np.float32).copy(); a[...,:3]*=a[...,3:]/255; return cv2.copyMakeBorder(a,3,3,3,3,cv2.BORDER_CONSTANT,value=0)
_v=None
def finish(o):
    global _v
    if _v is None: Y,X=np.mgrid[0:H,0:W].astype(np.float32); _v=(1-.30*np.clip(((X/W-.5)**2*1.2+(Y/H-.5)**2)*2.2-.25,0,1))[...,None]
    return np.clip(o*_v,0,255).astype(np.uint8)
