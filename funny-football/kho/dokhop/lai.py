"""The joints of a real man (do.npz) -> a movement our puppets can run:   python3 lai.py do.npz                      list of the men: speed, steps, how sharp
  python3 lai.py do.npz man out.npz [height in metres]   -> plan piece ('phim','out.npz') of nguoi.Nguoi, 60 frames a second
Works on what the picture shows: a man seen from the side gives true angles, one who runs towards the camera does not (value 'ngang' under .6)."""
import sys,os,numpy as np; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ma'))
from scipy.signal import savgol_filter
def lay(D,i):
    tr=D['tr']; q=tr[tr[:,1]==i]; k=q[:,0].astype(int); J=q[:,2:].reshape(-1,26,3).astype(float); K=np.arange(k[0],k[-1]+1); Z=np.zeros((len(K),26,3))
    for j in range(26):                                                                                # a joint that is hardly seen is taken from the frames around it
        g=J[:,j,2]>.3; g=g if g.sum()>3 else np.ones(len(k),bool)
        for a in (0,1): v=J[g,j,a]; m=np.array([np.median(v[max(0,n-2):n+3]) for n in range(len(v))]); s=np.median(abs(v-m))+1.; v=np.where(abs(v-m)>4*s,m,v); Z[:,j,a]=np.interp(K,k[g],v)
        Z[:,j,2]=np.interp(K,k,J[:,j,2])
    n=min(9,len(K)//2*2-1)
    if n>=5: Z[...,:2]=savgol_filter(Z[...,:2],n,3 if n>5 else 2,axis=0)
    return K,Z
def world(D,K,P):
    """where a point is, with the camera's movement taken out (pixels of the middle frame of his run)"""
    m=np.linalg.inv(D['H'][K[len(K)//2]]); R=[]
    for k,p in zip(K,P): g=m@D['H'][k]@np.array([*p,1]); R.append(g[:2]/g[2])
    return np.array(R)
def so(D,i,cao=1.80):
    K,Z=lay(D,i); fps=float(D['fps']); up=np.median(np.hypot(*(Z[:,18,:2]-Z[:,19,:2]).T)); leg=np.median([np.hypot(*(Z[:,a,:2]-Z[:,b,:2]).T) for a,b in((11,13),(12,14))])+np.median([np.hypot(*(Z[:,a,:2]-Z[:,b,:2]).T) for a,b in((13,15),(14,16))])
    px=(up+leg)/(.80*1.0)/cao                                                                          # pixels in a metre: neck to ankle is .80 of a man
    W=world(D,K,Z[:,19,:2]); n=min(15,len(K)//2*2-1); V=savgol_filter(W,n,2,deriv=1,axis=0)*fps/px if n>=5 else np.gradient(W,axis=0)*fps/px; return K,Z,px,W,V
def bang(D,i,cao=1.80):
    """-> table M for nguoi.py, and what was measured"""
    K,Z,px,W,V=so(D,i,cao); fps=float(D['fps']); f=1 if np.median(V[:,0])>=0 else -1; an=lambda a,b:np.degrees(np.unwrap(np.arctan2((Z[:,b,0]-Z[:,a,0])*f,Z[:,b,1]-Z[:,a,1]))); R,L=('R','L')
    if f<0: R,L='L','R'                                                                                # our man runs to the right: for one who runs left the near side is his other side
    C={}; C['trunk']=-an(19,18)%360-180; C['trunk']=np.where(C['trunk']>180,C['trunk']-360,C['trunk']); C['trunk']*=1; h=an(18,17); C['head']=((-h%360-180+180)%360-180)-C['trunk']; g={}
    for s,o in ((R,1),(L,0)):
        C[s+'T']=an(11+o,13+o); C[s+'S']=an(13+o,15+o); C[s+'U']=an(5+o,7+o); C[s+'O']=an(7+o,9+o); C[s+'F']=np.degrees(np.arctan2(Z[:,20+o,1]-Z[:,24+o,1],np.maximum(1e-3,(Z[:,20+o,0]-Z[:,24+o,0])*f)))
        w=world(D,K,Z[:,15+o,:2]); g[s]=np.hypot(*np.gradient(w,axis=0).T)*fps/px
    for a in C: C[a]=C[a]-360*np.round(np.median(C[a])/360)
    v=np.hypot(*V.T); on={s:(g[s]<np.maximum(.42*v,.7)) for s in 'RL'}; low={s:Z[:,15+o,1] for s,o in ((R,1),(L,0))}
    both=on['R']&on['L']&(v>4); on['R']&=~(both&(low['R']<low['L'])); on['L']&=~(both&(low['L']<=low['R']))
    for q in 'RL':                                                                                     # what no leg or elbow can do is a misread joint
        C[q+'S']=C[q+'T']-np.clip(C[q+'T']-C[q+'S'],2,148); C[q+'O']=C[q+'U']+np.clip(C[q+'O']-C[q+'U'],5,140); C[q+'T']=np.clip(C[q+'T'],-50,115); C[q+'S']=np.clip(C[q+'S'],-140,80)
    for s in 'RL':                                                                                     # a foot can stay down only while the body passes over it, about a metre
        e=np.flatnonzero(np.diff(np.r_[0,on[s].astype(int),0]))
        for a,b in zip(e[::2],e[1::2]):
            most=max(2,int(round(1.0/max(v[a:b].mean(),.1)*fps)))
            if b-a>most: m=a+(b-a-most)//2; on[s][a:b]=False; on[s][m:m+most]=True
    from nguoi import IX; t=np.arange(len(K))/fps; T=np.arange(0,t[-1],1/60); M=np.zeros((len(T),len(IX)),'f4')
    from scipy.interpolate import CubicSpline
    for a in C: M[:,IX[a]]=CubicSpline(t,C[a])(T)
    sw=(Z[:,6,0]-Z[:,5,0])*f/px/cao; M[:,IX['tw']]=np.interp(T,t,np.clip((sw-np.median(sw))/.14,-1,1)*15)*(1 if f>0 else -1); M[:,IX['v']]=np.interp(T,t,v)/(.742*cao/1.80)
    for s in 'RL': M[:,IX['C'+s]]=np.interp(T,t,on[s].astype(float))>.5
    st=sum(int((np.diff(on[s].astype(int))==1).sum()) for s in 'RL'); side=float(np.median(abs(V[:,0])/np.maximum(v,.1))); return M,dict(v=float(np.median(v)),vmax=float(np.percentile(v,95)),buoc=st/max(t[-1],.1),px=px*cao,ngang=side,diem=float(Z[:,5:17,2].mean()),huong='phai' if f>0 else 'trai',giay=float(t[-1]))
if __name__=='__main__':
    D=np.load(sys.argv[1]); tr=D['tr']
    if len(sys.argv)<4:
        for i in np.unique(tr[:,1]):
            if (tr[:,1]==i).sum()>=20: M,q=bang(D,i); print(int(i),' '.join(f'{a} {b:.2f}' if isinstance(b,float) else f'{a} {b}' for a,b in q.items()))
    else: M,q=bang(D,float(sys.argv[2]),float(sys.argv[4]) if len(sys.argv)>4 else 1.80); np.savez(sys.argv[3],M=M); print(q)
