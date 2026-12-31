import json,sys,numpy as np,cv2
from PIL import Image
D='/mnt/project-files/lampard-2010/gemini/dang-nguyen-nguoi/cat/'
NEN=(196,192,190)  # BGR cua (190,192,196)
P=180
def doc(n):
    a=np.array(Image.open(D+n+'.png').convert('RGBA'))
    return cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_CONSTANT,value=0)
import sys as _s; _s.path.insert(0,'/tmp/kx/xuong-that')
from khoac import va_lo_tu_to
_doc0=doc
def doc(n):
    a=_doc0(n)
    if not n.startswith('LP1'): return a
    a=a[P:-P,P:-P]; c=a[...,[2,1,0,3]].copy(); va_lo_tu_to(n,c); a=c[...,[2,1,0,3]].copy()
    x0,y0,x1,y1=dict(LP1_2=(90,300,270,660),LP1_3=(240,280,420,690)).get(n,(0,0,0,0)); r=a[y0:y1,x0:x1]; v=r[...,:3].astype(int)
    m=(np.ptp(v,axis=-1)<40)&(v.mean(-1)>110)&(v.mean(-1)<215)&(r[...,3]>200)
    nb,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); m=np.isin(l,[i for i in range(1,nb) if st[i,4]>250])
    r[m,:3]=240; r[m,3]=255
    return cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_CONSTANT,value=0)
def mask(a,pts):
    m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(pts)+P],255); return m>0
def cat(a,pts): o=a.copy(); o[~mask(a,pts)]=0; return o
def xoa(a,pts): o=a.copy(); o[mask(a,pts)]=0; return o
def bien(a,s0,s1,d0,d1,size):
    s0,s1,d0,d1=[np.array(v,float)+P for v in (s0,s1,d0,d1)]
    u,v=s1-s0,d1-d0; k=np.linalg.norm(v)/np.linalg.norm(u); g=np.arctan2(v[1],v[0])-np.arctan2(u[1],u[0])
    A=k*np.array([[np.cos(g),-np.sin(g)],[np.sin(g),np.cos(g)]]); M=np.column_stack([A,d0-A@s0])
    return cv2.warpAffine(a,M,(size[1],size[0]),flags=cv2.INTER_LINEAR)
def quay(a,tam,goc,size):
    s0=np.array(tam,float); e=s0+(100,0); g=np.deg2rad(goc); return bien(a,s0,e,s0,s0+100*np.array([np.cos(g),np.sin(g)]),size)
def chong(*ls):
    O=np.zeros_like(ls[0],np.float32)
    for l in ls:
        al=l[...,3:]/255.; O[...,:3]=O[...,:3]*(1-al)+l[...,:3]*al; O[...,3:]=O[...,3:]+al*255*(1-O[...,3:]/255)
    return O.clip(0,255).astype(np.uint8)
