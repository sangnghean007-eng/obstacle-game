"""Uốn MỘT tranh toàn thân theo xương rồi nối hai tranh khác dáng: xương chạy mềm từ dáng A sang dáng B, nửa đầu dùng tranh A uốn theo, nửa sau dùng tranh B uốn theo. Không trộn mờ, không cắt mảnh.
Tranh(png, khop) ; khop: tên -> (x,y) điểm ảnh gốc. Tên: H hông giữa(tự tính) N cổ D đầu | sG eG wG gG (tay gần) sX.. (tay xa) | hG kG aG tG (chân gần) hX kX aX tX (chân xa)
dang(t, [(giây, tranh)...], pm) -> (rgba nhân sẵn alpha, gốc hông); xem ham Chuoi"""
import cv2,numpy as np
XG=[('H','N'),('N','D'),('sG','eG'),('eG','wG'),('wG','gG'),('sX','eX'),('eX','wX'),('wX','gX'),('hG','kG'),('kG','aG'),('aG','tG'),('hX','kX'),('kX','aX'),('aX','tX')]
CHA={'N':'H','D':'N','sG':'N','eG':'sG','wG':'eG','gG':'wG','sX':'N','eX':'sX','wX':'eX','gX':'wX','hG':'H','kG':'hG','aG':'kG','tG':'aG','hX':'H','kX':'hX','aX':'kX','tX':'aX'}
THU=['H','N','D','sG','eG','wG','gG','sX','eX','wX','gX','hG','kG','aG','tG','hX','kX','aX','tX']
BK=dict(zip(range(14),[.11,.085,.045,.04,.04,.045,.04,.04,.07,.045,.05,.07,.045,.05]))          # bán kính xương, theo mét
muot=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
class Tranh:
    def __init__(s,anh,khop,pm,cung=11.,G=6,lat=False,le=60,thutu=((5,6,7),(11,12,13),(8,9,10),(0,1),(2,3,4)),bk={}):
        a=(cv2.imread(anh,-1) if isinstance(anh,str) else anh).astype(np.float32); K={k:np.array(v,float) for k,v in khop.items()}
        if lat: a=a[:,::-1].copy(); K={k:np.array((a.shape[1]-1-v[0],v[1])) for k,v in K.items()}
        a=np.dstack([a[...,:3]*a[...,3:]/255,a[...,3:]]); s.im=cv2.copyMakeBorder(a,le,le,le,le,cv2.BORDER_CONSTANT); K={k:v+le for k,v in K.items()}; K['H']=(K['hG']+K['hX'])/2; s.K=K; s.pm=pm; s.le=le; s.h,s.w=s.im.shape[:2]
        ys,xs=np.mgrid[0:s.h+G:G,0:s.w+G:G].astype(np.float32); P=np.stack([xs,ys],-1); D=[]
        for i,(u,v) in enumerate(XG):
            u,v=K[u],K[v]; d=v-u; q=np.clip(((P-u)@d)/(d@d+1e-6),0,1); D.append(np.hypot(*np.moveaxis(P-u-q[...,None]*d,-1,0))/(bk.get(i,BK[i])*pm))
        D=np.stack(D,-1); w=np.exp(-cung*(D-D.min(-1,keepdims=True))); w/=w.sum(-1,keepdims=True); w=cv2.GaussianBlur(w,(0,0),1.3); s.W=(w/w.sum(-1,keepdims=True)).astype(np.float32); s.P=P
        al=cv2.dilate((s.im[...,3]>2).astype(np.uint8),np.ones((2*G+1,2*G+1))); gh,gw=xs.shape; I=np.arange(gh*gw).reshape(gh,gw); a_,b_,c_,d_=[q.ravel() for q in(I[:-1,:-1],I[:-1,1:],I[1:,:-1],I[1:,1:])]; T=np.r_[np.c_[a_,b_,c_],np.c_[b_,d_,c_]]; on=al[np.clip(ys,0,s.h-1).astype(int),np.clip(xs,0,s.w-1).astype(int)].ravel()>0; T=T[on[T].any(1)]; wt=s.W.reshape(-1,14)[T].sum(1); L=np.argmax(np.stack([wt[:,list(g)].sum(1) for g in thutu],1),1); s.L=[T[L==i] for i in range(len(thutu))]; s.T=T
    def goc(s):                                                             # xương -> góc, dài theo mét
        return {c:(np.arctan2(*(s.K[c]-s.K[p])[::-1]),np.hypot(*(s.K[c]-s.K[p]))/s.pm) for c,p in CHA.items()}
    def uon(s,Q,pm):                                                        # Q: khớp đích (px). Trả ảnh cùng lưới, thu hẹp hộp
        V=np.zeros_like(s.P)
        for i,(u,v) in enumerate(XG):
            a0,a1=s.K[u],s.K[v]; b0,b1=Q[u],Q[v]; da,db=a1-a0,b1-b0; g=np.arctan2(db[1],db[0])-np.arctan2(da[1],da[0]); f=pm/s.pm; l=np.hypot(*db)/max(1e-6,np.hypot(*da)); e=da/np.hypot(*da); M=np.eye(2)*f+(l-f)*np.outer(e,e); R=np.array([[np.cos(g),-np.sin(g)],[np.sin(g),np.cos(g)]])@M; V+=s.W[...,i:i+1]*((s.P-a0)@R.T+b0).astype(np.float32)
        return V
