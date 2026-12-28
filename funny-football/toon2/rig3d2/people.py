"""Player = skin body + kit pieces, all vertices sharing one skinning space."""
from motion import *
from collections import defaultdict
V0,VT,F,FT,G=load();W0=weights()
def sub(faces,V,W,keep):
    ids=np.where(keep)[0];m=-np.ones(len(V),int);fs=[f for f in faces if keep[f].all()]
    ids=np.array(sorted({i for f in fs for i in f}));m[ids]=np.arange(len(ids))
    return V[ids].copy(),W[ids].copy(),[[m[i] for i in f] for f in fs]
def cutsub(faces,V,W,val,lim,ax_):
    """faces with any vertex inside every limit; vertices beyond a limit are slid back onto it (clean hems)"""
    ok=np.ones(len(V),bool)
    for v,l in zip(val,lim):ok&=v<=l
    fs=[f for f in faces if ok[f].any()];ids=np.array(sorted({i for f in fs for i in f}));m=-np.ones(len(V),int);m[ids]=np.arange(len(ids));P=V[ids].copy()
    for v,l,a in zip(val,lim,ax_):
        e=np.maximum(v[ids]-(l if np.ndim(l)==0 else l[ids]),0);P-=e[:,None]*(a if np.ndim(a)==1 else a[ids])
    return P,W[ids].copy(),[[m[i] for i in f] for f in fs]
def subdiv(V,W,F,smooth=True):
    """one Catmull-Clark style split, weights carried along"""
    X=np.hstack([V,W]);E={};nv=[x for x in X];ef=defaultdict(int)
    for f in F:
        for a,b in zip(f,f[1:]+f[:1]):ef[min(a,b),max(a,b)]+=1
    for (a,b) in ef:E[a,b]=len(nv);nv.append((X[a]+X[b])/2)
    out=[]
    for f in F:
        c=len(nv);nv.append(X[f].mean(0));n=len(f)
        for k in range(n):
            a,b,p=f[k],f[(k+1)%n],f[k-1];out.append([a,E[min(a,b),max(a,b)],c,E[min(a,p),max(a,p)]])
    X=np.array(nv);return X[:,:3],X[:,3:],out
def adj(F,n):
    import scipy.sparse as sp
    e=np.array([(a,b) for f in F for a,b in zip(f,f[1:]+f[:1])]);A=sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n));A=((A+A.T)>0).astype(float).tocsr()
    return sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
def boundary(F,n):
    c=defaultdict(int)
    for f in F:
        for a,b in zip(f,f[1:]+f[:1]):c[min(a,b),max(a,b)]+=1
    b=np.zeros(n,bool)
    for (x,y),k in c.items():
        if k==1:b[[x,y]]=1
    return b
def normals(V,F):
    N=np.zeros_like(V)
    for f in F:
        n=np.cross(V[f[2]]-V[f[0]],V[f[3%len(f)]]-V[f[1]]);N[f]+=n
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
def laplace(V,F,k,w=.5,lock=None):
    A=adj(F,len(V));V=V.copy()
    for _ in range(k):
        X=V+(A@V-V)*w
        if lock is not None:X[lock]=V[lock]
        V=X
    return V
def taubin(V,F,k,lock):
    A=adj(F,len(V));V=V.copy();fr=~lock
    for _ in range(k):
        for w in(.55,-.50):X=V+(A@V-V)*w;V[fr]=X[fr]
    return V
def T(*l):
    d=0
    for n,k in l:d=d+k*target(n)
    return d
