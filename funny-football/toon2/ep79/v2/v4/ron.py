"""bốn bộ khúc của Ronaldo: chạy (K1+K2), bật (K2), móc (K6), rơi (K5)"""
from xuong import *
from quan import *
QR=dict(chay=(76,-4,1.,133),moc=(-30,0,1/.82,128),roi=(-2,-4,1/.93,104)); RG=dict(roi=78)                       # cạp quần dọc trục thân, lệch ngang, về một cỡ, nửa bề ngang
def chi_da(L,box):
    """trong ô box chỉ giữ da: vải vàng, sọc xanh sót lại được tô bằng màu da kế bên"""
    im,al,o=L; im=im.copy(); x0,y0,x1,y1=[int(v) for v in(box[0]-o[0],box[1]-o[1],box[2]-o[0],box[3]-o[1])]; c=np.clip(im[y0:y1,x0:x1],0,255).astype('u1'); h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); A=al[y0:y1,x0:x1]
    m=((h[...,0]>17)&(h[...,1]>60)|(c[...,0]>c[...,2])&(h[...,1]>40)|(A<.6)).astype('u1')*255; m=cv2.dilate(m,np.ones((7,7),'u1')); im[y0:y1,x0:x1]=cv2.inpaint(c,m,5,cv2.INPAINT_TELEA); return im,al,o
from quan2 import Nua,hong,nua_ron,ca_quan5,nua_koul,nua_bou,Rm,lay
Q2=dict(chay=(1.,0.),moc=(1.22,.6),roi=(1.0,.6))                                   # cỡ; phần hông ngả theo hai đùi (khi cuộn người)
def q_ron(ten):
    c,ng=Q2[ten]
    def g(F,J,O,k,sang):
        e=J['co_']/np.hypot(*J['co_']); H={s:np.array(O)+J[s+'h'] for s in 'TP'}; G={s:np.array(O)+J[s+'g'] for s in 'TP'}
        if ten=='roi': d=np.array([1190-1560,1030-1180.]); Q=hong(d/np.hypot(*d),e,k,(1560,1180),np.array(O)+J['hong']); QT5.ve(F,None,Q,k,H['T'],G['T'],sang,toi=.88); Q5.ve(F,None,Q,k,H['P'],G['P'],sang); return
        if ng:
            f=lambda s:(lambda d:np.arctan2(-e[0]*d[1]+e[1]*d[0],-e@d))(G[s]-H[s]); t=(f('T')+f('P'))/2*ng; ee=Rm(t)@e; Q=hong(np.array([0,-1.]),ee,k*c,(445,760),(H['T']+H['P'])/2)
        else: Q=hong(np.array([30,-440.])/441.,e,k*c,(440,790),np.array(O)+J['hong'])
        for s,q,z in(('T',QT,.88),('P',QP,1.)): q.ve(F,None,Q,k*c,H[s],G[s],sang,toi=z,dai=(.8,1.12) if ten=='chay' else (.8,1.5))
    return g
def dat_quan(K1,K5):
    global QP,QT,Q5,QT5
    Z=ca_quan5(K5); Q5=Nua(*Z,(1590,1010),(1528,765),-60,90); QT5=Q5
    N=nua_ron(K1); QP=Nua(*N,(488,760),(436,1008),-20,95); QT=Nua(*N,(488,760),(436,1008),-20,95,guong=445)
def bap(q,sg=1.):
    """khối cơ đùi: mảng tối bên khuất, hai rãnh cơ thon đầu, theo trục đùi"""
    h,w=q.al.shape; Y,X=np.mgrid[0:h,0:w]; P=np.stack([X+q.o[0]-q.a[0],Y+q.o[1]-q.a[1]],-1); u=(q.b-q.a)/q.L; t=P@u/q.L; n=P@np.array([-u[1],u[0]]); T=np.clip((t*60).astype(int),-60,90)+60; lo=np.full(151,1e9); hi=np.full(151,-1e9); k=q.al>.5; np.minimum.at(lo,T[k],n[k]); np.maximum.at(hi,T[k],n[k]); ok=lo<1e8; I=np.arange(151); lo=np.interp(I,I[ok],lo[ok]); hi=np.interp(I,I[ok],hi[ok]); g=np.ones(9)/9; lo=np.convolve(np.pad(lo,4,'edge'),g,'valid'); hi=np.convolve(np.pad(hi,4,'edge'),g,'valid'); v=((n-lo[T])/np.maximum(hi[T]-lo[T],1)*2-1)*sg
    tan=sm(-.1,.25,t)*sm(1.02,.80,t); vet=lambda c,r,a,b:np.clip((r*np.sqrt(np.clip((t-a)/(b-a),0,1)*np.clip((b-t)/(b-a),0,1))*2-np.abs(v-c))/.05+.5,0,1)
    toi=np.maximum.reduce([sm(.34,.50,v+.10*np.sin(t*4.2))*.60,vet(.12-.42*(t-.5),.055,.25,1.0)*.75,vet(-.42+.30*(t-.4),.045,.05,.80)*.60,sm(-.74,-.90,v)*.45])*sm(1.05,.86,t); sang=vet(-.14-.15*(t-.5),.12,.1,.9)*.35*sm(1.0,.8,t)
    im=q.im.astype('f4'); im=im+(np.array([52,88,158],'f4')-im)*(toi*(im.max(2)>90))[...,None]; im=im+(np.array([150,190,246],'f4')-im)*(sang*(1-toi))[...,None]; q.im=im; return q
def mo_goi(q,a=-38,b=-4):
    """đầu gối: phần đè lên đùi tan dần (q.mo), phần thò ra ngoài đùi là chỏm tròn, viền sắc"""
    h,w=q.al.shape; Y,X=np.mgrid[0:h,0:w]; u=(q.b-q.a)/q.L; dx,dy=X+q.o[0]-q.a[0],Y+q.o[1]-q.a[1]; t=dx*u[0]+dy*u[1]; n=-dx*u[1]+dy*u[0]
    k=(np.abs(t-4)<5)&(q.al>.5); lo,hi=n[k].min(),n[k].max(); c,r=(lo+hi)/2,(hi-lo)/2+1; d=np.where(t<4,r-np.hypot((t-4)/.88,n-c),99.); q.al=(q.al*np.clip(d+.5,0,1)).astype('f4'); v=(sm(6,0,d)*.7)[...,None]; q.im=q.im*(1-v)+np.array([38,58,104],'f4')*v; q.mo=sm(a,b,t).astype('f4'); return q
