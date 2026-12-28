import bpy,bl,numpy as np,math
from people import *
from head import *
def attr_col(o,name,C):
    a=o.data.attributes.new(name,'FLOAT_COLOR','POINT');a.data.foreach_set('color',np.hstack([C,np.ones((len(C),1))]).astype(np.float32).ravel())
def colmat(name,rough=.6,spec=.3,attr='c',srgb=True,**k):
    m=bl.mat(name,rough=rough,spec=spec);n=m.node_tree;a=n.nodes.new('ShaderNodeAttribute');a.attribute_name=attr;n.links.new(a.outputs[0],n.nodes['Principled BSDF'].inputs['Base Color']);return m
lin=lambda c:np.where(np.asarray(c)<=.04045,np.asarray(c)/12.92,((np.asarray(c)+.055)/1.055)**2.4)
def headmat(kind):
    m=bl.mat('h'+kind,rough=.46,spec=.32,sss=.0);n=m.node_tree;L=n.links;im=bpy.data.images.load(f'/root/w/r3/tex/h_{kind}.png');o=[]
    for u in('f','s'):
        uv=n.nodes.new('ShaderNodeUVMap');uv.uv_map=u;t=n.nodes.new('ShaderNodeTexImage');t.image=im;t.extension='EXTEND';L.new(uv.outputs[0],t.inputs[0]);o.append(t)
    at=n.nodes.new('ShaderNodeAttribute');at.attribute_name='side';mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA';L.new(at.outputs['Fac'],mx.inputs[0]);L.new(o[0].outputs[0],mx.inputs[6]);L.new(o[1].outputs[0],mx.inputs[7]);L.new(mx.outputs[2],n.nodes['Principled BSDF'].inputs['Base Color']);return m
def cloth_mat(name,tex=None,col=None):
    m=bl.mat(name,col or (1,1,1),.8,tex,spec=.15);n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Sheen Weight'].default_value=.15
    return m
def eyeball(iris):
    """unit sphere looking along -y with painted iris"""
    V=[];Fc=[];C=[];nr=22;ns=32
    for i in range(nr+1):
        a=(i/nr)**1.5*math.pi*.75
        for j in range(ns):
            b=2*math.pi*j/ns;V.append((math.sin(a)*math.cos(b),-math.cos(a),math.sin(a)*math.sin(b)))
            d=math.degrees(a);C.append((.004,)*3 if d<13 else tuple(np.array(iris)*(.55 if d>30 else 1.15 if d<23 else .9)) if d<34 else tuple(np.array(iris)*.15) if d<37 else (.86,.86,.86))
    for i in range(nr):
        for j in range(ns):Fc.append([i*ns+j,(i+1)*ns+j,(i+1)*ns+(j+1)%ns,i*ns+(j+1)%ns][::-1])
    return np.array(V),Fc,np.array(C)
