from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2
from functools import lru_cache
@lru_cache(None)
def lop(lines,size):
    """chữ nghiêng nhẹ, viền mực đậm; lines: ((chữ,màu),...)"""
    f=ImageFont.truetype('/tmp/kho/ma/bangers.ttf',size); im=Image.new('RGBA',(1080,int(size*1.12*len(lines)+80)),(0,0,0,0)); d=ImageDraw.Draw(im)
    for off,sw,col in ((8,12,(8,10,20,255)),(0,12,(8,10,20,255)),(0,0,None)):
        for i,(s,c) in enumerate(lines): w=d.textlength(s,font=f); d.text((540-w/2,30+i*size*1.12+off),s,font=f,fill=col or c+(255,),stroke_width=sw,stroke_fill=col)
    a=np.asarray(im).astype('f4'); return a[...,[2,1,0]],a[...,3]/255
W_,Y_=(255,255,255),(255,212,40)
def ghi(F,lines,size,y,k=1.):
    """k 0..1: bật chữ ra"""
    if k<=0: return F
    c,a=lop(tuple(lines),size); h=a.shape[0]; s=.80+.2*min(1,k)+.06*np.sin(np.pi*min(1,k)); M=np.float32([[s,0,540*(1-s)],[0,s,h/2*(1-s)]]); c=cv2.warpAffine(c,M,(1080,h)); a=cv2.warpAffine(a,M,(1080,h))*min(1,k*2.5); F[y:y+h]=F[y:y+h]*(1-a[...,None])+c*a[...,None]; return F
