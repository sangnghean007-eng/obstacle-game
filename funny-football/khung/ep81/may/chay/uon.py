"""uon.py: one whole drawing -> as many bent frames as wanted. Every frame is the drawing itself, bent smoothly along its own bones (never cut, never blended).
   Doll(png).frame({'trunk':deg,'head':deg,'La':deg,'Lf':deg,'Ra':deg,'Rf':deg,'dx':px,'dy':px,'Lk':(dx,dy) ankle,'Rk':(dx,dy)})    L = the man's left"""
import sys; sys.argv=[sys.argv[0]]+sys.argv[1:]
import cv2,numpy as np,os,json
sys.path.insert(0,'/tmp/fi'); os.chdir('/tmp/fi')
from pose import pose
from numba import njit
M='/home/user/obstacle-game/funny-football/khung/ep81/m/'; BGC=np.array([139.,146.,2.])
SEG=['trunk','head','La','Lf','Ra','Rf','Lt','Ls','Lo','Rt','Rs','Ro']
@njit
def rast(V,W,T,h,w):
    m=np.full((h,w,2),-9.0,np.float32)
    for q in range(len(T)):
        a,b,c=T[q]; x0,y0=V[a]; x1,y1=V[b]; x2,y2=V[c]; d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(d)<1e-6: continue
        for y in range(max(0,int(np.floor(min(y0,y1,y2)))),min(h,int(np.ceil(max(y0,y1,y2)))+1)):
            for x in range(max(0,int(np.floor(min(x0,x1,x2)))),min(w,int(np.ceil(max(x0,x1,x2)))+1)):
                u=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d; v=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d
                if u>=-1e-4 and v>=-1e-4 and u+v<=1.0001: m[y,x,0]=W[a,0]+u*(W[b,0]-W[a,0])+v*(W[c,0]-W[a,0]); m[y,x,1]=W[a,1]+u*(W[b,1]-W[a,1])+v*(W[c,1]-W[a,1])
    return m
