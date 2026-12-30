"""New heads on the running bodies. The body loses its old head, the new head (neck and collar included) rides on a smoothed neck path, so it never jumps with the drawing."""
from chay import *
HD=dict(VB=dict(n='HB',k=.232,p={1:(387,1042),2:(568,958),3:(483,1011),4:(369,1019)},chin={1:940,2:985,3:980,4:955}),VI=dict(n='HJ',k=.243,p={1:(471,945),2:(539,903),3:(423,903),4:(400,931)},chin={1:893,2:950,3:845,4:890}))
SK=dict(VB=(.97,1.02,1.10),VI=(1.10,1.10,1.10))                # b g r: less orange
def sprite(t,i,S=2):
    h=HD[t]; a=cv2.imread(f'{M}{h["n"]}_{i}.png',-1).astype('f4'); f=a[...,:3]; sk=(f[...,2]>120)&(f[...,2]-f[...,0]>45)&(f[...,1]>f[...,2]*.42)
    q=cv2.GaussianBlur(sk.astype('f4'),(0,0),4)[...,None]; g=np.clip(f*np.array(SK[t],'f4'),0,255) if t=='VI' else np.clip(f*np.array([1.16,1.05,.98],'f4'),0,255); f=f*(1-q)+g*q
    if t=='VI':
        pk=np.clip((f[...,2]-f[...,1]-90)/40,0,1)*(f[...,0]>f[...,1]*1.05)*(np.arange(f.shape[0])[:,None]>h['chin'][i]-40); pk=cv2.GaussianBlur(pk.astype('f4'),(0,0),1.5)[...,None]; f=f*(1-pk)+np.clip(np.array([178,108,238],'f4')*(f[...,2:]/225),0,255)*pk
    A=a[...,3]/255; r=9; op=cv2.morphologyEx((A>.5).astype('u1'),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(2*r+1,)*2)); soft=cv2.GaussianBlur(op.astype('f4'),(0,0),3); soft=np.clip((soft-.35)/.4,0,1); A=np.minimum(A,soft)          # no spikes of hair on the outline
    if t=='VI':                                             # the left tip of the drawn collar would stick out in front of the shoulder
        yy,xx=np.mgrid[0:A.shape[0],0:A.shape[1]]; A=A*(1-np.clip((yy-h['chin'][i]-6)/6,0,1)*np.clip(({1:186,2:284,3:172,4:108}[i]-xx)/4,0,1))
    a=np.dstack([f*A[...,None],A*255]); H,W=a.shape[:2]; x,y=h['p'][i]; c=h['chin'][i]*1.0; k=h['k']*S; c0=min(c,y-60); 
    return a,(x,y),k
def neckpath(m):
    """base of the neck over the cycle, smoothed: x,y,lean"""
    N=136; q=np.array([(lambda o:np.r_[fk(o)['T1'],o['a']])(m.at(n/N*2*D)) for n in range(N)]); f=np.fft.rfft(q,axis=0); f[3:]=0; return np.fft.irfft(f,N,axis=0)
def cut_head(t,i,im):
    p=np.array(P[f'{t}{i}'])[:,:2]; q=joints(t,i); T1=(q['Nsh']+q['Fsh'])/2; c=(p[0]+(p[3]+p[4])/2)/2; yy,xx=np.mgrid[:CH,:CW]; A=im[...,3]
    hd=np.hypot(xx-c[0],yy-c[1])<(150 if t=='VB' else 182); hd&=yy<T1[1]-(8 if t=='VB' else 34)+.25*(xx-T1[0])*0; f=im[...,:3]/np.maximum(A[...,None]/255,1e-3); skin=(f[...,2]>95)&(f[...,2]-f[...,0]>40)&(f[...,1]>f[...,2]*.46)&(f[...,0]<f[...,1])&(f[...,1]<f[...,2]*.80); nk=skin&(np.hypot(xx-T1[0]+15,yy-T1[1]+25)<85)&(yy<T1[1]+20)
    if t=='VI': hd|=(yy<T1[1]-2)&(xx<T1[0]-52)&(xx>T1[0]-190)&(yy>T1[1]-90)
    n_,l_,st,_=cv2.connectedComponentsWithStats(((nk|hd)&(A>60)).astype('u1')); j=l_[int(c[1]),int(c[0])]; hd|=cv2.dilate((l_==j).astype('u1')*nk.astype('u1'),np.ones((7,7)))>0; m=1-cv2.GaussianBlur(hd.astype('f4'),(3,3),0); im*=m[...,None]; n_,l_,st,_=cv2.connectedComponentsWithStats((im[...,3]>40).astype('u1')); ok=np.isin(l_,[j for j in range(1,n_) if st[j,4]>4000]); im*=cv2.dilate(ok.astype('u1'),np.ones((3,3)))[...,None]; return im
LEG=dict(VB=[(2.18,2.55,8,7)],VI=[(.36,.78,5,4)])
BT=dict(VB=(1.10,1.03,.99),VI=(1.30,1.20,.98))
def tone(t,im):                                            # arms and legs get the colour of the new face
    A=im[...,3:]/255; f=im[...,:3]/np.maximum(A,1e-3); sk=(f[...,2]>70)&(f[...,2]-f[...,0]>30)&(f[...,1]>f[...,2]*.40)&(f[...,0]<f[...,1]*.92)&(f[...,1]<f[...,2]*.82); q=cv2.GaussianBlur(sk.astype('f4'),(0,0),1.5)[...,None]; g=np.clip(f*np.array(BT[t],'f4'),0,255); im[...,:3]=(f*(1-q)+g*q)*A; return im
# bodies whose arms are taken from a neighbour, where a drawing would be bent too far (body number: arms of body)
ARM=dict(VB={4:6,5:6,8:7.6,9:7.8,10:12,11:12,44:47,45:47,46:47,50:49,61:59.7,62:60},VI={14:13.5,15:13.7,16:18,17:18,39:41,40:41,43:42,44:42.3,45:48,46:48,47:48})
class Runner(Man):
    def at(s,d):
        o=s.at0(d); n=ARM[s.t].get(int(d%(2*D)/(2*D)*68+1e-6))
        if n is not None: q=s.at0(n/68*2*D); o.update({k:q[k] for k in ('Nsh','Fsh','Nua','Nfa','Fua','Ffa')})
        return o
    def __init__(s,t):
        super().__init__(t); s.at0=s.__dict__.pop('at'); s.np_=neckpath(s); s.sp={i:sprite(t,i) for i in (1,2,3,4)}
        for i in s.K: s.K[i]['im']=tone(t,cut_head(t,i,s.K[i]['im'].copy()))
    def mix(s,d):                                           # legs of one drawing under the trunk of another, both bent to the very same pose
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
