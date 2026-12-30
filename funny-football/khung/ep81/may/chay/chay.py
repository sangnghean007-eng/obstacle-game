"""One drawing per frame: every whole run drawing is bent along its own bones towards its neighbour's pose (never cut, never blended); at the half way point the next drawing, bent to the very same pose, takes over."""
import cv2,numpy as np,json,sys
from numba import njit
from scipy.interpolate import PchipInterpolator
from keys import VQ,M,CW,CH,HX,GY
KN=dict(VB={1:'R',2:'R',3:'L',4:'R',5:'R',6:'L',7:'R',8:'R'},VI={1:'R',2:'R',3:'R',4:'R',5:'R',6:'L',7:'R'})     # which detected leg is the near one
ORD=dict(VB=[1,2,3,4,5,6,7,8],VI=[1,2,3,4,5,6,7]); D=1.7
P=json.load(open('/tmp/fi/pose.json')); J={n:i for i,n in enumerate(['nose','leye','reye','lear','rear','Lsh','Rsh','Lel','Rel','Lwr','Rwr','Lhip','Rhip','Lkn','Rkn','Lan','Ran','Ltoe','Ls','Lheel','Rtoe','Rs','Rheel'])}
BN=['torso','Nua','Nfa','Fua','Ffa','Nth','Nsh','Nft','Fth','Fsh','Fft']; DEP=[2,4,4,0,0,3,3,3,1,1,1]; RAD=[105,42,36,42,36,60,40,38,60,40,38]
WIJ=json.load(open('/tmp/fi/wi.json')); WIH={int(i):(np.array(p)[11]+np.array(p)[12])/2 for i,p in WIJ.items()}; WIS={}
def wsize(i):
    if i not in WIS: WIS[i]=cv2.imread(f'{M}WI_{i}.png',-1).shape
    return WIS[i]
def joints(t,i):
    if t=='VI': p=np.array(WIJ[str(i)])+[HX-WIH[i][0],GY-wsize(i)[0]]; P[f'VI{i}']=np.c_[p,np.ones(len(p))].tolist()
    p=np.array(P[f'{t}{i}'])[:,:2]; g=lambda n:p[J[n]]; n='LR'[KN[t][i]=='L']; f='LR'[n=='L']; q={}
    for s,l in (('N',n),('F',f)): q[s+'hip'],q[s+'kn'],q[s+'an'],q[s+'toe']=g(l+'hip'),g(l+'kn'),g(l+'an'),g(l+'toe')
    for s,l in ((('N','R'),('F','L')) if t=='VI' else (('N','L'),('F','R'))): q[s+'sh'],q[s+'el'],q[s+'wr']=g(l+'sh'),g(l+'el'),g(l+'wr')
    return q
def pars(q):                                               # joints -> angles and lengths
    H=(q['Nhip']+q['Fhip'])/2; S=(q['Nsh']+q['Fsh'])/2; v=S-H; L=np.hypot(*v); a=np.arctan2(v[0],-v[1]); c,s=np.cos(-a),np.sin(-a); R=np.array([[c,-s],[s,c]]); o=dict(H=H,a=a,L=L)
    for k in ('Nsh','Fsh','Nhip','Fhip'): o[k]=R@(q[k]-H)
    for b,u,w in (('Nua','Nsh','Nel'),('Nfa','Nel','Nwr'),('Fua','Fsh','Fel'),('Ffa','Fel','Fwr'),('Nth','Nhip','Nkn'),('Nsn','Nkn','Nan'),('Nft','Nan','Ntoe'),('Fth','Fhip','Fkn'),('Fsn','Fkn','Fan'),('Fft','Fan','Ftoe')): v=q[w]-q[u]; o[b]=np.array([np.arctan2(v[0],v[1]),np.hypot(*v)])
    return o
