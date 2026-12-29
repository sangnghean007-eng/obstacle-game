"""gắn hình vẽ vào khung xương người thật (số đo 3D): mỗi khúc xoay đúng góc đo, dài ngắn theo phối cảnh đo, bàn chân đứng yên trên cỏ"""
import numpy as np,cv2
from ch import *
from sys import path
MX='/tmp/mx/'; f_=1.5345
class Do:
    """một động tác đo: góc và độ dài chiếu của từng khúc nhìn từ hướng az"""
    KH=dict(than=('Hips','Neck'),dau=('Neck','HeadTop_End'),**{s+k:(d+a,d+b) for s,d in(('T','Left'),('P','Right')) for k,a,b in(('dui','UpLeg','Leg'),('cang','Leg','Foot'),('ban','Foot','ToeBase'),('tay','Arm','ForeArm'),('khuyu','ForeArm','Hand'))})
    def __init__(s,ten,az,lap=False):
        D=np.load(MX+ten+'.npz'); N=[str(x).split(':')[1] for x in D['N']]; P=D['P'].astype(float); I={n:i for i,n in enumerate(N)}; a=np.deg2rad(az); s.lap=lap
        X=P[...,0]*np.cos(a)+P[...,1]*np.sin(a); Z=P[...,2]; s.n=len(P); s.V={}; s.h=Z[:,0]-0.; s.x=X[:,0]; s.J=(X,Z,I)
        for k,(p,q) in s.KH.items(): dx,dz=X[:,I[q]]-X[:,I[p]],Z[:,I[q]]-Z[:,I[p]]; L=np.linalg.norm(P[:,I[q]]-P[:,I[p]],axis=1).mean(); s.V[k]=np.stack([dx/L,-dz/L],1)      # màn hình: y xuống
        s.day=np.minimum.reduce([Z[:,I[k]] for k in('LeftToeBase','RightToeBase','LeftFoot','RightFoot')])
    def at(s,f):
        if s.lap: k=f%(s.n-1); vong=int(f//(s.n-1))
        else: k=float(np.clip(f,0,s.n-1.001)); vong=0
        i=int(k); w=k-i; g=lambda A:A[i]*(1-w)+A[min(i+1,s.n-1)]*w; r={k_:g(v) for k_,v in s.V.items()}; r['h']=float(g(s.h)); r['x']=float(g(s.x)+vong*(s.x[-1]-s.x[0])); return r
def tron(a,b,w): return {k:a[k]*(1-w)+b[k]*w for k in a}
class Khuc:
    def __init__(s,L,a,b,poly,tron=(),mem=1.): im,al,o=L; m=np.zeros(al.shape,'f4'); cv2.fillPoly(m,[np.int32([((x-o[0])*8,(y-o[1])*8) for x,y in poly])],1.,cv2.LINE_AA,3); \
        [cv2.circle(m,(int(x-o[0]),int(y-o[1])),int(r),1.,-1,cv2.LINE_AA) for x,y,r in tron]; m=np.clip(cv2.GaussianBlur(m,(0,0),mem),0,1); \
        s.cat(im,al*m,o); s.a=np.array(a,float); s.b=np.array(b,float); s.L=float(np.hypot(*(s.b-s.a)))
    def cat(s,im,al,o):
        y,x=np.where(al>.01); y0,y1,x0,x1=y.min(),y.max()+1,x.min(),x.max()+1; s.im=im[y0:y1,x0:x1].astype('f4'); s.al=al[y0:y1,x0:x1]; s.o=(o[0]+x0,o[1]+y0)
    def ve(s,F,A,B,ngang=None,doi=1.,sang=1.,nen=None):
        """a->A, b->B; ngang = phóng theo bề ngang; doi=-1 lật"""
        d=np.array(B,float)-A; l=max(np.hypot(*d),1e-3); e=d/l; u=(s.b-s.a)/s.L; sd=l/s.L; sn=ngang if ngang else sd
        S=np.array([[u[0],u[1]],[-u[1],u[0]]]); R=np.array([[e[0],-e[1]],[e[1],e[0]]]); M=R@np.diag([sd,sn*doi])@S; t=np.array(A)-M@(s.a-np.array(s.o))
        h,w=s.al.shape; c=np.array([[0,0],[w,0],[0,h],[w,h]])@M.T+t; x0,y0=np.floor(c.min(0)).astype(int)-1; x1,y1=np.ceil(c.max(0)).astype(int)+2; x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,F.shape[1]),min(y1,F.shape[0])
        if x1<=x0 or y1<=y0: return
        W_=np.float32([[M[0,0],M[0,1],t[0]-x0],[M[1,0],M[1,1],t[1]-y0]]); q=cv2.warpAffine(np.dstack([s.im*s.al[...,None],s.al]),W_,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA if min(sd,sn)<.6 else cv2.INTER_LINEAR)
        if nen is not None and hasattr(s,'mo'):
            g=cv2.warpAffine(s.mo,W_,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); q=q*(1-cv2.erode(nen[y0:y1,x0:x1],np.ones((3,3),'u1'))*(1-g))[...,None]
        F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-q[...,3:])+q[...,:3]*sang
        if nen is not None and not hasattr(s,'mo'): nen[:]=0; nen[y0:y1,x0:x1]=q[...,3]
