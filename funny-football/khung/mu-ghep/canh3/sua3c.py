"""Tielemans từ người phụ 1; tách tay trọng tài; dọn vệt xanh kẽ ngón x_r3."""
import sys; sys.argv=['x']; from in3 import *
def ve_da(a,P,mau,w=0,k=True):
    z=np.zeros(a.shape[:2],np.uint8); P=np.int32(np.array(P)*16); (cv2.polylines(z,[P],k,255,w,cv2.LINE_AA,4) if w else cv2.fillPoly(z,[P],255,cv2.LINE_AA,4)); m=z[...,None]/255.; a[...,:3]=a[...,:3]*(1-m)+np.array(mau)*m; return z/255.
def cong(P,n=12,kin=False):
    P=np.array(P,float); Z=[]; 
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for t in np.linspace(0,1,n,endpoint=False): Z.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    return np.array(Z+[P[-1]])
# --- Tielemans
a=cv2.imread('p1.png',-1).astype(np.float32); T0=a.copy(); H,W=a.shape[:2]; F_=3; a=cv2.resize(a,None,fx=F_,fy=F_,interpolation=cv2.INTER_CUBIC).clip(0,255)
h=hsv(a[...,2::-1]); da=((h[...,0]<22)&(h[...,1]>45)&(h[...,1]<165)&(h[...,2]>120)).astype(np.uint8); Y,X=np.mgrid[0:H*F_,0:W*F_]/F_
do=(h[...,1]>165); da=da*(a[...,3]>120); k=cv2.GaussianBlur(da.astype(np.float32),(0,0),1.)[...,None]; a[...,:3]*=1-k+k*np.array((.68,.77,.84))
q=lambda L:[((x/4+120)*F_,(y/4)*F_) for x,y in L]
ngoai=cong(q([(268,196),(272,140),(320,92),(420,68),(520,74),(610,108),(668,172),(688,255),(680,330),(648,395)])); trong=q([(640,385),(608,374),(575,392),(556,407),(534,400),(538,320),(512,275),(527,196),(470,170),(400,163),(300,165)])
z=np.zeros(a.shape[:2],np.uint8); vung=np.r_[ngoai,[(p[0],p[1]) for p in q([(900,395),(900,-40),(100,-40),(100,196)])]]; cv2.fillPoly(z,[np.int32(vung*16)],255,cv2.LINE_AA,4); a[...,3]*=1-z/255.
toc=np.r_[ngoai,np.array(trong)]; s=ve_da(a,toc,(26,30,38)); a[...,3]=np.maximum(a[...,3],s*255)
for f,al_ in ((cong(q([(300,140),(380,105),(500,100),(590,135)])),.5),): 
    b=a.copy(); ve_da(b,f,(52,60,74),10*1,False); a=a*(1-al_)+b*al_