class Actor:
    def __init__(s,kind,hz=True):
        s.k=kind;s.p=p=Player(kind);s.h=h=Head(kind,p);h.setup();s.d=s.loopd(np.load(f'/root/w/r3/sim/{kind}.npz'),19 if kind=='por' else 18);s.o={}
        sk=lin((.77,.54,.41) if kind=='por' else (.90,.66,.58));por=kind=='por';I=ORD.index('Head')
        s.sk=bl.mat('skin'+kind,tuple(sk*np.array([.93,.9,.88])),.5,spec=.3)
        s.o['legs']=bl.mesh(kind+'legs',p.legs[0],p.legs[2],s.sk,sub=1)
        for nm in('shirt','shorts','boots'):
            q=p.pieces[nm];s.o[nm]=bl.mesh(kind+nm,q['V'],q['F'],cloth_mat(kind+nm,f'/root/w/r3/tex/{q["tex"]}.png') if nm!='boots' else bl.mat(kind+nm,(1,1,1),.3,f'/root/w/r3/tex/{q["tex"]}.png',spec=.5),q['uv'],sub=1)
            if nm!='boots':
                so=s.o[nm].modifiers.new('th','SOLIDIFY');so.thickness=.004;so.offset=-1
        q=p.pieces['shirt'];from collections import defaultdict as dd
        cnt=dd(int)
        for f in q['F']:
            for a,b in zip(f,f[1:]+f[:1]):cnt[min(a,b),max(a,b)]+=1
        nx=dd(list)
        for (a,b),c in cnt.items():
            if c==1 and q['V'][a,2]>p.J['Neck','head'][2]-.13 and abs(q['V'][a,0])<.13:nx[a].append(b);nx[b].append(a)
        lp=[next(iter(nx))]
        while True:
            c=[v for v in nx[lp[-1]] if v not in lp[-2:]]
            if not c or c[0]==lp[0]:break
            lp.append(c[0])
        s.loop=lp;print('collar',len(lp),len(nx));S=6;n=len(lp);s.o['collar']=bl.mesh(kind+'collar',np.zeros((n*S,3)),[[i*S+j,i*S+(j+1)%S,(i+1)%n*S+(j+1)%S,(i+1)%n*S+j] for i in range(n) for j in range(S)],bl.mat(kind+'col',tuple(lin((.05,.42,.24)) if por else lin((.95,.95,.96))),.8,spec=.1),sub=1)
        q=p.pieces['socks'];s.o['socks']=bl.mesh(kind+'socks',q['V'],q['F'],colmat(kind+'sock',.9,.1),sub=1)
        c=np.where((q['V'][:,2]>q['band'])[:,None],lin((.05,.42,.24)) if por else lin((.96,.96,.97)),lin((.49,.063,.133)) if por else lin((.96,.96,.97)));attr_col(s.o['socks'],'c',c)
        o=s.o['head']=bl.mesh(kind+'head',h.N0,h.F,headmat(kind),sub=1)
        for nm,uv in(('f',h.uvf),('s',h.uvs)):
            l=o.data.uv_layers.new(name=nm);l.data.foreach_set('uv',uv[np.concatenate(h.F)].ravel())
        a=o.data.attributes.new('side','FLOAT','POINT');a.data.foreach_set('value',h.side.astype(np.float32))
        EV,EF,EC=eyeball(lin((.30,.17,.08)) if por else lin((.27,.45,.66)));s.EV=EV
        em=colmat(kind+'eye',.08,.6)
        for sg in(1,-1):s.o['eye',sg]=bl.mesh(kind+'eye',EV,EF,em);attr_col(s.o['eye',sg],'c',EC)
        for g,i,f in h.tw:s.o[g]=bl.mesh(kind+g,p.base[i],f,bl.mat(g,(.85,.84,.78) if 'teeth' in g else (.012,.008,.006) if 'lash' in g else (.55,.16,.15),.25,spec=.5),sub=1)
        T_,TF,s.tip,TC=h.tufts();s.T=T_;s.o['hair']=bl.mesh(kind+'hair',T_,TF,colmat(kind+'hair',.38 if por else .7,.5 if por else .2));attr_col(s.o['hair'],'c',lin(np.clip(TC*(.55 if por else 1.0),0,1))*(.8 if por else 1))
    def loopd(s,z,P):
        """the last settled stride, its ends cross-faded so it can repeat for ever"""
        s.P=P;n=len(z['Rm']);b=n-P-5;o={'Rm':z['Rm'],'P':z['P'],'speed':z['speed']};s.b=b%P
        o={'Rm':z['Rm'][b:b+P],'P':z['P'][b:b+P],'speed':float(z['speed'])}
        for nm in('shirt','shorts'):
            a=z[nm][b:b+P].copy()
            for k in range(5):w=1-(k+.5)/5;a[k]=a[k]*(1-w)+z[nm][b+P+k]*w
            o[nm]=a
        from scipy.spatial import cKDTree
        A=adj(s.p.pieces['shirt']['F'],o['shirt'].shape[1]);SF=s.p.pieces['shorts']['F'];lo=s.p.pieces['shirt']['V'][:,2]<s.p.J['Hips','head'][2]+.12
        q=s.p.pieces['shirt'];from collections import Counter;import scipy.sparse as sp
        ce=Counter((min(a,b),max(a,b)) for f in q['F'] for a,b in zip(f,f[1:]+f[:1]));ee=np.array([k for k,c in ce.items() if c==1]);nv=len(q['V'])
        BA=sp.coo_matrix((np.ones(len(ee)),(ee[:,0],ee[:,1])),(nv,nv));BA=(BA+BA.T).tocsr();dg=np.asarray(BA.sum(1)).ravel();bd_=dg>0;BA=sp.diags(1/np.maximum(dg,1))@BA;near=(A@bd_.astype(float))>0
        for i in range(P): # the shirt always lies outside the shorts
            Sh=o['shorts'][i];N=normals(Sh,SF);X=o['shirt'][i].astype(float);T_=cKDTree(Sh)
            for _ in range(3):
                ds,ix=T_.query(X);g=((X-Sh[ix])*N[ix]).sum(1);e=np.where(lo&(ds<.14),np.clip(.010-g,0,.11),0);D=N[ix]*e[:,None]
                for _ in range(3):
                    B=A@D;D=np.where((np.linalg.norm(B,axis=1)>np.linalg.norm(D,axis=1))[:,None],B,D)
                X+=D
            for _ in range(10):X=np.where(bd_[:,None],.5*X+.5*(BA@X),X) # even hems
            for _ in range(2):X=np.where(near[:,None]&~bd_[:,None],.5*X+.5*(A@X),X)
            o['shirt'][i]=X
        return o
    def pose(s,fr_,pos,ex,yaw,pitch,roll,gaze,lid=None):
        """ex: expression units; yaw/pitch/roll: head turn in rad (yaw + = the player's left); gaze (x,z) rad"""
        p,h,d=s.p,s.h,s.d;i=fr_%s.P;Rm={n:d['Rm'][i][k] for k,n in enumerate(ORD)};root=d['P'][i][0];J=p.J;W_={n:Rm[n].copy() for n in ORD}
        # head: mostly steady, plus the acted turn; neck shares it
        base=Ro.from_matrix(Rm['Spine1']);hd=Ro.from_matrix(Rm['Head'])
        calm=Ro.from_rotvec(hd.as_rotvec()*np.array([.35,.25,.15]))
        tr=lambda k:Ro.from_euler('zxy',[yaw*k,-pitch*k,roll*k])
        W_['Head']=(tr(1)*calm).as_matrix();W_['Neck1']=(tr(.62)*Ro.from_matrix(Rm['Neck1'])).as_matrix();W_['Neck']=(tr(.25)*Ro.from_matrix(Rm['Neck'])).as_matrix()
        P=chain(W_,J,root);sh=lambda V,W:skin(V,W,J,W_,P)+pos
        bl.setv(s.o['legs'],sh(p.legs[0],p.legs[1]))
        for n in('boots','socks'):q=p.pieces[n];bl.setv(s.o[n],sh(q['V'],q['W']))
        for n in('shirt','shorts'):bl.setv(s.o[n],d[n][i]+pos)
        c=d['shirt'][i][s.loop]+pos;c=(c+np.roll(c,1,0)+np.roll(c,-1,0)+np.roll(c,2,0)+np.roll(c,-2,0))/5;tg=np.roll(c,-1,0)-np.roll(c,1,0);tg/=np.linalg.norm(tg,axis=1,keepdims=True)
        ou=c-c.mean(0);ou-=(ou*tg).sum(1,keepdims=True)*tg;ou/=np.linalg.norm(ou,axis=1,keepdims=True);up=np.cross(tg,ou)
        bl.setv(s.o['collar'],np.concatenate([(c+.0055*math.cos(a)*ou+.011*math.sin(a)*up)[:,None] for a in np.arange(6)*math.pi/3],1).reshape(-1,3))
        fin=lambda ids:h.caric(h.warp(h.pose(ex,ids=ids)))
        bl.setv(s.o['head'],sh(h.big(fin(h.ids)-h.shr,h.wh),h.W))
        HM=W_['Head'];HP=P['Head']-HM@J['Head','head']+pos;rig=lambda V:h.big(V)@HM.T+HP
        for g,ii,f in h.tw:bl.setv(s.o[g],rig(fin(ii)+(np.array([0,-.004,-.001]) if g=='helper-upper-teeth' else 0)))
        for sg in(1,-1):
            R=Ro.from_euler('zx',[gaze[0],-gaze[1]]).as_matrix();r=h.eyer[sg]*h.eyek*1.0
            bl.setv(s.o['eye',sg],rig(s.EV@R.T*r+h.eyec[sg]))
        t=fr_/30;sway=s.tip[:,None]**2*np.array([[.002*math.sin(t*21),.0035+.003*math.sin(t*17+1),.0025*math.sin(t*23)]])*(1 if s.k=='por' else .15)
        bl.setv(s.o['hair'],rig(s.T+sway))
def chain(Rm,J,root):
    P={}
    for n in ORD:
        a=BONES[n]['parent'];P[n]=root+0 if not a else P[a]+Rm[a]@(J[n,'head']-J[a,'head'])
    return P