def da_cao(L):
    im,al,o=L; im=im.copy(); al=al.copy(); ox,oy=int(o[0]),int(o[1]); r=im[905-oy:935-oy,1190-ox:1360-ox]; q=al[905-oy:935-oy,1190-ox:1360-ox]
    S=im[912-oy:962-oy,1190-ox:1360-ox].copy(); A=al[912-oy:962-oy,1190-ox:1360-ox].copy(); im[760-oy:962-oy,1190-ox:1360-ox]=cv2.resize(S,(170,202),interpolation=cv2.INTER_CUBIC); al[760-oy:962-oy,1190-ox:1360-ox]=cv2.resize(A,(170,202))
    u=im[760-oy:1000-oy,1190-ox:1360-ox].astype('f4'); h=cv2.cvtColor(np.clip(u,0,255).astype('u1'),cv2.COLOR_BGR2HSV); w=((h[...,0]<17)&(h[...,1]>75)&(h[...,2]>150)&(al[760-oy:1000-oy,1190-ox:1360-ox]>.9)).astype('f4'); mo=lambda a:cv2.GaussianBlur(a,(0,0),16.); p=mo(u*w[...,None])/np.maximum(mo(w),1e-3)[...,None]; e=cv2.GaussianBlur(cv2.erode((al[760-oy:1000-oy,1190-ox:1360-ox]>.9).astype('u1'),np.ones((9,9),'u1')).astype('f4'),(0,0),2.)*(1-sm(925,985,np.arange(760,1000)))[:,None]; im[760-oy:1000-oy,1190-ox:1360-ox]=u*(1-e[...,None])+p*e[...,None]
    return im,al,o
def _lab(c): return cv2.cvtColor(np.clip(c,0,255).astype('f4')/255,cv2.COLOR_BGR2LAB)
def _da_(c): h=cv2.cvtColor(np.clip(c,0,255).astype('u1'),cv2.COLOR_BGR2HSV); return ((h[...,0]<17)&(h[...,1]>70)&(h[...,2]>60)).astype('f4')
def sua6(K):
    """băng đội trưởng: bỏ mảng xanh phẳng, soi gương phần vải đã vẽ"""
    im,al,o=K; im=im.copy(); al=al.copy(); ox,oy=int(o[0]),int(o[1]); b=slice(1128-oy,1204-oy); im[b,314-ox:364-ox]=im[b,364-ox:414-ox][:,::-1]; cv2.polylines(im,[np.int32([(x-ox,y-oy) for x,y in((832,900),(842,960),(844,1030),(836,1090),(818,1146))])],False,(16,30,36),6,cv2.LINE_AA); return im,al,o
def sua6b(K):
    """cánh tay xa: phần chui vào ống tay áo kéo dài băng đội trưởng, không dính mảnh tay áo"""
    im,al,o=K; im=im.copy(); al=al.copy(); ox,oy=int(o[0]),int(o[1]); im[1015-oy:1122-oy,310-ox:462-ox]=im[1123-oy,310-ox:462-ox][None]; al[1015-oy:1122-oy,310-ox:462-ox]=al[1123-oy,310-ox:462-ox][None]; al[1000-oy:1185-oy,440-ox:480-ox]=0; b=(slice(1128-oy,1244-oy),slice(300-ox,480-ox)); s_=(slice(1128-oy,1187-oy),b[1]); im[b]=cv2.resize(im[s_].copy(),(180,116),interpolation=cv2.INTER_CUBIC); al[b]=cv2.resize(al[s_].copy(),(180,116)); return im,al,o
def sua1(K):
    """vạt áo phải: bỏ viền trắng rách và vệt xanh"""
    im,al,o=K; im=im.copy(); ox,oy=int(o[0]),int(o[1]); y0,y1,x0,x1=640,775,525,625; c=np.clip(im[y0-oy:y1-oy,x0-ox:x1-ox],0,255).astype('u1'); h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); m=((h[...,1]<120)&(h[...,2]>120)|(h[...,0]>60)&(h[...,0]<135)&(h[...,2]>50)|(al[y0-oy:y1-oy,x0-ox:x1-ox]<.9)).astype('u1')*255; m[:, -1]=0; im[y0-oy:y1-oy,x0-ox:x1-ox]=cv2.inpaint(c,cv2.dilate(m,np.ones((5,5),'u1')),4,cv2.INPAINT_TELEA); return im,al,o
def sua5(K,K2):
    """tay áo gần: bít lỗ thủng dưới nách, bỏ viền trắng và mảng sẫm; khuỷu tay chỉ còn da; da cùng màu với các hình khác"""
    im,al,o=K; im=im.copy(); al=al.copy(); ox,oy=int(o[0]),int(o[1])
    x0,y0,x1,y1=1395,940,1530,1110; c=np.clip(im[y0-oy:y1-oy,x0-ox:x1-ox],0,255).astype('u1'); h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); z=np.zeros(c.shape[:2],'u1'); cv2.fillPoly(z,[np.int32([(x-x0,y-y0) for x,y in((1396,946),(1466,946),(1466,1036),(1484,1040),(1529,1036),(1529,1109),(1420,1109),(1396,1040))])],1)
    A=al[y0-oy:y1-oy,x0-ox:x1-ox]; m=((h[...,1]<150)&(h[...,2]>150)|(A<.95)).astype('u1')*z; m=cv2.dilate(m,np.ones((5,5),'u1'))*z; n=cv2.inpaint(c,m*255,4,cv2.INPAINT_TELEA).astype('f4')
    p=np.zeros(c.shape[:2],'f4'); cv2.fillPoly(p,[np.int32([(x-x0,y-y0) for x,y in((1413,952),(1466,950),(1464,1038),(1421,1042))])],1.); p=cv2.GaussianBlur(p,(0,0),1.5)[...,None]; yy=np.linspace(0,1,c.shape[0])[:,None,None]; n=n*(1-p)+p*np.clip(n*(1.30-.28*yy),0,[60,215,255]); im[y0-oy:y1-oy,x0-ox:x1-ox]=n; al[y0-oy:y1-oy,x0-ox:x1-ox]=np.maximum(A,z)
    y0,y1,x0,x1=915,1048,1481,1640; c=im[y0-oy:y1-oy,x0-ox:x1-ox]; h=cv2.cvtColor(np.clip(c,0,255).astype('u1'),cv2.COLOR_BGR2HSV); m=((h[...,0]<16)&(h[...,1]>60)).astype('u1'); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),'u1')); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),'u1')); k,lb,st,_=cv2.connectedComponentsWithStats(m); j=1+int(np.argmax(st[1:,4])); m=cv2.GaussianBlur((lb==j).astype('f4'),(0,0),2.2); E=np.clip((m-.35)*4,0,1)
    d=np.clip(1-cv2.distanceTransform((E>.5).astype('u1'),cv2.DIST_L2,5)/3.5,0,1)[...,None]; im[y0-oy:y1-oy,x0-ox:x1-ox]=c*(1-.8*d); K5t=al.copy(); K5t[y0-oy:y1-oy,x0-ox:x1-ox]*=E; sua5.tay=(im,K5t,o)
    s=cv2.GaussianBlur(_da_(im),(0,0),1.5)[...,None]; l=_lab(im); n=cv2.cvtColor(l,cv2.COLOR_LAB2BGR)*255; im2=im*(1-s)+n*s; sua5.tay=(im2,K5t,o); return im2,al,o
