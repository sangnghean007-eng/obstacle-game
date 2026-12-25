"""Seam-free second pass over cast/r72/body: arms without cut outlines or white rims (the rig inks the whole arm at once), and two more casts of the same painted body:
a_* = Argentina (sky and white stripes, white shorts and socks, tan skin), r_* = France with fair skin (Rabiot). Same joints as parts.js, so nothing in the rig moves."""
import cv2, numpy as np, json, re
B='cast/r72/body/'; J=json.loads(re.search(r'BODY_PARTS = (.*?);\n',open(B+'parts.js').read()).group(1))
P={n:cv2.imread(B+n+'.png',-1) for n in ('torso','upper','fore','shorts','shortsN','thigh','sock','boot')}
def dist(a): return cv2.distanceTransform((a>128).astype(np.uint8),cv2.DIST_L2,5)
def rim(p,skin):   # white rim light and leftovers of the old background near the cut edge -> the part's own paint
    c=p[...,:3]; a=p[...,3]; d=dist(a); f=c.astype(int); mx=f.max(2); mn=f.min(2); sat=(mx-mn)/np.maximum(mx,1)
    m=((sat<.33)&(mx>118)) if skin else ((mx>125)&(sat<.55)); m&=(d<46)&(a>0); m=cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8)); s=3; q=cv2.inpaint(cv2.resize(c,None,fx=1/s,fy=1/s,interpolation=cv2.INTER_AREA),cv2.resize(m,None,fx=1/s,fy=1/s,interpolation=cv2.INTER_NEAREST),4,cv2.INPAINT_TELEA) if False else None
    sm=cv2.resize(c,(c.shape[1]//3,c.shape[0]//3),interpolation=cv2.INTER_AREA); mm=cv2.resize(m,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_NEAREST); r=cv2.resize(cv2.inpaint(sm,mm,5,cv2.INPAINT_TELEA),(c.shape[1],c.shape[0]),interpolation=cv2.INTER_CUBIC)
    w=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]; p=p.copy(); p[...,:3]=(c*(1-w)+r*w).astype(np.uint8); return p
def axis(n):
    j=J[n]; a=np.array(j['a'],float); b=np.array(j['b'],float); L=np.hypot(*(b-a)); u=(b-a)/L; h,w=P[n].shape[:2]; y,x=np.mgrid[0:h,0:w]; return ((x-a[0])*u[0]+(y-a[1])*u[1])/L, (-(x-a[0])*u[1]+(y-a[1])*u[0])/L
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# number: the stray dot between 1 and 0
s=P['shorts']; c=s[...,:3]; j=J['shorts']; x0,y0=[int(j['a'][i]+((369,1177)[i]-(405,1125)[i])*3) for i in (0,1)]; m=np.zeros(c.shape[:2],np.uint8); cv2.circle(m,(x0,y0),22,1,-1); s[...,:3]=cv2.inpaint(c,m,7,cv2.INPAINT_TELEA)
for n in ('upper','fore'): P[n]=rim(P[n],True)
for n in ('torso','shorts','shortsN','sock'): P[n]=rim(P[n],False) if n!='sock' else P[n]
P['thigh']=rim(P['thigh'],True)
# arms: old ink off, sleeve cap and elbow end fade out so the paint runs on
for n in ('upper','fore'):
    a=P[n][...,3]; e=cv2.erode((a>128).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))).astype(np.float32); e=np.clip((cv2.GaussianBlur(e,(0,0),2)-.5)*3+.5,0,1); s,_=axis(n)
    if n=='upper': e*=(1-ss(.60,.86,s))
    else: e*=ss(-.10,.14,s)
    P[n][...,3]=(e*255).astype(np.uint8)
def skin_mask(c): f=c.astype(np.float32); return cv2.GaussianBlur(((f[...,2]>f[...,0]*1.25)&(f[...,2]>45)).astype(np.float32),(0,0),1.5)
def tone(c,g,k): f=c.astype(np.float32); w=(skin_mask(c)*k)[...,None]; return np.clip(f*(1-w)+np.minimum(f*g,250)*w,0,255).astype(np.uint8)
FAIR=np.array([2.05,1.62,1.34],np.float32); TAN=np.array([1.75,1.45,1.25],np.float32)
def arg(n,p):
    c=p[...,:3].copy(); f=c.astype(np.float32)
    if n=='torso':   # swoosh and crest off
        s,_=axis(n); g=((f[...,1]>f[...,0]*.92)&(f.max(2)>70)).astype(np.uint8); g=cv2.dilate(g,np.ones((13,13),np.uint8)); c=cv2.inpaint(c,g,7,cv2.INPAINT_TELEA); f=c.astype(np.float32)
    k=skin_mask(p[...,:3]) if n in('upper',) else np.zeros(c.shape[:2],np.float32); v=np.clip(f.max(2)/98,0,1.12); v=np.clip(.34+.76*v,0,1.0); v=np.where(f.max(2)<34,f.max(2)/34*.45,v); w=np.array([242,244,243],np.float32)
    col=np.broadcast_to(w,c.shape).copy()
    if n in('torso','upper'):
        s,t=axis(n); per,wd,ph=(.215,.5,.05) if n=='torso' else (.30,.5,.10); st=((t+ph+.06*np.sin(s*3)*(n=='torso'))/per)%1; q=ss(0,.05,st)*(1-ss(wd,wd+.05,st)); col=col*(1-q[...,None])+np.array([228,185,122],np.float32)*q[...,None]
    o=col*v[...,None]*np.array([1.0,.985,.965],np.float32); o=o*(1-k[...,None])+f*k[...,None]; return np.dstack([np.clip(o,0,255).astype(np.uint8),p[...,3]])
SK={}
def samp(q,n,lo,hi): c=q[...,:3].astype(int); s,_=axis(n); m=(q[...,3]>200)&(s>lo)&(s<hi)&(c[...,2]>c[...,0]*1.25)&(c[...,2]>90); return '#%02x%02x%02x'%tuple(int(v) for v in np.median(c[m],axis=0)[::-1])
for n,p in P.items():
    cv2.imwrite(B+'s_'+n+'.png',p)
    q=p.copy(); q[...,:3]=tone(p[...,:3],FAIR,1) if n in('upper','fore','thigh') else p[...,:3]; cv2.imwrite(B+'r_'+n+'.png',q)
    q=p.copy()
    if n in('torso','shorts','shortsN','sock','upper'): q=arg('shortsN' if n=='shorts' else n,P['shortsN'] if n=='shorts' else p)
    if n in('upper','fore','thigh'): q[...,:3]=tone(q[...,:3],TAN,1)
    cv2.imwrite(B+'a_'+n+'.png',q)
for k in 'sra': SK[k+'_']=[samp(cv2.imread(B+k+'_upper.png',-1),'upper',.45,.7),samp(cv2.imread(B+k+'_fore.png',-1),'fore',.1,.4)]
open(B+'skins.js','w').write('window.BODY_SKIN = '+json.dumps(SK)+';\n'); print(SK)
