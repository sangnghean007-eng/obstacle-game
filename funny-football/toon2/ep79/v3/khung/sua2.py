import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
a=np.asarray(Image.open('khung/sua1.png')).astype(np.float32); M=np.load('M.npy'); H,W=M.shape; Y0=560
S=.88; cx,cy=222,Y0+292; DY=-45
A=np.float32([[S,0,cx*(1-S)-4],[0,S,cy*(1-S)+DY]])
al=cv2.GaussianBlur(M.astype(np.float32),(0,0),.8)
k=cv2.warpAffine(a*al[...,None],A,(W,H),flags=cv2.INTER_AREA); ka=cv2.warpAffine(al,A,(W,H),flags=cv2.INTER_AREA)
D=cv2.dilate(M,np.ones((9,9),np.uint8)).astype(bool)
g=a.copy(); yy,xx=np.mgrid[0:H,0:W]
# nền sau thủ môn
def lay(dx,sl=.105):
    X=np.clip(xx+dx,0,W-1); Y=np.clip((yy+dx*sl),0,H-1); return cv2.remap(a,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR)
def chep(m,dx,s=3):
    w=cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),s)[...,None]; w=np.maximum(w,m[...,None].astype(np.float32)); g[:]=g*(1-w)+lay(dx)*w
low=D&(yy>Y0+410); up=D&~low
g[:]=cv2.inpaint(g.astype(np.uint8),up.astype(np.uint8),4,cv2.INPAINT_TELEA)
bong=(yy>Y0+800)&(xx<440)&(yy<Y0+925)
bad=cv2.dilate((D|bong).astype(np.uint8),np.ones((9,9),np.uint8)); bad[:Y0+400]=1; bad[:Y0+530,335:]=1; bad[:,612:]=1; bad[:Y0+545,:110]=1; bad[:Y0+530,:]|=(cv2.dilate(((a[...,2]>a[...,1]+25)).astype(np.uint8),np.ones((9,9),np.uint8))[:Y0+530])
con=cv2.dilate((low|bong).astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool); src=g.copy()
lab=np.full((H,W),-1)
DX=[330,300,270,240,210,180,150,120,90,60,-60,-90,-120,-150,-180,-210,-240,360,400,440,480,520,-270]
for n,dx in enumerate(DX):
    X=np.clip(xx+dx,0,W-1); Y=np.clip((yy+dx*.105).astype(int),0,H-1); ok=(bad[Y,X]==0)&(yy+dx*.105<H-2)&(xx+dx>=0)&(xx+dx<W)&con&(lab<0); lab[ok]=n
print('còn hở',int((con&(lab<0)).sum()))
W0=np.zeros((H,W,1),np.float32); acc=np.zeros_like(g)
for n,dx in enumerate(DX):
    q=(lab==n)
    if not q.any(): continue
    w=cv2.GaussianBlur(q.astype(np.float32),(0,0),2)[...,None]; X=np.clip(xx+dx,0,W-1); Y=np.clip((yy+dx*.105).astype(int),0,H-1)
    w=w*(bad[Y,X]==0)[...,None]; acc+=src[Y,X]*w; W0+=w
q=con&(lab<0); w=cv2.GaussianBlur(q.astype(np.float32),(0,0),2)[...,None]; acc+=(src[Y0+555+yy%60,430+xx%110]*[1.06,1.05,1.05])*w; W0+=w
w=cv2.GaussianBlur((~con).astype(np.float32),(0,0),2)[...,None]*(~con)[...,None]; acc+=src*w; W0+=w
g=np.where(W0>.01,acc/np.maximum(W0,.01),src)
g=np.clip(g,0,255)
# hoà sáng tối chậm của cỏ vá với cỏ quanh (LF)
va_=(~con)&(yy>Y0+400)&(bad==0)&(np.abs(a[...,1]-a.mean(2))>8); fv=va_.astype(np.float32); s_=28
lf=lambda im,f:cv2.GaussianBlur(im*f[...,None],(0,0),s_)/np.maximum(cv2.GaussianBlur(f,(0,0),s_),1e-3)[...,None]
LF=0; wc=0; wc=cv2.GaussianBlur((con&(yy>Y0+400)).astype(np.float32),(0,0),2)[...,None]; vach=(cv2.dilate((g.min(2)>100).astype(np.uint8),np.ones((15,15),np.uint8))>0)[...,None]; va2=(cv2.dilate((a.min(2)>100).astype(np.uint8),np.ones((15,15),np.uint8))==0); LF=lf(a,fv*va2); wc=cv2.GaussianBlur((con&(yy>Y0+400)&~vach[...,0]).astype(np.float32),(0,0),4)[...,None]; own=lf(g,((~vach[...,0])&con).astype(np.float32)); g=np.clip(g+np.clip(LF-own,-28,28)*wc,0,255)
r=(slice(Y0+290,Y0+345),slice(255,300)); p=g[r]; gm=np.median(a[Y0+325:Y0+345,290:330].reshape(-1,3),0); mm=((D[r])&(p[...,1]>p[...,2]+15)).astype(np.float32); mm=cv2.GaussianBlur(mm,(0,0),1.5)[...,None]
no=a[Y0+400:Y0+455,480-190:480-145]; g[r]=p*(1-mm)+(gm+(no-no.mean((0,1)))*.6)*mm
z=np.zeros((H,W),np.uint8); z[885:912,250:264]=1; z[804:822,186:201]=1; g=np.clip(g,0,255); g=cv2.inpaint(g.astype(np.uint8),z,3,cv2.INPAINT_NS).astype(np.float32)
ln=np.zeros((H,W),np.float32); cv2.line(ln,(240,Y0+314),(281,Y0+316),1,2,cv2.LINE_AA); g=g*(1-.75*ln[...,None])+np.array([205,215,200])*.75*ln[...,None]
sh=np.zeros((H,W),np.float32)
f=lambda x,y:(int(A[0,0]*x+A[0,2]),int(A[1,1]*y+A[1,2]))
for x,y,r in((40,Y0+862,40),(335,Y0+893,60),(190,Y0+870,120)): cv2.ellipse(sh,f(x+25,y),(int(r*1.2),10),2,0,360,1,-1)
sh=cv2.GaussianBlur(sh,(0,0),7)[...,None]; g=g*(1-.42*sh)
o=g*(1-ka[...,None])+k
im=None
# chữ KAFD đồng đội
im=Image.fromarray(np.clip(o,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); ye=tuple(int(v) for v in np.median(o[Y0+122:Y0+126,328:362].reshape(-1,3),0)); print(ye)
d.rectangle((326,Y0+127,364,Y0+142),fill=ye); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',11)
for i,c in enumerate('KAFD'): d.text((331+i*9.2,Y0+134.5),c,font=F,fill=(38,58,62),anchor='mm')
im.save('khung/sua1b.png')
c=im.crop((0,340,659,1512)); c.resize((988,1757)).save('z.jpg',quality=85)