def bo_vang(K):
    im,al,o=K; h=cv2.cvtColor(np.clip(im,0,255).astype('u1'),cv2.COLOR_BGR2HSV); J=np.arange(al.shape[0])[:,None]+o[1]; m=((h[...,0]>14)&(h[...,0]<29)&(h[...,1]>110)&(J>300)).astype('u1'); return im,al*(1-cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7),'u1')).astype('f4'),(0,0),1.)),o
def het_trang(K,b):
    im,al,o=K; im=im.astype('f4').copy(); s=(slice(int(b[1]-o[1]),int(b[3]-o[1])),slice(int(b[0]-o[0]),int(b[2]-o[0]))); h=cv2.cvtColor(np.clip(im[s],0,255).astype('u1'),cv2.COLOR_BGR2HSV); m=((h[...,1]<120)&(h[...,2]>150)).astype('f4'); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),'u1')),(0,0),1.2)[...,None]; im[s]=im[s]*(1-m*.85)+np.array([128,172,238],'f4')*m*.85; return im,al,o
def noi_khuyu(T):
    """tay phải lúc cuộn người: cẳng tay nối liền từ khuỷu, không còn nắm cụt thò khỏi tay áo"""
    im,al,o=T; im=im.copy(); al=al.copy(); ox,oy=int(o[0]),int(o[1]); P=[(1385,884),(1412,901),(1450,911),(1492,918),(1530,934),(1553,962),(1548,990),(1510,985),(1486,962),(1470,952),(1440,951),(1405,946),(1380,925)]
    x0,x1,y0,y1=1340,1600,860,1060; m=np.zeros((y1-y0,x1-x0),'f4'); cv2.fillPoly(m,[np.int32([((x-x0)*8,(y-y0)*8) for x,y in P])],1.,cv2.LINE_AA,3); c=np.clip(im[y0-oy:y1-oy,x0-ox:x1-ox],0,255).astype('u1')
    h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); da=(h[...,0]<17)&(h[...,1]>80)&(h[...,2]>150)&(al[y0-oy:y1-oy,x0-ox:x1-ox]>.9); da=cv2.erode(da.astype('u1'),np.ones((5,5),'u1')).astype('f4')
    n=cv2.GaussianBlur(c.astype('f4')*da[...,None],(0,0),22); d=cv2.GaussianBlur(da,(0,0),22)[...,None]; n=n/np.maximum(d,1e-3); Y=np.mgrid[y0:y1,x0:x1][0]; X=np.mgrid[y0:y1,x0:x1][1]; tr=np.interp(X[0],[1385,1412,1450,1492,1530,1553],[884,901,911,918,934,962])[None]; n=n*(1.10-.24*sm(6,44,Y-tr))[...,None]
    v=np.zeros(m.shape,'f4'); cv2.polylines(v,[np.int32([((x-x0)*8,(y-y0)*8) for x,y in P[:7]])],False,1.,3,cv2.LINE_AA,3); cv2.polylines(v,[np.int32([((x-x0)*8,(y-y0)*8) for x,y in((1545,985),(1512,972),(1488,955))])],False,.55,3,cv2.LINE_AA,3); w=cv2.GaussianBlur(m,(0,0),1.2)*np.where(X<1405,sm(1382,1405,X),1)
    C=im[y0-oy:y1-oy,x0-ox:x1-ox]; C[:]=C*(1-w[...,None])+n*w[...,None]; v=np.where(X<1400,0,v); C[:]=C*(1-v[...,None])+np.array([22,34,60],'f4')*v[...,None]; al[y0-oy:y1-oy,x0-ox:x1-ox]=np.maximum(al[y0-oy:y1-oy,x0-ox:x1-ox],np.maximum(m,v)); return im,al,o
