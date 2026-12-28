"""One clean looping stride from a CMU take, exaggerated into a sprint, on the MakeHuman bones."""
from body import *
def cycle(path,flip=False,N=48):
    b=BVH(path);nm=[n for n in ORD if n in b.names]
    Q=np.stack([b.R[n].as_quat() for n in nm],1)            # T,J,4 global
    key=[nm.index(n) for n in('LeftUpLeg','LeftLeg','RightUpLeg','RightLeg','LeftArm','RightArm','LeftForeArm','RightForeArm')]
    best=None
    for P in range(64,104):
        for a in range(4,b.n-P-6):
            d=0
            for o in(-4,0,4):
                c=np.abs((Q[a+o][key]*Q[a+P+o][key]).sum(-1)).clip(0,1);d+=np.arccos(c).sum()
            if best is None or d<best[0]:best=(d,a,P)
    d,a,P=best;M={}
    s=b.root.copy()*.056444
    dirv=s[a+P]-s[a];th=np.arctan2(dirv[0],dirv[2]);Y=Ro.from_euler('y',-th)
    t=np.arange(N)/N*P;idx=a+t;i0=np.floor(idx).astype(int);fr=idx-i0
    from scipy.spatial.transform import Slerp
    for n in nm:
        R=b.R[n];q=R.as_quat()
        for k in range(1,len(q)):
            if (q[k]*q[k-1]).sum()<0:q[k]*=-1
        sl=Slerp(np.arange(len(q)),Ro.from_quat(q));x=sl(idx)
        # close the loop: spread the end-to-start mismatch over the cycle
        mis=(sl(a)*sl(a+P).inv()).as_rotvec();x=Ro.from_rotvec(np.outer(t/P,mis))*x
        M[n]=Y*x
    y=np.interp(idx,np.arange(b.n),s[:,1]);y-=t/P*(s[a+P,1]-s[a,1])
    print(path[-10:],'loop error',round(d,2),'period',P/120,'speed',round(np.hypot(dirv[0],dirv[2])/(P/120),1))
    return b,M,y,P/120
def align(u,v):
    u=u/np.linalg.norm(u);v=v/np.linalg.norm(v);c=np.cross(u,v);s=np.linalg.norm(c)
    return Ro.identity() if s<1e-9 else Ro.from_rotvec(c/s*np.arctan2(s,u@v))
def cmat(R):  # global rotation y-up -> z-up
    return Ro.from_matrix(C@R.as_matrix()@C.T)
def retarget(b,M,J,amp=1.0,lean=0.0,armamp=None):
    """-> per bone global rotation (N) taking MakeHuman's rest to the pose"""
    out={};N=len(M['Hips']);lat=np.array([1.,0,0]);armamp=armamp or amp
    for n in ORD:
        if n not in M:out[n]=out[BONES[n]['parent']];continue
        R=cmat(M[n]);bd=C@b.restdir(n);md=J[n,'tail']-J[n,'head']
        A=align(md,bd) if not n.endswith(('Hips','HipJoint','Shoulder','Neck','Neck1','Head','Spine','Spine1','LowerBack','Foot','ToeBase')) else Ro.identity()
        out[n]=R*A
    # exaggerate: limb swing about its mean direction
    for n in('LeftShoulder','RightShoulder'):out[n]=Ro.from_rotvec([0,(.10 if n[0]=='L' else -.10),0])*Ro.from_rotvec(((out[n]*out['Spine1'].inv()).as_rotvec())*.6)*out['Spine1']
    if amp!=1 or armamp!=1:
        for n in ORD:
            if n[-5:] in('UpLeg',) or n.endswith(('Leg','Foot','ToeBase')):k=amp
            elif n.endswith(('Arm','Hand','FingerBase','Thumb','HandFinger1')):k=armamp
            else:continue
            m=out[n].mean();out[n]=Ro.from_rotvec((out[n]*m.inv()).as_rotvec()*k)*m
    L=Ro.from_rotvec(lat*lean)
    up=[n for n in ORD if not n.endswith(('Hips','HipJoint','Shoulder','Leg','Foot','ToeBase'))]
    for n in up:
        k={'LowerBack':.4,'Spine':.7,'Neck':.7,'Neck1':.35,'Head':.1}.get(n,1);out[n]=Ro.from_rotvec(lat*lean*k)*out[n]
    return out
def fk(R,J,i,root):
    P={}
    for n in ORD:
        p=BONES[n]['parent'];P[n]=root+0 if p is None or p=='' else P[p]+R[p][i].apply(J[n,'head']-J[p,'head'])
    return P
def skin(V,W,J,Rm,P):
    """Rm: bone -> 3x3 ; linear blend"""
    out=np.zeros_like(V)
    for k,n in enumerate(ORD):
        w=W[:,k];m=w>1e-4
        if m.any():out[m]+=w[m,None]*((V[m]-J[n,'head'])@Rm[n].T+P[n])
    return out
