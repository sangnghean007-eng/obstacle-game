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
# xoa vet xam cua so 8 cu
box=vung([(470,365),(566,365),(566,482),(470,482)])&(b[...,3]>200)&(h[...,1]<150)&(h[...,2]>60)
box=(cv2.dilate(box.astype('u1'),np.ones((5,5),'u1'))>0)&(b[...,3]>200)
b[...,:3]=cv2.inpaint(np.ascontiguousarray(b[...,:3]),box.astype('u1')*255,8,cv2.INPAINT_TELEA)
h=hsv(b); xanh=(h[...,0]>95)&(h[...,0]<135)&(h[...,1]>100)&(h[...,2]>50)&(b[...,3]>200)
# mang trang rong tren hai vai, ba soc xanh
vai=(vung([(298,302),(345,266),(440,238),(462,246),(488,286),(462,306),(385,318),(345,330),(300,372),(278,362),(262,318)])|vung([(540,278),(578,290),(604,322),(600,338),(566,330),(538,300)]))&(xanh|trang)
b[vai,:3]=(244,244,244)
soc=np.zeros(b.shape[:2],'u1')
for l_ in (((446,247),(338,282),(272,322)),((458,262),(346,296),(282,338)),((470,278),(356,311),(292,354))): cv2.polylines(soc,[np.int32(l_)],False,255,6,cv2.LINE_AA)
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
P=P.crop(P.getbbox()).resize((132,38),Image.LANCZOS).rotate(2,expand=True,resample=Image.BICUBIC)
p=np.array(P); al=p[...,3:]/255.; y0,x0=412,397; r=b[y0:y0+p.shape[0],x0:x0+p.shape[1]]
r[...,:3]=(r[...,:3]*(1-al)+p[...,:3][...,::-1]*al).astype('u1')
for r_,c_ in ((19,(60,36,24,255)),(17,(140,60,20,255)),(12,(246,246,246,255)),(7,(150,70,30,255))): cv2.circle(b,(540,362),r_,c_,-1,cv2.LINE_AA)
for k,(dx,hh) in enumerate(((0,12),(9,18),(18,24))):
    cv2.fillPoly(b,[np.int32([(436+dx,378),(442+dx,378),(450+dx,378-hh),(444+dx,378-hh)])],(246,246,246,255),cv2.LINE_AA)