from numba import njit
@njit(cache=True)
def rast(V,W,T,h,w):
    m=np.full((h,w,2),-9.0,np.float32)
    for q in range(len(T)):
        a,b,c=T[q]; x0,y0=V[a]; x1,y1=V[b]; x2,y2=V[c]; d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(d)<1e-6: continue
        for y in range(max(0,int(np.floor(min(y0,y1,y2)))),min(h,int(np.ceil(max(y0,y1,y2)))+1)):
            for x in range(max(0,int(np.floor(min(x0,x1,x2)))),min(w,int(np.ceil(max(x0,x1,x2)))+1)):
                u=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d; v=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d
                if u>=-1e-4 and v>=-1e-4 and u+v<=1.0001: m[y,x,0]=W[a,0]+u*(W[b,0]-W[a,0])+v*(W[c,0]-W[a,0]); m[y,x,1]=W[a,1]+u*(W[b,1]-W[a,1])+v*(W[c,1]-W[a,1])
    return m
def tron(A,B,k):                                                            # trộn hai bộ góc theo đường ngắn
    O={}
    for c in A: d=(B[c][0]-A[c][0]+np.pi)%(2*np.pi)-np.pi; O[c]=(A[c][0]+d*k,A[c][1]+(B[c][1]-A[c][1])*k)
    return O
def dungxuong(G,goc,pm,them=None):
    Q={'H':np.array(goc,float)}
    for c in THU[1:]:
        a,l=G[c]; h=(them or {}).get(c,0); h,f=h if isinstance(h,tuple) else (h,1.); a=a+np.deg2rad(h); l=l*f; Q[c]=Q[CHA[c]]+l*pm*np.array((np.cos(a),np.sin(a)))
    return Q
