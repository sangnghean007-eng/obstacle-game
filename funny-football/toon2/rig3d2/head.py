"""Head built from two drawings (front + profile): the MakeHuman head is bent to the drawing's landmarks, then painted with it."""
from people import *
import cv2
from scipy.interpolate import RBFInterpolator
# mesh landmarks, cm: front (x,z) , side (k,z) with y=-.03-k/100
MF=dict(ein=(1.78,.8185),eout=(4.34,.8185),etop=(3.1,.8235),ebot=(3.1,.8142),brow=(3.0,.835),browm=(0,.836),alar=(1.8,.777),nbot=(0,.769),nmid=(0,.80),mc=(2.35,.7505),ml=(0,.7515),ul=(0,.757),ll=(0,.740),chin=(0,.711),jaw=(5.0,.733),chk=(6.3,.776),tmp=(7.3,.85),earo=(8.65,.818),eart=(8.0,.8265),earb=(7.2,.776),nk=(5.65,.722),nkb=(7.0,.685),top=(0,.930),tops=(5.6,.905),fh=(0,.875))
MS=dict(nose=(14.6,.783),brow=(12.7,.838),nas=(12.3,.823),fh=(12.2,.875),nbase=(13.2,.770),ul=(13.4,.757),mc=(11.7,.7505),ll=(12.8,.745),cf=(12.4,.725),cb=(11,.7095),jn=(6.8,.698),earf=(3.2,.805),earb=(.6,.805),eart=(2,.8265),earl=(2.6,.776),eo=(10.5,.8185),ef=(11.7,.820),back=(-7.4,.845),nape=(-5,.76),nb=(-5.1,.70),nf=(6.1,.68),top=(2.5,.93))
D=dict(
 por=dict(img='ronaldo',cx=380,ey=323,s=.000482,ref=(942,3.2),
  F=dict(ein=(36,325),eout=(87,322),etop=(62,306),ebot=(62,333),brow=(65,290),browm=(0,292),alar=(36,396),nbot=(0,413),nmid=(0,360),mc=(52,455),ml=(0,457),ul=(0,438),ll=(0,476),chin=(0,547),jaw=(118,480),chk=(127,413),tmp=(150,245),earo=(172,325),eart=(150,311),earb=(138,413),nk=(114,530),nkb=(140,600),top=(0,100),tops=(118,150),fh=(0,215)),
  S=dict(nose=(1165,382),brow=(1140,300),nas=(1129,322),fh=(1121,215),nbase=(1143,410),ul=(1143,444),mc=(1100,460),ll=(1137,466),cf=(1122,505),cb=(1085,543),jn=(1032,550),earf=(942,365),earb=(873,365),eart=(905,308),earl=(925,418),eo=(1072,324),ef=(1100,325),back=(785,240),nape=(838,465),nb=(815,560),nf=(1022,595),top=(950,100))),
 eng=dict(img='rooney',cx=366,ey=330,s=.000453,ref=(940,3.2),
  F=dict(ein=(40,332),eout=(94,331),etop=(68,314),ebot=(68,341),brow=(70,298),browm=(0,300),alar=(47,400),nbot=(0,418),nmid=(0,365),mc=(62,463),ml=(0,461),ul=(0,447),ll=(0,477),chin=(0,573),jaw=(141,510),chk=(163,423),tmp=(180,225),earo=(221,340),eart=(200,300),earb=(172,423),nk=(148,555),nkb=(168,600),top=(0,82),tops=(130,115),fh=(0,215)),
  S=dict(nose=(1198,392),brow=(1173,303),nas=(1160,322),fh=(1150,215),nbase=(1170,418),ul=(1172,448),mc=(1128,465),ll=(1168,472),cf=(1169,525),cb=(1130,570),jn=(1060,577),earf=(940,370),earb=(853,370),eart=(897,297),earl=(925,425),eo=(1095,332),ef=(1122,332),back=(757,280),nape=(802,455),nb=(785,560),nf=(1045,600),top=(950,82))))
