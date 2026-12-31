"""Tách riêng hai người và in áo cho cảnh 3 (Maguire 5, Reinildo 17). Ra /tmp/c3/x_*.png"""
import sys; sys.path[:0]=['/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nhan-vat']; import in_ao as I, sua as S; from sua import *
from in_ao import huysun,hummel,CT,FN
def doc_(t): a=cv2.imread(t+'.png',-1); return kich(a)
def kich(a): S.H,S.W=a.shape[:2]; return a[...,[2,1,0]].astype(np.float32).copy(),a[...,3].astype(np.float32)/255
def ghi_(t,o,al): cv2.imwrite(t+'.png',np.dstack([o[...,::-1],al*255]).clip(0,255).astype(np.uint8))
INK=(14,12,14); SEMI=F+'Inter-SemiBold.otf'
def mk(o,al): h=hsv(o); return dict(R=mem(((h[...,0]<9)|(h[...,0]>168))&(h[...,1]>150)&(h[...,2]>110),1),T=mem((h[...,1]<45)&(h[...,2]>150),1),N=mem((h[...,0]>95)&(h[...,0]<130)&(h[...,1]>80),1),D=mem((h[...,2]<75)&(h[...,2]>28)&(h[...,1]<80),1),A=al)
def phang(o,P,b=7,nguong=110):                                             # xóa nếp cơ trong vùng P về đỏ phẳng
    m=mat(P)>.5; h=hsv(o); v=np.median(o[m&(h[...,1]>170)&(h[...,2]>195)],0); to(o,mat(P,blur=b)*mem(np.abs(o-v).max(2)<nguong,1),v)
def mu(o,al,ax,g,k=1.,adis=-125,huys=140,tay=(),quan=(),gau=(),tat=(),chan=(),xoa=None,bang=None):
    """ax: (tâm cổ, tâm gấu áo); g: góc chữ"""
    if xoa: phang(o,xoa)
    M=mk(o,al); a,b=map(np.array,ax); u=(b-a)/np.hypot(*(b-a)); v=np.array((np.cos(np.deg2rad(g)),np.sin(np.deg2rad(g)))); L=np.hypot(*(b-a)); P=lambda f,d: a+u*L*f+v*d*k
    dan(o,adi(TR),*P(.20,adis),70*k,g,M['R']); dan(o,huy(),*P(.19,huys),92*k,g,M['R']); dan(o,snap(),*P(.285,0),98*k,g,M['R']); dan(o,chu('Snapdragon',TR,SEMI),*P(.445,0),335*k,g,M['R'])
    for l,x,y,w,q in tay: dan(o,phu() if l=='phu' else chu('sumup',TR),x,y,w,q,M['R'])
    for l,x,y,w,q in quan: dan(o,huy() if l=='huy' else chu('5',DEN,FN),x,y,w,q,M['T'])
    for Q in gau: Q=np.array(Q,float); ve(o,Q+(0,-13),(200,40,42),8,ma=M['T'])
    for Q in tat: ve(o,Q,TR,7,ma=al*mat(Q,40))
    for x,y,q in chan: dan(o,chu('MUFC',TR),x,y-16,50,q,M['D']); dan(o,adi(TR),x,y+18,36,q,M['D'])
def sun(o,al,ds):
    M=mk(o,al)
    for l,x,y,w,q in ds: dan(o,{'hum':lambda:hummel(CT),'huy':huysun,'so':lambda:chu('17',TR,FN),'phu':phu}[l](),x,y,w,q,M['N'])
