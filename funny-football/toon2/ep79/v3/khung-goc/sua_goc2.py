# sua_goc2.py: sửa tờ s9 (bốn góc theo trận thật) -> goc/K6-*.png
from sua_goc import *
def K(a,x0,y0,x1,y1,r=3): return cv2.inpaint(np.clip(a,0,255).astype(np.uint8),cv2.rectangle(np.zeros(a.shape[:2],np.uint8),(x0,y0),(x1,y1),1,-1),r,cv2.INPAINT_TELEA).astype(np.float32)
def Kx(a,x0,y0,x1,y1):
    c=np.clip(a[y0:y1,x0:x1],0,255).astype(np.uint8); m=((c[...,2].astype(int)-c[...,0]>-55)&(c.max(2)>48)).astype(np.uint8); m=cv2.dilate(m,np.ones((5,5))); a[y0:y1,x0:x1]=cv2.inpaint(c,m,3,cv2.INPAINT_TELEA); return a
def Km(a,o,fm,g=5):
    x0,y0,x1,y1=o; c=np.clip(a[y0:y1,x0:x1],0,255).astype(np.uint8); m=cv2.dilate(fm(c.astype(np.float32)).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(g,g))); a[y0:y1,x0:x1]=cv2.inpaint(c,m,3,cv2.INPAINT_TELEA); return a
xanh=lambda c:(c[...,2]-c[...,0]>4)|((c[...,1]-c[...,0]>6)&(c[...,0]<140))
trang=lambda c:c.min(2)>105
def Kp(a,*P):
    m=np.zeros(a.shape[:2],np.uint8); [cv2.fillPoly(m,[np.int32(p)],1) for p in P]; return cv2.inpaint(np.clip(a,0,255).astype(np.uint8),m,3,cv2.INPAINT_TELEA).astype(np.float32)
def net(a,L,w,col):
    m=np.zeros((a.shape[0]*4,a.shape[1]*4),np.uint8)
    for p in L: 
        p=np.array(p,float); d=p[1]-p[0]; n=np.array([-d[1],d[0]])/np.hypot(*d)*w/2; cv2.fillPoly(m,[np.int32(np.array([p[0]+n,p[1]+n,p[1]-n,p[0]-n])*4)],255)
    m=cv2.resize(m,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)[...,None]/255.; return a*(1-m)+np.array(col,float)*m
XD=(28,82,116)
X_=(30,84,170); V_=(250,206,58)
def nassr(a,x,y,s,g=0):
    """huy hiệu Al-Nassr giản lược, MỘT mẫu cho mọi khung: vương miện, vòng xanh, lõi vàng, hình bản đồ xanh"""
    c,q=np.cos(np.radians(g)),np.sin(np.radians(g)); R=np.array([[c,q],[-q,c]]); T_=lambda P:np.array(P,float)*s@R+[x,y]; O=lambda r:[(r*np.cos(t),r*np.sin(t)) for t in np.linspace(0,2*np.pi,40)]
    a=poly(a,[T_(O(1.))],X_); a=poly(a,[T_(O(.84))],V_); a=poly(a,[T_(O(.72))],X_); a=poly(a,[T_(O(.62))],V_)
    a=poly(a,[T_([(-.4,-.3),(-.05,-.42),(.35,-.2),(.42,.12),(.12,.42),(-.02,.2),(-.3,.1)])],X_)
    return poly(a,[T_([(-.42,-1.08),(-.56,-1.62),(-.24,-1.36),(0,-1.75),(.24,-1.36),(.56,-1.62),(.42,-1.08)])],X_)
def swo(a,x,y,s,g,col): 
    c,q=np.cos(np.radians(g)),np.sin(np.radians(g)); R=np.array([[c,q],[-q,c]]); P=[(1,-.46),(.2,.02),(-.25,.27),(-.55,.38),(-.78,.36),(-.93,.2),(-.92,-.03),(-.8,-.26),(-.62,-.46),(-.7,-.26),(-.72,-.08),(-.64,.04),(-.48,.07),(-.25,.02)]; return poly(a,[np.array(P)*s@R+[x,y]],col)
