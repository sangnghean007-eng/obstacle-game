"""Cloth for one player over the whole shot. python3 sim.py por|eng -> sim/<kind>.npz (world pose before travel, facing -y)."""
import sys,struct,os
sys.path.insert(0,'/root/w/r3')
from people import *;import bpy,bl
FPS=30;PRE=26;NF=int(os.environ.get('NF',150))
CFG=dict(por=('009/09_06',1.35,.13,19/30,0),eng=('016/16_46',1.32,.17,.60,.37))
def smooth01(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def poses(kind,p):
    """per film frame: bone matrices and joint heads; feet pinned to the ground by the lowest boot"""
    f,am,lean,T_,ph=CFG[kind];b,M,y,Tt=cycle(CMU+f+'.bvh',N=96);R=p.hands(retarget(b,M,p.J,am,lean))
    q={n:np.vstack([R[n].as_matrix(),R[n].as_matrix()[:1]]) for n in ORD}
    B=p.pieces['boots'];lows=[];feet=[]
    for i in range(96):
        v=skin(B['V'][::3],B['W'][::3],p.J,{n:q[n][i] for n in ORD},fk(R,p.J,i,np.zeros(3)));lows.append(v[:,2].min());feet.append(v[v[:,2].argmin(),1])
    lows=np.array(lows);feet=np.array(feet)
    # hips height: stance where the boots would touch, a small hop where both are off
    h=-lows;k=np.hanning(13);k/=k.sum();hs=np.convolve(np.r_[h,h,h],k,'same')[96:192];hop=np.maximum(hs,h)
    d=np.diff(np.r_[feet,feet[0]]);d=d[(np.abs(d)<.09)&(d>0)];speed=np.median(d)*96/T_
    def at(t):
        c=(t/T_+ph)%1*96;i=int(c);w=c-i;j=(i+1)%96
        Rm={}
        for n in ORD:
            Rm[n]=(Ro.from_rotvec((Ro.from_matrix(q[n][j])*Ro.from_matrix(q[n][i]).inv()).as_rotvec()*w)*Ro.from_matrix(q[n][i])).as_matrix()
        return Rm,np.array([0,0,hop[i]*(1-w)+hop[j]*w])
    return at,speed,h
def chain(Rm,J,root):
    P={}
    for n in ORD:
        a=BONES[n]['parent'];P[n]=root+0 if not a else P[a]+Rm[a]@(J[n,'head']-J[a,'head'])
    return P
def pc2(path,A):
    A=np.asarray(A,np.float32)
    with open(path,'wb') as f:f.write(struct.pack('<12siiffi',b'POINTCACHE2\0',1,A.shape[1],0,1,A.shape[0]));f.write(A.tobytes())
if __name__=='__main__':
    kind=sys.argv[1];p=Player(kind);at,sp,h=poses(kind,p);print(kind,'speed',round(sp,2))
    I={n:np.eye(3) for n in ORD};z0=-p.pieces['boots']['V'][:,2].min()
    frames=[]
    for k in range(PRE+NF):
        t=(k-PRE)/FPS;Rm,r=at(t)
        w=smooth01((k-2)/(PRE*.6))
        if w<1:
            Rm={n:Ro.from_rotvec(Ro.from_matrix(Rm[n]).as_rotvec()*w).as_matrix() for n in ORD};r=r*w+np.array([0,0,z0])*(1-w)
        frames.append((Rm,chain(Rm,p.J,r)))
    # collider: full body under the kit
    body=[F[i] for i in np.where(G=='helper-tights')[0]];CV,CW,CF=sub(body,p.base,W0,np.ones(len(p.base),bool))
    sc=bl.reset();sc.frame_start=1;sc.frame_end=len(frames);sc.render.fps=FPS;os.makedirs('sim',exist_ok=True)
    def add(nm,V,W,F_):
        o=bl.mesh(nm,V,F_);A=[skin(V,W,p.J,a,b) for a,b in frames];pc2(f'/tmp/{kind}_{nm}.pc2',A)
        m=o.modifiers.new('c','MESH_CACHE');m.cache_format='PC2';m.filepath=f'/tmp/{kind}_{nm}.pc2';m.frame_start=1;return o,A
    c,_=add('col',CV,CW,CF);m=c.modifiers.new('k','COLLISION');c.collision.thickness_outer=.006;c.collision.cloth_friction=8
    out={};obs={}
    for nm in('shirt','shorts'):
        q=p.pieces[nm];o,A=add(nm,q['V'],q['W'],q['F']);out[nm+'_skin']=np.array(A,np.float32)
        g=o.vertex_groups.new(name='pin')
        soft=.12 if nm=='shirt' else .10
        for i,x in enumerate(q['pin']):g.add([i],float(max(x,soft)),'REPLACE')
        m=o.modifiers.new('cl','CLOTH');s=m.settings;s.quality=9;s.mass=.18;s.tension_stiffness=18;s.compression_stiffness=14;s.shear_stiffness=6;s.bending_stiffness=.25;s.air_damping=1.2
        s.vertex_group_mass='pin';s.pin_stiffness=1.0
        m.collision_settings.collision_quality=3;m.collision_settings.distance_min=.005;m.collision_settings.use_self_collision=False
        m.point_cache.frame_end=len(frames);obs[nm]=o;out[nm]=[]
    import time;t0=time.time()
    for k in range(len(frames)):
        sc.frame_set(k+1);dg=bpy.context.evaluated_depsgraph_get()
        if k<PRE:continue
        for nm,o in obs.items():
            me=o.evaluated_get(dg).data;a=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',a);out[nm].append(a.reshape(-1,3))
    print('sim s',round(time.time()-t0))
    for nm in obs:out[nm]=np.array(out[nm]);print(nm,out[nm].shape,'max drift',np.linalg.norm(out[nm]-out[nm+'_skin'][PRE:],axis=-1).max())
    np.savez(f'sim/{kind}.npz',speed=sp,Rm=np.array([[a[n] for n in ORD] for a,b in frames[PRE:]]),P=np.array([[b[n] for n in ORD] for a,b in frames[PRE:]]),**out)
