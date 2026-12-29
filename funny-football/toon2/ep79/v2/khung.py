from PIL import Image,ImageDraw,ImageFont,ImageFilter
I=Image.open('k2.png').convert('RGB').resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,70,2))
f=lambda n:ImageFont.truetype('/tmp/kho/ma/bangers.ttf',n)
import numpy as np,cv2
A=np.array(I).astype('f4'); R=A[880:1160,88:192]; H=cv2.cvtColor(R.astype('u1'),cv2.COLOR_RGB2HSV)
m=((H[...,0]<=14)&(H[...,1]>70)&(H[...,2]>38)).astype('f4'); m=cv2.GaussianBlur(m,(0,0),1.0)[...,None]
g=np.clip(R*np.array([2.15,2.15,1.9])+[14,8,4],0,225); A[880:1160,88:192]=R*(1-m)+g*m; I=Image.fromarray(A.clip(0,255).astype('u1'))
d=ImageDraw.Draw(I)
# name above 19
d.rectangle((128,936,166,948),fill=(228,190,26)); d.text((147,942),"ALHASSAN",font=f(13),fill=(24,40,110),anchor="mm")
I.save('khung-sach.png')
L=Image.new('RGBA',I.size,(0,0,0,0)); e=ImageDraw.Draw(L)
def T(y,s,n,c): e.text((540,y+7),s,font=f(n),fill=(0,0,0,190),stroke_width=10,stroke_fill=(0,0,0,190),anchor='mm'); e.text((540,y),s,font=f(n),fill=c,stroke_width=7,stroke_fill=(12,14,24),anchor='mm')
T(196,'WOULD YOU BET',112,(255,255,255)); T(312,'AGAINST THEM?',112,(255,214,40))
I=Image.alpha_composite(I.convert('RGBA'),L).convert('RGB'); d=ImageDraw.Draw(I)
# small broadcast bar
x,y=150,384; d.rectangle((x,y,x+600,y+64),fill=(14,18,34)); d.rectangle((x,y,x+14,y+64),fill=(250,214,30)); d.rectangle((x+586,y,x+600,y+64),fill=(30,96,220))
d.text((450,y+34),'10 MEN v 9 MEN   PENS 4-4',font=f(52),fill=(255,255,255),anchor='mm')
I.save('khung-mau.jpg',quality=93); I.save('khung-mau.png')