def luu(ten,a):
    n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>40).astype(np.uint8)); lon=1+st[1:,4].argmax(); a=a.copy(); a[cv2.dilate((l==lon).astype(np.uint8),np.ones((3,3),np.uint8))==0]=0
    ys,xs=np.nonzero(a[...,3]>40); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    Image.fromarray(a[...,[0,1,2,3]]).save(f'f/{ten}.png')
    s=min(1,672/a.shape[0]); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    H,W=[(v+56+15)//16*16 for v in a.shape[:2]]; o=np.full((H,W,3),(196,192,190),np.float32)
    y,x=(H-a.shape[0])//2,(W-a.shape[1])//2; al=a[...,3:]/255.; o[y:y+a.shape[0],x:x+a.shape[1]]=o[y:y+a.shape[0],x:x+a.shape[1]]*(1-al)+a[...,:3]*al
    Image.fromarray(o.astype(np.uint8)).save(f'a/{ten}.png')
# ---- Neuer: chan phai (xa) dung tu chan trai cua NY2_1
def soc(a,pts,hg):
    for d in (9,17):
        cv2.polylines(a,[np.int32([(x+hg*d,y) for x,y in pts])+P],False,(52,62,48,255),3,cv2.LINE_AA)
    return a
b=doc('NY2_1'); S=b.shape
b=soc(b,[(246,400),(248,450),(250,508)],1); b=soc(b,[(396,412),(392,450),(381,492)],-1)
luu('n-010',b)
gan=[(250,512),(325,510),(322,575),(328,600),(338,690),(346,745),(346,800),(272,800),(274,745),(284,720),(272,620),(258,560)]
chanxa=[(326,512),(400,505),(380,640),(350,660),(322,660),(322,575),(325,520)]
nen=xoa(b,chanxa); than=xoa(nen,gan); trai=cat(b,gan)
chan=cat(b,[(250,517),(325,517),(322,575),(328,600),(338,690),(346,745),(346,800),(272,800),(274,745),(284,720),(272,620),(258,560)])
da=np.median(chan[mask(chan,[(280,528),(300,528),(300,540),(280,540)])][:,:3],0)
def diem(p,s0,s1,d0,d1):
    u,v=np.subtract(s1,s0),np.subtract(d1,d0); z=complex(*np.subtract(p,s0))*complex(*v)/complex(*u); return (d0[0]+z.real,d0[1]+z.imag)
def noi(a,T):
    q=np.int32([(332,488),(384,484),T((322,540)),T((264,540))])+P
    cv2.fillPoly(a,[q],tuple(int(v) for v in da)+(255,),cv2.LINE_AA)
    for i,j in ((1,2),(3,0)): cv2.line(a,tuple(int(v) for v in q[i]),tuple(int(v) for v in q[j]),(30,44,26,255),4,cv2.LINE_AA)
    return a
r=524+P
for y in range(466+P,r): 
    d=int((r-y)*.06); chan[y,256+P:332+P]=np.roll(chan[r,256+P:332+P],d,0)
BEN={}
CHAN_N=chan.copy()
def noi_chan(goi,giay):
    x=bien(CHAN_N,(292,490),(310,768),(352,478),giay,CHAN_N.shape); x[...,:3]=(x[...,:3]*.93).astype(np.uint8); return x
for ten,goi,giay in [('n000',(360,600),(392,742)),('n008',(318,590),(258,722)),('n015',(300,585),(222,696)),('n030',(385,600),(432,752))]:
    xa=bien(chan,(292,490),(310,768),(352,478),giay,S)
    xa[...,:3]=(xa[...,:3]*.93).astype(np.uint8)
    xa=xoa(xa,[(374,380),(520,380),(520,498),(386,492)])
    than2=xoa(than,[(326,505),(350,508),(366,501),(382,490),(420,470),(428,700),(350,700),(330,600),(322,540)])
    cv2.polylines(than2,[np.int32([(328,503),(350,505),(366,499),(381,488)])+P],False,(30,44,14,255),5,cv2.LINE_AA)
    BEN[ten]=(xa,than2,trai)
    luu(ten,chong(xa,than2,trai))
# ---- Neuer -0.30: tay trai NY1_2 ha xuong
b=doc('NY1_2'); S=b.shape
tay=[(-5,180),(100,150),(196,138),(212,205),(100,240),(30,280),(-5,280)]
luu('n-030',chong(quay(cat(b,tay),(198,142),-24,S),xoa(b,tay)))
# ---- Lampard -0.05: LY1_1, chan gan gap ra sau, chan xa tru
b=doc('LY1_1'); S=b.shape
cg=[(290,522),(356,530),(348,600),(352,660),(392,688),(388,712),(278,704),(280,660),(292,600)]   # cang+giay chan truoc
cx=[(0,566),(55,560),(155,522),(190,578),(75,612),(60,674),(0,678)]                              # cang+giay chan sau
dui=[(176,436),(250,488),(234,540),(218,578),(174,566),(168,520),(174,480)]                    # dui xa
than=xoa(xoa(xoa(b,cg),cx),dui)
duix=quay(cat(b,dui),(215,430),-30,S)
tru=bien(cat(b,cg),(325,528),(322,690),(255,552),(238,708),S); tru[...,:3]=(tru[...,:3]*.94).astype(np.uint8)
gap=bien(cat(b,cx),(170,552),(30,620),(330,505),(185,558),S)
BENG=(tru,duix,than,gap)
luu('l005',chong(tru,duix,than,gap))
# ---- Lampard -0.20: than LY1_2 + chan LP1_3 (chan xa vuon toi)
a=doc('LY1_2'); b=doc('LP1_3'); S=b.shape
m=mask(b,[(338,500),(420,500),(418,552),(338,552)]); da=(b[...,0].astype(int)>b[...,2].astype(int)+40)
b=b.copy(); xam=(np.ptp(b[...,:3].astype(int),axis=-1)<45)&(b[...,:3].mean(-1)>90); q=mask(b,[(265,540),(340,540),(330,695),(270,695)])&xam&(b[...,3]>0); b[q,:3]=238; b[m&~da&(b[...,3]>0),:3]=np.median(b[mask(b,[(270,600),(290,600),(290,660),(270,660)])][:,:3],0)
chan=cat(b,[(240,503),(425,503),(490,640),(520,720),(565,875),(665,875),(665,980),(30,980),(30,780),(230,700),(250,660)])
truoc=[(392,530),(425,520),(490,635),(510,705),(565,875),(665,875),(665,975),(500,975),(455,820),(432,740),(385,690),(368,655)]
chan=chong(quay(cat(chan,truoc),(380,540),-9,S),xoa(chan,truoc))
tren=cat(a,[(0,0),(385,0),(385,365),(290,372),(288,398),(240,398),(232,378),(140,378),(0,378)])
T=np.zeros_like(b); T[:tren.shape[0],:tren.shape[1]]=tren[:T.shape[0],:T.shape[1]]
luu('l020',chong(bien(chan,(262,508),(414,508),(148,372),(266,374),S),T))
# ---- Lampard +0.33: LY2_4, chan sut nhac nhe
b=doc('LY2_4'); S=b.shape
tr=[(236,392),(300,385),(325,430),(358,470),(366,530),(366,630),(438,650),(435,692),(322,694),(305,560),(300,500),(250,470),(228,430)]
o33=chong(xoa(b,tr),quay(cat(b,tr),(245,405),-9,S)); luu('l033',o33)
b=doc('NY1_1'); luu('n-055',soc(b,[(92,348),(90,395),(88,436)],1))
b=doc('NY1_3'); luu('n-013',soc(b,[(248,348),(252,400),(262,455)],1))
b=doc('LP1_3')
def bang(a,pts):
    q=np.int32(pts)+P; m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[q],255); m=(m>0)&(a[...,3]>60)
    toi=a[...,:3].astype(int).sum(-1)<170; a[m&~toi,:3]=(236,203,52)
    for i,j in ((0,1),(3,2)):
        l=np.zeros_like(m,np.uint8); cv2.line(l,tuple(int(v) for v in q[i]),tuple(int(v) for v in q[j]),255,4,cv2.LINE_AA); a[(l>0)&m,:3]=(28,52,128)
    c=q.mean(0).astype(int); cv2.putText(a,'C',(int(c[0])-7,int(c[1])+7),cv2.FONT_HERSHEY_SIMPLEX,.7,(28,40,90,255),2,cv2.LINE_AA)
    return a
