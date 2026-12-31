"""day.py : chuỗi hình vẽ NGUYÊN NGƯỜI thay nhau theo nhịp đo; giữa hai hình chỉ uốn nhẹ (tối đa `lim` độ mỗi khớp).
Bước chân: chân trụ ghim trên cỏ, thân đi theo (root motion)."""
import sys,cv2,numpy as np; sys.path[:0]=['/tmp/v2']; import xuong as _x
from xuong import Tranh,Chuoi,tron,dungxuong,CHA,THU
from khopdang import KH as KD
import pickle as _p; KD.update({n:{k:(float(v[0]),float(v[1])) for k,v in K.items()} for n,K in _p.load(open('/tmp/v2/khde.pkl','rb')).items()})
PM={'LF':525,'DA':470,'DB':515,'DM':515,'NF':462,'V1':338,'V2':400,'L1':403,'L2':467,'L3':506,'K1':478,'K2':390,'N1':338,'N2':400,'N3':400,'N4':380,'N5':381}
_c={}
def TD(n,**k):
    q=(n,repr(k))
    if q not in _c: _c[q]=Tranh(f'/tmp/v2/s/{n}.png',KD[n],PM[n[:2]],le=30,**k)
    return _c[q]
wr=lambda a:(a+np.pi)%(2*np.pi)-np.pi
class Day:
    def __init__(s,moc,lim=12.,limchan=None,them=None,tach=False):
        s.moc=[(m[0],TD(m[1],tach=tach),*m[2:]) for m in moc]; s.G=[m[1].goc() for m in s.moc]; s.lim=np.deg2rad(lim); s.them=them or (lambda t:{}); s.R=None
    def _k(s,t):
        M=s.moc
        if t<=M[0][0]: return 0,0,0.
        for i in range(len(M)-1):
            if t<=M[i+1][0]: return i,i+1,(t-M[i][0])/(M[i+1][0]-M[i][0])
        return len(M)-1,len(M)-1,0.
    def day_du(s,t):                                        # khung xương mượt, không giới hạn: để tính bước chân, độ cao hông
        i,j,k=s._k(t); return tron(s.G[i],s.G[j],k)
    def xuong(s,t):
        i,j,k=s._k(t); a=i if k<.5 else j; G=s.G[a]; F=tron(s.G[i],s.G[j],k); O={}
        for c in G: d=float(np.clip(wr(F[c][0]-G[c][0]),-s.lim,s.lim)); l=float(np.clip(F[c][1]/max(1e-6,G[c][1]),.94,1.06)); O[c]=(G[c][0]+d,G[c][1]*l)
        return s.moc[a][1],O
    def Q(s,t): return dungxuong(s.day_du(t),(0,0),1.,s.them(t))
    def cao(s,t): Q=s.Q(t); return max(max(Q['t'+a][1]+.03,Q['a'+a][1]+.075) for a in 'GX')        # hông cao hơn điểm thấp nhất bấy nhiêu mét
    def buoc(s,tru,t0,t1,dt=1/96):
        """tru(t)->'G'/'X': chân đang trụ. Trả hàm R(t): thân đã đi ngang bao nhiêu mét (phải +)"""
        T=np.arange(t0,t1+dt,dt); R=np.zeros(len(T)); f=lambda q,c:(lambda Q:.5*Q['a'+c][0]+.5*Q['t'+c][0])(s.Q(q))
        for i in range(1,len(T)): c=tru((T[i]+T[i-1])/2); R[i]=R[i-1]+float(np.clip(-(f(T[i],c)-f(T[i-1],c)),.1*dt,4.5*dt))
        g=np.ones(7)/7; R=np.convolve(np.pad(R,3,'edge'),g,'valid'); s.R=lambda t:float(np.interp(t,T,R)); return s.R
    def ve(s,O,t,pm,dat,cam=None):
        T,G=s.xuong(t); Q=dungxuong(G,(0,0),pm,s.them(t)); (k,xy),=dat.items(); d=np.array(xy,float)-Q[k]; Q={a:b+d for a,b in Q.items()}; _x._ve4=None
        bienhinh(O,T,Q,pm); return Q
XG_=[('H','N'),('N','D'),('N','sG'),('N','sX'),('sG','eG'),('eG','wG'),('wG','gG'),('sX','eX'),('eX','wX'),('wX','gX'),('H','hG'),('H','hX'),('hG','kG'),('kG','aG'),('aG','tG'),('hX','kX'),('kX','aX'),('aX','tX')]
def bienhinh(O,T,Q,pm,G=6,sig=.085,mem=.05):
    """nắn cả bức bằng MỘT trường dịch chuyển trơn: không cắt mảnh, nên không thể rách hay lộ khe"""
    f=pm/T.pm; H0=T.K['H']; u=np.linspace(0,1,7)[:,None]; S=np.concatenate([T.K[a]*(1-u)+T.K[b]*u for a,b in XG_]); Dd=np.concatenate([Q[a]*(1-u)+Q[b]*u for a,b in XG_]); R=(S-H0)*f+Q['H']; d=Dd-R
    H,W=O.shape[:2]; e=int(.16*pm); y0,y1,x0,x1=[int(v) for v in(Q['H'][1]-H0[1]*f-e,Q['H'][1]+(T.h-H0[1])*f+e,Q['H'][0]-H0[0]*f-e,Q['H'][0]+(T.w-H0[0])*f+e)]; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1-x0<4 or y1-y0<4: return
    g=max(2,int(G*max(.35,pm/300))); ys,xs=np.mgrid[y0:y1+g:g,x0:x1+g:g].astype(np.float32); r2=(xs[...,None]-Dd[:,0])**2+(ys[...,None]-Dd[:,1])**2; w=np.exp(-(r2-r2.min(-1,keepdims=True))/(2*(sig*pm)**2)); w/=w.sum(-1,keepdims=True); V=np.stack([(w*d[:,0]).sum(-1),(w*d[:,1]).sum(-1)],-1).astype(np.float32); V=cv2.GaussianBlur(V,(0,0),max(.6,mem*pm/g),borderType=cv2.BORDER_REPLICATE)
    gr=max(np.abs(np.gradient(V[...,0],axis=(0,1))).max(),np.abs(np.gradient(V[...,1],axis=(0,1))).max())/g; V*=min(1.,.30/max(gr,1e-6))
    M=np.float32([[1/g,0,0],[0,1/g,0]]); h,w_=y1-y0,x1-x0; gx,gy=np.meshgrid(np.arange(w_,dtype=np.float32)/g,np.arange(h,dtype=np.float32)/g); V=cv2.remap(V,gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    X,Y=np.meshgrid(np.arange(x0,x1,dtype=np.float32),np.arange(y0,y1,dtype=np.float32)); sx=(X-V[...,0]-Q['H'][0])/f+H0[0]; sy=(Y-V[...,1]-Q['H'][1])/f+H0[1]
    q=round(f,2)
    if f<.8:
        if getattr(T,'_mo',(0,))[0]!=q: T._mo=(q,cv2.GaussianBlur(T.im,(0,0),.42/f))
        im=T._mo[1]
    else: im=T.im
    p=cv2.remap(im.astype(np.float32),sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR if f<1.2 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).clip(0,255); a=p[...,3:]/255; O[y0:y1,x0:x1]=O[y0:y1,x0:x1]*(1-a)+p[...,:3]
