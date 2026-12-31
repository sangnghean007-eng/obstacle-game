import cv2, numpy as np, os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; rng=np.random.default_rng(3)
class Sp:
    """premultiplied RGBA sprite with mips; ox,oy = where the anchor (0,0 of a shared frame) sits"""
    def __init__(s,a,o=(0,0)):
        a=a.astype('u2'); a[...,:3]=a[...,:3]*a[...,3:]//255; a=np.pad(a.astype('u1'),((3,3),(3,3),(0,0))) ; s.o=np.array(o,float)-3; s.m=[a]
        for _ in range(3): s.m.append(cv2.pyrDown(s.m[-1]))      # every level must really be half: draw() counts on it
def load(n,o=None):
    a=cv2.imread(f'cut/{n}.png',-1)[...,[2,1,0,3]]; return a,(np.load(f'cut/{n}.npy') if o is None else o)
def draw(F,sp,sc,x,y,rot=0,pose=None,sx=1.,dark=1.):
    """shared-frame origin goes to x,y on screen; sc = scale of the 4x art; pose(px,py)->(dx,dy) displacement in art pixels"""
    lv=0
    while lv<3 and sc*(2**(lv+1))<=1.02: lv+=1
    m=sp.m[lv]; k=2**lv; c,s_=np.cos(rot),np.sin(rot)
    A=np.array([[c*sc*k*sx,-s_*sc*k,0],[s_*sc*k*sx,c*sc*k,0]]); o=sp.o; A[:,2]=[x+(c*o[0]*sx-s_*o[1])*sc,y+(s_*o[0]*sx+c*o[1])*sc]
    h,w=m.shape[:2]; q=A@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1]]); mg=30
    x0,y0=np.maximum(np.floor(q.min(1)).astype(int)-mg,0); x1=min(W,int(q[0].max())+mg); y1=min(H,int(q[1].max())+mg)
    if x1<=x0 or y1<=y0: return
    I=np.linalg.inv(np.vstack([A,[0,0,1]]))[:2]
    if pose is None:
        A2=A.copy(); A2[:,2]-=[x0,y0]; L=cv2.warpAffine(m,A2,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    else:
        X,Y=np.meshgrid(np.arange(x0,x1,dtype='f4'),np.arange(y0,y1,dtype='f4')); U=I[0,0]*X+I[0,1]*Y+I[0,2]; V=I[1,0]*X+I[1,1]*Y+I[1,2]
        dx,dy=pose(U*k+o[0],V*k+o[1]); L=cv2.remap(m,(U-dx/k).astype('f4'),(V-dy/k).astype('f4'),cv2.INTER_LINEAR)
    R=F[y0:y1,x0:x1]; a=255-L[...,3:].astype('u2'); C=L[...,:3] if dark==1 else (L[...,:3]*dark).astype('u1')
    R[:]=np.minimum(C+((R*a+127)//255),255).astype('u1')
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def head(px,py,ang,breath=0,top=0,neck=(0,1),lean=0,bottom=1400):
    """head turns as one solid piece round the neck, shoulders rise a little with the breath; nothing is pulled long"""
    def f(X,Y):
        w=1-ss(neck[0],neck[1],Y); s,c=np.sin(ang),1-np.cos(ang); u,v=X-px,Y-py
        dx=w*(-s*v-c*u); dy=w*(s*u-c*v); b=(1-ss(neck[1],bottom,Y)); return dx+lean*(1-ss(top,bottom,Y)),dy-breath*b
    return f
# in-between drawings: each half comes from ONE drawing moved along the flow, never two mixed
_d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def canvas(items,align):
    """items [(rgba,(x,y))] after align offsets -> same-size canvases"""
    P=[np.array(o)-a for (_,o),a in zip(items,align)]; x0,y0=np.min(P,0).astype(int); x1=max(int(p[0])+i[0].shape[1] for p,i in zip(P,items)); y1=max(int(p[1])+i[0].shape[0] for p,i in zip(P,items)); R=[]
    for p,i in zip(P,items):
        c=np.zeros((y1-y0,x1-x0,4),'u1'); a,b=int(p[1])-y0,int(p[0])-x0; c[a:a+i[0].shape[0],b:b+i[0].shape[1]]=i[0]; R.append(c)
    return R,(x0,y0)
def flow(a,b):
    f=lambda i:cv2.resize(cv2.cvtColor((i[...,:3].astype('u2')*(i[...,3:])//255+(255-i[...,3:])*150//255).astype('u1'),cv2.COLOR_RGB2GRAY),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    q=_d.calc(f(a),f(b),None); q=cv2.GaussianBlur(q,(0,0),4); return cv2.resize(q,(a.shape[1],a.shape[0]))*2
def tween(a,b,fab,fba,t):
    if t<=.02: return a
    s,f,u=(a,fab,t) if t<.5 else (b,fba,1-t); h,w=s.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4'))
    return cv2.remap(s,X-f[...,0]*u,Y-f[...,1]*u,cv2.INTER_LINEAR)
FT=lambda s:ImageFont.truetype('bangers.ttf',s)
def caption(lines,y,size,W0=1000):
    """lines: [[(word,yellow,scale)]] -> list of (sprite,x,y) per word; one size for the line, shrunk to fit"""
    out=[]
    for L in lines:
        s=size
        while True:
            f=FT(s); ws=[f.getlength(w) for w,_ in L]; g=s*.24; T=sum(ws)+g*(len(L)-1)
            if T<=W0: break
            s-=4
        x=(W-T)/2
        for (w,yl),l in zip(L,ws):
            pad=26; im=Image.new('RGBA',(int(l)+pad*2,int(s*1.15)+pad*2)); d=ImageDraw.Draw(im); d.text((pad+4,pad+8),w,font=f,fill=(0,0,0,255),stroke_width=14,stroke_fill=(0,0,0,255)); d.text((pad,pad),w,font=f,fill=(255,214,0,255) if yl else (255,255,255,255),stroke_width=9,stroke_fill=(10,10,14,255))
            out.append((np.array(im),x+l/2,y+s*.55)); x+=l+g
        y+=int(s*1.02)
    return out
