"""A goalkeeper seen from the front as ONE drawing on a skeleton: the picture bends with the bones, so he never changes drawing and has no joints to hide.
k=ThuMon(rgba 0..1 stance drawing, heads); k.draw(F, x, y, s, pose)   (x,y) = the grass between his feet, s = pixels per drawing pixel
pose = dict: px,py pelvis moved (drawing pixels), b body turned (degrees clockwise), t trunk on top of that, UL UR upper arms, FL FR forearms, HL HR hands (degrees added to the drawn pose, clockwise),
 lx ly rx ry feet moved, w 0 = feet stay on the grass (knees follow) .. 1 = legs free: TL TR thighs, SL SR shins; san 1 = he lies: whatever is lowest rests on the grass; h head turned (clockwise), v head looks left -1 .. right 1"""
import numpy as np,cv2
from eng import ss
Z=1/.4655; J_={k:np.array(v)*Z for k,v in dict(pel=(268,282),neck=(268,146),sL=(187,146),sR=(350,146),eL=(128,205),eR=(410,205),wL=(80,257),wR=(460,257),gL=(38,308),gR=(500,308),hL=(226,288),hR=(311,288),kL=(150,348),kR=(387,348),aL=(126,462),aR=(411,462),tL=(82,506),tR=(456,506)).items()}
B_=[('trunk','pel','neck'),('UL','sL','eL'),('UR','sR','eR'),('FL','eL','wL'),('FR','eR','wR'),('HL','wL','gL'),('HR','wR','gR'),('TL','hL','kL'),('TR','hR','kR'),('SL','kL','aL'),('SR','kR','aR'),('AL','aL','tL'),('AR','aR','tR')]
R=lambda v,d:np.stack([v[...,0]*np.cos(np.radians(d))-v[...,1]*np.sin(np.radians(d)),v[...,0]*np.sin(np.radians(d))+v[...,1]*np.cos(np.radians(d))],-1)
ang=lambda v:np.degrees(np.arctan2(v[1],v[0]))
def one(a,e=5,fill=False):
    """only the biggest piece: no crumbs of cut lines"""
    k=np.ones((e,e),'u1'); n,lb,st,_=cv2.connectedComponentsWithStats(cv2.erode((a[...,3]>100).astype('u1'),k)); m=cv2.dilate((lb==1+int(st[1:,4].argmax())).astype('u1'),np.ones((e+4,e+4),'u1')); a=a.copy(); a[m==0]=0
    if fill: c,_=cv2.findContours((a[...,3]>100).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f=np.zeros(m.shape,'u1'); cv2.drawContours(f,c,-1,1,-1); h=(f>0)&(a[...,3]<250); h&=cv2.erode(f,np.ones((9,9),'u1'))>0; a[h]=(64,24,26,255)            # no holes: an open mouth is dark inside
    return a
class ThuMon:
    vien=3
    def __init__(s,a,heads,k=.42,g=9):
        """heads = {'L':(rgba,neck point), 'M':..., 'R':...}"""
        s.k=k; a=one(a); heads={q:(one(h,9,True),p,z) for q,(h,p,z) in heads.items()}; s.H={q:(cv2.resize(h,None,fx=k*z,fy=k*z,interpolation=cv2.INTER_AREA),np.array(p)*k*z) for q,(h,p,z) in heads.items()}
        im=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); h,w=im.shape[:2]; p=g+10; s.p=p; im=cv2.copyMakeBorder(im,p,p,p,p,cv2.BORDER_CONSTANT,value=0); s.im=im.astype('u2'); s.im[...,:3]=s.im[...,:3]*s.im[...,3:]//255; s.im=s.im.astype('u1'); s.J={n:v*k+p for n,v in J_.items()}
        al=cv2.dilate(im[...,3],np.ones((5,5))); ys,xs=np.mgrid[0:h+2*p-g:g,0:w+2*p-g:g]; q=[(x,y) for x,y in zip(xs.ravel(),ys.ravel()) if al[y:y+g+1,x:x+g+1].any()]
        P=sorted({(x+dx,y+dy) for x,y in q for dx in(0,g) for dy in(0,g)}); I={v:i for i,v in enumerate(P)}; s.V=np.array(P,float)
        D=[]                                                                    # how far each point is from each bone
        for n,c,d in B_:
            A,E=s.J[c],s.J[d]; u=np.clip(((s.V-A)@(E-A))/((E-A)@(E-A)),0,1); r=np.hypot(*(s.V-A-u[:,None]*(E-A)).T); D.append(np.maximum(0,r-{'trunk':74,'T':24,'U':16,'S':13,'F':11,'H':0,'A':0}[n if n=='trunk' else n[0]]*k*2.1)+(0 if n!='trunk' else 0))
        D=np.array(D).T; near=D.argmin(1); ok=np.zeros((len(B_),)*2,bool)           # only neighbours mix
        for i,(n,c,d) in enumerate(B_):
            for j,(m,e,f) in enumerate(B_): ok[i,j]=i==j or d==e or f==c or (i==0 and m[0] in 'UT') or (j==0 and n[0] in 'UT')
        W=np.exp(-(D-D.min(1)[:,None])/(9*k*2))*ok[near]; s.W=W/W.sum(1)[:,None]; s.T=[]
        for x,y in q: a_,b,c,d=(I[(x,y)],I[(x+g,y)],I[(x,y+g)],I[(x+g,y+g)]); s.T+=[(a_,b,d),(a_,d,c)]
        o={'trunk':1,'T':2,'S':3,'A':4,'U':5,'F':6,'H':7}; key=[max(o[B_[near[i]][0] if near[i]==0 else B_[near[i]][0][0]] for i in t) for t in s.T]; s.T=np.array([s.T[i] for i in np.argsort(key,kind='stable')])
    def draw(s,F,x,y,sc,p):
        g=lambda n:float(p.get(n,0.)); J=s.J; k=s.k; pel=J['pel']+np.array([g('px'),g('py')])*k; b=g('b'); bt=b+g('t'); N={}; sq=np.array([1.,1-g('gap')]); pt=lambda j,a:pel+R((J[j]-J['pel'])*(sq if j[0] in 'ns' else 1.),a)      # gap: he bends towards us, the trunk looks shorter
        N['trunk']=(J['pel'],pel,bt); w=g('w'); nk=pt('neck',bt)
        for q in 'LR':
            sh=pt('s'+q,bt); u=bt+g('U'+q); e=sh+R(J['e'+q]-J['s'+q],u); f=u+g('F'+q); wr=e+R(J['w'+q]-J['e'+q],f); N['U'+q]=(J['s'+q],sh,u); N['F'+q]=(J['e'+q],e,f); N['H'+q]=(J['w'+q],wr,f+g('H'+q))
            h=pt('h'+q,b); T=J['k'+q]-J['h'+q]; S=J['a'+q]-J['k'+q]; l1,l2=np.hypot(*T),np.hypot(*S); an=J['a'+q]+np.array([g(q.lower()+'x'),g(q.lower()+'y')])*k; d=an-h; r=np.clip(np.hypot(*d),abs(l1-l2)+2,(l1+l2)*.998); c=np.degrees(np.arccos(np.clip((l1*l1+r*r-l2*l2)/(2*l1*r),-1,1))); sg=1 if q=='L' else -1; t1=ang(d)+sg*c-ang(T); kn=h+R(T,t1); v=an-kn; s1=ang(v)-ang(S)
            t1=(t1+180)%360-180; s1=(s1+180)%360-180; t1=t1*(1-w)+(b+g('T'+q))*w; s1=s1*(1-w)+(b+g('T'+q)+g('S'+q))*w; kn=h+R(T,t1); an=kn+R(S,s1); N['T'+q]=(J['h'+q],h,t1); N['S'+q]=(J['k'+q],kn,s1); N['A'+q]=(J['a'+q],an,s1*w)
        O=np.zeros_like(s.V)
        for i,(n,_,_) in enumerate(B_): c,o,a=N[n]; O+=s.W[:,i:i+1]*(o+R((s.V-c)*(sq*[1+.10*g('gap'),1.] if n=='trunk' else 1.),a))
        s.xuong=N; gr=np.array([J['pel'][0],s.im.shape[0]-s.p]); z=sc/k; O=O-gr; dn=g('san')*-O[:,1].max(); O[:,1]+=dn; nk=nk+np.array([g('hx'),g('hy')])*k+np.array([0,dn]); s.dinh=np.array([x,y])+(nk-gr+R(np.array([0.,-372.*k*np.cos(np.radians(g('lat')))]),bt+g('h')))*z; O=O*z; m=int(np.abs(O).max()+160*sc/ .42*.42+260*sc)+6; L=np.zeros((2*m,2*m,4),'u1'); O=O+m; H,Wd=s.im.shape[:2]
        s.tay={q:np.array([x,y])+(N['H'+q][1]+R((J['g'+q]*.55+J['w'+q]*.45)-N['H'+q][0],N['H'+q][2])+np.array([0,dn])-gr)*z for q in 'LR'}
        def head():
            v=g('v'); q='L' if v<-.4 else 'R' if v>.4 else 'M'; im,o=s.H[q]; a=np.radians(bt+g('h')); sx=.80+.2*min(1,abs(v)) if q!='M' else 1-.25*abs(v); sy=np.cos(np.radians(g('lat'))); sy=np.copysign(max(.5,abs(sy)),sy); C=np.array([[np.cos(a)*sx,-np.sin(a)*sy],[np.sin(a)*sx,np.cos(a)*sy]])*z; c=(nk-gr)*z+m; T=cv2.warpAffine(np.dstack([im[...,:3].astype('u2')*im[...,3:]//255,im[...,3]]).astype('u1'),np.hstack([C,(c-C@o)[:,None]]),(2*m,2*m),flags=cv2.INTER_AREA if z<.8 else 1); L[:]=T+(L*(255-T[...,3:].astype('u2'))//255).astype('u1')
        pyr=s.im if z>.7 else cv2.resize(s.im,None,fx=max(z,.3),fy=max(z,.3),interpolation=cv2.INTER_AREA); f=pyr.shape[1]/Wd; V=s.V*f; done=False; oT=6
        def ve(T_):
            for t in T_:
                P=O[t].astype('f4'); Q=V[t].astype('f4'); x0,y0=np.floor(P.min(0)).astype(int)-1; x1,y1=np.ceil(P.max(0)).astype(int)+2
                c=P.mean(0); e=P+(P-c)/np.maximum(1e-3,np.hypot(*(P-c).T))[:,None]*1.0; M=cv2.getAffineTransform(Q,P-np.float32([x0,y0])); q=cv2.warpAffine(pyr,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR); K=np.zeros(q.shape[:2],'u1'); cv2.fillConvexPoly(K,np.int32(np.round((e-[x0,y0])*16)),255,cv2.LINE_8,4); r=L[y0:y1,x0:x1]; k_=(K>0)&(q[...,3]>0); a=q[...,3:].astype('u2'); n=(q+(r*(255-a))//255).astype('u1'); r[k_]=np.where((r[...,3:]>250)&(a<250),r,n)[k_]
        ve(s.T)
        c=(nk-gr)*z+m; hd=.5*(bt+bt+g('h')); up=R(np.array([0.,-1.]),bt); u2=R(np.array([0.,-1.]),bt+g('h')); q=np.array([c-up*18*Z*sc,c+up*8*Z*sc,c+up*8*Z*sc+u2*34*Z*sc]); wd=54*Z*sc             # the neck: always under the head and inside the collar
        L0=L; w0=int(190*Z*sc)+8; cx0,cy0=int(c[0]),int(c[1]); ax,ay=max(0,cx0-w0),max(0,cy0-w0); L=L0[ay:cy0+w0,ax:cx0+w0]; cc=c-[ax,ay]; U=(np.stack(np.meshgrid(np.arange(L.shape[1]),np.arange(L.shape[0])),-1)-cc)@up      # only the window of the neck
        N8=np.zeros(L.shape[:2],'u1'); N9=N8.copy(); ip=np.int32(np.round((q-[ax,ay])*16)); cv2.polylines(N8,[ip],False,255,max(2,int(round(wd))),cv2.LINE_AA,4); cv2.polylines(N9,[ip],False,255,max(1,int(round(wd-15*Z*sc*.6))),cv2.LINE_AA,4)
        N8[(L[...,3]>200)&((U<6*Z*sc)|(L[...,0]>120))]=0; N8*=g('gap')<.3 and abs(g('lat'))<50; N9=np.minimum(N9,N8); lo=U<10*Z*sc; N8[lo]=np.minimum(N8,N9)[lo]
        for K8,col in ((N8,(17,15,19)),(N9,(214,150,116))): k8=K8[...,None]/255.; L[:]=(np.dstack([np.full(K8.shape+(3,),col,'u1'),np.full(K8.shape,255,'u1')])*k8+L*(1-k8)).astype('u1')
        L=L0
        head()
        if g('che'): i_=[j for j,(n,_,_) in enumerate(B_) if n in('FR','HR')]; L=L0; ve([t for t in s.T if s.W[t][:,i_].sum()>1.5])   # his hand is in front of his face
        xx,yy=int(round(x))-m,int(round(y))-m; bx=cv2.boundingRect(cv2.threshold(L[...,3],0,255,0)[1]); e=12; L=L[max(0,bx[1]-e,-yy-e):min(bx[1]+bx[3]+e,F.shape[0]-yy+e),max(0,bx[0]-e,-xx-e):min(bx[0]+bx[2]+e,F.shape[1]-xx+e)]; oy,ox=max(0,bx[1]-e,-yy-e),max(0,bx[0]-e,-xx-e)
        if L.size==0: return
        L=L.copy(); L[cv2.morphologyEx((L[...,3]>40).astype('u1'),cv2.MORPH_OPEN,np.ones((4,4),'u1'))==0]=0                 # no crumbs from the mesh
        if s.vien: rw=max(1,int(round(s.vien*sc))); al=L[...,3]; E=cv2.dilate(al,cv2.getStructuringElement(2,(2*rw+1,2*rw+1))).astype('u2'); ia=255-al.astype('u2'); L=np.dstack([np.minimum(255,L[...,i]+(E*k//255*ia)//255).astype('u1') for i,k in enumerate((255,232,170,255))])
        xx,yy=xx+ox,yy+oy; h_,w_=F.shape[:2]; a0,b0,a1,b1=max(0,xx),max(0,yy),min(w_,xx+L.shape[1]),min(h_,yy+L.shape[0])
        if a1>a0 and b1>b0: l=L[b0-yy:b1-yy,a0-xx:a1-xx]; r=F[b0:b1,a0:a1]; r[:]=np.minimum(255,l[...,:3]+(r*(255-l[...,3:].astype('u2'))+127)//255).astype('u1')
def tay(q,X,Y,duoi=0):
    """UL,FL (or UR,FR) that bring the glove to X,Y: drawing pixels from the neck, seen in the body's own frame; the elbow points outwards (duoi=1: downwards the other way)"""
    a,b,c=J_['s'+q],J_['e'+q],J_['g'+q]*.55+J_['w'+q]*.45; T=J_['neck']+np.array([X,Y],float); d=T-a; l1,l2=np.hypot(*(b-a)),np.hypot(*(c-b)); r=np.clip(np.hypot(*d),abs(l1-l2)+8,(l1+l2)*.995); d=d/np.hypot(*d)*r; al=np.degrees(np.arccos(np.clip((l1*l1+r*r-l2*l2)/(2*l1*r),-1,1)))*(1 if (q=='L')!=bool(duoi) else -1); u=ang(d)-al if q=='L' else ang(d)-al; e=R(d/r*l1,-al); f=d-e; w=lambda v:(v+180)%360-180
    U=w(ang(e)-ang(b-a)); return {'U'+q:U,'F'+q:w(ang(f)-ang(c-b)-U)}
def chuoi(K,t):
    """K = [(second, pose dict)]: smooth between the poses, every value on its own soft curve"""
    from scipy.interpolate import PchipInterpolator as I
    n=sorted({k for _,d in K for k in d}); T=[a for a,_ in K]; o={}; last={k:0. for k in n}
    A=[]; 
    for _,d in K: last={**last,**d}; A.append([last[k] for k in n])
    v=I(T,np.array(A,float))(np.clip(t,T[0],T[-1])); return dict(zip(n,v))