def bo(L):
    dat_quan(L['K1'],L['K5']); K1,K2=sua1(L['K1']),L['K2']; K6b=sua6b(sua6(L['K6'])); K5,K6=sua5(L['K5'],L['K2']),sua6(L['K6']); R={}
    than1=Khuc(K1,(440,790),(470,350),[(330,365),(400,330),(560,330),(610,385),(612,470),(596,560),(598,690),(584,752),(560,738),(520,714),(470,701),(420,702),(380,718),(330,742),(276,778),(262,760),(285,700),(305,600),(318,500),(322,440)],[(318,440,44),(590,430,50)])
    dau1=Khuc(K1,(470,350),(455,150),[(330,120),(600,120),(600,340),(545,362),(480,362),(425,366),(400,330),(330,300)])
    tT=Khuc(K1,(272,425),(142,574),[(300,380),(330,440),(300,540),(210,600),(186,580),(130,524),(150,440),(230,390)],[(282,440,52),(142,574,37)]); kT=Khuc(K1,(142,574),(64,725),[(172,606),(158,640),(130,720),(140,800),(60,850),(-20,840),(-20,740),(92,576)],[(142,574,37)])
    tP=Khuc(K1,(605,420),(700,575),[(570,370),(640,360),(700,480),(760,560),(740,640),(660,600),(590,520)],[(600,430,60),(702,580,40)]); kP=Khuc(K1,(700,575),(815,665),[(690,530),(760,560),(920,640),(920,730),(840,730),(760,690),(670,620)],[(702,578,40)])
    dD=Khuc(da_cao(chi_da(K2,(1190,890,1350,1040))),(1280,700),(1275,985),[(1212,770),(1340,770),(1345,960),(1322,985),(1215,985),(1200,900)],[(1270,975,54)])      # chân trụ: ống quần + đùi
    dD=bap(dD)
    cD=Khuc(K2,(1275,985),(1165,1290),[(1200,975),(1340,975),(1330,1030),(1290,1120),(1200,1290),(1190,1330),(1120,1290),(1110,1240),(1140,1080)],[(1272,985,58),(1162,1285,38)]); cD=mo_goi(cD); bD=Khuc(K2,(1163,1285),(1140,1440),[(1110,1240),(1180,1250),(1195,1330),(1200,1500),(1050,1500),(1040,1270)],[(1162,1285,36)])
    dN=Khuc(K2,(1330,620),(1540,470),[(1290,560),(1390,470),(1500,410),(1590,420),(1600,500),(1500,600),(1420,700),(1330,720)],[(1535,478,54)]); cN=Khuc(K2,(1540,470),(1580,725),[(1500,440),(1600,440),(1620,600),(1610,740),(1555,740),(1500,620),(1490,520)],[(1538,478,52),(1578,725,30)]); bN=Khuc(K2,(1578,722),(1630,870),[(1540,700),(1615,700),(1680,860),(1660,910),(1580,890),(1520,760)],[(1578,725,28)])
    dai=dict(than=440,dau=205,Tdui=300,Pdui=300,Tcang=325,Pcang=325,Tban=155,Pban=155,Ttay=215,Ptay=205,Tkhuyu=170,Pkhuyu=165)
    ch=dict(than=than1,dau=dau1,Ttay=tT,Tkhuyu=kT,Ptay=tP,Pkhuyu=kP,Tdui=dD,Tcang=cD,Tban=bD,Pdui=dD,Pcang=cD,Pban=bD)
    R['chay']=Nguoi(ch,dai,dict(T=(-38,-30),P=(48,-30)),dict(T=(-148,-98),P=(135,-74)),[('Ttay','Tv','Tk',1),('Tkhuyu','Tk','Tt',1),('Tdui','Th','Tg',1),('Tban','Tc','Tn',1),('Tcang','Tg','Tc',1),('Pdui','Ph','Pg'),('Pban','Pc','Pn'),('Pcang','Pg','Pc'),q_ron('chay'),('than','hong','co_'),('Ptay','Pv','Pk'),('Pkhuyu','Pk','Pt'),('dau','co_','dau')])
    than6=Khuc(K6,(800,940),(440,830),[(300,1000),(370,880),(420,800),(545,772),(585,764),(620,757),(652,753),(690,752),(722,782),(752,826),(778,858),(818,872),(838,905),(848,960),(850,1030),(842,1090),(822,1150),(760,1185),(640,1210),(480,1180),(430,1120),(330,1110),(290,1040)],[(350,1070,42)])
    dau6=Khuc(K6,(440,830),(420,520),[(260,560),(500,480),(620,650),(592,757),(500,775),(400,860),(370,860),(330,740),(260,700)])
    tT6=Khuc(K6b,(370,1070),(400,1270),[(310,1080),(460,1090),(470,1200),(462,1270),(350,1270),(310,1200)],[(378,1075,44),(404,1265,50)]); kT6=Khuc(K6,(400,1265),(440,1520),[(345,1265),(462,1265),(490,1500),(540,1620),(400,1700),(330,1640),(390,1500)],[(404,1265,50)])
    dP6=Khuc(chi_da(K6,(740,560,900,700)),(853,696),(872,610),[(770,664),(800,600),(830,590),(910,600),(905,695),(850,668)],[(872,605,42)]); dP6.keo=(.55,1.); cP6=Khuc(K6,(872,605),(935,350),[(820,590),(830,480),(900,340),(970,350),(950,480),(925,600)],[(872,605,44),(935,355,26)]); bP6=Khuc(bo_vang(K6),(935,355),(905,215),[(890,372),(870,190),(1000,190),(1020,330),(965,390)])
    dT6=Khuc(K6,(850,1000),(1000,1050),[(830,900),(925,960),(1030,1010),(1060,1040),(1000,1110),(900,1130),(830,1100)],[(1008,1055,42)]); cT6=Khuc(K6,(1005,1052),(1135,1250),[(990,1000),(1070,1030),(1190,1240),(1110,1280),(990,1130)],[(1008,1055,44),(1138,1248,30)]); bT6=Khuc(K6,(1138,1250),(1240,1335),[(1100,1230),(1180,1215),(1290,1330),(1260,1390),(1060,1370)],[(1138,1250,28)])
    g6=1/.82; l6=dict(than=410,dau=310,Tdui=366,Pdui=335,Tcang=396,Pcang=350,Tban=189,Pban=165,Ttay=262,Ptay=205,Tkhuyu=260,Pkhuyu=165)
    import copy; dDk=copy.copy(dD); dDk.keo=(0,.78)
    ch6=dict(than=than6,dau=dau6,Ttay=tT6,Tkhuyu=kT6,Tdui=dD,Tcang=cD,Tban=bD,Pdui=dD,Pcang=cD,Pban=bD)
    R['moc']=Nguoi(ch6,l6,dict(T=(-55,-30),P=(75,0)),dict(T=(-235,5),P=(100,-250)),[('Tdui','Th','Tg',1),('Tban','Tc','Tn',1),('Tcang','Tg','Tc',1),('Pban','Pc','Pn'),('Pdui','Ph','Pg'),('Pcang','Pg','Pc'),q_ron('moc'),('dau','co_','dau'),('Tkhuyu','Tk','Tt'),('Ttay','Tv','Tk'),('than','hong','co_')])
    than5=Khuc(noi_khuyu(sua5.tay),(1560,1180),(1190,1030),[(1040,1130),(1130,1050),(1210,990),(1300,945),(1310,900),(1245,850),(1240,730),(1395,730),(1385,870),(1412,897),(1450,907),(1492,914),(1532,931),(1551,954),(1553,978),(1542,1000),(1520,1018),(1494,1034),(1500,1050),(1524,1062),(1566,1100),(1580,1150),(1579,1210),(1556,1300),(1530,1330),(1300,1310),(1130,1225),(1080,1230),(1020,1190)],[(1080,1180,55)])
    dau5=Khuc(K5,(1190,1030),(1130,780),[(1000,830),(1180,750),(1290,930),(1262,995),(1200,1000),(1128,1052),(1105,1050),(1010,930)])
    tT5=Khuc(K5,(1080,1170),(985,1290),[(1040,1140),(1120,1230),(1080,1290),(1010,1335),(940,1320),(960,1240),(1000,1180)],[(1080,1185,50)]); kT5=Khuc(K5,(990,1295),(880,1300),[(1000,1250),(1010,1335),(850,1330),(850,1280),(930,1255)])
    tay5=Khuc(K5,(1470,980),(1330,830),[(1240,730),(1390,730),(1380,880),(1480,935),(1470,960),(1370,960),(1310,890),(1240,850)])
    im_,al_,o_=K5; c_=np.clip(im_,0,255).astype('u1'); m_=np.zeros(al_.shape,'u1')
    for P_ in (((1541,744),(1553,748),(1576,768),(1572,780),(1550,778),(1540,762)),((1452,756),(1476,756),(1476,790),(1452,790))): cv2.fillPoly(m_,[np.int32([(x-o_[0],y-o_[1]) for x,y in P_])],1)
    m_=cv2.dilate(m_,np.ones((3,3),'u1')); h_=cv2.cvtColor(c_,cv2.COLOR_BGR2HSV); m_*=((h_[...,0]<18)|(h_[...,2]<90)).astype('u1'); ne=cv2.dilate(m_,np.ones((13,13),'u1'))*((h_[...,0]<14)&(h_[...,2]>190)&(h_[...,1]>90)&(h_[...,1]<190)&(al_>.95)).astype('u1'); mau=np.median(c_[(ne>0)&(m_==0)],0).astype('f4'); w_=cv2.GaussianBlur(m_.astype('f4'),(0,0),1.5)[...,None]; K5=(im_*(1-w_)+mau*w_,al_,o_)
    S5=het_trang(chi_da(K5,(1440,700,1680,930)),(1440,690,1680,940)); dP5=Khuc(S5,(1570,1000),(1525,765),[(1474,900),(1460,840),(1455,770),(1580,790),(1622,850),(1612,896)],[(1514,772,53)]); dT5=Khuc(K5,(1570,1000),(1525,765),[(1490,960),(1460,840),(1455,750),(1530,690),(1600,760),(1630,900),(1640,960)],[(1570,985,62),(1528,765,58)]); cP5=Khuc(K5,(1528,765),(1710,520),[(1480,730),(1510,700),(1680,500),(1750,540),(1600,770),(1560,810)],[(1528,762,58),(1712,522,32)]); bP5=Khuc(K5,(1712,522),(1700,365),[(1660,490),(1680,330),(1780,350),(1830,500),(1740,560)],[(1712,522,28)])
    cT5=Khuc(K5,(1660,930),(1825,775),[(1620,900),(1790,740),(1850,790),(1720,960),(1690,980)],[(1665,925,44),(1825,775,28)]); bT5=Khuc(K5,(1825,775),(1820,640),[(1780,745),(1790,600),(1930,620),(1920,800),(1840,810)],[(1825,775,26)])
    l5=dict(than=400,dau=258,Tdui=290,Pdui=290,Tcang=330,Pcang=330,Tban=158,Pban=158,Ttay=155,Ptay=205,Tkhuyu=130,Pkhuyu=165)
    dP5=bap(dP5,-1.); cP5=mo_goi(cP5)
    ch5=dict(than=than5,dau=dau5,Ttay=tT5,Tkhuyu=kT5,Tdui=dP5,Tcang=cP5,Tban=bP5,Pdui=dP5,Pcang=cP5,Pban=bP5,tay=tay5)
    R['roi']=Nguoi(ch5,l5,dict(T=(130,0),P=(165,60)),dict(T=(-160,30),P=(100,-250)),[('Ttay','Tv','Tk',1),('Tkhuyu','Tk','Tt',1),('Tdui','Th','Tg',1),('Tban','Tc','Tn',1),('Tcang','Tg','Tc',1),('Pdui','Ph','Pg'),('Pban','Pc','Pn'),('Pcang','Pg','Pc'),q_ron('roi'),('dau','co_','dau'),('than','hong','co_')])
    R['moc'].co=dict(Pban=1/.82,Pcang=1/.82,Pdui=1/.82,Tdui=1/.82,Tcang=1/.82,Tban=1/.82); return R