luu('l013',bang(doc('LP1_3'),[(183,262),(222,241),(245,299),(204,318)]))
for n in ('LY2_4',):
    luu('l042',bang(doc(n),[(117,196),(146,232),(127,245),(100,208)]))
b=doc('LP1_2')
h=xoa(b,[(226,388),(305,378),(305,468),(212,468),(214,430)])
luu('l025',h)

# ---- N2: tay trai ha dan, than nghieng ; N1: co dau bang nhau
def dau(a,k,y0,cx):
    # phong/thu phan tren co ao (y<y0) quanh diem co (cx,y0)
    hop=[(cx-62,-60),(cx+90,-60),(cx+90,y0+16),(cx+22,y0+16),(cx+8,y0),(cx-62,y0)]; top=cat(a,hop); rest=xoa(a,[(cx-62,-60),(cx+90,-60),(cx+90,y0+13),(cx+24,y0+13),(cx+10,y0-3),(cx-62,y0-3)])
    M=np.float32([[k,0,(cx+P)*(1-k)],[0,k,(y0+P)*(1-k)]]); top=cv2.warpAffine(top,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR)
    return chong(rest,top)
TAY=[(-20,150),(108,150),(214,165),(246,168),(232,196),(226,224),(110,232),(-20,240)]
def neuer(ten,xa,than,trai,ha,khuyu,nghieng,k=.725):
    S=than.shape; goc=chong(than,trai)
    arm=cat(goc,TAY); body=xoa(goc,TAY)
    if khuyu:
        ng=cat(arm,[(-20,140),(122,150),(122,250),(-20,250)]); tr=xoa(arm,[(-20,140),(118,150),(118,250),(-20,250)])
        arm=chong(quay(ng,(122,205),-khuyu,S),tr)
    arm=quay(arm,(238,178),-ha,S) if ha else arm
    o=chong(arm,body)
    o=dau(o,k,152,378)
    al=(o[...,3]>128).astype(np.uint8); kv=np.zeros_like(al); kv[135+P:215+P,185+P:300+P]=1
    moi=(cv2.morphologyEx(al,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))>0)&(al==0)&(kv>0)
    o[moi,:3]=np.median(o[mask(o,[(285,190),(300,190),(300,210),(285,210)])][:,:3],0); o[moi,3]=255
    if nghieng:
        tren=o.copy(); tren[402+P:]=0; duoi=o.copy(); duoi[:392+P]=0
        o=chong(xa,duoi,quay(tren,(320,400),-nghieng,S))
    else: o=chong(xa,o)
    luu(ten,o)
