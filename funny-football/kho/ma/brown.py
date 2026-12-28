"""S19 (Lampard, nine loose pieces by Gemini) -> S38: Fulham's Ian Pearce, white and black, 19"""
import cv2,numpy as np,shutil
from PIL import Image,ImageDraw,ImageFont
def rd(i): return cv2.imread(f'cut/S19_{i}.png',-1)
for i in range(9): shutil.copy(f'cut/S19_{i}.npy',f'cut/S42_{i}.npy'); shutil.copy(f'cut/S19_{i}.png',f'cut/S42_{i}.png')
def parts(a):
    b,g,r=[a[...,k].astype(int) for k in range(3)]; navy=(b>r+14)&(r<110)&(b<170); red=(r>g+45)&(g<95)&(b<115)&(r>110); return navy,red
def yoke(a,ymax,w):
    """black along the top of the shoulder"""
    al=(a[...,3]>120).astype('u1'); al[ymax:]=1; al=cv2.copyMakeBorder(al,1,0,0,0,cv2.BORDER_CONSTANT,value=0); d=cv2.distanceTransform(al,cv2.DIST_L2,5)[1:]; g=a[...,:3].astype(int); white=(g.min(2)>150)&(g.max(2)-g.min(2)<34); Y=np.arange(a.shape[0])[:,None]; return white&(d<w*np.clip((ymax-Y)/60,0,1))
def white(a,m): a[cv2.dilate(m.astype('u1'),np.ones((9,9)))>0,:3]=(252,252,253)
t=rd(1); navy,red=parts(t); up=np.zeros(navy.shape,bool); up[250:910,80:620]=1; H,W=t.shape[:2]; X=np.arange(W)[None]
m=navy&up; ink=(t[...,:3].max(2)<60); white(t,m&~ink); r=red.copy(); r[:,:]=red; k=cv2.dilate(r.astype('u1'),np.ones((9,9)))>0; keep=t[...,:3].max(2)<45; t[k&~keep,:3]=(252,252,253)
y=yoke(t,360,64); y[:,690:]&=True; t[y,:3]=(t[y,:3]*.13).astype('u1')
short=navy&(np.arange(H)[:,None]>1050); t[short,:3]=np.stack([t[short,:3].mean(1)*.55]*3,1).astype('u1')
im=Image.new('L',(W,H),0); f=ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf',165); cx,R0=350,760; adv=[f.getlength(c)+4 for c in 'BROWN']; a0=-sum(adv)/2
for c,w in zip('BROWN',adv):
    an=(a0+w/2)/R0; g=Image.new('L',(260,260),0); ImageDraw.Draw(g).text((130,130),c,255,f,anchor='mm'); g=g.rotate(-np.degrees(an),Image.BICUBIC); im.paste(255,(int(cx+R0*np.sin(an)-130),int(365+R0*(1-np.cos(an))-130)),g); a0+=w
f2=ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf',560); d=ImageDraw.Draw(im); d.text((345,690),'8',255,f2,anchor='mm'); q=np.array(im)[...,None]/255.; t[...,:3]=(t[...,:3]*(1-q)+np.array([22,20,20])*q).astype('u1'); cv2.imwrite('cut/S42_1.png',t)
for i,(ym,w) in ((2,(330,60)),(4,(330,60))):
    a=rd(i); navy,red=parts(a); k=cv2.dilate(red.astype('u1'),np.ones((7,7)))>0; low=np.arange(a.shape[0])[:,None]>330; ink=a[...,:3].max(2)<45; a[k&~ink&~low,:3]=(252,252,253); a[k&~ink&low,:3]=(26,24,24); y=yoke(a,ym,w); a[y,:3]=(a[y,:3]*.13).astype('u1'); cv2.imwrite(f'cut/S42_{i}.png',a)
a=rd(6); navy,_=parts(a); k=navy; a[k,:3]=np.stack([a[k,:3].mean(1)*.55]*3,1).astype('u1'); cv2.imwrite('cut/S42_6.png',a)
for i in (7,8):
    a=rd(i); h=a.shape[0]; g=a[...,:3].astype(int); w=(g.max(2)-g.min(2)<30)&(np.arange(h)[:,None]>h*.80); a[w,:3]=(a[w,:3]*.22).astype('u1'); cv2.imwrite(f'cut/S42_{i}.png',a)
a=rd(0); g=a[...,:3].astype(int); hair=(g[...,2]<100)&(g[...,2]>38)&(g[...,2]>=g[...,0]); a[hair,:3]=np.clip(a[hair,:3]*np.array([1.25,1.5,1.75]),0,255).astype('u1'); cv2.imwrite('cut/S42_0.png',a)