def fk(o):
    c,s=np.cos(o['a']),np.sin(o['a']); R=np.array([[c,-s],[s,c]]); H=o['H']; q={k:H+R@o[k] for k in ('Nsh','Fsh','Nhip','Fhip')}; q['T0']=H; q['T1']=H+R@np.array([0,-o['L']]); d=lambda b:o[b][1]*np.array([np.sin(o[b][0]),np.cos(o[b][0])])
    for s_ in 'NF': q[s_+'el']=q[s_+'sh']+d(s_+'ua'); q[s_+'wr']=q[s_+'el']+d(s_+'fa'); q[s_+'kn']=q[s_+'hip']+d(s_+'th'); q[s_+'an']=q[s_+'kn']+d(s_+'sn'); q[s_+'toe']=q[s_+'an']+d(s_+'ft')
    return q
SW=dict(VB=[(0,1),(.16,2),(.47,3),(.68,4),(1.47,5),(1.97,6),(2.22,8),(3.14,1)],VI=[(0,1),(.06,2),(.22,3),(.55,4),(1.38,5),(2.03,6),(2.36,7),(3.22,1)]); SWA=[(0,1),(.14,3),(.66,6),(.98,4),(1.48,5),(2.14,6),(2.62,7),(3.2,1)]       # from which metre which drawing is used
SEG=[('T0','T1'),('Nsh','Nel'),('Nel','Nwr'),('Fsh','Fel'),('Fel','Fwr'),('Nhip','Nkn'),('Nkn','Nan'),('Nan','Ntoe'),('Fhip','Fkn'),('Fkn','Fan'),('Fan','Ftoe')]
def segs(q): return np.array([[q[a],q[b]] for a,b in SEG])
def cyc(t):
    Q=VQ[t]; U=2.12/Q['h']; o=ORD[t]; X=[]
    if t=='VI':
        ft=lambda i,s:(lambda q:((q[s+'an']+q[s+'toe'])/2-(q['Nhip']+q['Fhip'])/2)[0]*U*.45)(joints(t,i)); a=[ft(i,'F') for i in (1,2,3)]; b=[ft(i,'N') for i in (5,6)]; q4=ft(4,'F')-a[0]; q7=ft(7,'N')-b[0]; X=[0,a[1]-a[0],a[2]-a[0],q4,D,D+b[1]-b[0],D+q7]; print('X',np.round(X,2)); 
    for st,g in enumerate((o[:4],o[4:]) if t!='VI' else ()):
        oc=Q['P'][g[0]][1]*U
        X+=[st*D+oc-Q['P'][i][1]*U for i in g]
    A=[pars(joints(t,i)) for i in o]; X=np.array(X); x=np.r_[X-2*D,X,X+2*D]; F={}
    for k in A[0]:
        v=np.array([np.atleast_1d(a[k]) for a in A]).astype(float)
        if k=='a' or v.shape[1]==2 and k not in ('H','Nsh','Fsh','Nhip','Fhip'):
            w=np.r_[v[:,0],v[:,0],v[:,0]]; w=np.unwrap(w); v3=np.c_[w,np.tile(v[:,1:],(3,1))] if v.shape[1]>1 else w[:,None]
        else: v3=np.tile(v,(3,1))
        F[k]=PchipInterpolator(x,v3,axis=0)
    if t=='VI':                                             # the arms swing on their own clock: forward at 0, past the body at .85, back at 1.7, past the body at 2.5
        AN=[(0,1),(.30,3),(.80,6),(1.25,4),(1.70,5),(2.42,6),(2.95,7)]; Ad={i:pars(joints(t,i)) for i in (1,3,4,5,6,7)}; xa=np.array([d for d,_ in AN]); x3=np.r_[xa-2*D,xa,xa+2*D]
        for k in ('Nsh','Fsh','Nua','Nfa','Fua','Ffa'):
            v=np.array([Ad[i][k] for _,i in AN],float)
            if k[1:]!='sh': w=np.unwrap(np.r_[v[:,0],v[:,0],v[:,0]]); v3=np.c_[w,np.tile(v[:,1:],(3,1))]
            else: v3=np.tile(v,(3,1))
            F[k]=PchipInterpolator(x3,v3,axis=0)
    def at(d): return {k:(f(d) if len(f(d))>1 else float(f(d)[0])) for k,f in F.items()}
    return X,at,o