def q_koul(F,J,O,k,sang):
    e=J['co_']/np.hypot(*J['co_']); d=np.array([95.,-630.]); Q=hong(d/np.hypot(*d),e,k,(1085,1400),np.array(O)+J['hong'])
    for s in 'PT': QK[s].ve(F,None,Q,k,np.array(O)+J[s+'h'],np.array(O)+J[s+'g'],sang,toi=.9 if s=='P' else 1.)
def co_koul(K):
    """cổ kéo dài xuống trong cổ áo, cúi ngả không hở"""
    im,al,o=K; im=im.copy(); al=al.copy(); ox,oy=int(o[0]),int(o[1]); x0,x1=1240-ox,1372-ox; y=744-oy
    for j in range(120): im[y+j,x0:x1]=im[y-6:y,x0:x1].mean(0)*(1-.45*min(j/40,1)); al[y+j,x0:x1]=al[y-3,x0:x1]
    return im,al,o
def tron_khuyu(K):
    """khuỷu tay gần: vá thành khối tròn trơn, bỏ răng cưa"""
    im,al,o=K; im=im.astype('f4').copy(); al=al.copy(); x0,y0,x1,y1=890,840,1070,1000; s=(slice(int(y0-o[1]),int(y1-o[1])),slice(int(x0-o[0]),int(x1-o[0]))); P=[(1006,868),(975,868),(948,874),(930,890),(925,910),(931,932),(947,949),(972,959),(1000,964),(1030,968),(1022,940)]
    m=np.zeros(al[s].shape,'f4'); cv2.fillPoly(m,[np.int32([((x-x0)*8,(y-y0)*8) for x,y in P])],1.,cv2.LINE_AA,3); c=np.clip(im[s],0,255).astype('u1'); h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); da=((h[...,0]<20)&(h[...,1]>60)&(h[...,2]>45)&(al[s]>.95)).astype('u1'); da=cv2.erode(da,np.ones((5,5),'u1')); xanh=((h[...,0]>95)&(h[...,0]<130)&(h[...,1]>90)&(al[s]>.9)).astype('f4')
    n=cv2.inpaint(c,((1-da)*(m>.01)).astype('u1')*255,6,cv2.INPAINT_TELEA).astype('f4'); n=np.where(da[...,None]>0,c,cv2.GaussianBlur(n,(0,0),2.)); d=cv2.distanceTransform((m>.5).astype('u1'),cv2.DIST_L2,5); n*=(.62+.38*np.clip(d/14,0,1))[...,None]; w=cv2.GaussianBlur(m,(0,0),1.)*(1-cv2.GaussianBlur(xanh,(0,0),1.))
    vung=np.zeros(m.shape,'f4'); cv2.fillPoly(vung,[np.int32([((x-x0)*8,(y-y0)*8) for x,y in((1000,840),(890,840),(890,1000),(1060,1000),(1036,960))])],1.,cv2.LINE_AA,3); im[s]=im[s]*(1-w[...,None])+n*w[...,None]; al[s]=np.where((vung>.5)&(xanh<.5),w,np.maximum(al[s],w)); return im,al,o
