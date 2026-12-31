"""đầu Bounou (tranh Z-Image của mình) ghép vào K6-5"""
import cv2,numpy as np,sys
from sua_goc2 import net
def sach(f):
    a=cv2.imread(f)[...,::-1].astype(np.float32); H,W=a.shape[:2]; Y,X=np.mgrid[:H,:W].astype(np.float32)
    # râu lún phún: đưa về màu da, giữ môi, nét viền và bóng dưới môi
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([(186,325),(196,385),(222,412),(300,444),(345,444),(366,415),(372,330),(350,322),(320,326),(285,335),(230,330)])],1); cv2.fillPoly(m,[np.int32([(286,366),(318,346),(362,348),(362,368),(350,372),(296,373)])],0)
    L=a.mean(2); da=np.median(a[285:320,225:290].reshape(-1,3),0); s=(m>0)&(L>98); s=cv2.morphologyEx(s.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))*(L>70)*(m>0); k=cv2.GaussianBlur(s.astype(np.float32),(0,0),1.)[...,None]
    bong=1/(1+np.exp(-((X-352)+(Y-390)*.25)/2)); nen=da*(1-.13*bong[...,None]); a=a*(1-k)+nen*k
    # mắt ngước về phía bóng
    dx=dy=np.zeros((H,W),np.float32)
    for x,y in((263,241),(355,239)): g=np.exp(-((X-x)/11)**4-((Y-y)/9)**4); dx=dx+4*g; dy=dy-3*g
    a=cv2.remap(a.astype(np.float32),X-dx,Y-dy,cv2.INTER_CUBIC)
    # mũi to và rõ hơn
    g=np.exp(-((X-336)/34)**2-((Y-306)/30)**2); a=cv2.remap(a.astype(np.float32),X-(X-332)*.24*g,Y-(Y-296)*.24*g,cv2.INTER_CUBIC)
    n=np.zeros((H,W),np.float32); cv2.fillPoly(n,[np.int32([(318,190),(338,190),(368,300),(372,336),(296,336),(294,296),(318,280)])],1); n=cv2.GaussianBlur(n,(0,0),2); e=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),.7); l=np.clip((a.mean(2)-e.mean(2)-22)/30,0,1)*n; a=a*(1-l[...,None])+e*l[...,None]
    # da cùng màu với cẳng tay, bóng dưới gò má và hàm
    L=a.mean(2); da2=np.median(a[285:320,225:285].reshape(-1,3),0); ty=np.array([232,172,132.])/da2; w=((a[...,0]-a[...,2]>48)&(L>100)).astype(np.uint8); w[:,:104]=0; w=cv2.GaussianBlur(cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8)[...,None]; a=a*(1-w)+np.clip(a*ty,0,250)*w
    b=np.zeros((H,W),np.uint8); cv2.fillPoly(b,[np.int32([(190,290),(228,322),(262,352),(284,400),(300,440),(290,446),(204,398),(186,345)])],255); cv2.fillPoly(b,[np.int32([(300,428),(345,424),(366,400),(362,440),(320,450),(296,448)])],255); b=cv2.GaussianBlur(b.astype(np.float32)/255,(0,0),1.2)*w[...,0]; a=a*(1-.13*b[...,None]*np.array([.8,1.1,1.25]))
    b=np.zeros((H,W),np.uint8); cv2.fillPoly(b,[np.int32([(196,150),(212,148),(206,200),(188,270),(180,262)])],255); b=cv2.GaussianBlur(b.astype(np.float32)/255,(0,0),1.5)*w[...,0]; a=a*(1-.1*b[...,None]*np.array([.8,1.1,1.25]))
    # môi hé
    a=net(a,[((312,364),(330,366.5)),((330,366.5),(350,365.5))],4.2,(70,26,24)); a=net(a,[((318,363),(345,364))],1.6,(232,224,214))
    return a
