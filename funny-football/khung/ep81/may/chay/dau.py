"""New heads on the running bodies. The body loses its old head, the new head (neck and collar included) rides on a smoothed neck path, so it never jumps with the drawing."""
from chay import *
from co import mk,da
HD=dict(VB=dict(n='HU',k=.247,dy={1:0,2:0,3:0,4:0}),VI=dict(n='HV',k=.272,dy={1:0,2:0,3:0,4:0}))
SK=dict(VB=(.97,1.02,1.10),VI=(1.10,1.10,1.10))                # b g r: less orange
def sprite(t,i,S=2):
    h=HD[t]; a,p,c=mk(h['n'],i); return a,p,h['k']*S
def neckpath(m):
    """base of the neck over the cycle, smoothed: x,y,lean"""
    N=136; q=np.array([(lambda o:np.r_[fk(o)['T1'],o['a']])(m.at(n/N*2*D)) for n in range(N)]); f=np.fft.rfft(q,axis=0); f[3:]=0; return np.fft.irfft(f,N,axis=0)
def cut_head(t,i,im):
    p=np.array(P[f'{t}{i}'])[:,:2]; q=joints(t,i); T1=(q['Nsh']+q['Fsh'])/2; c=(p[0]+(p[3]+p[4])/2)/2; yy,xx=np.mgrid[:CH,:CW]; A=im[...,3]
    hd=np.hypot(xx-c[0],yy-c[1])<(150 if t=='VB' else 182); hd&=yy<T1[1]-(8 if t=='VB' else 34)+.25*(xx-T1[0])*0; f=im[...,:3]/np.maximum(A[...,None]/255,1e-3); skin=(f[...,2]>95)&(f[...,2]-f[...,0]>40)&(f[...,1]>f[...,2]*.46)&(f[...,0]<f[...,1])&(f[...,1]<f[...,2]*.80); nk=skin&(np.hypot(xx-T1[0]+15,yy-T1[1]+25)<85)&(yy<T1[1]+20)
    if t=='VI': hd|=(yy<T1[1]-2)&(xx<T1[0]-52)&(xx>T1[0]-190)&(yy>T1[1]-90)
    n_,l_,st,_=cv2.connectedComponentsWithStats(((nk|hd)&(A>60)).astype('u1')); j=l_[int(c[1]),int(c[0])]; hd|=cv2.dilate((l_==j).astype('u1')*nk.astype('u1'),np.ones((7,7)))>0; m=1-cv2.GaussianBlur(hd.astype('f4'),(3,3),0); im*=m[...,None]; n_,l_,st,_=cv2.connectedComponentsWithStats((im[...,3]>40).astype('u1')); ok=np.isin(l_,[j for j in range(1,n_) if st[j,4]>4000]); im*=cv2.dilate(ok.astype('u1'),np.ones((3,3)))[...,None]; return im