def bo_koul(L):
    global QK
    K,T=L['KK'],L['KT']; Z=nua_koul(K); QK=dict(T=Nua(*Z[0],(1015,1380),(905,1625),-20,95),P=Nua(*Z[1],(1155,1380),(1150,1640),-20,95)); R={}
    than=Khuc(K,(1085,1400),(1180,770),[(1062,960),(1040,850),(1070,775),(1140,740),(1260,760),(1340,790),(1420,870),(1424,960),(1398,1050),(1368,1105),(1330,1160),(1300,1196),(1298,1270),(1298,1346),(1286,1338),(1200,1325),(1100,1312),(1040,1303),(984,1301),(1000,1260),(1034,1200),(1060,1100)])
    dau=Khuc(co_koul(K),(1180,770),(1240,560),[(1130,740),(1140,640),(1200,500),(1400,500),(1450,640),(1372,738),(1352,790),(1322,858),(1285,858),(1262,806),(1238,768),(1170,775)])
    KS=(K[0],K[1].copy(),K[2]); q=(slice(765-int(K[2][1]),872-int(K[2][1])),slice(930-int(K[2][0]) if K[2][0]<930 else 0,1072-int(K[2][0]))); c_=cv2.cvtColor(np.clip(K[0][q],0,255).astype('u1'),cv2.COLOR_BGR2HSV); KS[1][q]*=1-cv2.dilate(((c_[...,0]<22)&(c_[...,1]>50)&(c_[...,2]>25)).astype('u1'),np.ones((7,7),'u1')).astype('f4')
    tay=Khuc(tron_khuyu(KS),(1060,850),(962,900),[(1050,785),(1110,850),(1085,930),(1010,985),(925,975),(915,870),(1000,800)],[(1060,860,72),(966,908,36)]); kh=Khuc(T,(945,905),(1085,715),[(930,960),(905,880),(1050,540),(1250,540),(1250,700),(1010,930)],[(945,905,34)],1.6)
    dT=Khuc(chi_da(K,(850,1470,1075,1680)),(985,1420),(905,1625),[(870,1500),(960,1500),(1045,1530),(1030,1580),(990,1610),(960,1640),(860,1640),(850,1560)],[(910,1622,48)]); cT=Khuc(K,(905,1625),(1078,1955),[(860,1590),(940,1570),(1040,1640),(1100,1760),(1130,1900),(1110,1960),(1050,1975),(960,1850),(880,1720)],[(912,1625,46)]); bT=Khuc(K,(1078,1950),(975,2075),[(1040,1940),(1100,1900),(1160,1920),(1200,1990),(1170,2060),(1060,2060),(920,2120),(880,2110),(890,2060)])
    dai=dict(than=640,dau=215,Tdui=365,Pdui=365,Tcang=372,Pcang=372,Tban=165,Pban=165,Ttay=225,Ptay=225,Tkhuyu=215,Pkhuyu=215)
    ch=dict(than=than,dau=dau,Ttay=tay,Ptay=tay,Tkhuyu=kh,Pkhuyu=kh,Tdui=dT,Pdui=dT,Tcang=cT,Pcang=cT,Tban=bT,Pban=bT)
    return Nguoi(ch,dai,dict(T=(-70,-20),P=(70,-20)),dict(T=(-100,-112),P=(150,-95)),[('Ptay','Pv','Pk',1),('Pkhuyu','Pk','Pt',1),('Pdui','Ph','Pg',1),('Pban','Pc','Pn',1),('Pcang','Pg','Pc',1),('Tdui','Th','Tg'),('Tban','Tc','Tn'),('Tcang','Tg','Tc'),q_koul,('dau','cd','dau'),('than','hong','co_'),('Tkhuyu','Tk','Tt'),('Ttay','Tv','Tk')])
def _dui(P):
    """nối da đùi lên trên gấu quần để chân xoay không hở, không lộ quần thứ hai"""
    im,a,o=P; im=im.copy(); a=a.copy(); ox,oy=int(o[0]),int(o[1])
    y0=1490; y1=1652; S0=im[1613-oy:y1-oy].copy(); A0=a[1613-oy:y1-oy].copy(); im[y0-oy:y1-oy]=cv2.resize(S0,(S0.shape[1],y1-y0),interpolation=cv2.INTER_CUBIC); a[y0-oy:y1-oy]=cv2.resize(A0,(S0.shape[1],y1-y0))
    return im,a,o
