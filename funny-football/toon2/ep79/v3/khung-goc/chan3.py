import cv2,numpy as np
W,H=1080,1920
d=np.load('/tmp/v8/chanlop.npz'); n,z,am,bm=d['n'],d['z'],d['am'],d['bm']
def lau(z,m,w=9,t=16):
    g=cv2.cvtColor(z,cv2.COLOR_BGR2GRAY); th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,cv2.getStructuringElement(2,(w,w)))
    s=cv2.dilate(((th>t)&(m>0)).astype(np.uint8),np.ones((3,3)))
    # chi cham nho
    k,l,st,_=cv2.connectedComponentsWithStats(s); keep=[i for i in range(1,k) if st[i][4]<150]; s=np.isin(l,keep).astype(np.uint8)
    return cv2.inpaint(z,s,4,cv2.INPAINT_TELEA)
hs=cv2.cvtColor(z,cv2.COLOR_BGR2HSV); tat=((hs[...,0]>15)&(hs[...,0]<32)&(hs[...,1]>110)).astype(np.uint8)
z=lau(z,cv2.dilate(tat,np.ones((5,5)))); z=lau(z,cv2.erode(bm.astype(np.uint8),np.ones((9,9))),9,22)
da=((hs[...,0]<14)&(np.arange(H)[:,None]>1640)&(am>.5)).astype(np.uint8); da=cv2.erode(cv2.morphologyEx(da,cv2.MORPH_CLOSE,np.ones((15,15))),np.ones((9,9)))
gg=cv2.cvtColor(z,cv2.COLOR_BGR2GRAY); s_=(np.maximum(cv2.morphologyEx(gg,cv2.MORPH_BLACKHAT,np.ones((13,13))),cv2.morphologyEx(gg,cv2.MORPH_TOPHAT,np.ones((13,13))))>16).astype(np.uint8)&da
k,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(s_,np.ones((3,3)))); s_=np.isin(l,[i for i in range(1,k) if st[i][4]<420]).astype(np.uint8); z=cv2.inpaint(z,s_,6,cv2.INPAINT_TELEA)
def tron(c):
    # . hai mep trai/phai cua cang chan theo tung hang (y>1010)
    ys=np.arange(1010,H); L=np.array([np.argmax(c[y]>.5) for y in ys],float); R=np.array([W-1-np.argmax(c[y][::-1]>.5) for y in ys],float)
    f=lambda v:cv2.GaussianBlur(cv2.copyMakeBorder(v[:,None].astype(np.float32),60,60,0,0,cv2.BORDER_REFLECT_101),(1,0),16 if False else 14,sigmaY=14)[60:-60,0] if False else np.convolve(np.pad(v,40,mode='reflect',reflect_type='odd'),np.hanning(81)/np.hanning(81).sum(),'valid')
    L,R=f(L),f(R); o=c.copy(); x=np.arange(W)[None]; w=np.clip((ys-1010)/40,0,1)[:,None]
    nw=np.clip(x-L[:,None]+.5,0,1)*np.clip(R[:,None]-x+.5,0,1); o[1010:]=c[1010:]*(1-w)+nw*w; return o.astype(np.float32)
# chan
bn=cv2.dilate((bm>.3).astype(np.uint8),np.ones((9,9)))
c=((am>.5)&(bn==0)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(13,13))); c0=((am>.5)&(bn==0)).astype(np.uint8); c0[440:575,511:]=0; cv2.fillPoly(c0,[np.array([[511,575],[404,905],[408,1010],[700,1010],[700,440],[511,440]])],0); c0[:, :]=np.where(np.arange(H)[:,None]<1000,c0,c)
k,l,st,_=cv2.connectedComponentsWithStats(c0); c=(l==1+np.argmax(st[1:,4])).astype(np.float32)
c=cv2.GaussianBlur(c,(0,0),1); c=np.where(np.arange(H)[:,None]>1000,c,cv2.GaussianBlur((l==1+np.argmax(st[1:,4])).astype(np.float32),(0,0),4)); ca=tron(np.clip((c-.5)*4+.5,0,1)); c=.5+(ca-.5)/4
vien=np.clip((c-.5)*4+.5,0,1)-np.clip((cv2.erode(ca,cv2.getStructuringElement(2,(15,15)))),0,1); vien=cv2.GaussianBlur(np.clip(vien,0,1),(0,0),.8)
chan=z*(1-vien[...,None])+np.array([14,12,16])*vien[...,None]
z[900:935,378:412]=np.where((cv2.cvtColor(z[900:935,378:412],cv2.COLOR_BGR2HSV)[...,:1]<34)&(cv2.cvtColor(z[900:935,378:412],cv2.COLOR_BGR2HSV)[...,1:2]>60),np.array([14,12,16]),z[900:935,378:412]).astype(np.uint8)
def bong(tam,bep=1.,goc=0.,quay=0.,ty=1.):
    """bong dat tam moi, bep theo huong goc (do)"""
    c0=np.array([775.5,552.]); 
    R=lambda t:np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
    t=np.radians(goc); A=R(t)@np.diag([bep,1/np.sqrt(bep)])@R(-t)@R(np.radians(quay))*ty; M=np.hstack([A,(np.array(tam)-A@c0)[:,None]])
    Z=2; T=np.diag([Z,Z,1.])@np.vstack([M,[0,0,1]]); v=cv2.warpAffine(z,T[:2],(W*Z,H*Z),flags=cv2.INTER_CUBIC).astype(np.float32); e=np.zeros((H*Z,W*Z),np.float32); r=e.copy()
    g=np.linspace(0,2*np.pi,241); pt=lambda R:((A@(np.stack([np.cos(g),np.sin(g)])*R)).T+np.array(tam))*Z
    cv2.fillPoly(e,[np.round(pt(256)*16).astype(np.int32)],1.,cv2.LINE_AA,4); cv2.fillPoly(r,[np.round(pt(247)*16).astype(np.int32)],1.,cv2.LINE_AA,4)
    v=v*r[...,None]+np.array([14,12,16])*(1-r[...,None]); f=lambda q:cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA)
    return f(v),np.clip(f(e),0,1)[...,None]
def khung(tam=(676,742),bep=.95,goc=180-10,cham=1.,quay=-20):
    o=n.astype(np.float32); o=o*(1-ca[...,None])+chan*ca[...,None]
    b,e=bong(tam,bep,goc,quay)
    sh=np.roll(cv2.GaussianBlur(e[...,0],(0,0),16),(14,-20),(0,1))*.62*cham; o*=1-(sh*ca)[...,None]
    return (o*(1-e)+b*e).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    o=khung()
    rng=np.random.default_rng(7)
    for _ in range(9):
        x,y,g,l=rng.integers(90,480),rng.integers(280,640),rng.uniform(0,3.1),rng.integers(9,20)
        if ca[y,x]>0: continue
        p=np.array([[x,y],[x+l*np.cos(g)-3,y+l*np.sin(g)],[x+1.8*l*np.cos(g+.2),y+1.8*l*np.sin(g+.2)],[x+l*np.cos(g)+3,y+l*np.sin(g)+3]],np.int32); cv2.fillPoly(o,[p],(110,235,170),cv2.LINE_AA); cv2.polylines(o,[p],True,(20,50,24),2,cv2.LINE_AA)
    cv2.imwrite('/tmp/v8/goc/K6-4b.png',o)
    r=lambda i:cv2.resize(i,(540,960),interpolation=cv2.INTER_AREA)
    cv2.imwrite('/tmp/v8/z.jpg',np.hstack([r(cv2.imread('/tmp/v8/goc/K6-2q.png')),r(o)]))