def toc(a,o,g=0):
    x0,y0,x1,y1=o; h=a[y0:y1,x0:x1]; L=h.mean(2); m=((L<95)&(h[...,1]<=h[...,0]+4)).astype(np.float32); m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3))),(0,0),.7)[...,None]; H,W=L.shape
    q=np.random.RandomState(2).rand(H*2,W*2).astype(np.float32); q=cv2.warpAffine(cv2.GaussianBlur(q,(0,0),sigmaX=5,sigmaY=.6),cv2.getRotationMatrix2D((W,H),g,1),(W*2,H*2))[H//2:H//2+H,W//2:W//2+W]; q=np.clip((q-.5)*8+.25,0,1)[...,None]
    a[y0:y1,x0:x1]=h*(1-m)+(np.array([20,16,15])*(1-q)+np.array([44,36,32])*q)*m; return a
def xanhla(b): return (b[...,1]>b[...,0]+12)&(b[...,1]>b[...,2]+30)
def ra2(a,n,y,x=None):
    H,W=a.shape[:2]; x0,w=(4,W-8) if x is None else x; h=int(round(w*16/9)); c=np.clip(a[y:y+h,x0:x0+w],0,255).astype(np.uint8); print(n,c.shape,y,x0); c=cv2.resize(c,(1080,1920),interpolation=cv2.INTER_LANCZOS4); c=np.clip(c+.35*(c.astype(np.float32)-cv2.GaussianBlur(c,(0,0),2)),0,255).astype(np.uint8); cv2.imwrite(f'goc/{n}.png',c[...,::-1])
W=T
def k3():
    a=D('s9-1'); a=Km(a,(100,700,188,735),trang); a=Km(a,(106,732,172,750),lambda c:c.min(2)>62); a=chu(a,'SAVVY',142,722,17,W,5,.96,toi=True); a=chu(a,'GAMES GROUP',140,740,5,W,5,1.2)
    a=Kp(a,[(173,680),(192,681),(191,700),(179,713),(172,700)]); a=hilal(a,182,694,14); a=mat(a,164,610.5,4.6,2.3,.42,-.22); a=mat(a,183.5,610.5,4.,2.2,.42,-.22)
    a=xam(a,(196,716,250,762)); a=xam(a,(0,700,34,790),5)
    # Mané: đầu lấy từ tờ s7 cho đúng người (không râu quai nón)
    s=D('s7-1')[336:436,430:536]; k=~xanhla(s); k=cv2.morphologyEx(k.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))); k[92:]=0; k[(s[...,0]>s[...,2]+90)&(s[...,1]>120)]=0; n,l,st,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(st[1:,4])).astype(np.float32)
    q=.9; M=np.float32([[q,0,557-q*44],[0,q,310-q*8]]); z=(a.shape[1],a.shape[0]); s_=cv2.warpAffine(s,M,z,flags=cv2.INTER_AREA); k_=cv2.GaussianBlur(cv2.warpAffine(k,M,z),(0,0),.5)[...,None]
    dau=np.zeros(a.shape[:2],np.uint8); b=~xanhla(a); dau[286:384,518:594]=b[286:384,518:594]; dau[384:]=0; dau=cv2.dilate(dau,np.ones((5,5))); dau[388:]=0; vg=((a[...,0]>a[...,2]+90)&(a[...,1]>120)).astype(np.uint8); vg[:372]=0; dau[cv2.dilate(vg,np.ones((5,5)))>0]=0; nen=np.roll(a,95,axis=1); dau=cv2.GaussianBlur(dau.astype(np.float32),(0,0),.8)[...,None]; a=a*(1-dau)+nen*dau;  a=poly(a,[[(541,391),(545.5,374),(547,360),(571,360),(572.5,374),(577,391),(560,397)]],(66,43,32)); a=a*(1-k_)+s_*k_
    a=mat(a,460*q+557-q*44-430*q,(383.6-336)*q+310-q*8,4.3,2.1,-.36,-.16,(50,30,20),.85); a=mat(a,485.2*q+557-q*44-430*q,(384.2-336)*q+310-q*8,4.3,2.1,-.36,-.16,(50,30,20),.85)
    a=K(a,575,409,598,440); a=nassr(a,586,430,9.5); a=K(a,501,748,531,781); a=nassr(a,514,768,11,28)
    a=mat(a,528.6,653,5.6,3.,-.3,-.16,(58,34,20),.86); a=xoa(xoa(a,150,372,206,456),150,372,206,456,'toi',14)
    a=chu(a,'بنك الرياض',488,1296,14,W,-4,.95,font=DV); a=poly(a,[[(412,1294),(422,1292),(418,1310),(408,1312)]],(120,225,215));
    a=K(a,485,1423,498,1437); a=Kp(a,[(316,887),(328,884),(348,912),(338,916)],[(329,886),(350,884),(350,871),(360,872),(365,893),(334,901)]); a=chu(a,'7',345,889,25,X_,16,1.)
    b=a[728:758,382:434]; g=(b[...,1]>b[...,0]+5)&(b[...,1]>b[...,2]+8); g=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3))); g=cv2.GaussianBlur(g.astype(np.float32),(0,0),.5)[...,None]; a[728:758,382:434]=b*(1-g)+a[958:988,382:434]*g
    a=Kp(a,[(452,711),(462,707),(469,716),(480,724),(475,729),(462,724),(452,723)],[(411.5,852),(424,851),(427.5,866),(415,877),(411.8,872)]); a=swo(a,463,716,12.5,38,XD); a=Kp(a,[(426,745),(440,730),(452,740),(452,746),(440,757),(427,752)]); a=net(a,[((429.5,746.5),(442,733.5)),((435,740),(449,741.5)),((437,738.5),(437.5,753.5))],2.1,(26,70,102))
    a=Km(a,(124,940,148,958),trang); a=poly(a,[[(143.5,944.5),(148.3,944.5),(148.1,953),(143,953)]],np.median(a[934:942,140:147].reshape(-1,3),0))
    cg=[(542.5,382),(546,385.5),(550.5,388),(556,389),(561.5,388),(566,385.5),(568.5,382.5)]; a=poly(a,[cg+[(566,380),(545,380)]],np.median(a[380:384,550:560].reshape(-1,3),0)); a=poly(a,[[(534.5,385),(541,376),(543,383),(546.5,388),(538,391)],[(568,386),(573,377),(576.5,379),(577.5,386),(576,392),(566,394)]],(66,43,32)); a=net(a,list(zip(cg[:-1],cg[1:]))+[((577.5,380),(578.2,386)),((578.2,386),(575,392)),((575,392),(567,395.5))],1.5,(24,15,12))
    a=Kp(a,[(455,722),(461,722),(461,728),(455,728)]); da_=(228,152,120)
    a=poly(a,[[(548.6,1029),(552,1029),(551.8,1036),(550,1037),(548.2,1036)],[(550.5,1023.5),(553,1023.5),(552.6,1029),(550.3,1029)],[(558,1032),(562,1032),(561.3,1040),(559,1041),(557.6,1039)],[(564,1035),(568,1034),(567,1042),(565,1044),(563.4,1042)]],da_)
    # nhấc Koulibaly lên 30 điểm để không mất đầu Mané lẫn tên áo
    k=(~xanhla(a)).astype(np.uint8); k[:1092]=0; k[:,:262]=0; k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((7,7))); n,l,st,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(st[1:,4])).astype(np.uint8); ct=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]; k=cv2.drawContours(k,ct,-1,1,-1).astype(np.float32); k=cv2.GaussianBlur(k,(0,0),.5)
    kk=cv2.GaussianBlur(cv2.dilate(k,np.ones((9,9))),(0,0),1.)[...,None]; o=a; a=a*(1-kk)+np.roll(a,300,1)*kk; a=a*(1-np.roll(k,-30,0)[...,None])+np.roll(o,-30,0)*np.roll(k,-30,0)[...,None]; ra2(a,'K6-3',308)