def ghep(g,f,k=.222,X0=392.,Y0=474.,ky=1.):
    a=sach(f); r,gg,b=a[...,0],a[...,1],a[...,2]; key=(gg>r+35)&(gg>b+20); m=(~key).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    ao=np.zeros_like(m); ao[548:]=1; cv2.fillPoly(ao,[np.int32([(0,455),(156,462),(170,485),(215,520),(262,544),(300,545),(318,525),(322,470),(512,460),(512,640),(0,640)])],1); m[ao>0]=0
    a[key]=0; H,W=g.shape[:2]; Y0=Y0+(1-ky)*k*468; A=np.float32([[k,0,X0],[0,k*ky,Y0]]); sig=.42/k
    q=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),sig),A,(W,H),flags=cv2.INTER_LINEAR); mm=cv2.warpAffine(cv2.GaussianBlur(m.astype(np.float32),(0,0),sig),A,(W,H)); mm=np.clip((mm-.28)/.5,0,1)
    er=cv2.erode(q,np.ones((3,3))); dk=(er.mean(2)<70)[...,None]; q=np.where(dk,q*.35+er*.65,q)
    q=np.clip(q+.5*(q-cv2.GaussianBlur(q,(0,0),1.1)),0,255); q=q*np.array([.97,.955,.93])
    # nền dưới đầu cũ
    P=lambda L:[(390+x/6,460+y/6) for x,y in L]
    N=np.zeros((H,W),np.float32); e=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(e,[np.int32(np.array(P([(122,330),(140,210),(190,150),(240,125),(310,112),(400,128),(470,175),(503,230),(510,390),(505,512),(470,505),(140,500),(108,500),(108,380)]))*4)],255); N=cv2.resize(e,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    nv=np.median(g[466:474,398:416].reshape(-1,3),0); bg=g.copy(); yy=np.arange(H)[:,None]; bg=np.where((yy<511)[...,None],nv,np.array([232,239,247.])).repeat(W,1) if bg.shape[1]!=W else np.broadcast_to(np.where((yy<511)[...,None],nv,np.array([232,239,247.])),g.shape).copy()
    D=(198,218,238); E_=(176,190,206)
    for x,y,u,v in((95,30,190,92),(190,92,190,210),(190,92,285,45),(285,45,375,105),(375,105,375,215),(375,105,465,55),(90,245,190,210),(190,210,285,260),(285,260,375,215),(375,215,465,270),(465,270,558,235)): bg=net(bg,[tuple(P([(x,y),(u,v)]))],1.4,D)
    for x,y,u,v in((85,345,140,390),(465,270,465,390),(465,390,510,440),(510,440,570,420)): bg=net(bg,[tuple(P([(x,y),(u,v)]))],1.1,E_)
    g=g*(1-N[...,None])+bg*N[...,None]
    # cổ áo: lấp phần cổ cũ bằng vải, rồi khoét cổ mới
    c=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(c,[np.int32(np.array(P([(150,560),(205,600),(440,480),(468,503),(470,600),(425,712),(360,765),(300,778),(240,762),(180,700),(152,600)]))*4)],255); c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; g=g*(1-c)+np.array([44,44,45.])*c
    V=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(V,[np.int32(np.array(P([(74,470),(240,470),(236,560),(222,592),(172,560),(134,545),(106,537),(82,533),(74,535)]))*4)],255); V=cv2.resize(V,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; g=g*(1-V)+bg*V
    vai=P([(70,537),(84,534),(106,538),(134,546),(172,561),(222,590)]); g=net(g,[(vai[i],vai[i+1]) for i in range(5)],2.6,(10,10,11))
    U=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(U,[np.int32(np.array(P([(236,530),(230,560),(220,592),(204,618),(204,700),(300,780),(400,700),(400,560)]))*4)],255); U=cv2.resize(U,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    # viền cổ áo tròn, cổ chỉ hiện trong vòng cổ
    t=np.linspace(0,1,40); cx=np.array([(196+t_*216,612+4*t_*(1-t_)*142) for t_ in t]); v=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(v,[np.int32(np.array(P([tuple(p) for p in cx]+[(660,612),(660,0),(0,0),(0,612)]))*4)],255); v=cv2.resize(v,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; fm=np.zeros(m.shape,np.uint8); cv2.fillPoly(fm,[np.int32([(0,0),(512,0),(512,470),(362,452),(330,454),(290,449),(202,396),(184,352),(160,352),(0,352)])],1); fm=cv2.warpAffine(cv2.GaussianBlur((fm*m).astype(np.float32),(0,0),sig),A,(W,H)); fm=np.clip((fm-.28)/.5,0,1); mm=mm*v; U=(U*v)[...,None]; g=g*(1-U)+np.array([214,152,114.])*U
    g=g*(1-mm[...,None])+q*mm[...,None]
    co=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(co,[np.int32(np.array(P([(238,530),(230,560),(220,592),(204,618),(214,660),(268,690),(268,560)]))*4)],255); co=cv2.GaussianBlur(cv2.resize(co,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),.5)[...,None]*v[...,None]; g=g*(1-co)+np.array([214,152,114.])*co
    g=net(g,[tuple(P([(238,530),(231,560)])),tuple(P([(231,560),(220,592)]))],2.4,(12,11,12))
    pp=P([tuple(p) for p in cx]); g=net(g,[(pp[i],pp[i+1]) for i in range(2,37)],2.2,(10,10,11)); po=P([(290+(x-290)*1.16,y+20) for x,y in cx]); g=net(g,[(po[i],po[i+1]) for i in range(4,35)],1.1,(18,18,19))
    g=g*(1-fm[...,None])+q*fm[...,None]
    return g
def taykou(g):
    G=lambda x,y:(920+(x-900)/2.609,630+y/2.609)
    H,W=g.shape[:2]; co=np.median(g[770:800,935:948].reshape(-1,3),0); da=np.median(g[785:795,968:976].reshape(-1,3),0)
    def to(P,c,g,s=.5):
        m=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(m,[np.int32(np.array(P)*4)],255); m=cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),s)[...,None]; return g*(1-m)+np.array(c)*m
    ly=np.clip((812-np.arange(H))/10,0,1)[:,None,None]; g1=g.copy()
    g=to([(960,755),(978,755),(989,764),(968,795),(955,812),(940,805)],co,g); g=to([(1016,764),(1022,770),(1027,800),(995,812),(980,818),(994,799)],co,g)
    g=to([(988,762),(1017,764),(995,799),(978,816),(952,814),(967.5,795)],da,g); g=to([(989,763),(1016,767),(1010,776),(984,772)],da*.7,g,1.); g=to([(1010,775),(995,798),(980,813),(976,808),(992,788),(1003,773)],da*.8,g,.8)
    L=[(1052,190),(1056,240),(1064,290),(1080,338),(1088,346)]; g=net(g,[(G(*L[i]),G(*L[i+1])) for i in range(4)],3.,(12,14,20))
    L=[(1084,342),(1104,354),(1130,358),(1152,354),(1168,344)]; g=net(g,[(G(*L[i]),G(*L[i+1])) for i in range(4)],3.,(12,14,20))
    L=[(988,763),(978,780),(967,796),(953,814)]; g=net(g,[(L[i],L[i+1]) for i in range(3)],2.6,(12,10,10)); L=[(1016,766),(1006,783),(994,800),(978,817)]; g=net(g,[(L[i],L[i+1]) for i in range(3)],2.6,(12,10,10)); g=g*ly+g1*(1-ly)
    s_=[(1021,763),(1025,778),(1029,794),(1030,816)]; g=to(s_+[(1044,816),(1044,763)],(27,84,158),g,.8); g=to([(1034,763),(1044,763),(1044,816),(1036,816)],(25,74,142),g,1.); return net(g,[(s_[i],s_[i+1]) for i in range(3)],2.8,(12,14,20))
if __name__=='__main__':
    g=ghep(np.load('m5d.npy').astype(np.float32),sys.argv[1]); g=taykou(g); u=g[1186:1212,180:206].clip(0,255).astype(np.uint8); w=((u[...,2]>110)|(u[...,0]<205)).astype(np.uint8); w[:3]=0; g[1186:1212,180:206]=cv2.inpaint(u,cv2.dilate(w,np.ones((3,3),np.uint8)),4,cv2.INPAINT_TELEA); e=np.zeros(g.shape[:2],np.float32); e[1187:1214,168:219]=1; e=cv2.GaussianBlur(e,(0,0),2.2)[...,None]; g=g*(1-e)+np.median(g[1216:1230,170:225].reshape(-1,3),0)*e; np.save('m5e.npy',g); f=g.clip(0,255).astype(np.uint8)[...,::-1]; cv2.imwrite('goc/K6-5e.png',f)
    s=sach(sys.argv[1]).clip(0,255).astype(np.uint8)[...,::-1]; r=lambda i,h:cv2.resize(i,None,fx=h/i.shape[0],fy=h/i.shape[0],interpolation=3)
    cv2.imwrite('z.jpg',np.hstack([r(s,800),r(f[460:620,390:500],800),r(f[600:900,900:1080],800)]))
