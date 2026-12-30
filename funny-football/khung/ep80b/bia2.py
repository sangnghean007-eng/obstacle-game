"""python3 bia2.py ra.jpg : ảnh bìa 6TH SACKED / 15TH PARTY?! từ mau/d6d-goc.jpg"""
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
i=cv2.resize(cv2.imread('mau/d6d-goc.jpg'),(1080,1920),interpolation=cv2.INTER_LANCZOS4)
z=1.0; M=np.float32([[z,0,540-z*540],[0,z,130]]); i=cv2.warpAffine(i,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
b=cv2.GaussianBlur(i,(0,0),2.2); i=np.clip(i.astype(np.float32)*1.55-b.astype(np.float32)*.55,0,255)
g=np.clip(1-np.arange(1920)/760.,0,1)[:,None,None]**.6; i=i*(1-.45*g); im=Image.fromarray(i.astype(np.uint8)[:,:,::-1]).convert('RGBA')
F=lambda s:ImageFont.truetype('/tmp/bangers.ttf',s)
def chu(t,cx,y,s,col,goc=0,v=16):
    f=F(s); L=Image.new('RGBA',(1080,s*2),(0,0,0,0)); d=ImageDraw.Draw(L); w=d.textlength(t,font=f); d.text((540-w/2+8,s*.4+10),t,font=f,fill=(0,0,0,255),stroke_width=v,stroke_fill=(0,0,0,255)); d.text((540-w/2,s*.4),t,font=f,fill=col,stroke_width=v,stroke_fill=(0,0,0,255)); L=L.rotate(goc,resample=Image.BICUBIC); im.alpha_composite(L,(0,0)) if 0 else im.paste(L,(int(cx-540),int(y)),L)
chu('6TH',272,130,320,(255,255,255,255),4); chu('15TH',795,135,305,(255,220,40,255),-4)
chu('SACKED!',275,455,165,(255,70,60,255),4,13); chu('PARTY?!',800,455,165,(255,255,255,255),-4,13)
im.convert('RGB').save(sys.argv[1],quality=94)
