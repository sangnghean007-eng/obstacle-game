# sua khung moi (Gemini to 6 va cac to truoc): bong Oceaunz, chu ao, da, vach
import cv2,numpy as np
from nhoB import chuanh
BG=cv2.imread('bong_cot.png',-1).astype(np.float32)
_ys,_xs=np.where(BG[...,3]>128); BG=BG[_ys.min():_ys.max()+1,_xs.min():_xs.max()+1]; BG=cv2.resize(BG,(400,400),interpolation=cv2.INTER_AREA)
KF=cv2.imread('kafd.png',-1)
def doc(n): return cv2.imread('m/%s.png'%n).astype(np.float32)
def ghi(n,o): cv2.imwrite('m2/%s.png'%n,o.clip(0,255).astype(np.uint8))
def da_giac(P,soft=1.):
    m=np.zeros((1920,1080),np.float32); cv2.fillPoly(m,[np.int32(P)],1,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),soft)[...,None]
def elip(x,y,a,b,soft=1.):
    m=np.zeros((1920,1080),np.float32); cv2.ellipse(m,(int(x),int(y)),(int(a),int(b)),0,0,360,1,-1,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),soft)[...,None]
def va(o,m,r=9):   # xoa vung, va bang inpaint + hat
    mk=(m[...,0]>.05).astype(np.uint8)*255; q=cv2.inpaint(o.clip(0,255).astype(np.uint8),mk,r,cv2.INPAINT_TELEA).astype(np.float32); return o*(1-m)+q*m
def chep(o,m,dx,dy):  # dap co tu cho lech dx,dy
    q=cv2.warpAffine(o,np.float32([[1,0,-dx],[0,1,-dy]]),(1080,1920),borderMode=cv2.BORDER_REFLECT); return o*(1-m)+q*m
def bong(o,x,y,r,g=0,giu=None,toi=1.):
    M=cv2.getRotationMatrix2D((200,200),g,r/200.); M[:,2]+=[x-200,y-200]; b=cv2.GaussianBlur(BG,(0,0),max(.01,.4*200/r-.4)) if r<150 else BG
    p=b.copy(); p[...,:3]*=p[...,3:]/255; q=cv2.warpAffine(p,M,(1080,1920),flags=cv2.INTER_LINEAR); a=q[...,3:]/255; c=q[...,:3]/np.maximum(a,1e-3)
    if giu is not None: a=a*(1-giu)
    return o*(1-a)+c*toi*a
def chu(o,t,x,y,w,mau=(240,240,240),g=0,nghieng=0,cao=None,co=90,alp=.96):
    a=t if not isinstance(t,str) else chuanh(t,co,mau); a=a.astype(np.float32); sx=w/a.shape[1]; sy=sx if cao is None else cao/a.shape[0]
    if min(sx,sy)<.8: a=cv2.GaussianBlur(a,(0,0),.42/min(sx,sy))
    R=np.float32([[np.cos(np.radians(g)),-np.sin(np.radians(g))+nghieng],[np.sin(np.radians(g)),np.cos(np.radians(g))]]); A=R@np.diag([sx,sy]); M=np.float32(np.c_[A,np.array([x,y])-A@[a.shape[1]/2,a.shape[0]/2]])
    p=a.copy(); p[...,:3]*=p[...,3:]/255; q=cv2.warpAffine(p,M,(1080,1920),flags=cv2.INTER_LINEAR); al=q[...,3:]/255; return o*(1-al*alp)+q[...,:3]/np.maximum(al,1e-3)*al*alp
def phang(o,P,k=None):  # xoa chu tren ao: to mau trung vi theo tung hang, giu do toi vien
    m=da_giac(P,1.5); s=(m[...,0]>.5); med=np.median(o[s],0) if k is None else np.float32(k); return o*(1-m)+med*m
def dsang(o,P,k,da=True):  # nhan mau vung da trong da giac
    h=cv2.cvtColor(o.clip(0,255).astype(np.uint8),40); s=((h[...,0]<20)|(h[...,0]>172))&(h[...,1]>45)&(h[...,2]>28); m=da_giac(P,.6)[...,0]*s; m=cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.float32),cv2.MORPH_CLOSE,np.ones((3,3))),(0,0),.7)[...,None]; return o*(1-m)+(np.power(o/255,k[3])*255*np.float32(k[:3]))*m
