import cv2,numpy as np
from nhoA import dat,chuanh,lam
def tachnen(o,goc=None):
    """RGBA: nen xam noi lien bien -> trong suot, ca ho kin lon"""
    f=(o if goc is None else goc).astype(np.float32); bg=np.median(f[:20].reshape(-1,3),0); d=np.abs(f-bg).max(2); n=(d<22).astype(np.uint8); k,l,st,_=cv2.connectedComponentsWithStats(n); a=np.ones(d.shape,np.float32)
    for i in range(1,k):
        if st[i,4]>500: a[l==i]=0
    a=cv2.erode(a,np.ones((3,3))); a=cv2.GaussianBlur(a,(0,0),.7); return np.dstack([o.astype(np.float32),a*255])
def xanh(o):
    h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); m=((h[...,0]>95)&(h[...,0]<130)&(h[...,1]>120)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),.7)[...,None]; f=o.astype(np.float32); v=(f[...,0:1]/150.).clip(.25,1.12); return (f*(1-m)+np.float32([196,96,24])*v*m).clip(0,255).astype(np.uint8)
def giay(o,box,mau):
    x0,y0,x1,y1=[2*v for v in box]; c=o[y0:y1,x0:x1].astype(np.float32); fg=(np.abs(c-np.median(o[:40].reshape(-1,3),0)).max(2)>30).astype(np.uint8); inn=cv2.erode(fg,np.ones((5,5))); a=(inn&(c.max(2)<120)&((c.max(2)-c.min(2))<62)).astype(np.float32); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3))); a=cv2.GaussianBlur(a,(0,0),.9)[...,None]; k=np.clip(.72+c.max(2)/190.,.6,1.06)[...,None]; o[y0:y1,x0:x1]=(c*(1-a)+np.float32(mau)*k*a).clip(0,255)
def B():
    o=xanh(cv2.resize(cv2.imread('/tmp/w/nhoB.png'),None,fx=2,fy=2,interpolation=4))
    for b in ((58,545,112,595),(228,545,284,595)): giay(o,b,(196,226,150))
    for b in ((330,556,438,592),(680,386,742,434),(892,558,964,590)): giay(o,b,(232,234,236))
    for b in ((432,424,490,488),(600,560,674,590)): giay(o,b,(70,232,206))
    f=o.astype(np.float32); W=(240,240,240)
    cv2.polylines(f,[np.int32(np.array([(144,117),(156,130),(169,134),(182,130),(195,117)])*2)],False,W,5,cv2.LINE_AA)
    for a,b in (((79,196),(106,203)),((233,201),(258,190))): cv2.line(f,(2*a[0],2*a[1]-6),(2*b[0],2*b[1]-6),W,5,cv2.LINE_AA)
    A=cv2.resize(cv2.imread('goc/K6-5.png')[440:940,230:560],None,fx=2,fy=2,interpolation=4)[312:360,466:502].astype(np.float32); H=np.dstack([np.full(A.shape,240,np.float32),((A.min(2)-90)/100).clip(0,1)*255])
    dat(f,H,205,163,34); dat(f,chuanh('SAVVY',60,W),169,196,124); dat(f,H,112,372,18); dat(f,chuanh('3',50,W),112,356,13)
    # ao nhin nghieng: tay ao, co ao trang, huy hieu nho
    for pts in ([(356,284),(372,290),(391,291)],[(566,303),(584,311),(600,313)],[(850,322),(866,334),(884,344)]): cv2.polylines(f,[np.int32(np.array(pts)*2)],False,W,5,cv2.LINE_AA)
    dat(f,H,412,270,18); dat(f,H,654,316,20,-20); dat(f,H,912,318,18,-10)
    dat(f,chuanh('8',60,W),366,420,14); dat(f,chuanh('SEVEN',40,W),378,262,34,0)
    return f.clip(0,255).astype(np.uint8)
def C():
    g=cv2.resize(cv2.imread('/tmp/w/nhoC.png'),None,fx=2,fy=2,interpolation=4); o=xanh(g); f=o.astype(np.float32)
    # soc trang vai, quan, tat cua nguoi toc xoan -> xanh
    hs=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); w=((hs[...,1]<120)&(hs[...,2]>110)).astype(np.float32); m=np.zeros(w.shape,np.float32)
    for poly in ([(564,170),(608,140),(613,152),(570,182)],[(660,143),(694,152),(700,168),(664,156)],[(674,290),(692,290),(696,368),(684,366)],[(648,428),(692,424),(690,446),(648,448)],[(655,470),(690,470),(690,500),(655,500)]): cv2.fillPoly(m,[np.int32(np.array(poly)*2)],1.)
    a=cv2.GaussianBlur(cv2.dilate(w*m,np.ones((3,3))),(0,0),.8)[...,None]; f=f*(1-a)+np.float32([200,98,26])*a
    W=(240,240,240); A=cv2.resize(cv2.imread('goc/K6-5.png')[440:940,230:560],None,fx=2,fy=2,interpolation=4)[312:360,466:502].astype(np.float32); H=np.dstack([np.full(A.shape,240,np.float32),((A.min(2)-90)/100).clip(0,1)*255])
    dat(f,H,664,206,30,6); dat(f,chuanh('SAVVY',60,W),628,234,108,4); dat(f,H,588,372,18,0)
    return tachnen(f.clip(0,255).astype(np.uint8),g)
def cat(o,x0,x1):
    c=o[:,2*x0:2*x1]; a=c[...,3]>60; k,l,st,_=cv2.connectedComponentsWithStats(a.astype(np.uint8)); i=1+np.argmax(st[1:,4]); c=c.copy(); c[...,3]*=cv2.dilate((l==i).astype(np.uint8),np.ones((3,3))); ys,xs=np.where(l==i); return c[max(0,ys.min()-3):ys.max()+4,max(0,xs.min()-3):xs.max()+4]
if __name__=='__main__':
    a=tachnen(lam()); b=tachnen(B(),cv2.resize(cv2.imread('/tmp/w/nhoB.png'),None,fx=2,fy=2,interpolation=4)); R={'ota':cat(a,20,344),'ron':cat(a,270,551) if 0 else None}
    a2=a.copy(); a2[2*530:,2*530:,3]*=0; a2[:,2*549:,3]*=0; R['ron']=cat(a2,270,560)
    a3=a.copy(); a3[960:,:2*156]=0; R['ota']=cat(a3,20,342)
    for k,x0,x1 in (('kou',40,300),('tam',320,440),('rau',434,720),('chan',676,980)): R[k]=cat(b,x0,x1)
    c=C(); R['xoa']=cat(c,500,760); R['trong']=cat(c,55,220)
    R['bou']=cv2.imread('bnho.png',-1).astype(np.float32)
    np.savez('nguoi.npz',**R)
    g=np.float32([84,150,84]); H=700; L=[]
    for k,c in R.items():
        s=H*.55/800 if 0 else .75; c=cv2.resize(c,None,fx=s,fy=s,interpolation=3); t=np.zeros((820,c.shape[1]+10,3),np.float32)+g; h=min(820,c.shape[0]); al=c[-h:,:,3:]/255; t[820-h:,5:-5]=t[820-h:,5:-5]*(1-al)+c[-h:,:,:3]*al; L.append(t); print(k,c.shape)
    cv2.imwrite('z.jpg',np.hstack(L).clip(0,255))
