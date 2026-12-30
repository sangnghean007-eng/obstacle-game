"""đầu Bounou (tranh Z-Image của mình) ghép vào K6-5"""
import cv2,numpy as np,sys
from sua_goc2 import net
def sach(f):
    a=cv2.imread(f)[...,::-1].astype(np.float32); r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(170,270),(178,370),(215,410),(300,462),(352,462),(368,425),(372,385),(368,335),(330,325),(290,318),(240,300)])],1); cv2.fillPoly(m,[np.int32([(286,366),(330,344),(368,366),(366,388),(320,388)])],0)
    L=a.mean(2); s=(m>0)&(L>105)&(r-b<100)&(r<232); s=cv2.dilate(s.astype(np.uint8),np.ones((5,5)))*(L>95); base=np.array([228,166,126.]); k=cv2.GaussianBlur(s.astype(np.float32),(0,0),1.2)[...,None]; q=a*(1-k)+base*k
    w=np.zeros(m.shape,np.uint8); cv2.fillPoly(w,[np.int32([(255,150),(350,146),(350,178),(255,182)]),np.int32([(205,292),(250,350),(258,345),(214,288)]) ],1); w=((w>0)&(cv2.morphologyEx(L.astype(np.uint8),cv2.MORPH_BLACKHAT,np.ones((13,13),np.uint8))>10)).astype(np.uint8); q=cv2.inpaint(q.clip(0,255).astype(np.uint8),cv2.dilate(w,np.ones((4,4),np.uint8)),4,cv2.INPAINT_TELEA).astype(np.float32)
    # rút dọc nhẹ, bớt biếm họa
    return q
def ghep(g,f,k=.232,X0=384.,Y0=469.,ky=.95):
    a=sach(f); r,gg,b=a[...,0],a[...,1],a[...,2]; key=(gg>r+35)&(gg>b+20); m=(~key).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    ao=np.zeros_like(m); ao[555:]=1; cv2.fillPoly(ao,[np.int32([(0,470),(165,488),(168,505),(200,535),(245,555),(285,552),(297,520),(300,478),(512,470),(512,640),(0,640)])],1); m[ao>0]=0
    a[key]=0; H,W=g.shape[:2]; Y0=Y0+(1-ky)*k*468; A=np.float32([[k,0,X0],[0,k*ky,Y0]]); sig=.42/k
    q=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),sig),A,(W,H),flags=cv2.INTER_LINEAR); mm=cv2.warpAffine(cv2.GaussianBlur(m.astype(np.float32),(0,0),sig),A,(W,H)); mm=np.clip((mm-.28)/.5,0,1)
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
    c=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(c,[np.int32(np.array(P([(150,503),(200,480),(440,480),(468,503),(470,600),(425,712),(360,765),(300,778),(240,762),(180,700),(152,600)]))*4)],255); c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; g=g*(1-c)+np.array([44,44,45.])*c
    # viền cổ áo tròn, cổ chỉ hiện trong vòng cổ
    t=np.linspace(0,1,40); cx=np.array([(172+t_*236,560+4*t_*(1-t_)*190) for t_ in t]); v=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(v,[np.int32(np.array(P([tuple(p) for p in cx]+[(660,560),(660,0),(0,0),(0,560)]))*4)],255); v=cv2.resize(v,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; fm=np.zeros(m.shape,np.uint8); cv2.fillPoly(fm,[np.int32([(0,0),(512,0),(512,500),(330,476),(300,470),(204,408),(186,360),(160,352),(0,352)])],1); fm=cv2.warpAffine(cv2.GaussianBlur((fm*m).astype(np.float32),(0,0),sig),A,(W,H)); fm=np.clip((fm-.28)/.5,0,1); mm=mm*v
    g=g*(1-mm[...,None])+q*mm[...,None]
    pp=P([tuple(p) for p in cx]); g=net(g,[(pp[i],pp[i+1]) for i in range(2,37)],2.2,(10,10,11)); po=P([(290+(x-290)*1.16,y+20) for x,y in cx]); g=net(g,[(po[i],po[i+1]) for i in range(4,35)],1.1,(18,18,19))
    g=g*(1-fm[...,None])+q*fm[...,None]
    return g
if __name__=='__main__':
    g=ghep(np.load('m5d.npy').astype(np.float32),sys.argv[1]); np.save('m5e.npy',g); f=g.clip(0,255).astype(np.uint8)[...,::-1]; cv2.imwrite('goc/K6-5e.png',f)
    s=sach(sys.argv[1]).clip(0,255).astype(np.uint8)[...,::-1]; r=lambda i,h:cv2.resize(i,None,fx=h/i.shape[0],fy=h/i.shape[0],interpolation=3)
    cv2.imwrite('z.jpg',np.hstack([r(s,800),r(f[460:620,390:500],800),r(f[400:800,180:640],800)]))