class Chuoi:
    """moc: [(giây, tranh, cách)] cách: 'm' mềm hai đầu, 'n' nhanh dần, 'c' chậm dần. neo: hàm t -> tên khớp giữ trên cỏ hoặc None; them: hàm t -> {khớp: độ thêm}"""
    def __init__(s,moc,them=None): s.moc=moc; s.them=them or (lambda t:{}); s.G=[m[1].goc() for m in moc]
    def xuong(s,t):
        M=s.moc
        if t<=M[0][0]: return M[0][1],s.G[0]
        for i in range(len(M)-1):
            a,b=M[i],M[i+1]
            if t<=b[0]:
                k=(t-a[0])/(b[0]-a[0]); c=b[2] if len(b)>2 else 'm'; k={'m':k*k*(3-2*k),'n':k*k,'c':1-(1-k)**2,'t':k}[c]; return (a[1] if k<(b[3] if len(b)>3 else .5) else b[1]),tron(s.G[i],s.G[i+1],k)
        return M[-1][1],s.G[-1]
    def ve(s,O,t,pm,dat,cam=None):                                          # dat: dict(khop=tên, xy=(x,y)) đặt khớp ấy đúng chỗ trên khung; hoặc {'H':(x,y)}
        T,G=s.xuong(t); Q=dungxuong(G,(0,0),pm,s.them(t)); (k,xy),=dat.items(); d=np.array(xy,float)-Q[k]; Q={a:b+d for a,b in Q.items()}; ve(O,T,Q,pm); return Q
CANG=6.
def ve(O,T,Q,pm):
    if hasattr(T,'phu'):
        for q in T.phu: ve(O,q,Q,pm)
        return
    V=T.uon(Q,pm).reshape(-1,2); U=V[np.unique(T.T)]; H,W=O.shape[:2]; x0,y0=np.maximum(0,np.floor(U.min(0)-2)).astype(int); x1,y1=np.ceil(U.max(0)+2).astype(int); x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0: return
    f=pm/T.pm; src=T.im if f>.75 else cv2.GaussianBlur(T.im,(0,0),.36/f); R=O[y0:y1,x0:x1]; A=np.zeros((y1-y0,x1-x0,4),np.float32)
    for L in T.L:
        if not len(L): continue
        L=L[np.argsort((T.W.reshape(-1,14)[L].mean(1)*(np.arange(14)+(np.arange(14)==8)*0)).sum(1),kind='stable')]                # bắp tay trước, cẳng tay và bàn tay đè lên
        a,b,c=[V[L[:,i]] for i in(0,1,2)]; lat=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(b[:,1]-a[:,1]); r0=T.P.reshape(-1,2); a,b,c=[r0[L[:,i]] for i in(0,1,2)]; g0=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(b[:,1]-a[:,1]); xau=(lat*np.sign(g0)<abs(g0)*f*f*.08); L=np.r_[L[xau],L[~xau]]; e=np.stack([np.linalg.norm(V[L[:,i]]-V[L[:,(i+1)%3]],axis=1)/(np.linalg.norm(r0[L[:,i]]-r0[L[:,(i+1)%3]],axis=1)*f) for i in(0,1,2)],1).max(1); wt=T.W.reshape(-1,14)[L][:,:,[3,4,6,7]].sum(2).mean(1); L=L[(e<CANG)|(wt<.3)]                # bỏ tam giác bị kéo quá mức (tránh vệt rách)
        m=rast(V-np.float32([x0,y0]),T.P.reshape(-1,2),L,y1-y0,x1-x0); p=cv2.remap(src,m[...,0],m[...,1],cv2.INTER_LINEAR if f<1.3 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).clip(0,255); A=A*(1-p[...,3:]/255)+p
    R[:]=R*(1-A[...,3:]/255)+A[...,:R.shape[2]]
def xemkhop(T):
    a=T.im; v=(a[...,:3]+np.array((70,150,110))*(1-a[...,3:]/255)).astype(np.uint8).copy()
    for u,w in XG: cv2.line(v,tuple(int(q) for q in T.K[u]),tuple(int(q) for q in T.K[w]),(255,0,255),3)
    for k,q in T.K.items(): cv2.circle(v,tuple(int(z) for z in q),5,(0,255,255),-1); cv2.putText(v,k,tuple(int(z)+5 for z in q),0,.6,(255,255,0),2)
    return v