R2=lambda a:np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
class Doll:
    def __init__(s,png,H=1100,pad=(.22,.14),joints=None,stiff=9.,rad=None,flip=False):
        a=cv2.imread(M+png+'.png',-1).astype('f4'); 
        if flip: a=a[:,::-1].copy()
        k=H/a.shape[0]; a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); h,w=a.shape[:2]; px,py=int(pad[0]*H),int(pad[1]*H); s.im=cv2.copyMakeBorder(a,py,30,px,px,cv2.BORDER_CONSTANT); s.h,s.w=s.im.shape[:2]; s.foot=(s.h-30); s.k=k
        A=s.im[...,3:]/255; f=(s.im[...,:3]+BGC*(1-A)).astype('u1'); p=pose(f)[:,:2]; s.p=p; g=lambda i:p[i].copy()
        J=dict(nose=g(0),Ls=g(5),Rs=g(6),Le=g(7),Re=g(8),Lw=g(9),Rw=g(10),Lh=g(11),Rh=g(12),Lk=g(13),Rk=g(14),La=g(15),Ra=g(16),Lt=g(17),Rt=g(20))
        for q,v in (joints or {}).items(): J[q]=np.array(v,float)
        J['H']=(J['Lh']+J['Rh'])/2; J['N']=(J['Ls']+J['Rs'])/2; J['T']=J['N']+(J['nose']-J['N'])*1.75; s.J=J
        for q in 'LR': v=J[q+'w']-J[q+'e']; J[q+'x']=J[q+'w']+v/np.hypot(*v)*H*.055; v=J[q+'t']-J[q+'a']; J[q+'y']=J[q+'t']+v/np.hypot(*v)*H*.02
        S=dict(trunk=('H','N'),head=('N','T'),La=('Ls','Le'),Lf=('Le','Lx'),Ra=('Rs','Re'),Rf=('Re','Rx'),Lt=('Lh','Lk'),Ls=('Lk','La'),Lo=('La','Ly'),Rt=('Rh','Rk'),Rs=('Rk','Ra'),Ro=('Ra','Ry')); s.S=S
        r=dict(trunk=.085,head=.075,La=.035,Lf=.032,Ra=.035,Rf=.032,Lt=.055,Ls=.036,Lo=.030,Rt=.055,Rs=.036,Ro=.030); r.update(rad or {})
        G=8; ys,xs=np.mgrid[0:s.h:G,0:s.w:G]; W=np.c_[xs.ravel(),ys.ravel()].astype('f4'); D=[]
        for b in SEG:
            u0,u1=J[S[b][0]],J[S[b][1]]; v=u1-u0; u=np.clip(((W-u0)@v)/(v@v),0,1); d=np.hypot(*(W-u0-u[:,None]*v).T)/(r[b]*H); D.append(d-(.25 if b[1:] in('f','a') and b!='head' else 0))
        D=np.array(D).T; w=np.exp(-stiff*(D-D.min(1,keepdims=True))); w/=w.sum(1,keepdims=True); gh,gw=xs.shape
        w=cv2.GaussianBlur(w.reshape(gh,gw,12).astype('f4'),(0,0),1.6).reshape(-1,12); s.wt=w/w.sum(1,keepdims=True); I=np.arange(gh*gw).reshape(gh,gw); a_,b_,c_,d_=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(); T=np.r_[np.c_[a_,b_,c_],np.c_[b_,d_,c_]]
        al=cv2.dilate((s.im[...,3]>2).astype('u1'),np.ones((25,25)))[ys,xs].ravel()>0; s.T=T[al[T].any(1)]; s.W=W
    def frame(s,o):
        J=s.J; d=lambda k:np.radians(o.get(k,0)); root=J['H']+[o.get('dx',0),o.get('dy',0)]; X={}; tr=d('trunk')
        X['trunk']=(tr,J['H'],root); at=lambda b,p:R2(X[b][0])@(p-X[b][1])+X[b][2]
        X['head']=(tr*.5+d('head'),J['N'],at('trunk',J['N']))
        for q in 'LR':
            X[q+'a']=(tr+d(q+'a'),J[q+'s'],at('trunk',J[q+'s'])); X[q+'f']=(X[q+'a'][0]+d(q+'f'),J[q+'e'],at(q+'a',J[q+'e']))
            h=root+(J[q+'h']-J['H']); an=J[q+'a']+np.array(o.get(q+'k',(0,0)),float); l1=np.hypot(*(J[q+'k']-J[q+'h'])); l2=np.hypot(*(J[q+'a']-J[q+'k'])); v=an-h; L=np.hypot(*v); f=max(1.,L/(l1+l2-.5)); L_=min(L,(l1+l2-.5))
            c0=np.arccos(np.clip((l1*l1+L_*L_-l2*l2)/(2*l1*L_),-1,1)); A_=J[q+'a']-J[q+'h']; B_=J[q+'k']-J[q+'h']; sg=np.sign(A_[0]*B_[1]-A_[1]*B_[0]) or 1; u=v/L; kn=h+R2(sg*c0)@u*l1*f
            ang=lambda a,b,c,e:np.arctan2(*(e-c)[::-1])-np.arctan2(*(b-a)[::-1])
            X[q+'t']=(ang(J[q+'h'],J[q+'k'],h,kn),J[q+'h'],h); X[q+'s']=(ang(J[q+'k'],J[q+'a'],kn,an),J[q+'k'],kn); X[q+'o']=(d(q+'o'),J[q+'a'],an)
        V=np.zeros_like(s.W)
        for i,b in enumerate(SEG): a,p,c=X[b]; V+=s.wt[:,i:i+1]*((s.W-p)@R2(a).T+c).astype('f4')
        m=rast(V,s.W,s.T,s.h,s.w); return cv2.remap(s.im,m[...,0],m[...,1],cv2.INTER_LINEAR,borderValue=(0,0,0,0))
def show(im,bg=(70,120,60)):
    A=im[...,3:]/255; return (im[...,:3]+np.array(bg)*(1-A)).clip(0,255).astype('u1')
def save(name,F):
    from PIL import Image
    O=M+'uon/'; os.makedirs(O,exist_ok=True); U=np.max([f[...,3] for f in F],0); ys,xs=np.where(U>4); x0,x1,y0,y1=max(0,xs.min()-2),xs.max()+3,max(0,ys.min()-2),ys.max()+3
    for i,f in enumerate(F): f=f[y0:y1,x0:x1]; A=f[...,3:]/255; g=np.dstack([f[...,:3]/np.maximum(A,1e-3),f[...,3:]]).clip(0,255).astype('u1'); Image.fromarray(g[...,[2,1,0,3]]).save(f'{O}{name}_{i:02d}.webp',quality=92,method=2)
    return dict(n=len(F),x0=int(x0),y0=int(y0),w=int(x1-x0),h=int(y1-y0))
if __name__=='__main__':
    R=[]
    for n in ('BS_1','BS_4','LD_3','LD_4','RW_1','RW_2','RW_3','RW_4'):
        q=Doll(n); f=show(q.frame({})); 
        for a,b in q.S.values(): cv2.line(f,tuple(int(z) for z in q.J[a]),tuple(int(z) for z in q.J[b]),(255,255,0),5)
        g=show(q.frame(dict(trunk=5,head=8,La=12,Ra=-12,Lf=10,Rf=-10,dy=20,dx=15))); R.append(cv2.resize(np.hstack([f,g]),(520,360),interpolation=3))
    cv2.imwrite('/tmp/u.jpg',np.vstack([np.hstack(R[:3]),np.hstack(R[3:6]),np.hstack(R[6:]+[R[0]*0])]))
