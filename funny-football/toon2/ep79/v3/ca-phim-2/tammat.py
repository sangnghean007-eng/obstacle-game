import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
D=[('AL-BULAIHI 5',[('m2/M3-C',524,517,330),('m2/M3-D',430,1000,360)],'dTgLJAuFuLQ maxres3, maxresdefault'),
('AL-NAJEI 14',[('m2/M3-C',812,529,330)],'dTgLJAuFuLQ maxres3; voT-gO6QkZY maxres2'),
('NEVES 8',[('m2/S-N',610,410,330),('m2/M3-C',150,650,300)],'dTgLJAuFuLQ maxres2; wLReyCawQ5I maxres3'),
('OSPINA 26',[('m2/M2-B',822,800,330),('m2/M2-C',540,1290,380),('m2/S-M',240,320,200)],'ttU7EaSdanI maxres3; 89bLL1cb8Ms maxresdefault'),
('MALCOM 77',[('m2/M2-C',410,325,340)],'89bLL1cb8Ms maxres1'),
('YAHYA 23',[('m2/M3-B',610,280,330)],'J2EbRBV38aY maxres2'),
('KOULIBALY 3',[('m2/M8-C',330,620,460),('m2/M8-A',670,630,300)],'GSvakNVVyr0 maxres3; vmbkv1xMAz8'),
('AO VANG BEN KOULIBALY',[('m2/M8-C',865,800,400)],'GSvakNVVyr0 maxres3'),
('BOUNOU 37',[('m2/S-B',650,730,380),('m2/M7-C',504,440,300),('m2/M7-B',200,1150,340),('du/M1-C',0,0,0)],'J2EbRBV38aY maxres1; 2Jd1ScLslE4 hq3'),
('AL-HASSAN 19',[('du/M5-D',0,0,0),('du/M10-B',0,0,0)],'o__fmCzl7tw hq3; Cg_6VQLQCV4 (co ten)'),
('AL-NEMER 30',[('m2/M6-D',548,610,400),('m2/M7-A',880,790,150)],'wKRgrb0pIys hq3 (co ten); yc7tI7EAZRo'),
('WALEED ABDULLAH',[('m2/M8-A',162,1140,330)],'1X_-sWZFFC4 (co ten)'),
('MITROVIC 9',[('m2/S-M',655,630,280),('du/M2-A',0,0,0)],'89bLL1cb8Ms maxres1'),
('RONALDO 7',[('m2/E-W',560,720,400),('m2/E-K',560,620,1000),('m2/E-G',540,700,1000),('m2/E-T',480,540,900),('m2/M10-A',530,190,340),('du/M8-D',0,0,0)],'qlcNnuD8L5A maxresdefault; vmbkv1xMAz8 hq3; 2Jd1ScLslE4'),
]
import json,os
T=json.load(open('tammat.json')) if os.path.exists('tammat.json') else {}
S=300; cells=[]
for ten,A,ma in D:
    for i,(n,x,y,s) in enumerate(A):
        if n in T: x,y,s=T[n]
        im=cv2.imread(n+'.png'); 
        if s==0: im=cv2.resize(im,(1080,1920)); x,y,s=540,540,1080
        x0,y0=max(0,min(1080-s,x-s//2)),max(0,min(1920-s,y-s//2)); c=cv2.resize(im[y0:y0+s,x0:x0+s],(S,S),interpolation=cv2.INTER_AREA if s>S else 2); cells.append((c,ten,ma,n.split('/')[1]))
W=6; H=(len(cells)+W-1)//W; I=Image.new('RGB',(W*S+(W+1)*10,H*(S+76)+10),(245,245,245)); d=ImageDraw.Draw(I)
for i,(c,t,m,n) in enumerate(cells):
    x=10+i%W*(S+10); y=10+i//W*(S+76); I.paste(Image.fromarray(c[...,::-1]),(x,y)); d.text((x,y+S+2),t[:24],font=ImageFont.truetype(F.path,18 if len(t)>18 else 22),fill=(10,10,10)); p=m.split('; '); d.text((x,y+S+28),n+' | '+p[0],font=ImageFont.truetype(f.path,12),fill=(150,20,20)); d.text((x,y+S+44),'; '.join(p[1:]),font=ImageFont.truetype(f.path,12),fill=(150,20,20))
I.save('tammat.png'); print(I.size)