def nguc(a):
    """ngực Koulibaly: phủ mảng xanh phẳng bằng sắc vải thật (sọc, bóng, đường tay áo) rồi vẽ lại Puma"""
    m=(np.abs(a-np.array([26,92,190])).max(2)<9).astype(np.uint8); m[:,:640]=0; m[:655]=0; m[722:]=0
    m[664:676,664:681]|=(a[664:676,664:681].min(2)>60).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))).astype(np.float32),(0,0),.8)
    den=(a.max(2)<60)|((a.min(2)>150)&(np.arange(a.shape[0])[:,None]>690)); m=(m*(1-den))[...,None]
    Y,X=np.mgrid[:a.shape[0],:a.shape[1]].astype(np.float32); u=X-(Y-660)*.06; g=lambda v:1/(1+np.exp(-v/.8))
    t=np.full(a.shape,(33.,102,180),np.float32); soc=g(u-682)*g(699-u); t*=(1-.10*soc)[...,None]
    bong=g((u-(690-(Y-690)*.55)))*g((Y-703)/1.5); t*=(1-.16*bong)[...,None]; t*=(1-.18*g((662+(Y-670)*.2)-X))[...,None]
    a=a*(1-m)+t*m; a=net(a,[((674,672),(676.5,690)),((676.5,690),(680,705)),((680,705),(681,717))],1.5,(14,40,84)); a=net(a,[((668,700),(674,694)),((664,706),(671,703))],1.,(20,62,120))
    q=a[716:726,655:682]; w=(q[...,1]>q[...,2]+5)&(q[...,1]>q[...,0]+25)&(q[...,2]>60)&(np.arange(655,682)<674)[None]; q[w]=(12,16,22)
    a=net(a,[((661,717),(667,720)),((667,720),(674,719.5)),((674,719.5),(681,716.5))],1.8,(12,16,22))
    return poly(a,[[(666,664.5),(668.5,664.8),(671.5,667.2),(674.5,668),(677.5,665.6),(678,666.4),(675.6,669.4),(676.4,672.6),(675.2,672.8),(673.4,670.4),(670,669)]],(238,243,248))
