"""Ảnh bìa Ep80: Pochettino đội mũ giấy nghiến răng giằng tấm bảng số 6. Chữ chỉ ở trên, xa mép, không gì ở đáy."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from inthem import so
from inmu import doc
def main(ra='mau/bia.jpg',chu_=("SIXTH?","I'LL TAKE IT!")):
    o=doc('mau/bia-goc.jpg'); so(o,[(22,772),(396,712),(462,968),(62,1026)],'6',(208,24,30),co=(.3,.99))
    k=1080/720; b=cv2.resize(o.clip(0,255).astype(np.uint8),(1296,2304),interpolation=cv2.INTER_CUBIC); b=b[260-260:1920,150:1230] if 0 else b
    M=np.float32([[1.5*1.0,0,0],[0,1.5*1.0,60]]); c=cv2.warpAffine(o.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    g=cv2.cvtColor(cv2.GaussianBlur(c,(0,0),3),cv2.COLOR_RGB2BGR); s=cv2.addWeighted(c,1.35,cv2.GaussianBlur(c,(0,0),3),-.35,0); im=Image.fromarray(s); d=ImageDraw.Draw(im)
    f=ImageFont.truetype('/tmp/bangers.ttf',240); t=chu_[0]; w=d.textlength(t,font=f); d.text(((1080-w)/2-60*0,30),t,font=f,fill=(255,214,40),stroke_width=16,stroke_fill=(14,12,16))
    im.save(ra,quality=95)
if __name__=='__main__': main()