def bo_dong(L):
    P=L['P']; D_=_dui(P); than=Khuc(P,(1330,1460),(1345,985),[(1290,950),(1360,960),(1420,960),(1500,1060),(1510,1250),(1460,1300),(1460,1440),(1475,1600),(1340,1612),(1200,1600),(1195,1500),(1225,1410),(1225,1290),(1170,1290),(1170,1180),(1220,1000),(1235,960)])
    dau=Khuc(P,(1345,985),(1310,740),[(1190,680),(1460,690),(1460,830),(1400,900),(1390,985),(1335,1010),(1308,985),(1290,945),(1190,940)])
    dT=Khuc(D_,(1402,1500),(1406,1660),[(1352,1500),(1460,1500),(1462,1665),(1420,1690),(1372,1680),(1352,1620)]); cT=Khuc(P,(1406,1660),(1430,1955),[(1352,1626),(1462,1630),(1490,1700),(1478,1850),(1455,1965),(1398,1965),(1384,1850),(1376,1700)]); bT=Khuc(P,(1430,1950),(1360,2045),[(1398,1945),(1460,1945),(1475,1990),(1470,2070),(1330,2080),(1336,2042),(1390,1992)])
    dP=Khuc(D_,(1312,1500),(1312,1660),[(1255,1500),(1351,1500),(1349,1620),(1345,1670),(1300,1690),(1265,1660)]); cP=Khuc(P,(1312,1660),(1342,1940),[(1250,1628),(1350,1628),(1352,1660),(1377,1720),(1372,1800),(1366,1945),(1310,1945),(1296,1850),(1278,1700)]); bP=Khuc(P,(1342,1935),(1230,2005),[(1305,1928),(1372,1930),(1385,2005),(1345,2022),(1190,2030),(1190,1985)])
    dai=dict(than=475,dau=250,Tdui=235,Pdui=235,Tcang=300,Pcang=292,Tban=90,Pban=90,Ttay=1,Ptay=1,Tkhuyu=1,Pkhuyu=1)
    return Nguoi(dict(than=than,dau=dau,Tdui=dT,Tcang=cT,Tban=bT,Pdui=dP,Pcang=cP,Pban=bP),dai,dict(T=(68,-60),P=(-22,-60)),dict(T=(0,0),P=(0,0)),[('Pdui','Ph','Pg'),('Tdui','Th','Tg'),('Pban','Pc','Pn'),('Pcang','Pg','Pc'),('Tban','Tc','Tn'),('Tcang','Tg','Tc'),('dau','co_','dau'),('than','hong','co_')],ngan=.8,ban=dict(T=(-70,95),P=(-112,70)))
DEN=dict(nen=(29,26,25),toi=(19,17,16),dam=(12,10,10),sang=(50,46,44),soc=(0,0,0),vien=(6,5,5),ria=(96,90,86))
def q_bou(F,J,O,k,sang):
    e=J['co_']/np.hypot(*J['co_']); d=np.array([24.,-195.]); Q=hong(d/np.hypot(*d),e,k,(156,1740),np.array(O)+J['hong'])
    for s in 'PT': QB[s].ve(F,None,Q,k,np.array(O)+J[s+'h'],np.array(O)+J[s+'g'],sang,toi=.95 if s=='P' else 1.)
def bo_bounou(L,mat_):
    global QB
    im,a,o=L['B']; R=[]; Z=nua_bou(L['B']); im=im.copy(); J_,X_=np.mgrid[0:a.shape[0],0:a.shape[1]]; J_=J_+o[1]; X_=X_+o[0]; z=cv2.cvtColor(im.astype('u1'),cv2.COLOR_BGR2HSV); da=((z[...,0]<25)&(z[...,1]>60)&(z[...,2]>40)&(J_>1738)&(J_<1850)&(np.abs(X_-156)<=118-np.clip(1765-J_,0,30)*.7)).astype('u1'); w=cv2.GaussianBlur(cv2.dilate(da,np.ones((5,5),'u1')).astype('f4'),(0,0),1.)[...,None]; im=(im*(1-w)+np.array([33,30,29])*w).astype(im.dtype); QB=dict(P=Nua(*Z,(110,1726),(35,1840),-8,38,min_=2.5),T=Nua(*Z,(110,1726),(35,1840),-8,38,guong=156,min_=2.5))
    f=lambda P:[(X,Y) for X,Y in P]; mr=lambda P:[(312-X,Y) for X,Y in P]          # trái phải gần đối xứng qua x=156
    for g in np.linspace(-2.2,2.2,7):
        B=(mat_(im,o,g),a,o); z_=cv2.cvtColor(np.clip(B[0],0,255).astype('u1'),cv2.COLOR_BGR2HSV); m_=((z_[...,0]<25)&(z_[...,1]>60)&(z_[...,2]>50)&(J_>1590)&(J_<1700)).astype('u1'); BT=(B[0],a*(1-cv2.GaussianBlur(cv2.dilate(m_,np.ones((3,3),'u1')).astype('f4'),(0,0),.6)),o); m_=((z_[...,2]>48)&(X_>256)&(J_>1596)&(J_<1700)).astype('u1'); at=BT[1]*(1-cv2.dilate(m_,np.ones((5,5),'u1'))); nc,lb,st_,_=cv2.connectedComponentsWithStats((at>.4).astype('u1')); k_=1+int(np.argmax(st_[1:,4])); BT=(BT[0],at*cv2.dilate((lb==k_).astype('u1'),np.ones((3,3),'u1')),o); m_=((z_[...,2]<95)&(J_>1745)).astype('u1'); BG=(B[0],a*(1-cv2.GaussianBlur(cv2.dilate(m_,np.ones((3,3),'u1')).astype('f4'),(0,0),.6)),o); than=Khuc(BT,(156,1740),(180,1545),[(150,1520),(230,1515),(290,1590),(300,1650),(226,1666),(208,1690),(210,1710),(205,1722),(156,1726),(107,1722),(80,1712),(95,1700),(92,1640),(70,1640),(50,1600),(60,1560)]); dau=Khuc(B,(185,1545),(180,1330),[(60,1300),(300,1300),(320,1500),(235,1540),(215,1560),(195,1570),(165,1550),(150,1520),(60,1500)])
        P=[(75,1590),(90,1640),(60,1720),(20,1740),(-5,1720),(25,1620)]; tT=lambda q,A,C,z:Khuc(B,A,C,q,z)
        ta1=Khuc(B,(62,1600),(18,1700),[(48,1572),(88,1590),(80,1650),(52,1700),(38,1712),(-6,1690),(25,1600)],[(18,1698,24),(64,1598,30)]); kh1=Khuc(BG,(18,1700),(-25,1800),[(-8,1690),(42,1710),(15,1780),(20,1830),(-40,1840),(-75,1800),(-30,1730)],[(18,1700,24)])
        ta2=Khuc(B,(270,1600),(303,1700),[(255,1575),(285,1590),(312,1655),(306,1692),(288,1708),(272,1700),(245,1650)],[(303,1698,24),(266,1602,30)]); kh2=Khuc(BG,(303,1700),(340,1800),[(280,1712),(298,1694),(314,1704),(370,1760),(390,1820),(340,1845),(300,1820),(300,1770)],[(303,1700,24)])
        d1=Khuc(B,(110,1755),(35,1840),[(70,1774),(116,1770),(110,1830),(60,1860),(5,1830),(34,1796)],[(38,1838,32)]); c1=Khuc(B,(35,1840),(-38,1970),[(0,1815),(70,1850),(40,1910),(-10,1990),(-65,1960),(-20,1880)],[(38,1838,32)]); b1=Khuc(B,(-38,1965),(-80,2005),[(-70,1945),(0,1965),(0,2015),(-130,2040),(-130,1985)])
        d2=Khuc(B,(205,1755),(275,1840),[(196,1770),(242,1774),(278,1796),(305,1830),(250,1860),(205,1830)],[(275,1838,32)]); c2=Khuc(B,(275,1840),(350,1970),[(240,1850),(310,1815),(335,1880),(380,1960),(320,1990),(270,1910)],[(275,1838,32)]); b2=Khuc(B,(350,1965),(392,2005),[(315,1965),(385,1945),(440,1985),(440,2040),(315,2015)])
        R.append(dict(than=than,dau=dau,Ptay=ta1,Pkhuyu=kh1,Ttay=ta2,Tkhuyu=kh2,Pdui=d1,Pcang=c1,Pban=b1,Tdui=d2,Tcang=c2,Tban=b2))
    dai=dict(than=197,dau=215,Tdui=135,Pdui=135,Tcang=152,Pcang=152,Tban=58,Pban=58,Ttay=110,Ptay=110,Tkhuyu=110,Pkhuyu=110)
    n=Nguoi(R[3],dai,dict(T=(46,-14),P=(-46,-14)),dict(T=(90,-55),P=(-118,-55)),[('Pdui','Ph','Pg'),('Tdui','Th','Tg'),('Pban','Pc','Pn'),('Tban','Tc','Tn'),('Pcang','Pg','Pc'),('Tcang','Tg','Tc'),q_bou,('Pkhuyu','Pk','Pt'),('Tkhuyu','Tk','Tt'),('Ptay','Pv','Pk'),('Ttay','Tv','Tk'),('than','hong','co_'),('dau','co_','dau')],ban=dict(T=(42,40),P=(-42,40))); n.mat=R; return n