@njit
def rast(V,W,T,O,h,w):
    m=np.full((h,w,2),-1.0,np.float32)
    for q in range(len(O)):
        a,b,c=T[O[q]]; x0,y0=V[a]; x1,y1=V[b]; x2,y2=V[c]; d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(d)<1e-6: continue
        for y in range(max(0,int(np.floor(min(y0,y1,y2)))),min(h,int(np.ceil(max(y0,y1,y2)))+1)):
            for x in range(max(0,int(np.floor(min(x0,x1,x2)))),min(w,int(np.ceil(max(x0,x1,x2)))+1)):
                u=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d; v=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d
                if u>=-1e-4 and v>=-1e-4 and u+v<=1.0001: m[y,x,0]=W[a,0]+u*(W[b,0]-W[a,0])+v*(W[c,0]-W[a,0]); m[y,x,1]=W[a,1]+u*(W[b,1]-W[a,1])+v*(W[c,1]-W[a,1])
    return m
def canvas(t,i,src=M):
    a=cv2.imread(f'{src}{"WI" if t=="VI" else t}_{i}.png',-1).astype('f4'); h,w=a.shape[:2]; a[...,:3]*=a[...,3:]/255; return cv2.warpAffine(a,np.float32([[1,0,HX-(WIH[i][0] if t=='VI' else VQ[t]['P'][i][0]/.45)],[0,1,GY-h]]),(CW,CH),flags=cv2.INTER_LINEAR)