rong=np.zeros_like(doc('NY2_1'))
b=soc(doc('NY2_1'),[(246,400),(248,450),(250,508)],1); b=soc(b,[(396,412),(392,450),(381,492)],-1)
neuer('n-010',rong,b,rong,0,0,0)
for ten,ha,kh,ng in [('n000',0,0,4),('n008',15,0,3),('n015',30,0,2),('n022',42,8,1),('n026',50,12,0),('n030',55,15,0)]:
    xa,than2,trai=BEN['n015' if ten=='n022' else ('n030' if ten=='n026' else ten)]
    if ten=='n026':
        x_=noi_chan((345,595),(335,732)); xa=xoa(x_,[(374,380),(520,380),(520,498),(386,492)])
    neuer(ten,xa,than2,trai,ha,kh,ng)

b=doc('NY1_2'); b=soc(b,[(259,362),(253,400),(249,442)],1); b=soc(b,[(380,362),(420,405),(462,455)],-1)
o=chong(quay(cat(b,tay),(198,142),-24,b.shape),xoa(b,tay))
luu('n-030',dau(o,1.074,78,360))
# ---- G: than tren tay ngang suon (LP1_2 khong tay xa) + chan G
tru,duix,than,gap=BENG
h=doc('LP1_2'); h=xoa(h,[(226,388),(305,378),(305,468),(212,468),(214,430)])
tren=cat(h,[(-20,-20),(440,-20),(440,455),(212,470),(208,505),(150,505),(140,466),(40,455),(-20,455)])
T=np.zeros_like(than); hh,ww=min(T.shape[0],tren.shape[0]),min(T.shape[1],tren.shape[1])
up=bien(tren,(55,458),(206,471),(186,362),(308,377),than.shape)
quan=xoa(than,[(-50,-50),(500,-50),(500,362),(300,372),(190,358),(-50,358)]); quan=xoa(quan,[(300,250),(500,250),(500,400),(300,400)])
goi=np.zeros_like(than); q=np.int32([(230,520),(274,528),(268,575),(234,570)])+P
cv2.fillPoly(goi,[q],(236,178,140,255),cv2.LINE_AA)
for i,j in ((1,2),(3,0)): cv2.line(goi,tuple(map(int,q[i])),tuple(map(int,q[j])),(25,25,35,255),4,cv2.LINE_AA)
luu('l005',chong(goi,tru,duix,quan,up,gap))
# ---- F: va phang cho ho giua quan
a=np.array(Image.open('f/l020.png'))
q=np.int32([(240,371),(298,373),(284,420),(270,492),(250,492),(248,420)]); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[q],255)
v=a[...,:3].astype(int); xanh=(v[...,2]>v[...,0]+50)&(a[...,3]>240); mau=np.median(a[xanh&(m>0)][:,:3],0)
yy=np.arange(a.shape[0])[:,None]; sua=(m>0)&((a[...,3]<250)|((v[...,0]>v[...,2]+30)&(yy>392))); sua=cv2.dilate(sua.astype(np.uint8),np.ones((3,3),np.uint8))>0; a[sua,:3]=mau; a[sua,3]=255
Image.fromarray(a).save('f/l020.png')
a=np.array(Image.open('f/l005.png'))
def da(pts,mau,vien=()):
    cv2.fillPoly(a,[np.int32(pts)],mau+(255,),cv2.LINE_AA)
    if vien: cv2.polylines(a,[np.int32(vien)],False,(22,26,36,255),4,cv2.LINE_AA)
skin=(248,184,146); blue=tuple(int(v) for v in np.median(a[420:440,90:110,:3].reshape(-1,3),0))
a[505:560,0:18]=0
da([(166,474),(188,484),(204,500),(204,514),(196,526),(183,524),(176,500)],skin,[(183,524),(194,526)])
da([(30,436),(52,444),(46,458),(34,452)],blue,[(31,438),(36,456)])
da([(30,357),(64,360),(66,368),(31,366)],blue)
Image.fromarray(a).save('f/l005.png')
a=np.array(Image.open('f/l020.png'))
blue=tuple(int(v) for v in np.median(a[420:450,285:300,:3].reshape(-1,3),0))
m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(244,370),(272,372),(274,396),(246,396)])],255); a[m>0]=blue+(255,)
cv2.line(a,(245,371),(270,375),(20,30,55,255),4,cv2.LINE_AA)
cv2.line(a,(268,396),(252,488),(24,44,90,255),3,cv2.LINE_AA)
Image.fromarray(a).save('f/l020.png')
a=np.array(Image.open('f/l025.png'))
cv2.polylines(a,[np.int32([(224,378),(212,408),(206,440),(206,468)])],False,(16,22,40,255),5,cv2.LINE_AA)
Image.fromarray(a).save('f/l025.png')

b=doc('NY1_2'); b=soc(b,[(259,362),(253,400),(249,442)],1); b=soc(b,[(380,362),(420,405),(462,455)],-1)
luu('n-021',dau(chong(quay(cat(b,tay),(198,142),-10,b.shape),xoa(b,tay)),1.074,78,360))