b=a.copy(); ve_da(b,cong(q([(538,300),(600,290),(672,290),(670,335),(646,388),(608,374),(575,392),(556,407),(534,400),(538,300)])),(44,58,82)); a=a*.5+b*.5       # hai bên cạo sát
s=ve_da(a,ngoai,(12,10,12),9,False); a[...,3]=np.maximum(a[...,3],s*255); ve_da(a,cong(np.array(trong)[3:][::1]),(14,14,16),4,False)
ve_da(a,q([(262,170),(300,163),(300,172),(266,196)]),(26,30,38))
for P in (q([(222,275),(270,266),(272,284),(222,292)]),q([(330,270),(420,272),(458,312),(415,298),(340,290)])): ve_da(a,cong(P+P[:1]),(22,24,30))
b=a.copy(); ve_da(b,cong(q([(244,478),(262,470),(300,474),(345,498),(352,522),(338,518),(300,494),(250,490),(244,478)])),(30,34,44)); ve_da(b,cong(q([(246,560),(300,560),(345,535),(356,560),(330,610),(296,630),(246,622),(236,590),(246,560)])),(34,40,52)); a=a*.3+b*.7
a=cv2.GaussianBlur(a,(0,0),.9); p=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA); m=np.ones((H,W,1),np.float32); p=np.where((np.mgrid[0:H,0:W][0]<150)[...,None],p,cv2.resize(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA),(W,H)))
giua=(np.mgrid[0:H,0:W][0]>=150)[...,None]&((np.abs(p-T0).max(2)<26)[...,None]); p=np.where(giua,T0,p); p[...,3][(np.mgrid[0:H,0:W][1]<186)&(np.mgrid[0:H,0:W][0]<49)&(cv2.cvtColor(p[...,:3].clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)<256)&(p[...,3]<200)]*=.0; cv2.imwrite('p1b.png',p.clip(0,255).astype(np.uint8))
# --- trọng tài
a=cv2.imread('nguoi-phu_6.png',-1)
if a is None: a=cv2.imread('/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nhan-vat/roi/nguoi-phu_6.png',-1)
a=a.astype(np.float32); H,W=a.shape[:2]; h=hsv(a[...,2::-1]); V=np.zeros((H,W),np.uint8); cv2.fillPoly(V,[np.int32([(207,248),(240,260),(300,276),(370,286),(415,286),(478,296),(478,350),(420,360),(380,358),(345,343),(300,335),(240,328),(200,326),(164,322),(180,285)])],1)
da=((h[...,0]<24)&(h[...,2]>90)&(h[...,1]>30)&(V>0)&(a[...,3]>60)).astype(np.uint8); n_,l_,st,_=cv2.connectedComponentsWithStats(da); i=1+np.argmax(st[1:,4]); da=(l_==i).astype(np.uint8); da=cv2.morphologyEx(da,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m=cv2.dilate(da,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))*(a[...,3]>10); mm=cv2.GaussianBlur(m.astype(np.float32),(0,0),.6)
tay=a.copy(); tay[...,3]*=mm; than=a.copy(); lo=cv2.dilate(m,np.ones((3,3),np.uint8)); 
xanh=np.median(a[(h[...,0]>90)&(h[...,0]<110)&(h[...,2]>200)&(h[...,1]>80)][:,:3],0); vai=np.zeros((H,W),np.uint8); cv2.fillPoly(vai,[np.int32([(150,240),(312,240),(326,330),(322,342),(150,342)])],1)
than[lo>0]=0; f=(lo>0)&(vai>0); than[f]=np.r_[xanh,255]; cv2.imwrite('w0.png',than.astype('u1')); than=than.copy()
ve_da(than,[(311,244),(319,285),(327,334)],(14,12,12),4,False); than[...,3]=np.maximum(than[...,3],0); hs=hsv(than[...,2::-1]); sk=((hs[...,0]<24)&(hs[...,1]>30)&(hs[...,2]>90)&(vai>0)&(np.mgrid[0:H,0:W][1]<260)).astype(np.uint8); than[cv2.dilate(sk,np.ones((3,3),np.uint8))>0]=np.r_[xanh,255]; ve_da(than,cong([(214,255),(193,274),(180,296),(170,320)]),(14,12,12),3,False)
cv2.imwrite('tt_than.png',than.clip(0,255).astype('u1')); cv2.imwrite('tt_tay.png',tay.clip(0,255).astype('u1'))
a=cv2.imread('x_r3.png',-1); b,g,r=[a[...,i].astype(int) for i in range(3)]; m=((b>r-6)&(g>r-10)&(g>120)); m[560:]=0; m[:,340:880]=0; m=cv2.dilate(m.astype('u1'),np.ones((3,3))); f=np.clip(cv2.GaussianBlur(m.astype('f4'),(0,0),.6)*1.3,0,1); a[...,3]=(a[...,3]*(1-f)).astype('u1'); cv2.imwrite('x_r3.png',a); print(m.sum())
n=lambda f,c,s:cv2.resize((lambda a:(a[...,:3]*(a[...,3:]/255.)+np.array((120,180,120))*(1-a[...,3:]/255.)).astype('u1'))(cv2.imread(f,-1)[c]),None,fx=s,fy=s,interpolation=2)
A=[n('p1b.png',np.s_[0:260,60:480],2.6),n('tt_than.png',np.s_[150:410,60:477],2.6),n('tt_tay.png',np.s_[150:410,60:477],2.6)]; cv2.imwrite('w1.png',np.hstack(A))