class Man:
    def __init__(s,t):
        s.t=t; s.X,s.at,s.o=cyc(t); s.K={}
        for i in s.o: s.K[i]=s.prep(i)
    def prep(s,i,G=6):
        im=canvas(s.t,i); A=im[...,3]; q=joints(s.t,i); q['T0']=(q['Nhip']+q['Fhip'])/2; q['T1']=(q['Nsh']+q['Fsh'])/2; S=segs(q).copy()
        for b in (2,4): v=S[b,1]-S[b,0]; S[b,1]+=v/np.hypot(*v)*45
        for b in (7,10): v=S[b,1]-S[b,0]; S[b,1]+=v/np.hypot(*v)*18
        ys,xs=np.mgrid[0:CH:G,0:CW:G]; W=np.c_[xs.ravel(),ys.ravel()].astype('f4'); s_=[]
        c=im[...,:3]/np.maximum(im[...,3:]/255,1e-3); c=cv2.blur(c,(5,5))[W[:,1].astype(int),W[:,0].astype(int)]; b_,g_,r_=c.T
        cloth=(c.max(1)>75); skin=(r_>110)&(g_>60)&(b_<g_*.98)&(r_-b_>50)&(g_/np.maximum(r_,1)>.42); yy=W[:,1]
        for b in range(11):
            p,e=S[b]; v=e-p; u=np.clip(((W-p)@v)/(v@v),0,1); d=np.hypot(*(W-p-u[:,None]*v).T)/(RAD[b]*(1+(.45*u if b in (2,4) else 0)))
            if b==0: d=d+skin*1.2*(yy>q['T1'][1]+40)
            if b in (2,4): d=d+(~skin&cloth)*.8
            d=d+{0:.0,4:-.30,3:-.12,1:.0}.get(DEP[b],0)
            if b in (3,4): d=d+.12
            s_.append(d)
        s_=np.array(s_).T; w=np.exp(-7*(s_-s_.min(1,keepdims=True))); w/=w.sum(1,keepdims=True); gh,gw=xs.shape
        w=cv2.blur(w.reshape(gh,gw,11).astype('f4'),(3,3)).reshape(-1,11); I=np.arange(gh*gw).reshape(gh,gw); a,b,c_,d_=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(); T=np.r_[np.c_[a,b,c_],np.c_[b,d_,c_]]
        al=cv2.dilate((A>2).astype('u1'),np.ones((2*G+1,)*2))[ys,xs].ravel()>0; T=T[al[T].any(1)]; return dict(im=im,W=W,w=w,T=T,S=segs(q),q=q)
    def bend(s,i,o,only=None):
        k=s.K[i]; S0=k['S']; S1=segs(fk(o)); W=k['W']; V=np.zeros_like(W)
        for b in range(11):
            a0,b0=S0[b]; a1,b1=S1[b]; u=b0-a0; v=b1-a1; L0,L1=np.hypot(*u),np.hypot(*v); th=np.arctan2(v[1],v[0])-np.arctan2(u[1],u[0]); r=np.clip(L1/L0,.8,1.25); e=u/L0; n=np.array([-e[1],e[0]]); c,si=np.cos(th),np.sin(th); R=np.array([[c,-si],[si,c]]); p=W-a0
            V+=k['w'][:,b:b+1]*((np.outer(p@e*r,e)+np.outer(p@n,n))@R.T+a1).astype('f4')
        T=k['T']; dom=k['w'].argmax(1); dep=np.array(DEP if (s.t,i) not in (('VB',3),('VI',2)) else [2,4,4,0,0,1,1,1,3,3,3])[dom]; e=np.max([np.hypot(*(V[T[:,x]]-V[T[:,y]]).T) for x,y in ((0,1),(1,2),(2,0))],0)
        g=np.array([0,1,1,2,2,3,3,3,4,4,4])[dom][T]; far=np.array([0,0,1,0,1,0,1,1,0,1,1])[dom][T]; mix=(g!=g[:,:1]).any(1); bad=mix&((far.max(1)>0)|((g>0).all(1)))&(e>11)|(e>40)|(((V[T[:,1],0]-V[T[:,0],0])*(V[T[:,2],1]-V[T[:,0],1])-(V[T[:,2],0]-V[T[:,0],0])*(V[T[:,1],1]-V[T[:,0],1]))*np.sign((W[T[:,1],0]-W[T[:,0],0])*(W[T[:,2],1]-W[T[:,0],1])-(W[T[:,2],0]-W[T[:,0],0])*(W[T[:,1],1]-W[T[:,0],1]))<=0); out=np.zeros((CH,CW,4),'f4'); lay=dep[T].min(1); ar=((g==1)|(g==2)); keep=np.ones(len(T),bool) if only is None else (ar.any(1) if only else ~ar.any(1))
        for z in range(5):
            O=np.where((lay==z)&~bad&keep)[0]; O=O[np.argsort(-np.array([0,1,2,1,2,1,2,3,1,2,3])[dom][T[O]].min(1),kind='stable')]
            if not len(O): continue
            mp=rast(V,W,T,O,CH,CW); q=cv2.remap(k['im'],mp[...,0],mp[...,1],cv2.INTER_LINEAR,borderValue=(0,0,0,0)); out=q+out*(1-q[...,3:]/255)
        return out
    def frame(s,d):
        d=d%(2*D); i=[n for x,n in SW[s.t] if d>=x][-1]; return s.bend(i,s.at(d)),i
BG=np.array([139,146,2])
def flat(a): return (a[...,:3]+BG*(1-a[...,3:]/255)).clip(0,255).astype('u1')
if __name__=='__main__':
    t=sys.argv[1]; m=Man(t); R=[]
    for n in range(24): f,i=m.frame(n/24*2*D); b=flat(f)[60:1250,230:1300].copy(); cv2.imwrite(f'out/{t}_{n:02d}.png',f); cv2.putText(b,f'{n} <{i}>',(10,50),0,1.6,(255,255,255),3); R.append(b)
    print(np.round(m.X,2)); cv2.imwrite(f'/tmp/fi/c_{t}.jpg',cv2.resize(np.vstack([np.hstack(R[k:k+8]) for k in (0,8,16)]),None,fx=.235,fy=.235,interpolation=3))