def clean(kind):
    d=D[kind];a=cv2.imread(f'/root/w/r3/tex/f_{d["img"]}.png');bg=np.median(a[:40].reshape(-1,3),0)
    m=(np.abs(a.astype(int)-bg).sum(2)>60).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));m=cv2.erode(m,np.ones((3,3)),iterations=9)
    m[1180:]=0
    # flood everything outside with the nearest inside colour
    _,lab=cv2.distanceTransformWithLabels(1-m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.where(m>0);lut=np.zeros((lab.max()+1,3),np.uint8);lut[lab[ys,xs]]=a[ys,xs];b=lut[lab];b=np.where(m[...,None]>0,a,cv2.GaussianBlur(b,(0,0),5))
    # empty the painted eyeballs so only the lids stay
    M=np.zeros(a.shape[:2],np.uint8);F_=d['F']
    for s in(-1,1):
        p=np.array([[d['cx']+s*F_['ein'][0],F_['ein'][1]],[d['cx']+s*F_['etop'][0],F_['etop'][1]+9],[d['cx']+s*F_['eout'][0],F_['eout'][1]],[d['cx']+s*F_['ebot'][0],F_['ebot'][1]-3]])*2
        cv2.fillPoly(M,[p.astype(int)],1)
    sk=b[(int(F_['ebot'][1])+24)*2,int(d['cx']+F_['ebot'][0])*2];M=cv2.dilate(M,np.ones((3,3)));b=cv2.inpaint(b,M,7,cv2.INPAINT_TELEA);b=np.where(M[...,None]>0,cv2.GaussianBlur(b,(0,0),3),b)
    cv2.imwrite(f'/root/w/r3/tex/h_{kind}.png',b);return sk[::-1]/255.
class Head:
    def __init__(s,kind,p):
        s.kind=kind;s.p=p;d=D[kind];s.skin=clean(kind)
        body=[F[k] for k in np.where(G=='body')[0]]
        ids=np.where(p.headkeep)[0];s.ids=ids;m=-np.ones(len(p.base),int);fs=[f for f in body if p.headkeep[f].all()];ids=np.array(sorted({i for f in fs for i in f}));m[ids]=np.arange(len(ids));s.ids=ids;s.F=[[m[i] for i in f] for f in fs];s.W=W0[ids]
        V=p.base[ids];s.V=V;sc=d['s'];zf=lambda py:.8185+(d['ey']-py)*sc
        src=[];dx=[];s2=[];dy=[]
        for k,(x,z) in MF.items():
            q=np.array([x/100,z]);e=np.hypot(V[:,0]-q[0],V[:,2]-z);cand=np.where(e<e.min()+.003)[0]
            yv=V[cand,1].min() if k not in('earo','eart','earb','tmp','nk','nkb','top','tops') else np.median(V[cand,1])
            X,Y=d['F'][k]
            for sg in((1,-1) if x else (1,)):src.append([sg*q[0],yv,z]);dx.append([sg*X*sc,zf(Y)])
        s.fx=RBFInterpolator(np.array(src),np.array(dx)-np.array(src)[:,[0,2]],kernel='linear',degree=1,smoothing=1e-5)
        rx,rk=d['ref'];yy=lambda px:-.03-rk/100-(px-rx)*sc
        for k,(kk,z) in MS.items():
            y=-.03-kk/100;x={'earf':.075,'earb':.08,'eart':.08,'earl':.07,'eo':.0434,'ef':.031,'mc':.0235}.get(k,0)
            for sg in((1,-1) if x else (1,)):s2.append([sg*x,y,z]);dy.append(yy(d['S'][k][0])-y)
        s.fy=RBFInterpolator(np.array(s2),np.array(dy),kernel='linear',degree=1,smoothing=1e-5)
        N0=s.warp(V);s.N0=N0
        px=lambda X,Y:np.stack([X*2/2688,1-Y*2/1480],-1)
        s.uvf=px(d['cx']+N0[:,0]/sc,d['ey']-(N0[:,2]-.8185)/sc);s.uvs=px(rx+(-.03-rk/100-N0[:,1])/sc,d['ey']-(N0[:,2]-.8185)/sc)
        n=normals(N0,s.F);s.n0=n;a=np.abs(n[:,0])/np.maximum(np.hypot(n[:,0],np.minimum(n[:,1],0)),1e-6);a=np.where(n[:,1]>.1,1,a)
        w=smooth((a-.62)/.25);w=np.where((np.abs(N0[:,0])<.012)&(N0[:,1]<-.02),0,w)
        ear=(np.abs(V[:,0])>.066)&(V[:,2]<.829)&(V[:,2]>.774);w=np.where(ear,smooth((a-.45)/.3),w);A=adj(s.F,len(V));
        for _ in range(3):w=.5*w+.5*(A@w)
        s.side=w
        s.units={}
    def warp(s,V):
        f=s.fx(V);return np.stack([V[:,0]+f[:,0],V[:,1]+s.fy(V),V[:,2]+f[:,1]],-1)
    def unit(s,n):
        if n not in s.units:s.units[n]=target('expression/units/caucasian/'+n)
        return s.units[n]
    def pose(s,ex,V=None,ids=None):
        """ex: {unit: amount} -> neutral-space head vertices"""
        ids=s.ids if ids is None else ids;v=s.p.base[ids].copy()
        for n,k in ex.items():
            if k:v+=k*s.unit(n)[ids]
        return v
    def caric(s,V):
        V=V.copy()
        for sg in(1,-1):
            c=s.eyec[sg];r=np.linalg.norm(V-c,axis=1);w=1-smooth((r-.017)/.022);V=V+(V-c)*(w*(s.eyek-1))[:,None]
        z=V[:,2];fr=smooth((-V[:,1]-.02)/.06)
        jaw=np.exp(-((z-.735)/.022)**2)
        if s.kind=='por':
            V[:,0]*=1+.05*jaw*fr;V[:,2]-=.012*smooth((.745-z)/.03)*fr;V[:,1]-=.008*np.exp(-((z-.725)/.014)**2)*fr
            V[:,1]-=.010*np.exp(-((z-.783)/.014)**2-(V[:,0]/.014)**2)
        else:
            V[:,0]*=1+.10*np.exp(-((z-.765)/.03)**2)*smooth((.09-np.abs(V[:,0]))/.01);V[:,1]-=.007*np.exp(-((z-.79)/.018)**2-(V[:,0]/.02)**2)
        return V
    eyek=1.38
    def setup(s):
        s.eyec={};s.eyer={}
        for g,sg in(('helper-l-eye',1),('helper-r-eye',-1)):
            i=np.array(sorted({a for k in np.where(G==g)[0] for a in F[k]}));v=s.warp(s.p.base[i]);s.eyec[sg]=(v.min(0)+v.max(0))/2;e=(v.max(0)-v.min(0))/2;print(s.kind,'eye extents',e.round(4));s.eyer[sg]=float(min(e[0],e[2]))
        s.wh=smooth(s.W[:,ORD.index('Head')]/.9);A=adj(s.F,len(s.V))
        for _ in range(4):s.wh=.5*s.wh+.5*(A@s.wh)
        nn=normals(s.V,s.F);s.shr=nn*(.012*smooth((.727-s.V[:,2]+.45*s.V[:,1])/.02)*(1-s.wh))[:,None]
        s.piv=np.array([0,-.03,.715])
        s.tw=[]
        for g in('helper-upper-teeth','helper-lower-teeth','helper-tongue'):
            f=[F[i] for i in np.where(G==g)[0]];i=np.array(sorted({a for x in f for a in x}));mp={a:j for j,a in enumerate(i)};s.tw.append((g,i,[[mp[a] for a in x] for x in f]))
    def big(s,V,w=1):return V+(V-s.piv)*((s.p.head-1)*np.asarray(w).reshape(-1,1) if np.ndim(w) else (s.p.head-1)*w)
    def tufts(s):
        """hair in rest space (before the head is enlarged)"""
        rng=np.random.default_rng(4);im=cv2.imread(f'/root/w/r3/tex/h_{s.kind}.png');V=s.caric(s.N0);n=normals(V,s.F)
        def col(uv):return im[np.clip(((1-uv[:,1])*1480).astype(int),0,1479),np.clip((uv[:,0]*2688).astype(int),0,2687)].astype(float)
        c=np.where(s.side[:,None]>.5,col(s.uvs),col(s.uvf));lum=c.mean(1)
        hair=(V[:,2]>.79)&((lum<np.where(V[:,2]>.872,125,78)) if s.kind=='por' else (lum<150))&(~((np.abs(V[:,0])>.074)&(V[:,2]<.835)&(V[:,1]>-.09)))&~((V[:,2]<.862)&(V[:,1]<-.075))
        fs=[f for f in s.F if hair[f].all()];a=np.array([np.linalg.norm(np.cross(V[f[1]]-V[f[0]],V[f[-1]]-V[f[0]])) for f in fs]);N=1500 if s.kind=='por' else 6500
        pk=rng.choice(len(fs),N,p=a/a.sum());P=[];Q=[];tip=[];C=[]
        for k in pk:
            f=fs[k];w=rng.dirichlet(np.ones(len(f)));p=w@V[f];d=w@n[f];h=np.clip((p[2]-.845)/.06,0,1);j=rng.normal(size=3)
            if s.kind=='por':
                fwd=np.clip((-p[1]-.02)/.09,0,1);ln=.0065+.0115*h*(.55+.9*rng.random())+.007*h*fwd;wd=.0036+.0022*h
                g=d*(.45+.5*h)+np.array([0,-.75*h-.1,.35*h-.75*(1-h)])+j*.26*(.4+h);g2=np.array([0,-.15*fwd,.9*h])+j*.25
            else:ln=.0045+.003*rng.random();wd=.0009;g=d*.55+np.array([0,-.5,-.1-.3*(1-h)])+j*.18;g2=j*.05
            g/=np.linalg.norm(g);e1=np.cross(g,[.3,.9,.2]);e1/=np.linalg.norm(e1);e2=np.cross(g,e1);b=len(P);R_=4 if s.kind=='por' else 1;S=5 if s.kind=='por' else 3
            for r in range(R_):
                t=r/R_;m=p-d*.002+g*ln*t+g2*ln*t*t*.6;rad=wd*(1-t**1.6)*(1 if r else .9)
                for q in range(S):
                    an=6.283*q/S;P.append(m+rad*(np.cos(an)*e1+.55*np.sin(an)*e2));tip.append(t);C.append(w@c[f]) 
            P.append(p+g*ln+g2*ln*.6);tip.append(1);C.append(w@c[f])
            for r in range(R_):
                for q in range(S):
                    u=b+r*S+q;v=b+r*S+(q+1)%S
                    Q.append([u,v,v+S,u+S] if r<R_-1 else [u,v,b+R_*S])
        return np.array(P),Q,np.array(tip),np.array(C)[:,::-1]/255.
def smooth(x):x=np.clip(x,0,1);return x*x*(3-2*x)