def lapngang(a,P):
    """thay một mảng nhỏ bằng màu nội suy ngang giữa hai mép"""
    m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(P)],1); b=a.copy(); s=cv2.GaussianBlur(a,(0,0),1.)
    for y in np.where(m.any(1))[0]:
        x=np.where(m[y])[0]; l,r=x[0]-2,x[-1]+3; k=((x-l)/(r-l))[:,None]; b[y,x]=s[y,l]*(1-k)+s[y,r]*k
    b[m>0]=cv2.GaussianBlur(b,(0,0),1.5)[m>0]; k=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None]; return a*(1-k)+b*k
def k5():
    a=D('s9-2')[:,:646]; H,W0=a.shape[:2]; N=78
    # tách Koulibaly, đưa sang phải 78 điểm cho giày Ronaldo không chạm vào
    B,G,R_=a[...,2],a[...,1],a[...,0]; bx=np.zeros((H,W0),bool); bx[556:1000,536:]=1
    giay=((G>B+35)&(G>R_+25)&(G>95))|((R_>B+70)&(G>120)); giay[:640]=0; giay[728:]=0; giay=cv2.morphologyEx(giay.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2))); giay=np.zeros_like(giay); tat=np.zeros((H,W0),np.uint8); cv2.fillPoly(tat,[np.int32([(536,682),(566,684),(580,690),(606,673),(620,664),(628,667),(627,677),(612,694),(596,712),(580,719),(562,712),(536,708)])],1); giay=cv2.morphologyEx(((giay>0)|(tat>0)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))); giay[(B>R_+40)&(B>70)]=0; giay[704:][((R_>B+12)&(R_<150)&(G<R_-15)&(a.max(2)>40))[704:]]=0; giay[:,:566][(R_[:,:566]<0)]=0
    k=((B>R_+45)&(B>90))|((R_>B+12)&(R_>=G)&(R_<190)&(R_-B>14))|(a.max(2)<46); k=(k&bx&(giay==0)).astype(np.uint8); xl=xanhla(a); k[(xl)&(a.max(2)>60)]=0; k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5))); vai=[(573,650),(576,690),(585,718),(612,722),(630,716),(630,650)]; cv2.fillPoly(k,[np.int32(vai)],1)
    mint=((G>130)&(B>105)&(R_<165)&(G>R_+30)&bx); mint[:895]=0; mint[:,:572]=0; k|=mint.astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5))); k[:,-3:]|=k[:,-6:-3]; n,l,st,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(st[1:,4])).astype(np.uint8); ct=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]; k=cv2.drawContours(k,ct,-1,1,-1)
    ng=a.copy(); kin=(cv2.dilate(giay,np.ones((5,5)))>0)&(k>0); ng=cv2.inpaint(ng.astype(np.uint8),kin.astype(np.uint8),3,cv2.INPAINT_TELEA).astype(np.float32); kc=cv2.dilate(kin.astype(np.uint8),np.ones((5,5))); vp=np.zeros((H,W0),np.uint8); cv2.fillPoly(vp,[np.int32(vai)],1); kc=cv2.GaussianBlur((kc*vp).astype(np.float32),(0,0),1.)[...,None]; ng=ng*(1-kc)+np.array([26,92,190])*kc; ng=net(ng,[(vai[0],vai[1]),(vai[1],vai[2])],3.4,(10,12,16)); ng=net(ng,[((583,716),(594,720)),((596,718),(607,739))],2.6,(10,12,16)); ng=Km(ng,(592,688,646,732),lambda c:(c.min(2)>42)&(c[...,2]>c[...,0]+10),7); ng=chu(ng,'SAVVY',632,703,14,T,3,.8,toi=True); ng=K(ng,626,656,646,684) if 0 else ng
    # nền chỗ trống và phần nới bên phải
    b=np.concatenate([a,a[:,::-1][:,:N]],1); xx=np.arange(W0+N); v=np.zeros((H,W0+N),np.uint8); v[:,:W0]=cv2.dilate(k,np.ones((9,9))); v[556:,W0-4:]=1; v[:,:W0][giay>0]=0
    G2=b.copy(); L_=lambda y0,y1,dx,dy:G2.__setitem__(slice(y0,y1),b[y0+dy:y1+dy][:,434+((xx-434)%dx)] if dx else 0)
    def lap(y0,y1,x0,x1,dy=0):
        w=x1-x0; q=(xx-x0)%(2*w); q=np.where(q<w,q,2*w-1-q); G2[y0:y1]=b[y0+dy:y1+dy][:,x0+q]
    lap(556,618,452,560); lap(618,655,452,560,-58); lap(655,690,549,559); lap(676,690,478,534,62); lap(690,728,478,534,48); lap(728,880,478,534); lap(880,H,440,542); lap(942,972,506,536); lap(972,1004,440,542,42); G2=net(G2,[((560,683.5),(W0+N,683.5))],5,(20,26,18)); G2=net(G2,[((560,683.5),(W0+N,683.5))],3,(222,230,224))
    v=cv2.GaussianBlur(v.astype(np.float32),(0,0),.8)[...,None]; g_=np.pad(giay,((0,0),(0,N))).astype(np.float32); g_=cv2.GaussianBlur(g_,(0,0),.5)[...,None]; b2=b*(1-v)+G2*v; b2=b2*(1-g_)+b*g_
    e=np.zeros((H,W0+N),np.float32); e[944:972,604:656]=1; e=cv2.GaussianBlur(e,(0,0),1.5)[...,None]; b2=b2*(1-e)+G2*e
    kk=np.zeros((H,W0+N),np.float32); kk[:,N:]=k; kk=cv2.GaussianBlur(kk,(0,0),.7)[...,None]; ngg=np.zeros_like(b2); ngg[:,N:]=ng; a=b2*(1-kk)+ngg*kk; W_=T
    a=chu(a,'بنك الرياض',88,617,8,W_,4,.95,font=DV); a=seven(a,84,697,54,5); a=xam(a,(0,632,50,742)); a=xam(a,(143,664,196,712),5)
    a=poly(a,[[(119,576),(124,584),(133,589),(140,585),(145,586),(144,592),(141,599),(134,599),(125,592),(119,584)]],(26,20,18),.9)
    # tay 96 rút vào, rời găng thủ môn
    o=a.copy()
    for y in range(656,714):
        for x in range(166,198):
            t=np.clip((x-168)/20,0,1); sx=x+11*t*t*(3-2*t); a[y,x]=o[y,int(sx)] if sx<196.5 else (o[y-29,x] if y<668 else o[y,x+33])
    a[698:716,183:198]=o[698:716,178:179] if 0 else a[698:716,183:198]; a[697:705,184:198]=o[697:705,214:228]; a[705:716,182:198]=o[705:716,178:179]; a=net(a,[((186,679),(186.6,690)),((186.6,690),(185,699))],2,(14,12,10))
    da=lambda a:(a[...,0]>a[...,2]+45)&(a.mean(2)>95)
    g=da(a); a0=a.copy(); a=Km(a,(266,622,330,646),lambda c:c.min(2)>85,7); a=Kp(a,[(307,601),(327,601),(328,624),(317,630),(306,624)]); a=chu(a,'SAVVY',300,637,12,W_,2,1.); a=chu(a,'GAMES GROUP',300,649,4,W_,2,1.2); a=hilal(a,317,615,9.5); g=cv2.GaussianBlur(cv2.dilate(g.astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),.5)[...,None]; g[:619]=0; a=a*(1-g)+a0*g
    a=poly(a,[[(291,604),(301,604),(301,608),(291,608)]],(206,44,58)); a=mat(a,289.3,565,3.8,2.,.4,-.3,(40,26,18),.9); a=mat(a,302.5,565,3.8,2.,.4,-.3,(40,26,18),.9)
    # gáy Ronaldo: làm mượt vệt tết trên đỉnh, giữ phần cạo mờ và tai
    h=a[738:802,192:246]; sm=cv2.GaussianBlur(cv2.medianBlur(np.clip(h,0,255).astype(np.uint8),9),(0,0),1.2).astype(np.float32); m=np.zeros(h.shape[:2],np.float32); cv2.fillPoly(m,[np.int32([(10,14),(22,8),(36,14),(40,34),(36,52),(24,54),(10,38),(7,24)])],1); m=cv2.GaussianBlur(m,(0,0),2.5)[...,None]; a[738:802,192:246]=h*(1-m)+sm*m
    a=Kp(a,[(269,786),(284,785),(284,808),(271,808)]); a=chu(a,'RONALDO',289,797,11,X_,-101,.92); a=poly(a,[[(360.5,646),(371,646),(371,681),(360.5,681)]],np.median(a[650:680,373:383].reshape(-1,3),0))
    a=poly(a,[[(262,940),(284,943),(283,953),(260,950)]],(236,236,230)); a=net(a,[((262,940),(284,943)),((260,950),(283,953))],1.6,(14,12,10))
    a=mat(a,583.6+N,594.6,3.8,2.1,-.36,-.3,(40,24,16),.9); a=mat(a,598.6+N,594.3,4.2,2.2,-.36,-.3,(40,24,16),.9); a=poly(a,[[(164.5,983),(171,990.5),(176,988.5),(179.5,991),(179.5,996.5),(173,999),(167,995.5)]],np.median(a[968:982,160:170].reshape(-1,3),0)); a=chu(a,'MANÉ',119,1036,8.5,X_,1,1.1)
    q=a.copy()
    for x in(227,492,655): q=chu(q,'موجز',x,602,33,(196,62,130),0,1.,font=DV)
    k=((a.min(2)>205)&(np.arange(H)[:,None]>556)&(np.arange(H)[:,None]<656)).astype(np.float32); k[:,:178]=0; k[:,270:400]=0; k[:,N+575:]=0; k=cv2.GaussianBlur(k,(0,0),.5)[...,None]; a=a*(1-k)+q*k; a=nguc(a); np.save('k5.npy',a); ra2(a,'K6-5',212)