class Player:
    def __init__(s,kind,head=1.75):
        s.kind=kind;V=V0+T(('macrodetails/caucasian-male-young',1),('macrodetails/universal-male-young-maxmuscle-averageweight',1. if kind=='por' else .55))
        if kind=='eng':V=V+T(('macrodetails/universal-male-young-maxmuscle-maxweight',.45))
        s.J=J=joints(V,F,G);s.base=V
        tf=[F[i] for i in np.where(G=='helper-tights')[0]];x,z=V[:,0],V[:,2]
        def t(n,P=V):
            a,b=J[n,'head'],J[n,'tail'];d=b-a;return (P-a)@d/(d@d)
        s.t=t
        armW=lambda W,sd:sum(W[:,ORD.index(sd+n)] for n in('Arm','ForeArm','Hand','FingerBase','HandFinger1'))+W[:,ORD.index(sd[0]+'Thumb')]
        s.pieces={}
        # ---- shirt
        ta=np.where(x>0,t('LeftArm'),t('RightArm'));arm=np.where(x>0,armW(W0,'Left'),armW(W0,'Right'))>.5
        hip=J['LeftUpLeg','head'][2]
        zc=J['Neck','head'][2]
        aL=(J['LeftArm','tail']-J['LeftArm','head']);AX=np.where(x[:,None]>0,aL,aL*[-1,1,1]);tL=np.where(x[:,None]>0,J['LeftUpLeg','tail']-J['LeftUpLeg','head'],J['RightUpLeg','tail']-J['RightUpLeg','head']);Z=np.array([0,0,1.])
        P,W,Fs=cutsub(tf,V,W0,[-z,z-.55*V[:,1],np.where(arm,ta,0)],[-(hip-.062),zc+.028,.84],[-Z,Z,AX]);P,W,Fs=subdiv(P,W,Fs)
        N=normals(P,Fs);ta=np.where(P[:,0]>0,t('LeftArm',P),t('RightArm',P));aw=np.where(P[:,0]>0,armW(W,'Left'),armW(W,'Right'))
        uv0=P.copy();sl=(aw>.55)&(ta>.12)
        fat=.007 if kind=='eng' else .002;Q=P+N*(.010+fat+(.020+fat)*np.clip(ta,0,1)*aw)[:,None]
        kc=np.clip((P[:,2]-.55*P[:,1]-(zc-.035))/.05,0,1)*(aw<.3);Q-=N*((.008+fat)*kc)[:,None] # snug at the collar
        for q_ in ORD: # the hem hangs from the hips, it does not follow the thighs
            if q_.endswith(('UpLeg','HipJoint','Leg')):W[:,ORD.index('Hips')]+=W[:,ORD.index(q_)];W[:,ORD.index(q_)]=0
        chest=J['Spine1','head'][2]+.02 # hang straight from the chest
        tor=(aw<.3)&(Q[:,2]<chest);ez=np.clip((chest-Q[:,2])/.12,0,1);ez=ez*ez*(3-2*ez);ring=(aw<.3)&(np.abs(Q[:,2]-chest)<.03);c=Q[ring].mean(0)
        th=np.arctan2(Q[:,1]-c[1],Q[:,0]);r=np.hypot(Q[:,1]-c[1],Q[:,0]);o=np.argsort(th[ring]);rr=np.interp(th,th[ring][o],r[ring][o],period=2*np.pi)
        f=np.where(tor,1+ez*(np.maximum(1,rr*(.97+.12*np.clip((chest-Q[:,2])/.35,0,1))/r)-1),1);Q[:,0]*=f;Q[:,1]=c[1]+(Q[:,1]-c[1])*f
        bd=boundary(Fs,len(Q));Q=taubin(Q,Fs,14,bd)
        # atlas: front | back | sleeves
        X=.27;z0,z1=hip-.11,zc+.06
        Nf=normals(uv0,Fs);uv=[]
        for f_ in Fs:
            p=uv0[f_];n=Nf[f_].mean(0)
            if sl[f_].all():
                L=p[:,0].mean()>0;n_='LeftArm' if L else 'RightArm';a,b=J[n_,'head'],J[n_,'tail'];d=(b-a)/np.linalg.norm(b-a);e=np.array([0,1.,0]);u3=np.cross(d,e);q=p-a;ang=np.arctan2(q@e,q@u3);ang=np.where(ang-ang[0]>np.pi,ang-2*np.pi,np.where(ang-ang[0]<-np.pi,ang+2*np.pi,ang))
                u=2/3+(ang/(2*np.pi)+.5)/3*.98+.003;v=np.clip(np.where(True,ta[f_],0)/.85,0,1)*.5;v=(1-v) if L else .5-v
            else:
                fr=n[1]<0;u=(p[:,0]/(2*X)+.5);u=np.clip(u,0.002,.998)/3 if fr else (1-np.clip(u,.002,.998))/3+1/3;v=np.clip((p[:,2]-z0)/(z1-z0),0,1)
            uv.append(np.stack([u,v],-1))
        pin=np.clip((Q[:,2]-(zc-.10))/.05,0,1);s.pieces['shirt']=dict(V=Q,W=W,F=Fs,uv=uv,pin=np.maximum(pin,.0),tex=kind+'shirt',sleeve=sl)
        # ---- shorts
        tl=np.where(x>0,t('LeftUpLeg'),t('RightUpLeg'));nb=(np.abs(x)<.33)&(~arm);tl=np.where(z<hip,tl,0);P,W,Fs=cutsub([f for f in tf if nb[f].all()],V,W0,[z,tl],[hip+.12,.80],[Z,tL]);P,W,Fs=subdiv(P,W,Fs);N=normals(P,Fs);uv0=P.copy()
        tl=np.where(P[:,0]>0,t('LeftUpLeg',P),t('RightUpLeg',P)).clip(0,1);inner=np.clip(-N[:,0]*np.sign(P[:,0]),0,1)
        Q=P+N*(.003+.045*tl*(1-.55*inner))[:,None];bd=boundary(Fs,len(Q));Q=taubin(Q,Fs,12,bd)
        z0,z1=uv0[:,2].min(),uv0[:,2].max();uv=[]
        for f_ in Fs:
            p=uv0[f_];fr=N[f_].mean(0)[1]<0;u=np.clip(p[:,0]/.54+.5,.002,.998);u=u/2 if fr else (1-u)/2+.5;uv.append(np.stack([u,(p[:,2]-z0)/(z1-z0)],-1))
        s.pieces['shorts']=dict(V=Q,W=W,F=Fs,uv=uv,pin=np.clip((Q[:,2]-(hip+.06))/.04,0,1),tex=kind+'shorts')
        # ---- socks, boots
        ank=J['LeftFoot','head'][2];kn=J['LeftLeg','head'][2];top=kn-.085
        P,W,Fs=cutsub([f for f in tf if (z[f]<top+.05).all()],V,W0,[z,-z],[top,-(ank-.03)],[Z,-Z]);P,W,Fs=subdiv(P,W,Fs);N=normals(P,Fs);N[:,2]=0;N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);Q=P+N*.006
        k=np.clip((Q[:,2]-(top-.04))/.01,0,1);Q+=N*(.004*k)[:,None]
        s.pieces['socks']=dict(V=Q,W=W,F=Fs,uv=None,band=top-.045)
        P,W,Fs=cutsub([f for f in tf if (z[f]<ank+.12).all()],V,W0,[z],[ank+.03],[Z]);P,W,Fs=subdiv(P,W,Fs);P=laplace(P,Fs,4);N=normals(P,Fs)
        Q=P+N*np.array([.012,.012,.010]);cen=np.array([J['LeftFoot','head'][0],J['LeftFoot','head'][1]-.03,ank])
        zb=Q[:,2].min();Q[:,2]=np.maximum(Q[:,2],zb+.012)
        y0,y1=Q[:,1].min(),Q[:,1].max();u=(Q[:,1]-y0)/(y1-y0);v=(Q[:,2]-zb)/(ank+.04-zb)
        out=np.sign(P[:,0]);UU=np.stack([1-u,v.clip(0,1)],-1);s.pieces['boots']=dict(V=Q,W=W,F=Fs,uv=[UU[f_] for f_ in Fs],tex=kind+'boot')
        # ---- skin: head+neck, forearms, knees
        ta=np.where(x>0,t('LeftArm'),t('RightArm'));isarm=np.where(x>0,armW(W0,'Left'),armW(W0,'Right'))>.5
        tl=np.where(x>0,t('LeftUpLeg'),t('RightUpLeg'))
        hw=W0[:,ORD.index('Head')]+W0[:,ORD.index('Neck1')]+W0[:,ORD.index('Neck')]
        body=[F[i] for i in np.where(G=='body')[0]]
        s.legs=sub(body,V,W0,(isarm&(ta>.5))|((~isarm)&(tl>.45)&(z>top-.05)&(z<hip-.02)))
        s.headkeep=(z>zc-.085)&(~isarm)&(np.abs(x)<.068+np.clip((z-zc+.015)/.03,0,1)*.06)
        s.head=head
    def hands(s,R):
        for sd,sg in(('Left',1),('Right',-1)):
            for n in ORD:
                if n in(sd+'FingerBase',sd+'HandFinger1'):
                    a=s.J[sd+'Hand','tail']-s.J[sd+'Hand','head']
                    k=.7 if n.endswith('Base') else 1.5
                    # curl about the hand's knuckle axis (thumb side)
                    th=s.J[('L' if sd=='Left' else 'R')+'Thumb','head']-s.J[sd+'Hand','head'];d=a/np.linalg.norm(a);kx=th-(th@d)*d;kx/=np.linalg.norm(kx)
                    R[n]=R[sd+'Hand']*Ro.from_rotvec(kx*-k*sg*s.curl)
            tn=sd[0]+'Thumb';h_=s.J[tn,'tail']-s.J[tn,'head'];R[tn]=R[sd+'Hand']*Ro.from_rotvec(kx*-.75*sg)
        return R
    curl=1.6