def bo_dong2(L,goc):
    """đồng đội buông tay chắp, đưa hai tay lên ôm đầu: áo vá sọc liền, tay cắt rời theo màu da"""
    im,a,o=L['P']; im=im.copy(); al=a.copy(); ox,oy=int(o[0]),int(o[1]); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H_,W_=a.shape
    da=((h[...,0]<16)|(h[...,0]>170)|(h[...,2]<70)).astype('u1')*255
    m=np.zeros(a.shape,'u1'); cv2.fillPoly(m,[np.int32([(x-ox,y-oy) for x,y in [(1258,1000),(1300,1010),(1318,1030),(1335,1090),(1385,1130),(1412,1110),(1428,1130),(1428,1290),(1400,1300),(1360,1300),(1258,1300)]])],255)
    dong=cv2.resize(im[1306-oy:1326-oy].astype('f4').mean(0,keepdims=True),(W_,1)); sang=np.interp(np.arange(H_)+oy,[1000,1300],[1.06,1.])[:,None,None]; va=np.clip(dong[None][0][None]*sang,0,255) if dong.ndim==2 else np.clip(dong*sang,0,255)
    w=cv2.GaussianBlur(m.astype('f4')/255,(0,0),3)[...,None]; im=(im*(1-w)+va*w).astype('u1'); al=np.maximum(al,w[...,0]); Y,X=np.mgrid[0:H_,0:W_]; X=X+ox; Y=Y+oy
    al[(X<1258)&(Y>1085)&(Y<1295)]=0; al[(X>1428-(Y-1100)*.0)&(Y>1100)&(Y<1300)]=0; al[(X<1322)&(Y<1032)]=0
    P2=(im,al,o); P=L['P']; ske=np.zeros(a.shape,'u1'); cv2.fillPoly(ske,[np.int32([(x-ox,y-oy) for x,y in [(1250,960),(1300,960),(1322,1050),(1330,1100),(1400,1180),(1428,1200),(1432,1260),(1400,1278),(1365,1262),(1290,1140),(1255,1125),(1250,1040)]])],255); ske=cv2.morphologyEx(cv2.bitwise_and(ske,da),cv2.MORPH_CLOSE,np.ones((7,7),'u1')); n_,lb,st_,_=cv2.connectedComponentsWithStats(ske); ske=(lb==1+np.argmax(st_[1:,4])).astype('f4'); PF=(L['P'][0],a*cv2.GaussianBlur(ske,(0,0),1.),o)
    n=Nguoi(dict(goc.bo),dict(goc.dai),goc.hong,dict(T=(98,-70),P=(-78,-62)),goc.tt,ngan=.8,ban=goc.ban); n.bo['than']=Khuc(P2,(1330,1460),(1345,985),[(1240,1010),(1300,950),(1360,960),(1420,960),(1448,1000),(1448,1300),(1475,1600),(1340,1612),(1200,1600),(1195,1500),(1225,1410),(1230,1290),(1235,1100)])
    up=Khuc(P,(1440,1045),(1408,1250),[(1405,1000),(1470,1010),(1505,1080),(1480,1150),(1438,1190),(1436,1262),(1398,1262),(1390,1160),(1390,1080)],[(1440,1055,40)]); da2=Khuc(PF,(1398,1255),(1284,1000),[(1180,900),(1460,900),(1460,1300),(1180,1300)])
    n.bo.update(Ttay=up,Tkhuyu=da2,Ptay=up,Pkhuyu=da2); n.dai.update(Ttay=170,Ptay=170,Tkhuyu=235,Pkhuyu=235); n.lat={'Ptay','Pkhuyu'}; n.tt=[t for t in goc.tt if t[0] not in('dau','than')]+[('than','hong','co_'),('Pkhuyu','Pk','Pt'),('Tkhuyu','Tk','Tt'),('dau','co_','dau'),('Ptay','Pv','Pk'),('Ttay','Tv','Tk')]; return n
