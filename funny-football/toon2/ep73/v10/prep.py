# Free recolours: the stadium becomes the Bernabeu (blue seats, white shirts, light-blue boards) and one painted leg becomes a plain Real Madrid leg.
import sys, numpy as np
from PIL import Image, ImageFilter
T=sys.argv[1]
im=np.asarray(Image.open(T+'/day.jpg').convert('RGB')).copy(); hsv=np.asarray(Image.fromarray(im).convert('HSV')).astype(np.int16)
h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
red=((h>215)|(h<8))&(s>70); yy=np.arange(im.shape[0])[:,None]
crowd=yy<1400
m=red&crowd
hsv[...,0]=np.where(m,156,h); hsv[...,1]=np.where(m,np.minimum(230,s),s); hsv[...,2]=np.where(m,np.clip(v*1.25,0,235),v)
# ad boards: blue-grey band under the stands -> light blue
b=(yy>1285)&(yy<1410)&(s<90)&(v<150)&(v>50)&((h>120)&(h<185))
hsv[...,0]=np.where(b,140,hsv[...,0]);hsv[...,1]=np.where(b,130,hsv[...,1]);hsv[...,2]=np.where(b,np.clip(v*2.0,0,235),hsv[...,2])
o=Image.fromarray(hsv.astype(np.uint8),'HSV').convert('RGB'); o.save('day_rm.jpg',quality=92); o.resize((960,480)).filter(ImageFilter.GaussianBlur(5)).save('day_rm_b.jpg',quality=90)
a=np.asarray(Image.open(T+'/m/n4f.png').convert('RGBA')).copy(); H=np.asarray(Image.fromarray(a[...,:3]).convert('HSV')).astype(np.int16); y=np.arange(a.shape[0])[:,None]
lum=H[...,2]; blue=(H[...,0]>140)&(H[...,0]<185)&(H[...,1]>90)&(lum>45); rd=((H[...,0]>225)|(H[...,0]<6))&(H[...,1]>120)&(y<1420)
w=np.clip(120+lum*1.05,0,250); 
for k,c in enumerate((1.0,1.0,1.03)): a[...,k]=np.where(blue|(rd&(lum<190)),np.clip(w*c,0,255),a[...,k])
bt=(y>1440)&~blue; g=a[...,:3].mean(-1)
for k in range(3): a[...,k]=np.where(bt&(H[...,1]>60)&(lum>50),np.clip(g*.75,0,255),a[...,k])
Image.fromarray(a).save('leg_rm.png')

# the inner side of the right leg carries no number: paint the yellow and its dark rim over with the shorts' own blue
n=np.asarray(Image.open(T+'/m/n2.png').convert('RGBA')).copy(); q=n[...,:3].astype(int); yel=(q[...,0]>120)&(q[...,1]>90)&(q[...,2]<110)&(np.arange(n.shape[0])[:,None]<1215)&(np.abs(q[...,0]-q[...,1])<75)
m=np.asarray(Image.fromarray((yel*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(21)))>0
m&=n[...,3]>0; base=Image.fromarray(np.where(m[...,None],np.array([18,38,110],np.uint8),n[...,:3])).filter(ImageFilter.GaussianBlur(9)); sm=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)))[...,None]/255
n[...,:3]=(np.asarray(base)*sm+n[...,:3]*(1-sm)).astype(np.uint8); 
# match photos: Barcelona's socks are plain blue with a gold swoosh and BARCA on the shin, no ring under the knee
q=n[...,:3].astype(int); Y,X=np.mgrid[0:n.shape[0],0:n.shape[1]]; ring=(X>600)&(X<790)&(Y>1376)&(Y<1490)&(q[...,0]>q[...,2]*.75)&(q[...,0]>24)
for i,c in enumerate((.18,.33,.97)): n[...,i]=np.where(ring,np.clip(np.maximum(q[...,0],q[...,2])*c,0,255),n[...,i])
im_=Image.fromarray(n); k=4; m_=Image.new('RGBA',(110*k,120*k)); from PIL import ImageDraw,ImageFont; d=ImageDraw.Draw(m_); gold=(246,196,40,255)
pt=lambda P:[(x*k,y*k) for x,y in P]; bz=lambda a,b,c,e:[tuple((1-t)**3*a[i]+3*(1-t)**2*t*b[i]+3*(1-t)*t*t*c[i]+t**3*e[i] for i in (0,1)) for t in np.linspace(0,1,24)]
d.polygon(pt(bz((88,8),(55,22),(38,30),(27,30))+bz((27,30),(16,30),(14,18),(24,6))+bz((24,6),(4,24),(4,46),(24,45))+bz((24,45),(34,45),(50,34),(88,8))),fill=gold)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',25*k); d.text((52*k,82*k),'BAR\u00c7A',font=f,fill=gold,anchor='mm')
m_=m_.resize((110,120),Image.LANCZOS).transpose(Image.FLIP_LEFT_RIGHT).rotate(3,resample=Image.BICUBIC); im_.alpha_composite(m_,(640,1398)); im_.save('n2_plain.png')
# Marcelo's boot is orange on the painted sheet: tint the plain dark one to match
l=np.asarray(Image.open('leg_rm.png')).copy(); y=np.arange(l.shape[0])[:,None]; q=l[...,:3].astype(float); g=np.asarray(Image.fromarray(q.mean(-1).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))).astype(float); m=(y>1436)&(q.mean(-1)<140)&(l[...,3]>0); k=np.clip((g-13)/34,0,1)**.8*m
for i,c in enumerate((236,78,26)): l[...,i]=np.clip(q[...,i]*(1-k)+(c*.98+q[...,i]*1.0-12)*k,0,255)
Image.fromarray(l).save('leg_marcelo.png')