if __name__=='__main__':
    # Maguire đứng
    o,al=doc_('dung'); XOA=[(222,715),(610,715),(618,830),(560,865),(260,865),(215,830)]
    KD=dict(ax=((410,520),(428,1130)),g=0,tay=[('phu',78,668,44,8),('sum',835,665,62,78)],quan=[('huy',262,1420,78,0),('so',600,1420,52,0)],gau=[[(186,1495),(300,1520),(428,1528)],[(448,1502),(580,1531),(707,1488)]],tat=[[(236,1758),(320,1768),(402,1752)],[(548,1764),(640,1770),(722,1742)]],chan=[(300,1900,0),(665,1925,0)],xoa=XOA)
    mu(o,al,**KD); ghi_('x_dung',o,al)
    # Maguire đờ mặt: đầu lấy từ hình đang đổ, dựng thẳng lại
    q,aq=doc_('do'); aq=aq*mat([(29,143),(88,-20),(302,-20),(410,167),(385,298),(366,325),(330,398),(267,434),(203,414),(160,373),(120,337),(66,262),(40,220)]); g=np.deg2rad(24.8); c_,n_=np.cos(g),np.sin(g); A=np.float32([[c_,-n_,0],[n_,c_,0]]); A[:,2]=np.float32([412,424])-A[:,:2]@np.float32([267,425])
    H,W=al.shape; hd=cv2.warpAffine(np.dstack([q*aq[...,None],aq]),A,(W,H),flags=cv2.INTER_LINEAR); S.H,S.W=H,W
    xo=mat([(200,-5),(640,-5),(640,300),(566,300),(548,318),(505,362),(452,418),(400,428),(345,420),(312,372),(250,250)]); a0=al*(1-xo); co=mat([(355,330),(540,300),(540,420),(470,470),(380,470),(350,430)]); da=np.median(o[430:445,400:440].reshape(-1,3),0)
    o0=o*a0[...,None]+da*(co*(1-a0))[...,None]; a0=a0+co*(1-a0); o0=o0*(1-hd[...,3:])+hd[...,:3]; a0=a0*(1-hd[...,3])+hd[...,3]; ghi_('x_do',o0/np.maximum(a0,.01)[...,None],a0)
    # nằm sấp, lật ngang, thay đầu đang khóc
    p=cv2.imread('sap.png',-1)[:,::-1]; p=cv2.copyMakeBorder(p,60,0,60,0,cv2.BORDER_CONSTANT); o,al=kich(p); H,W=al.shape; r,ar=doc_('meu'); S.H,S.W=H,W
    al*=1-mat([(200,40),(505,40),(500,200),(478,255),(462,330),(446,405),(405,440),(340,425),(290,330),(200,250)])
    S.H,S.W=ar.shape; ar=ar*mat([(60,300),(60,-20),(900,-20),(900,560),(850,640),(800,700),(700,960),(600,1075),(480,1085),(330,1040),(190,900),(100,500)],blur=1); g=np.deg2rad(-7); sc=.36; A=np.float32([[sc*np.cos(g),-sc*np.sin(g),0],[sc*np.sin(g),sc*np.cos(g),0]]); A[:,2]=np.float32([412,436])-A[:,:2]@np.float32([430,1055])
    hd=cv2.warpAffine(cv2.GaussianBlur(np.dstack([r*ar[...,None],ar]),(0,0),.9),A,(W,H)); S.H,S.W=H,W; co=mat([(395,330),(470,280),(482,300),(474,400),(420,455),(380,430)]); da=(232,170,140)
    vr=mat([(306,352),(312,366),(322,425),(368,446),(398,430),(385,380),(335,345)])*(1-al); o=(o*al[...,None]+np.array((205,42,44),np.float32)*vr[...,None])/np.maximum(al+vr,.01)[...,None]; al=al+vr
    a0=al+co*(1-al); o=(o*al[...,None]+np.array(da,np.float32)*(co*(1-al))[...,None])*(1-hd[...,3:])+hd[...,:3]; al=a0*(1-hd[...,3])+hd[...,3]; o=o/np.maximum(al,.01)[...,None]
    M=mk(o,al); dan(o,adi(TR),362,505,38,10,M['R']); dan(o,huy(),520,520,50,2,M['R']); dan(o,snap(),436,532,46,4,M['R']); dan(o,chu('Snapdragon',TR,SEMI),466,580,150,4,M['R']); dan(o,chu('5',DEN,FN),900,615,34,-4,M['T']); n_,l_,st_,_=cv2.connectedComponentsWithStats((al>.1).astype(np.uint8)); al=al*(l_==1+np.argmax(st_[1:,4])); ghi_('x_sap',o,al)
    # cặp 1
    o,al=doc_('c1'); d,ad=doc_('dung'); S.H,S.W=o.shape[:2]
    d_=lambda K,dx,dy:{**K,'ax':tuple((x+dx,y+dy) for x,y in K['ax']),'tay':[(l,x+dx,y+dy,w,q) for l,x,y,w,q in K['tay']],'quan':[(l,x+dx-8,y+dy,w,q) for l,x,y,w,q in K['quan']],'gau':[[(68/.42,1481),(280,1512),(405,1512)],[(425,1490),(560,1521),(679,1476)]],'tat':[[(212,1748),(300,1758),(374,1744)],[(502,1750),(590,1765),(668,1748)]],'chan':[(280,1890,0),(600,1925,0)],'xoa':[(x+dx,y+dy) for x,y in K['xoa']]}
    # bản không tay: vá cổ, vai từ hình đứng
    dx,dy=-6,5; T=np.float32([[1,0,dx],[0,1,dy]]); dd=cv2.warpAffine(d,T,(S.W,S.H)); da=cv2.warpAffine(ad,T,(S.W,S.H))
    TAY=[(200,400),(208,372),(232,350),(290,341),(334,337),(342,375),(349,400),(357,470),(380,498),(404,526),(473,541),(504,571),(520,610),(514,643),(494,654),(482,669),(460,675),(436,684),(408,684),(382,668),(366,642),(341,592),(326,568),(268,524),(236,493),(211,440)]
    VA=[(190,420),(196,340),(337,325),(339,372),(347,398),(358,430),(376,465),(400,508),(560,560),(545,690),(440,725),(360,705),(320,620),(240,560),(150,560),(60,600),(60,540),(190,490)]
    m=mat(VA,blur=2); r0=np.median(o[620:660,200:260].reshape(-1,3),0)-np.median(dd[620:660,200:260].reshape(-1,3),0); dd=dd+r0*mk(dd,da)['R'][...,None]
    o1=o*(1-m[...,None])+dd*m[...,None]; a1=al*(1-m)+da*m; mt=mat(TAY)
    tay=o.copy(); ghi_('x_c1tay',tay,al*mt*(1-mk(o,al)['R']*(1-cv2.erode(mt,np.ones((23,23))))))
    sun1=[('huy',1010,655,78,3),('so',1090,1385,92,0),('phu',1232,640,40,0),('hum',1120,1235,44,0)]
    for ten,oo,aa in (('x_c1',o,al),('x_c1khong',o1,a1)): mu(oo,aa,**d_(KD,-6,5)); sun(oo,aa,sun1); ghi_(ten,oo,aa)
    # cặp 2
    o,al=doc_('c2'); mu(o,al,ax=((862,520),(643,1045)),g=13,k=.98,tay=[('phu',425,470,42,20),('sum',1105,650,60,82)],quan=[('huy',368,1262,76,10),('so',752,1335,52,8)],gau=[[(288,1298),(420,1355),(515,1390)],[(560,1398),(700,1432),(833,1424)]],tat=[[(248,1578),(310,1604),(385,1618)],[(548,1650),(630,1680),(712,1688)]],chan=[(292,1745,12),(600,1810,8)],xoa=[(560,640),(700,690),(930,730),(925,850),(860,900),(620,860),(530,770)])
    sun(o,al,[('hum',1195,655,58,4),('huy',1385,675,76,6),('so',1335,1290,90,2),('huy',1010,1290,52,0),('phu',1545,585,38,20),('hum',1370,1180,42,0)]); ghi_('x_c2',o,al)
    # Reinildo giơ tay, chân trái lấy từ hình ôm mặt
    o,al=doc_('c3r'); H,W=al.shape; q=mat([(0,0),(1134,0),(1134,2334),(500,2334),(500,1560),(420,1552),(330,1550),(262,1522),(271,1440),(279,1350),(288,1250),(296,1155),(330,900),(318,720),(290,705),(200,690),(170,668),(0,640)]); al*=q; al[1900:,:600]=0
    ve(o,[(299,1150),(290,1250),(281,1350),(273,1440),(268,1522)],(38,56,92),16); ve(o,[(297,1160),(288,1250),(279,1350),(271,1440),(267,1524)],INK,10); al=np.maximum(al,mat([(297,1160),(279,1350),(267,1524)],10))
    e,ae=doc_('om'); S.H,S.W=e.shape[:2]; ae*=mat([(140,1535),(420,1535),(400,1700),(372,2330),(0,2330),(0,2050),(180,2050),(180,1700)]); K=np.float32([[.905,0,365-280*.905],[0,.905,1528-1540*.905+12]]); e=cv2.warpAffine(e*ae[...,None],K,(W,H)); ae=cv2.warpAffine(ae,K,(W,H)); S.H,S.W=H,W
    e=e/np.maximum(ae,.01)[...,None]; vg=mem((hsv(e)[...,0]>13)&(hsv(e)[...,0]<26)&(hsv(e)[...,1]>90)&(np.mgrid[0:H,0:W][0]>1690),1)[...,None]; e=e*(1-vg)+e*np.array((.87,.79,.74),np.float32)*vg
    wa=mat([(250,2012),(450,2006),(450,2110),(250,2110)])*mem((hsv(e)[...,0]>13)&(hsv(e)[...,0]<26)&(e.max(2)>95)&(ae>.5),1); to(e,wa,(246,245,242)); ve(e,[(280,2014),(330,2020),(392,2010)],INK,6,ma=ae)
    out=o*al[...,None]+e*(ae*(1-al))[...,None]; a2=al+ae*(1-al); o=out/np.maximum(a2,.01)[...,None]; al=a2
    sun(o,al,[('hum',430,735,60,-3),('huy',690,745,78,4),('so',655,1440,92,0),('huy',375,1440,54,0),('phu',300,640,38,-20),('hum',330,1260,42,0),('hum',690,1260,42,0)]); ghi_('x_r3',o,al)
    from cat import xem
    A=[xem(t,.40) for t in ('x_c1khong','x_c1','x_c2')]; H=max(a.shape[0] for a in A); cv2.imwrite('w1.png',np.hstack([cv2.copyMakeBorder(a,0,H-a.shape[0],0,0,0) for a in A])); cv2.imwrite('w2.png',xem('x_sap',1.2))