def tach_tay(T,x0,x1,y1):                                                    # tay giơ cạnh đầu: vùng ngoài x0..x1 phía trên y1 không dính đầu, thân
    P=T.P-60 if T.K['N'][0]>0 and T.le else T.P
    m=((P[...,0]<x0)|(P[...,0]>x1))&(P[...,1]<y1); W=T.W.copy(); W[m,0:2]=0; W[m,8:]=0; W[(P[...,0]<x0)&m,2:5]=0; W[(P[...,0]>x1)&m,5:8]=0; T.W=(W/np.maximum(W.sum(-1,keepdims=True),1e-9)).astype(np.float32); return T

def tay_roi(T,x0,x1,y1,thutu=((11,12,13),(8,9,10),(0,1),(5,),(2,))):
    """hai cánh tay trần thành lớp riêng: thân và tay áo không dính cẳng tay, tay không dính thân. x0,x1,y1: vùng có tay trần trên ảnh gốc"""
    im=T.im; le=T.le; al=np.maximum(im[...,3:],1)/255; h=cv2.cvtColor((im[...,:3]/al).clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); Y,X=np.mgrid[0:T.h,0:T.w]; X=X-le; Y=Y-le; vung=((X<x0)|(X>x1))&(Y<y1)&(Y>=-le)
    da=(((h[...,0]<24)|(h[...,0]>172))&(h[...,1]>45)&(h[...,2]>85)&(im[...,3]>60)&vung).astype(np.uint8); da=cv2.morphologyEx(da,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(da); da=np.isin(l,[i for i in range(1,n) if st[i,4]>3000]).astype(np.uint8)
    dam=(im[...,3]>5)&(h[...,2]<95)|(im[...,3]<=200); xa=cv2.dilate(da,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)))>0; m=(da>0)|(xa&dam&vung); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None]; chi=cv2.dilate(da,np.ones((3,3),np.uint8)); than=1-cv2.GaussianBlur(((da>0)|(xa&dam&vung&~(cv2.dilate(((h[...,0]>95)&(h[...,0]<130)&(h[...,1]>80)&(im[...,3]>200)).astype(np.uint8),np.ones((13,13),np.uint8))>0))).astype(np.float32),(0,0),.7)[...,None]
    R=[]
    for anh,bo in ((im*than,[3,4,6,7]),(im*m,[0,1]+list(range(8,14)))):
        q=T.__class__.__new__(T.__class__); q.__dict__=dict(T.__dict__); q.im=anh; W=T.W.copy(); W[...,bo]=0
        if bo[0]==0: gan=np.argmin(np.abs(np.stack([T.P[...,0]-le-T.K['sX'][0]+le,T.P[...,0]-T.K['sG'][0]],-1)),-1); W[gan==0,2:5]=0; W[gan==1,5:8]=0; t0=W.sum(-1)<1e-6; W[t0&(gan==0),5]=1; W[t0&(gan==1),2]=1
        s_=W.sum(-1,keepdims=True); W=np.where(s_>1e-7,W/np.maximum(s_,1e-7),np.eye(14,dtype=np.float32)[0]); q.W=W.astype(np.float32)
        TT=T.T; on=anh[...,3][np.clip(T.P[...,1],0,T.h-1).astype(int),np.clip(T.P[...,0],0,T.w-1).astype(int)]; al2=cv2.dilate((anh[...,3]>2).astype(np.uint8),np.ones((13,13),np.uint8)); on=al2[np.clip(T.P[...,1],0,T.h-1).astype(int),np.clip(T.P[...,0],0,T.w-1).astype(int)].ravel()>0; TT=TT[on[TT].any(1)]; tt=((11,12,13),(8,9,10),(5,),(2,),(0,1)) if bo[0]==3 else ((5,6,7),(2,3,4)); wt=q.W.reshape(-1,14)[TT].sum(1); L=np.argmax(np.stack([wt[:,list(g)].sum(1) for g in tt],1),1); q.L=[TT[L==i] for i in range(len(tt))]; q.T=TT; R.append(q)
    T.phu=R; return T