def k2():
    a=D('s9-3'); a=Km(a,(446,644,482,672),xanh); a=swo(a,463,660,13,32,XD); a=Kp(a,[(422,686),(438,667),(450,672),(449,681),(442,690),(436.5,699.5),(427,697)]); a=net(a,[((427,690.5),(440,671.5)),((433,682),(448,676.5)),((435.5,681),(435,696.5))],2.4,(26,66,100)); a=K(a,502,681,535,716); a=nassr(a,517,702,12,24)
    a=Kp(a,[(287,822),(303,823),(309,857),(302,858)],[(300,828),(322,832),(320,818),(330,817),(337,842),(302,840)]); a=chu(a,'7',310,834,30,X_,14,1.); 
    a=lapngang(a,[(398,794),(413,793),(419,829),(402,831)])
    b=a[600:628,466:498]; w=(b[...,1]>95)&(b[...,2]>85)&(b[...,1]>b[...,0]-5); w=cv2.GaussianBlur(cv2.dilate(w.astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),.5)[...,None]; a[600:628,466:498]=b*(1-w)+np.array([31,43,86])*w
    # bỏ khung thành xa và Koulibaly đứng sai chỗ; Mané chạy tới ở phía xa
    e=np.zeros(a.shape[:2],np.float32); e[1070:1142,270:390]=1; e=cv2.GaussianBlur(e,(0,0),1.5)[...,None]; a=a*(1-e)+np.roll(a,-135,1)*e
    F=np.zeros(a.shape[:2],np.float32); F[958:1236,112:238]=1; F=cv2.GaussianBlur(F,(0,0),6)[...,None]; t=np.clip((np.arange(a.shape[0])-1040)/40,0,1)[:,None,None]; nn=np.roll(a,(2,-170),(0,1))*(1-t)+np.roll(a,(0,-170),(0,1))*t; a=a*(1-F)+nn*F
    p=D('s9-4')[598:754,112:202]; p=Kp(p,[(48,56),(60,56),(60,70),(48,70)]); m=(~xanhla(p)).astype(np.uint8); m[131:,:42]=0; m[:64,65:]=0; m[95:,71:]=0; m[p[...,2]>p[...,0]+30]=0; n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3)))); m=(l==1+np.argmax(st[1:,4])).astype(np.float32)
    p=p[:,::-1]; m=m[:,::-1]; S=1.95; M=np.float32([[S*.93,0,96],[0,S*.93,962]]); z=(a.shape[1],a.shape[0]); P=cv2.warpAffine(p.copy(),M,z,flags=cv2.INTER_CUBIC); P=np.clip(P+.6*(P-cv2.GaussianBlur(P,(0,0),2)),0,255); m=np.clip((cv2.warpAffine(m.copy(),M,z,flags=cv2.INTER_LINEAR)-.5)*3+.5,0,1)[...,None]; e=np.zeros(a.shape[:2],np.float32); cv2.ellipse(e,(170,1234),(66,7),0,0,360,1,-1); e=cv2.GaussianBlur(e,(0,0),3)[...,None]; a=a*(1-.35*e); a=a*(1-m)+P*m
    a=net(a,[((229,1200),(247,1199.5))],1.6,(12,10,8)); a=chu(a,'KAFD',162,1076,9.5,XD,5,1.,toi=True); ra2(a,'K6-2',262)
