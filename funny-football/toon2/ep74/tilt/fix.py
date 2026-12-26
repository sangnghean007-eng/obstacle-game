from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
im=Image.open('key-original.png').convert('RGB'); a=np.array(im)
# Kroos boots: orange -> white/blue (photo 451866278)
x0,y0,x1,y1=625,355,680,412
r=a[y0:y1,x0:x1].astype(int); R,G,B=r[...,0],r[...,1],r[...,2]
m=(R>150)&(R-B>90)&(R-G>50)
lum=(R/255.)
new=np.stack([70*lum,150*lum,225*lum],-1)
r[m]=new[m]; a[y0:y1,x0:x1]=r.clip(0,255)
# Luiz shorts: clear the garbled number
x0,y0,x1,y1=460,501,486,526
r=a[y0:y1,x0:x1]; m=(r[...,0]>75)&(r[...,2]>95)&(r[...,1]>95)&(r.min(-1)>60)
mm=np.array(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)))>0
r[mm]=(28,78,160)
im=Image.fromarray(a).resize((1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,70,2))
F='lilita.ttf'
S=4
def patch(sz,fn,ang,pos):
    p=Image.new('RGBA',(sz[0]*S,sz[1]*S)); fn(ImageDraw.Draw(p)); p=p.rotate(ang,expand=True,resample=3); p=p.resize((p.width//S,p.height//S),Image.LANCZOS)
    im.paste(p,(int(pos[0]-p.width/2),int(pos[1]-p.height/2)),p)
patch((26,30),lambda d:d.text((52,60),'4',font=ImageFont.truetype(F,104),fill='white',anchor='mm'),62,(703,769))
# Cesar: lime sleeve trim + green FIFA-style patch (photo 451867704)
L=Image.new('RGBA',(1080*2,1920*2)); d=ImageDraw.Draw(L)
def P(q): return [(x*2,y*2) for x,y in q]
d.polygon(P([(369,1234),(380,1241),(394,1245),(410,1245),(426,1241),(441,1233),(443,1242),(427,1251),(410,1255),(393,1255),(379,1251),(367,1244)]),fill=(190,235,60,255),outline=(25,25,25,255),width=4)
d.polygon(P([(402,1190),(424,1186),(428,1216),(406,1220)]),fill=(245,245,245,255),outline=(25,25,25,255),width=3)
d.polygon(P([(405,1204),(426,1200),(428,1214),(407,1218)]),fill=(30,160,80,255))
L=L.resize((1080,1920),Image.LANCZOS); im.paste(L,(0,0),L)
im.save('/tmp/clean.png')
f=lambda s:ImageFont.truetype(F,s)
T=Image.new('RGBA',(1080,1920)); d=ImageDraw.Draw(T)
for t,s,y,c in [('DO YOU',92,262,'white'),('REMEMBER',118,362,(255,214,40)),('THIS MATCH?',92,464,'white')]:
    d.text((52+5,y+8),t,font=f(s),fill=(8,14,40),anchor='lm',stroke_width=11,stroke_fill=(8,14,40))
    d.text((52,y),t,font=f(s),fill=c,anchor='lm',stroke_width=9,stroke_fill=(8,14,40))
im.paste(T,(0,0),T); im.save('/tmp/final.png')
W=Image.new('RGB',(1800,900))
for i,b in enumerate([(900,480,1060,640),(640,700,800,860),(300,1130,480,1310)]):
    W.paste(im.crop(b).resize((600,600),3),(i*600,0))
W.crop((0,0,1800,600)).save('/tmp/chk.png')

im.save('key.jpg',quality=95,subsampling=0)