N['l11']=(cv2.resize(b,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_AREA),f,o)
# tat: vach xanh ngang va ba soc xanh o mieng tat
for k in list(N):
    if not k.startswith('l'): continue
    im=N[k][0].copy(); h=hsv(im); a=im[...,3]>200; H_=im.shape[0]
    tr=(a&(h[...,1]<60)&(h[...,2]>165)).astype('u1'); tr=cv2.morphologyEx(tr,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    da_=(a&(h[...,0]<22)&(h[...,1]>60)&(h[...,2]>120)).astype('u1')
    tr=cv2.morphologyEx(tr,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    n,L,st,_=cv2.connectedComponentsWithStats(tr,8)
    chan=np.isin(L,[j for j in range(1,n) if st[j,4]>=200 and st[j,1]+st[j,3]>=.55*H_])
    n2,L2,st2,_=cv2.connectedComponentsWithStats(da_,8)
    da_to=np.isin(L2,[j for j in range(1,n2) if st2[j,4]>=60]).astype('u1')
    d=cv2.distanceTransform(1-da_to,cv2.DIST_L2,5); kk=H_/528.
    for lo,hi in ((3.5,8.5),(11,13.5),(16,18.5)):
        sel=chan&(d>=lo*kk+1.5)&(d<hi*kk+1.5)&(im[...,:3].max(2)>90); im[sel,:3]=(150,80,30)
    N[k]=(im,)+tuple(N[k][1:])
# ---- Neuer: xanh chuoi #A8DC32, ao dai tay lien, co trang, soc navy, giay trang giu net
NAVY=(70,40,30)
def tay_ao(im):   # sua rieng than tren n9 (phong 4 lan roi thu lai)
    b=cv2.resize(im,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); X=lambda pts:(np.array(pts)*4).astype(np.int32)
    h=hsv(b); ao=(b[...,3]>200)&(h[...,0]>=23)&(h[...,0]<=42)&(h[...,1]>100)
    def xoa_toi(pts,day):   # xoa net toi doc mot duong
        m=np.zeros(b.shape[:2],'u1'); cv2.polylines(m,[X(pts)],False,1,day)
        t=(m>0)&(b[...,:3].max(2)<170)&(b[...,3]>200)&(cv2.erode((b[...,3]>200).astype('u1'),np.ones((13,13),'u1'))>0)
        t=cv2.dilate(t.astype('u1'),np.ones((7,7),'u1'))&(b[...,3]>200)
        b[...,:3]=cv2.inpaint(np.ascontiguousarray(b[...,:3]),t.astype('u1')*255,11,cv2.INPAINT_TELEA)
    def muot(A,B,sig=38):   # lam muot duong vien that giua hai diem, hai dau giu nguyen
        al=(b[...,3]>127).astype('u1')
        cs,_=cv2.findContours(al,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
        P=[c[:,0,:].astype(float) for c in cs if len(c)>50]
        A=np.array(A)*4.; B=np.array(B)*4.
        k=min(range(len(P)),key=lambda i:np.linalg.norm(P[i]-A,axis=1).min()+np.linalg.norm(P[i]-B,axis=1).min())
        c=P[k]; n=len(c); ia=int(np.linalg.norm(c-A,axis=1).argmin()); ib=int(np.linalg.norm(c-B,axis=1).argmin())
        if (ib-ia)%n>n//2: ia,ib=ib,ia
        L=(ib-ia)%n; M=int(3*sig); idx=(np.arange(-M,L+M+1)+ia)%n; q=c[idx]
        g=np.exp(-.5*(np.arange(-M,M+1)/sig)**2); g/=g.sum()
        sm=np.c_[[np.convolve(np.pad(q[:,d],M,mode='edge'),g,'valid') for d in (0,1)]].T
        w=np.clip(np.minimum(np.arange(len(q))-M,L+M-np.arange(len(q)))/28.,0,1)[:,None]
        moi_=q*(1-w)+sm*w; c2=c.copy(); c2[idx]=moi_; P[k]=c2
        new=np.zeros(al.shape,'u1'); cv2.fillPoly(new,[np.round(p).astype(np.int32) for p in P],1)
        seg=moi_[M:L+M+1].astype(np.int32)
        band=np.zeros(al.shape,'u1'); cv2.polylines(band,[seg],False,1,44)
        rong=(band>0)&(new>0)&(b[...,3]<235)
        fill=cv2.inpaint(np.ascontiguousarray(b[...,:3]),(b[...,3]<235).astype('u1')*255,6,cv2.INPAINT_TELEA); b[rong,:3]=fill[rong]; b[rong,3]=255
        b[(band>0)&(new==0),3]=0
        toi_=((band>0)&(new>0)&(b[...,:3].max(2)<110)).astype('u1')
        b[...,:3]=cv2.inpaint(np.ascontiguousarray(b[...,:3]),cv2.dilate(toi_,np.ones((5,5),'u1'))*255*(band&new),9,cv2.INPAINT_TELEA)
        ve=np.zeros(al.shape,'u1'); cv2.polylines(ve,[seg],False,255,20,cv2.LINE_AA)
        ve=(ve>100)&(new>0); b[ve,:3]=(14,20,12)
    xoa_toi([(148,89),(146,100),(147,108),(152,118)],30)
    xoa_toi([(297,174),(307,167),(316,162),(324,160),(331,160)],30)
    muot((108,89),(182,82)); muot((108,113),(187,128)); muot((314,120),(350,205)); muot((290,152),(312,192))
    h=hsv(b); trong=(b[...,3]>200)&(cv2.erode((b[...,3]>200).astype('u1'),np.ones((9,9),'u1'))>0)
    vai=np.zeros(b.shape[:2],'u1'); cv2.fillPoly(vai,[X([(296,100),(310,100),(336,140),(330,146),(312,122)])],1); cv2.fillPoly(vai,[X([(165,82),(228,74),(232,88),(196,93),(165,93)])],1); cv2.fillPoly(vai,[X([(272,86),(285,92),(312,115),(322,140),(322,152),(308,140),(296,115),(272,99)])],1)
    V=h[...,2]; cu=(vai>0)&(b[...,3]>200)&(V>55)&(V<185)&(cv2.erode((b[...,3]>200).astype('u1'),np.ones((5,5),'u1'))>0)
    nen_=np.median(b[...,:3][(vai==0)&ao&(h[...,2]>200)],0)
    b[cu,:3]=nen_
    lop=np.zeros(b.shape[:2],'u1')
    for base,dy in ((((222,82),(190,88),(150,90),(110,92),(81,93)),(0,3.2)),(((279,95),(303,113),(316,136),(326,160),(340,186),(357,224)),(-3.2,1.2))):
        for k_ in (1,2,3): cv2.polylines(lop,[X([(x+dy[0]*k_,y+dy[1]*k_) for x,y in base])],False,255,5,cv2.LINE_AA)
    # mang navy doc nach
    cv2.fillPoly(lop,[X([(188,127),(196,135),(193,190),(194,243),(186,245),(188,180)])],255)
    cv2.fillPoly(lop,[X([(290,152),(284,190),(290,236),(281,238),(276,190),(284,155)])],255)
    # co tay ao toi
    cv2.line(lop,tuple(X((80,91))),tuple(X((78,107))),255,18,cv2.LINE_AA); cv2.line(lop,tuple(X((348,230))),tuple(X((363,223))),255,18,cv2.LINE_AA)
    s_=(lop>100)&trong; b[s_,:3]=NAVY
    nach=np.zeros(b.shape[:2],'u1'); cv2.fillPoly(nach,[X([(188,127),(196,135),(193,190),(194,243),(186,245),(188,180)])],1); cv2.fillPoly(nach,[X([(290,152),(284,190),(290,236),(281,238),(276,190),(284,155)])],1)
    lan=(cv2.dilate(nach,np.ones((33,33),'u1'))>0)&(b[...,3]>60)&(hsv(b)[...,2]>60)&(hsv(b)[...,0]>15)&(hsv(b)[...,0]<60)
    ria=cv2.erode((b[...,3]>200).astype('u1'),np.ones((37,37),'u1'))==0
    b[lan&ria,:3]=NAVY
    cung=X([(232,81),(240,80),(250,84),(262,86),(276,91)])
    cv2.polylines(b,[cung],False,(246,246,246,255),18,cv2.LINE_AA); cv2.polylines(b,[cung+[0,11]],False,NAVY+(255,),6,cv2.LINE_AA)
    return cv2.resize(b,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_AREA)
for k in list(N):
    if not k.startswith('n'): continue
    im=N[k][0].copy(); h=hsv(im).astype(int); a=im[...,3]>60
    ao=a&(h[...,0]>=23)&(h[...,0]<=40)&(h[...,1]>110)
    h2=h.copy(); h2[...,0][ao]=39; h2[...,1][ao]=np.clip(h[...,1][ao]*.95,0,200); h2[...,2][ao]=h[...,2][ao]*.93
    doi=cv2.cvtColor(h2.astype('u1'),cv2.COLOR_HSV2BGR); im[ao,:3]=doi[ao]
    ys=np.nonzero(a.any(1))[0]; H=ys[-1]-ys[0]; Y=np.arange(im.shape[0])[:,None]
    # giay: lap lo nen ben trong, roi dao sang toi (giu vien, dinh, day)
    toi=(a&(im[...,:3].max(2)<95)&(Y>ys[0]+.62*H)).astype('u1')
    loi=cv2.morphologyEx(toi,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    n,L,st,_=cv2.connectedComponentsWithStats(loi,8)
    for j in range(1,n):
        if st[j,4]<120: continue
        m=cv2.morphologyEx((L==j).astype('u1'),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
        cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m=np.zeros_like(m); cv2.drawContours(m,cs,-1,1,-1); m=m>0
        v=im[...,:3].max(2).astype(float); ho=m&(im[...,3]<200); v[ho]=30; im[m,3]=255
        v=cv2.medianBlur(v.astype('u1'),5).astype(float)
        moi=np.where(v<17, v+25, np.clip(238-(v-28)*3.0,150,242))
        moi=np.where((v>=17)&(v<22), 150, moi)
        im[m,:3]=np.clip(moi[m][:,None]*np.array([1.,.99,.98]),0,255).astype('u1')
        trong_=cv2.erode(m.astype('u1'),np.ones((5,5),'u1'))>0
        g_=im[...,:3].max(2); nho=(trong_&(g_<215)).astype('u1')
        n2,L2,st2,_=cv2.connectedComponentsWithStats(nho,8)
        cham=np.isin(L2,[t for t in range(1,n2) if st2[t,4]<14]).astype('u1')
        if cham.any(): im[...,:3]=np.where((cv2.dilate(cham,np.ones((3,3),'u1'))&trong_.astype('u1'))[...,None]>0, cv2.medianBlur(np.ascontiguousarray(im[...,:3]),7), im[...,:3])
        t_=max(1.2,H*.0036)     # vien giay manh nhu vien tat, theo co cua tung tranh
        d_=cv2.distanceTransform(m.astype('u1'),cv2.DIST_L2,5)
        dam=m&(d_<3*t_)&(im[...,:3].max(2)<135)
        im[dam,:3]=(168,170,170)
        w_=(np.clip(t_-(d_-1),0,1)*m)[...,None]
        im[...,:3]=(im[...,:3]*(1-w_)+np.array([18.,22,20])*w_).astype('u1')
    # gang hong do, mep min
    n,L,st,_=cv2.connectedComponentsWithStats((a&(h[...,1]<75)&(h[...,2]>150)&(Y<ys[0]+.6*H)).astype('u1'),8)
    xs=np.nonzero(a.any(0))[0]; gang=np.zeros(a.shape,'u1')
    for j in range(1,n):
        x,y,w,hh,dt=st[j]
        if dt<150 or abs(x+w/2-(xs[0]+xs[-1])/2)<.22*(xs[-1]-xs[0]): continue
        m=L==j; v=h[...,2][m]/255.; im[m,:3]=(np.array([105,70,232])[None,:]*v[:,None]).astype('u1'); gang[m]=1
    vung_=cv2.dilate(gang,np.ones((7,7),'u1'))>0
    mo=cv2.GaussianBlur(im,(3,3),0); mo[...,:3]=cv2.medianBlur(np.ascontiguousarray(mo[...,:3]),3); im[vung_]=mo[vung_]
    if k=='n9': im=tay_ao(im)
    if k=='n3':   # xoa cham den o gau quan phai
        g0=im.copy(); yy,xx=np.mgrid[550:588,416:446]; m=((xx-430)**2+((yy-567)/1.35)**2<=13**2)&(cv2.erode((g0[...,3]>200).astype("u1"),np.ones((5,5),"u1"))[yy,xx]>0)
        im[yy[m],xx[m]]=g0[yy[m]-30,xx[m]]
    N[k]=(im,)+tuple(N[k][1:])
pickle.dump(N,open('full/N-ao.pkl','wb'))
def nen(k):
    im=N[k][0]; al=im[...,3:]/255.; return (im[...,:3]*al+np.array([62,128,65])*(1-al)).astype('u1')
c=[cv2.resize(nen(k),None,fx=900/nen(k).shape[0],fy=900/nen(k).shape[0]) for k in ('l11','n9','n2')]
cv2.imwrite('z.png',np.hstack(c))