def k1():
    a=D('s9-4'); F=lambda b:~xanhla(b)
    # số 7: dời về sát vạch 5 m 50, giày xanh lá, băng đội trưởng, tên và số
    o=(250,706,334,890); c=a[o[1]:o[3],o[0]:o[2]].copy(); m=F(c)&~((c.min(2)>120)&(c.max(2)-c.min(2)<40)&(np.arange(c.shape[0])[:,None]<150)); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype(np.float32)
    a=K(a,328,859,343,876)
    c=poly(c,[[(12.5,57),(22,60.5),(20,67),(10.5,63)]],(38,84,178)); c=chu(c,'7',35,72,17,X_,3,.9); c=chu(c,'RONALDO',36,57,4.4,X_,3,.78,toi=True); b=c[150:]; w=(b.min(2)>95)&(b.max(2)-b.min(2)<60); w=cv2.dilate(w.astype(np.uint8),np.ones((2,2)))[...,None]; c[150:]=b*(1-w)+np.array([92,190,78])*(b.mean(2,keepdims=True)/215)*w
    sh=np.zeros(a.shape[:2],np.uint8); sh[o[1]:o[3],o[0]:o[2]]=cv2.dilate(m,np.ones((7,7))); sh[850:883,250:330]=1; sh=cv2.GaussianBlur(sh.astype(np.float32),(0,0),1.2)[...,None]; nn=np.roll(a,(50,-145),(0,1)); nn[:800]=np.roll(a,(-44,-145),(0,1))[:800]; a=a*(1-sh)+nn*sh
    S=.94; M=np.float32([[S,0,352],[0,S,533]]); z=(a.shape[1],a.shape[0]); mm=cv2.GaussianBlur(cv2.warpAffine(m,M,z,flags=cv2.INTER_LINEAR),(0,0),.4)[...,None]; cc=cv2.warpAffine(c,M,z,flags=cv2.INTER_CUBIC); e=np.zeros(a.shape[:2],np.float32); cv2.ellipse(e,(386,697),(40,7),2,0,360,1,-1); e=cv2.GaussianBlur(e,(0,0),2)[...,None]; a=a*(1-.38*e); a=a*(1-mm)+cc*mm
    # chữ áo từng người
    for o_,x,y,t,h,col,g in(((52,630,72,646),62,639,'SAVVY',5.2,W,0),((114,768,137,782),126,775,'SAVVY',5.4,W,2),((208,714,230,730),219,722,'SAVVY',5.4,W,0),((158,654,177,668),167,661,'KAFD',4.8,X_,-6),((20,764,36,778),28,771,'KAFD',4.8,X_,2)):
        a=K(a,*o_); a=chu(a,t,x,y,h,col,g,.95,toi=True)
    a=K(a,115,785,126,800); a=poly(a,[[(126,739),(129,743),(134,741.5),(137,743),(135,748),(129,748),(125.5,744)]],(26,20,18),.85); a=K(a,58,906,72,940); a=chu(a,'8',66,926,20,W,2,.85,toi=True); a=chu(a,'NEVES',66,941,4.4,W,2,1.1,toi=True)
    a=chu(a,'3',381,888,23,W,4,.9,toi=True); a=chu(a,'KOULIBALY',379,905,4.8,W,4,.72,toi=True); a=chu(a,'5',463,918,23,W,0,.9,toi=True); a=chu(a,'AL-BULAIHI',463,935,4.8,W,0,.72,toi=True); a=chu(a,'10',251,1016,22,X_,0,.85,toi=True); a=chu(a,'MANÉ',251,999,5,X_,0,1.05,toi=True)
    for o_,mau in(((328,1004-40,346,1040),(150,226,196)),((362,1000-20,384,1024),(150,226,196)),((424,1022,446,1044),(214,212,204)),((460,1022,480,1046),(214,212,204))): 
        b=a[o_[1]:o_[3],o_[0]:o_[2]]; w=((b[...,0]>b[...,1]+50)&(b[...,0]>120))|((b[...,1]>150)&(b[...,0]<120)); w=cv2.GaussianBlur(cv2.dilate(w.astype(np.uint8),np.ones((2,2))).astype(np.float32),(0,0),.5)[...,None]; a[o_[1]:o_[3],o_[0]:o_[2]]=b*(1-w)+np.array(mau)*np.clip(b.max(2,keepdims=True)/215,.4,1.05)*w
    h=a[836:858,370:394]; w=(h.max(2)<62); w=cv2.erode(w.astype(np.uint8),np.ones((4,4))); w=cv2.GaussianBlur(cv2.dilate(w,np.ones((3,3))).astype(np.float32),(0,0),.6)[...,None]; a[836:858,370:394]=h*(1-w)+np.array([84,54,40])*w
    a=K(a,476,566,492,576); a=chu(a,'SAVVY',483,571,4.6,W,2,.95,toi=True)
    for x,y,h_,t in((196,346,14,'abyat.com'),(330,417,14,'abyat.com')): a=chu(a,t,x,y,h_,(246,240,236),27,.95,toi=True)
    ra2(a,'K6-1',196)
if __name__=='__main__':
    k3(); k5(); k2(); k1()
