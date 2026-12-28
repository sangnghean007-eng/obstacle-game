"""MakeHuman (CC0) body + CMU sprint mocap, skinned in numpy. Blender axes: x = the player's left, -y = front, z up. Metres."""
import json,re,glob
import numpy as np
from scipy.spatial.transform import Rotation as Ro
MH='/root/w/dl/mh/makehuman/data/'; MP='/root/w/dl/mpfb/src/mpfb/data/'; CMU='/root/w/dl/cmu/data/'
def ax(v): return np.stack([v[...,0],-v[...,2],v[...,1]],-1)*.1
def load():
    V=[];VT=[];F=[];FT=[];G=[];g=None
    for l in open(MH+'3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v':V.append([float(a) for a in p[1:4]])
        elif p[0]=='vt':VT.append([float(a) for a in p[1:3]])
        elif p[0]=='g':g=p[1]
        elif p[0]=='f':
            q=[a.split('/') for a in p[1:]]
            F.append([int(a[0])-1 for a in q]);FT.append([int(a[1])-1 for a in q]);G.append(g)
    return ax(np.array(V)),np.array(VT),F,FT,np.array(G)
def target(name,n=19158):
    d=np.zeros((n,3))
    for l in open(MH+'targets/'+name+'.target'):
        if l[0]=='#' or not l.strip():continue
        p=l.split();d[int(p[0])]=[float(a) for a in p[1:4]]
    return ax(d)
BONES=json.load(open(MP+'rigs/standard/rig.cmu_mb.json'))
def order():
    out=[]
    def go(b):
        if b in out:return
        p=BONES[b]['parent']
        if p:go(p)
        out.append(b)
    for b in BONES:go(b)
    return out
ORD=order()
def joint(V,F,G,cube):
    ids=sorted({i for k in np.where(G==cube)[0] for i in F[k]});return V[ids].mean(0)
def joints(V,F,G):
    J={}
    for b in ORD:
        for e in('head','tail'):
            s=BONES[b][e]
            if s['strategy']=='CUBE':J[b,e]=joint(V,F,G,s['cube_name'])
            elif s['strategy']=='MEAN':J[b,e]=V[s['vertex_indices']].mean(0)
            elif s['strategy']=='VERTEX':J[b,e]=V[s['vertex_index']]
            else: raise Exception(s)
    return J
def weights(n=19158):
    w=json.load(open(MP+'rigs/standard/weights.cmu_mb.json'))['weights']
    W=np.zeros((n,len(ORD)))
    for i,b in enumerate(ORD):
        for v,x in w.get(b,[]):W[v,i]=x
    s=W.sum(1,keepdims=True);miss=s[:,0]<1e-6;W[miss,ORD.index('Head')]=1
    return W/W.sum(1,keepdims=True)
class BVH:
    def __init__(s,path):
        s.names=[];s.par=[];s.off=[];s.ch=[];st=[];L=open(path).read().split('\n');i=0;end=False
        while True:
            p=L[i].split();i+=1
            if not p:continue
            if p[0] in('ROOT','JOINT'):s.names.append(p[1]);s.par.append(st[-1] if st else -1);st.append(len(s.names)-1);s.off.append(None);s.ch.append([])
            elif p[0]=='End':st.append(-2)
            elif p[0]=='OFFSET' and st[-1]!=-2:s.off[st[-1]]=[float(a) for a in p[1:]]
            elif p[0]=='OFFSET':s.end=getattr(s,'end',{});s.end[st[-2]]=[float(a) for a in p[1:]]
            elif p[0]=='CHANNELS':s.ch[st[-1]]=p[2:]
            elif p[0]=='}':st.pop()
            elif p[0]=='MOTION':break
        n=int(L[i].split()[1]);s.dt=float(L[i+1].split()[-1]);D=np.array([[float(a) for a in l.split()] for l in L[i+2:i+2+n]])[1:] # frame 0 is the T-pose
        s.off=np.array(s.off);k=0;s.R={};s.n=len(D);par=s.par;gl=[]
        for j,nm in enumerate(s.names):
            c=s.ch[j];x=D[:,k:k+len(c)];k+=len(c)
            if len(c)==6:s.root=x[:,:3];x=x[:,3:];c=c[3:]
            r=Ro.from_euler(''.join(a[0] for a in c),x,degrees=True)
            g=r if par[j]<0 else gl[par[j]]*r
            gl.append(g);s.R[nm]=g
        s.gl=gl
    def restdir(s,nm):
        j=s.names.index(nm);kids=[k for k,p in enumerate(s.par) if p==j]
        d=np.array(s.end[j]) if not kids else s.off[[k for k in kids if np.linalg.norm(s.off[k])>0][0]] if any(np.linalg.norm(s.off[k])>0 for k in kids) else s.off[[q for q,p in enumerate(s.par) if p==kids[0]][0]]
        return d/np.linalg.norm(d)
C=np.array([[1,0,0],[0,0,-1],[0,1,0]],float) # bvh y-up -> z-up
if __name__=='__main__':
    for f in sorted(glob.glob(CMU+'009/*.bvh'))[:11]+[CMU+'127/127_%02d.bvh'%k for k in(3,6,7,8)]:
        b=BVH(f);r=b.root*.056444;d=np.diff(r,axis=0)/b.dt;sp=np.hypot(d[:,0],d[:,2])
        L=b.R['LeftUpLeg'].as_matrix()[:,:,1];print(f[-9:],b.n,'speed',np.round(sp[[5,b.n//2,-5]],1),'mean dir',np.round((r[-1]-r[0]),1))