LEG=dict(VB=[(2.18,2.55,8,7)],VI=[])
BT=dict(VB=(1.10,1.03,.99),VI=(1.02,1.0,1.0))
BAND={3:(797,465,86,62,3),4:(770,455,78,60,22),5:(747,477,78,58,14),8:(906,421,72,60,-33)}
def band(im,i0=0):                                           # captain's band: a clean white band with light green edges and a C
    A=im[...,3:]/255; f=im[...,:3]/np.maximum(A,1e-3); w=((f.min(2)>95)&(f.max(2)-f.min(2)<60)&(A[...,0]>.9)).astype('u1'); w[int(CH*.50):]=0; w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((15,15))); w=cv2.morphologyEx(w,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(31,31))); n,l,st,c=cv2.connectedComponentsWithStats(w); I=[i for i in range(1,n) if st[i,4]>900]
    if not I: I=[0]
    i=max(I,key=lambda i:c[i][0]); r=cv2.minAreaRect(np.argwhere(l==i)[:,::-1].astype('f4')); P=cv2.boxPoints(r); P=P[np.argsort(P[:,1])]; t=P[:2][np.argsort(P[:2,0])]; b_=P[2:][np.argsort(P[2:,0])]; Q=np.float32([t[0],t[1],b_[1],b_[0]])
    if np.hypot(*(Q[1]-Q[0]))<np.hypot(*(Q[3]-Q[0]))*1.0: Q=np.roll(Q,1,0)
    if i0 in BAND:
        x,y,w_,h_,an=BAND[i0]; c_,s_=np.cos(np.radians(an)),np.sin(np.radians(an)); Q=np.float32([[x+u*w_/2*c_-v*h_/2*s_,y+u*w_/2*s_+v*h_/2*c_] for u,v in((-1,-1),(1,-1),(1,1),(-1,1))])
    c0=Q.mean(0); Q=c0+(Q-c0)*np.float32([1.05]); W,H=240,170; s=np.zeros((H,W,4),'f4'); s[...]=(246,246,246,255); s[:30]=(130,222,160,255); s[-30:]=(130,222,160,255); sh=1-.22*np.abs(np.linspace(-1,1,W))**2; s[...,:3]*=sh[None,:,None]; s=s.clip(0,255).astype('u1').copy(); cv2.putText(s,'C',(W//2-34,H//2+33),0,3.0,(16,14,18,255),15,cv2.LINE_AA); cv2.rectangle(s,(0,0),(W-1,H-1),(14,10,12,255),9); s=s.astype('f4')
    if Q[1][0]<Q[0][0]: Q=Q[[1,0,3,2]]
    T=cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32(Q)); q=cv2.warpPerspective(cv2.GaussianBlur(s,(0,0),1.5),T,(im.shape[1],im.shape[0]),flags=cv2.INTER_LINEAR); a=q[...,3:]/255; q[...,:3]*=1; return q+im*(1-a)
def tone(t,im,i=0):
    if t=='VB': im=band(im,i)                                            # arms and legs get the colour of the new face
    A=im[...,3:]/255; f=im[...,:3]/np.maximum(A,1e-3); sk=(f[...,2]>70)&(f[...,2]-f[...,0]>30)&(f[...,1]>f[...,2]*.40)&(f[...,0]<f[...,1]*.92)&(f[...,1]<f[...,2]*.82); q=cv2.GaussianBlur(sk.astype('f4'),(0,0),1.5)[...,None]; g=np.clip(f*np.array(BT[t],'f4'),0,255); im[...,:3]=(f*(1-q)+g*q)*A; return im
# bodies whose arms are taken from a neighbour, where a drawing would be bent too far (body number: arms of body)
ARM=dict(VB={4:6,5:6,8:7.6,9:7.8,10:12,11:12,44:47,45:47,46:47,50:49,61:59.7,62:60},VI={})
def plain(im):                                              # the shorts lose their drawn number and chevrons (a clean set is laid on after bending)
    A=im[...,3]; f=im[...,:3]/np.maximum(A[...,None]/255,1e-3); dk=((f.max(2)<62)&(A>250)).astype('u1'); y0,y1=int(CH*.40),int(CH*.66); dk[:y0]=0; dk[y1:]=0; dk=cv2.morphologyEx(dk,cv2.MORPH_OPEN,np.ones((9,9))); n,l,st,_=cv2.connectedComponentsWithStats(dk)
    if n<2: return im
    k=(l==1+st[1:,4].argmax()).astype('u1'); full=cv2.morphologyEx(cv2.copyMakeBorder(k,60,60,60,60,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(61,61)))[60:-60,60:-60]; w=((full>0)&(f.min(2)>58)&((f.max(2)-f.min(2))<46)).astype('u1'); w=cv2.dilate(w,np.ones((9,9)))&(full); red=((full>0)&(f[...,2]>70)&(f[...,1]<45)&(f[...,0]<60)).astype('u1'); w|=cv2.dilate(red,np.ones((5,5)))&full; w=(w>0)&(A>200)
    g=cv2.inpaint(f.clip(0,255).astype('u1'),w.astype('u1'),5,cv2.INPAINT_TELEA).astype('f4'); g=np.where(w[...,None],np.minimum(g,np.array([40,36,36.])),f); im=im.copy(); im[...,:3]=g*A[...,None]/255; return im
_DE=None
def decal():
    global _DE
    if _DE is None:
        W,H=300,420; s=np.zeros((H,W,4),'u1'); from PIL import Image,ImageDraw,ImageFont; import glob; p=Image.fromarray(s); d=ImageDraw.Draw(p); ft=ImageFont.truetype([x for x in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'LiberationSans-Bold.ttf' in x][0],138); d.text((2,196),'18',font=ft,fill=(248,248,248,255))
        for j in range(5): y=26+j*74; d.line([(222,y),(252,y+28),(282,y)],fill=(248,248,248,255),width=19,joint='curve')
        _DE=np.array(p).astype('f4'); _DE[...,:3]*=_DE[...,3:]/255
    return _DE
def stamp(f,o):
    q=fk(o); a,b=q['Nhip'],q['Nkn']; v=b-a; L=np.hypot(*v); u=v/L; n=np.array([u[1],-u[0]]); n=-n if n[0]>0 else n            # n: towards the front (left)
    D_=decal(); h=L*.64; k=h/420; c=a+u*(L*.37)+n*(-12); ex=-n*k; ey=u*k; T=np.float32([[ex[0],ey[0],c[0]-ex[0]*160-ey[0]*210],[ex[1],ey[1],c[1]-ex[1]*160-ey[1]*210]]); g=cv2.warpAffine(cv2.GaussianBlur(D_,(0,0),1.0),T,(f.shape[1],f.shape[0]),flags=cv2.INTER_AREA)
    A=f[...,3:]/255; dk=(((f[...,:3]/np.maximum(A,1e-3)).max(2)<66)&(f[...,3]>240)).astype('u1'); dk=cv2.morphologyEx(dk,cv2.MORPH_OPEN,np.ones((7,7))); dk=cv2.erode(dk,np.ones((5,5))); dk=cv2.GaussianBlur(dk.astype('f4'),(3,3),0)[...,None]; g=g*dk; return g+f*(1-g[...,3:]/255)
class Runner(Man):
    def at(s,d):
        o=s.at0(d); n=ARM[s.t].get(int(d%(2*D)/(2*D)*68+1e-6))
        if n is not None: q=s.at0(n/68*2*D); o.update({k:q[k] for k in ('Nsh','Fsh','Nua','Nfa','Fua','Ffa')})
        return o
    def __init__(s,t):
        super().__init__(t); s.at0=s.__dict__.pop('at'); s.np_=neckpath(s); s.sp={i:sprite(t,i) for i in (1,2,3,4)}
        for i in s.K: q=tone(t,cut_head(t,i,s.K[i]['im'].copy()),i); s.K[i]['im']=plain(q) if t=='VI' else q
    def bend(s,i,o,only=None):
        if s.t!='VI': return super().bend(i,o)
        q=pars(joints('VI',i)); o=dict(o); wr=lambda a:(a+np.pi)%(2*np.pi)-np.pi; st={3:.16,6:.16}.get(i,.34)     # an arm never leaves its own drawing by more than a small swing: no torn cloth
        for k in ('Nua','Nfa','Fua','Ffa'): e=wr(o[k][0]-q[k][0]); o[k]=np.array([q[k][0]+st*np.tanh(e/st),q[k][1]+np.clip(o[k][1]-q[k][1],-6,6)])
        for k in ('Nsh','Fsh'): o[k]=q[k]+np.clip(o[k]-q[k],-7,7)
        return super().bend(i,o,only)
    def mix(s,d):
        if s.t!='VI': return s.mixb(d)
        f,i=s.mixv(d); return stamp(f,s.at(d%(2*D))),i
    def mixv(s,d):
        d=d%(2*D); o=s.at(d); lo=[n for x,n in SW['VI'] if d>=x][-1]; hi=[n for x,n in SWA if d>=x][-1]; A=s.bend(hi,o)
        if hi==lo: return A,hi
        B=s.bend(lo,o,0); C=s.bend(hi,o,1); y=o['H'][1]-(34 if lo==4 else 10); w=np.clip((np.arange(CH)-y)/10+.5,0,1)[:,None,None].astype('f4'); return C+(A*(1-w)+B*w)*(1-C[...,3:]/255),(hi,lo)
    def mixb(s,d):                                           # legs of one drawing under the trunk of another, both bent to the very same pose
        d=d%(2*D); o=s.at(d); up=[n for x,n in SW[s.t] if d>=x][-1]
        for a,b,lo,hi in LEG[s.t]:
            if a<=d<b:
                A=s.bend(hi,o); B=s.bend(lo,o); y=o['H'][1]-6; w=np.clip((np.arange(CH)-y)/10+.5,0,1)[:,None,None].astype('f4'); return A*(1-w)+B*w,(hi,lo)
        return s.bend(up,o),up
    def close(s,f): return s.close1(s.close1(f))
    def close1(s,f):                                         # slits between two parts are filled from their edges
        A=(f[...,3]>128).astype('u1'); C=cv2.morphologyEx(A,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(15,15))); M_=((C>0)&(A==0)).astype('u1')
        nl,lb,st,_=cv2.connectedComponentsWithStats((A==0).astype('u1'),connectivity=4)
        for z in range(1,nl):
            if st[z,4]<2600: M_[lb==z]=1
        if M_.sum()==0: return f
        g=f.copy(); c=(f[...,:3]/np.maximum(f[...,3:]/255,1e-3)).clip(0,255).astype('u1'); c=cv2.inpaint(c,cv2.dilate(M_,np.ones((3,3))),4,cv2.INPAINT_TELEA); w=cv2.GaussianBlur(cv2.dilate(M_,np.ones((3,3))).astype('f4'),(3,3),0)[...,None]; return f*(1-w)+np.dstack([c,np.full(A.shape,255)]).astype('f4')*w
    def full(s,d,h=1,rot=0,dx=0,dy=0):
        f,i=s.mix(d); f=s.close(f); n=(d%(2*D))/(2*D)*len(s.np_); j=int(n); u=n-j; x,y,a=s.np_[j%136]*(1-u)+s.np_[(j+1)%136]*u
        im,(px,py),k=s.sp[h]; k/=2; th=np.degrees(a)*.55+rot; c,si=np.cos(np.radians(th))*k,np.sin(np.radians(th))*k; X,Y=x+OFF[s.t][0]+dx,y+OFF[s.t][1]+dy
        Mx=np.float32([[c,-si,X-c*px+si*py],[si,c,Y-si*px-c*py]]); b=cv2.warpAffine(cv2.GaussianBlur(im,(0,0),1.6),Mx,(CW,CH),flags=cv2.INTER_LINEAR); return b+f*(1-b[...,3:]/255)
OFF=dict(VB=(-6,0),VI=(-6,0))
if __name__=='__main__':
    R=[]
    for t in ('VB','VI'):
        m=Runner(t)
        for n in range(12): b=flat(m.full((n+.4)/12*3.4,h=1+n%4))[30:1250,330:1230].copy(); cv2.putText(b,f'{t}{n}',(10,50),0,1.6,(255,255,255),3); R.append(b)
    cv2.imwrite('z.jpg',cv2.resize(np.vstack([np.hstack(R[:12]),np.hstack(R[12:])]),None,fx=.185,fy=.185,interpolation=3)); cv2.imwrite('z1.jpg',cv2.resize(np.hstack([R[2],R[8],R[13],R[14]]),None,fx=.55,fy=.55,interpolation=3))
