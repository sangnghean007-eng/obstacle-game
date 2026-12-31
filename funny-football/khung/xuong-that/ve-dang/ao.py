# ao dung tran chung ket 2012 (ho-so-ao-chung-ket-2012.md): sua tren tranh da cat -> full/N-ao.pkl
import pickle,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
N=pickle.load(open('full/N.pkl','rb'))
def hsv(im): return cv2.cvtColor(im[...,:3],cv2.COLOR_BGR2HSV)
# ---- Lampard: than tren l11
im,f,o=N['l11'][0],N['l11'][1],N['l11'][2]
K4=4; b=cv2.resize(im,None,fx=K4,fy=K4,interpolation=cv2.INTER_CUBIC); h=hsv(b)
xanh=(h[...,0]>95)&(h[...,0]<135)&(h[...,1]>110)&(h[...,2]>60)&(b[...,3]>200)
trang=(h[...,1]<60)&(h[...,2]>170)&(b[...,3]>200)
def vung(pts):
    m=np.zeros(b.shape[:2],'u1'); cv2.fillPoly(m,[np.int32(pts)],1); return m>0
# xoa so 8 tren nguc
so=vung([(488,378),(548,378),(548,470),(488,470)])&~xanh
so=cv2.dilate(so.astype('u1'),np.ones((9,9),'u1'))*(vung([(480,370),(556,370),(556,478),(480,478)]).astype('u1'))
b[...,:3]=cv2.inpaint(np.ascontiguousarray(b[...,:3]),so*255,6,cv2.INPAINT_TELEA)
h=hsv(b); xanh=(h[...,0]>95)&(h[...,0]<135)&(h[...,1]>100)&(h[...,2]>50)&(b[...,3]>200)
# mang trang rong tren hai vai, ba soc xanh
vai=(vung([(298,302),(345,266),(440,238),(462,246),(488,286),(462,306),(385,318),(322,338)])|vung([(540,278),(578,290),(604,322),(600,338),(566,330),(538,300)]))&(xanh|trang)
b[vai,:3]=(244,244,244)
soc=np.zeros(b.shape[:2],'u1')
for p,q in (((338,282),(446,247)),((346,296),(458,262)),((356,311),(470,278))): cv2.line(soc,p,q,255,6,cv2.LINE_AA)
for p,q in (((552,288),(596,320)),((546,297),(590,328))): cv2.line(soc,p,q,255,5,cv2.LINE_AA)
s_=(soc>80)&vai; b[s_,:3]=(150,80,30)
# co tron vien trang: lap chu V
cung=np.array([(452,240),(464,268),(484,292),(508,306),(530,302),(545,284),(552,272)],np.int32)
duoi=vung(np.vstack([cung,[(560,270),(560,330),(450,330),(440,240)]]))
tren=vung(np.vstack([cung,[(530,240),(480,225)]]))
da=b[232:262,478:500,:3].reshape(-1,3); da=np.median(da[da.sum(1)>250],0)
duoi_=duoi&~xanh&(b[...,3]>200)&vung([(445,240),(560,268),(560,325),(470,325)])
b[duoi_,:3]=(150,86,36)
hv=hsv(b); tren_=tren&(((hv[...,0]>95)&(hv[...,0]<135)&(hv[...,1]>90))|((hv[...,1]<60)&(hv[...,2]>170)))&(b[...,3]>200)
b[tren_,:3]=da
cv2.polylines(b,[cung],False,(246,246,246,255),10,cv2.LINE_AA); cv2.polylines(b,[cung+[0,6]],False,(60,36,24,255),2,cv2.LINE_AA)
# chu SAMSUNG, huy hieu, adidas
P=Image.new('RGBA',(400,90),(0,0,0,0)); d=ImageDraw.Draw(P); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',54)
w=d.textlength('SAMSUNG',font=F); d.text(((400-w)/2,14),'SAMSUNG',font=F,fill=(255,255,255,255))
P=P.crop(P.getbbox()).resize((150,42),Image.LANCZOS).rotate(2,expand=True,resample=Image.BICUBIC)
p=np.array(P); al=p[...,3:]/255.; y0,x0=412,418; r=b[y0:y0+p.shape[0],x0:x0+p.shape[1]]
r[...,:3]=(r[...,:3]*(1-al)+p[...,:3][...,::-1]*al).astype('u1')
cv2.circle(b,(540,362),17,(246,246,246,255),-1,cv2.LINE_AA); cv2.circle(b,(540,362),13,(140,60,20,255),-1,cv2.LINE_AA); cv2.circle(b,(540,362),5,(60,60,210,255),-1,cv2.LINE_AA); cv2.circle(b,(540,362),17,(60,36,24,255),2,cv2.LINE_AA)
for k,(dx,hh) in enumerate(((0,12),(9,18),(18,24))):
    cv2.fillPoly(b,[np.int32([(436+dx,378),(442+dx,378),(450+dx,378-hh),(444+dx,378-hh)])],(246,246,246,255),cv2.LINE_AA)
N['l11']=(cv2.resize(b,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_AREA),f,o)
# ---- Neuer: xanh chuoi neon, giay trang, gang hong do
for k in list(N):
    if not k.startswith('n'): continue
    im=N[k][0].copy(); h=hsv(im).astype(int); a=im[...,3]>60
    ao=a&(h[...,0]>=23)&(h[...,0]<=40)&(h[...,1]>110)
    h2=h.copy(); h2[...,0][ao]=np.clip(h[...,0][ao]+13,0,179)
    doi=cv2.cvtColor(h2.astype('u1'),cv2.COLOR_HSV2BGR); im[ao,:3]=doi[ao]
    ys=np.nonzero(a.any(1))[0]; H=ys[-1]-ys[0]; Y=np.arange(im.shape[0])[:,None]
    toi=(a&(im[...,:3].max(2)<95)&(Y>ys[0]+.62*H)).astype('u1')
    loi=cv2.morphologyEx(toi,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    loi=cv2.morphologyEx(loi,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    n,L,st,_=cv2.connectedComponentsWithStats(loi,8)
    for j in range(1,n):
        if st[j,4]<120: continue
        m=L==j; v=cv2.medianBlur(im[...,:3].max(2),5)[m].astype(float); im[m,:3]=np.clip(205+v*.55,0,245)[:,None]; im[m,3]=255
        cs,_=cv2.findContours(m.astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); vv=np.ascontiguousarray(im); cv2.drawContours(vv,cs,-1,(60,50,45,255),2,cv2.LINE_AA); im=vv
    n,L,st,_=cv2.connectedComponentsWithStats((a&(h[...,1]<75)&(h[...,2]>150)&(Y<ys[0]+.6*H)).astype('u1'),8)
    xs=np.nonzero(a.any(0))[0]
    for j in range(1,n):
        x,y,w,hh,dt=st[j]
        if dt<150: continue
        cx=x+w/2
        if abs(cx-(xs[0]+xs[-1])/2)<.22*(xs[-1]-xs[0]): continue
        m=L==j; v=h[...,2][m]/255.; im[m,:3]=(np.array([105,70,232])[None,:]*v[:,None]).astype('u1')
    N[k]=(im,)+tuple(N[k][1:])
pickle.dump(N,open('full/N-ao.pkl','wb'))
def nen(k):
    im=N[k][0]; al=im[...,3:]/255.; return (im[...,:3]*al+np.array([62,128,65])*(1-al)).astype('u1')
c=[cv2.resize(nen(k),None,fx=900/nen(k).shape[0],fy=900/nen(k).shape[0]) for k in ('l11','n9','n2')]
cv2.imwrite('z.png',np.hstack(c))
