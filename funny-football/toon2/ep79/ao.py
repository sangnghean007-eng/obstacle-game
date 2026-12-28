"""Kits of the King Cup final, 31 May 2024, made by code from finished drawings (0 credits).
vang(): a Portugal 2006 front drawing -> Al-Nassr yellow (KAFD, blue pinstripes, blue details). thumon(): the grey keeper -> Bounou 37."""
import sys; sys.path[:0]=['/tmp/kho','/tmp/kho/ma']
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
CB='/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'; YEL=np.array([250,216,36.]); BLU=np.array([32,62,150.])
def rd(n): return cv2.imread(f'/tmp/kho/dang/wink-{n}.png',-1)[...,[2,1,0,3]].copy()
def poly(sh,P): m=np.zeros(sh[:2],'u1'); cv2.fillPoly(m,[np.int32(P)],1); return m>0
def clean(a):
    """pale blue drawing paper left between fingers and on the edge"""
    p=a[...,:3].astype(int); m=(p[...,2]>p[...,0]+10)&(p[...,2]>150)&(a[...,3]>0); d=cv2.distanceTransform((a[...,3]>120).astype('u1'),cv2.DIST_L2,5); m&=d<40; a[cv2.dilate(m.astype('u1'),np.ones((5,5)))>0,3]=0; return a
def text(sh,items):
    """items (text,x,y,size,angle,colour) -> list of (alpha,colour)"""
    R=[]
    for s,x,y,z,r,c in items:
        im=Image.new('L',(int(z*4)+8,int(z*4)+8)); ImageDraw.Draw(im).text((im.width//2,im.height//2),s,255,ImageFont.truetype(CB,int(z)),anchor='mm'); t=np.array(im.rotate(-r,Image.BICUBIC)); T=np.zeros(sh[:2],'f4'); h,w=T.shape; y0,x0=int(y)-t.shape[0]//2,int(x)-t.shape[1]//2; a0,b0,a1,b1=max(0,y0),max(0,x0),min(h,y0+t.shape[0]),min(w,x0+t.shape[1])
        if a1>a0 and b1>b0: T[a0:a1,b0:b1]=t[a0-y0:a1-y0,b0-x0:b1-x0]/255.
        R.append((T,np.array(c,float)))
    return R
def put(a,R,where=None):
    c=a[...,:3].astype(float)
    for T,col in R:
        T=T if where is None else T*where; c=c*(1-T[...,None])+col*T[...,None]
    a[...,:3]=np.clip(c,0,255).astype('u1'); return a
def vang(a,wipe=[],items=[],stripes=None,boot=None):
    """wipe: polygons (crest, swoosh, number) painted over with the shirt; stripes (x list, angle dx per y, polygon)"""
    c=a[...,:3].astype(int); r,g,b=c[...,0],c[...,1],c[...,2]; bt=np.zeros(r.shape,bool) if boot is None else np.any([poly(r.shape,p) for p in boot],0)
    red=(r-g>38)&(g<92)&(b<110)&~bt; gre=(g>r+8)&(g>b)&(r<110)&~bt; w=np.zeros(r.shape,bool)
    for p in wipe: w|=poly(r.shape,p)
    V=np.where(red,r/150.,1.); med=np.median(r[red]); f=np.clip(.30+.70*r/med,.50,1.04)
    o=a.copy().astype(float); o[red,:3]=(YEL*f[...,None]*np.array([1,.5+.5*1,1]))[red]; gl=np.clip(g/90.,.6,1.1); o[gre,:3]=(BLU*gl[...,None])[gre]
    if w.any():
        fill=w&(a[...,3]>200)&(cv2.distanceTransform((a[...,3]>120).astype('u1'),cv2.DIST_L2,5)>10); o[fill,:3]=YEL*.99
    o=np.clip(o,0,255).astype('u1')
    sh=(np.abs(o[...,:3].astype(int)-YEL).max(2)<60)
    if stripes:
        xs,k,P=stripes; Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; pm=poly(r.shape,P)&sh; T=np.zeros(r.shape,'f4')
        for x in xs: T=np.maximum(T,np.clip(2.6-np.abs(X-x-k*(Y-P[0][1])),0,1))
        o=put(o,[(T*pm*.55,BLU)])
    return put(o,text(a.shape,items))