class Nguoi:
    """bo: các khúc; dai: độ dài thật của từng khúc (điểm nguồn, trước phối cảnh); thutu: xếp trước sau"""
    def __init__(s,bo,dai,hong,vai,thutu,co=None,ngan=.62,ban=None): s.ban=ban; s.bo=bo; s.dai=dai; s.hong=hong; s.vai=vai; s.tt=thutu; s.co=co or {}; s.ngan=ngan
    def khop(s,g,k,bu={}):
        """vị trí khớp (điểm nguồn) quanh hông (0,0); y xuống"""
        J={}; 
        def di(kh,v): 
            l=np.hypot(*v); e=v/max(l,1e-6); l=np.clip(l,s.ngan,1.); 
            if kh in bu: a=np.deg2rad(bu[kh]); e=np.array([e[0]*np.cos(a)-e[1]*np.sin(a),e[0]*np.sin(a)+e[1]*np.cos(a)])
            return e*l*s.dai[kh]*k
        th=g['than']; q_=np.deg2rad(bu.get('than',0.)); th=np.array([th[0]*np.cos(q_)-th[1]*np.sin(q_),th[0]*np.sin(q_)+th[1]*np.cos(q_)]); bu={x:y for x,y in bu.items() if x!='than'}; e=th/np.hypot(*th); a=np.array([-e[1],e[0]]); J['co_']=di('than',th); J['hong']=np.zeros(2)     # trục thân e (lên), a = bên phải hình
        q=J['co_']/(s.dai['than']*k)*1.
        for S in 'TP':
            h=s.hong[S]; J[S+'h']=(a*h[0]+e*h[1])*k; J[S+'g']=J[S+'h']+di(S+'dui',g[S+'dui']); J[S+'c']=J[S+'g']+di(S+'cang',g[S+'cang']); J[S+'n']=J[S+'c']+(di(S+'ban',g[S+'ban']) if not s.ban else np.array(s.ban[S])*k)
            v=s.vai[S]; J[S+'v']=J['co_']+(a*v[0]+e*v[1])*k; J[S+'k']=J[S+'v']+di(S+'tay',g[S+'tay']); J[S+'t']=J[S+'k']+di(S+'khuyu',g[S+'khuyu'])
        J['dau']=J['co_']+di('dau',g['dau']) if 'dau' in s.dai else J['co_']; return J
    def ve(s,F,J,O,k,sang=1.,toi=.86):
        O=np.array(O,float); mo={c[0] for c,p in s.bo.items() if hasattr(p,'mo')}; NEN={c:np.zeros(F.shape[:2],'f4') for c in mo}
        for t in s.tt:
            if callable(t): t(F,J,O,k,sang); continue
            kh,A,B=t[:3]; far=len(t)>3 and t[3]; p=s.bo[kh]; ke=getattr(p,'keo',(0,1)); a_,b_=J[A]+(J[B]-J[A])*ke[0],J[A]+(J[B]-J[A])*ke[1]; p.ve(F,O+a_,O+b_,k*s.co.get(kh,1.),-1. if kh in getattr(s,'lat',()) else 1.,sang*(toi if far else 1.),nen=NEN.get(kh[0]) if kh[1:] in('dui','cang') else None)
