import sys,subprocess,os
import numpy as np,cv2
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,'/mnt/project-files/bo-khung/duyet')
import khoac as K
from khop_tranh import KH
from kg import J as KJ
from tu_soi import Ghi
T_='D N sX eX wX gX sG eG wG gG hX kX aX tX hG kG aG tG'.split()
for n,s in KJ.items(): KH[n]={k:tuple(map(float,v.split(','))) for k,v in zip(T_,s.split())}
TEN=dict(co='N',dau='D',Tvai='sX',Tkhuyu='eX',Ttay='wX',Pvai='sG',Pkhuyu='eG',Ptay='wG',Thang='hX',Tgoi='kX',Tco='aX',Tmui='tX',Phang='hG',Pgoi='kG',Pco='aG',Pmui='tG')
KHUNG=dict(neuer=(440,(620,1220),24.),lampard=(250,(650,1220),8.))
BEATS=dict(
 neuer=[('gn01',-.45,'a'),('tn02',-.36,'t'),('n01',-.31,'n'),('gn03',-.27,'a'),('gn04',-.18,'a'),('gn05',-.09,'a'),('n02',-.045,'n'),('n03',0,'n'),('gn06',.045,'a'),('tn04',.10,'t'),('gn07',.17,'a')],
 lampard=[('gl02',-.45,'p'),('g02',-.385,'g'),('gl05',-.32,'p'),('v01',-.275,'v'),('tl02',-.235,'t'),('gl06',-.19,'p'),('v02',-.14,'v'),('tl01',-.09,'t'),('v03',-.045,'v'),('tl03',0,'t'),('tl04',.04,'t'),('g05',.075,'g'),('gl08',.11,'p'),('g01',.14,'g'),('gl09',.18,'p'),('gl10',.225,'p'),('g08',.27,'g'),('gl11',.31,'p')])
import os,json as _js
if os.environ.get('BEATS'): BEATS.update(_js.loads(os.environ['BEATS']))
if os.environ.get('VB'): KHUNG['lampard']=(250,(650,1220),float(os.environ['VB']))
OUT=os.environ.get('OUT',H)
def tao(ai):
    s=K.Nguoi.__new__(K.Nguoi); s.tt,s.goc,s.cao=K.MAY[ai]; s.may=K.May(s.goc,cao=s.cao,xa=6.,tieu=2200,W=520,H=900,dat=.53)
    s.K=[int(np.clip(K.CT+round(t*K.FPS),0,len(K.A)-1)) for _,t,_ in BEATS[ai]]; s.T=[]
    I=K.I
    for (n,t,g),k in zip(BEATS[ai],s.K):
        im=cv2.imread(f'{H}/{n}.png',-1); assert im is not None,n
        Kn={a:np.array(v) for a,v in KH[n].items()}; J=np.zeros((len(K.TEN),2)); hong=(Kn['hX']+Kn['hG'])/2
        for a,b in TEN.items(): J[I[a]]=Kn[b]
        J[I['hong']]=hong; J[I['lung']]=(hong+Kn['N'])/2; J[I['dinh']]=Kn['D']+(Kn['D']-Kn['N'])*.6
        P,_=s.may.chieu(K.A[k],K.A[k,0].copy()); than=lambda Q: np.linalg.norm(Q[I['co']]-(Q[I['Thang']]+Q[I['Phang']])/2)
        s.T.append(dict(n=n,im=im,J=J,P=P,ti=than(J)/than(P),g=g))
    for t in s.T:
        if ai=='neuer':
            im=t['im']; v=im[...,:3].astype(int); m=((im[...,3]>250)&(v.max(-1)<60)).astype('u1'); m[int(.45*len(m)):]=0; m[:int(.17*len(m))]=0
            cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
            t['co']=max(max(cv2.minAreaRect(c)[1]) for c in cs if .05*len(m)<max(cv2.minAreaRect(c)[1])<.2*len(m) and cv2.contourArea(c)>300)
        else: t['co']=np.linalg.norm(t['J'][I['dau']]-t['J'][I['co']])
    for t in s.T: t['co']=dict(t=1.37 if ai=='neuer' else 1.73,n=1.55,v=2.62,g=1.43).get(t['g'],1.)
    nhom=(lambda t:'n') if ai=='neuer' else (lambda t:t['g'])
    co={g:np.median([t['co'] for t in s.T if nhom(t)==g]) for g in {nhom(t) for t in s.T}}
    if ai=='neuer': k=float(np.median([s.may.f/6.*t['ti']/t['co'] for t in s.T])); 
    else: k=float(np.median([s.may.f/6.*t['ti']/co[nhom(t)] for t in s.T]))
    for t in s.T: t['pm']=k*(t['co'] if ai=='neuer' else co[nhom(t)])
    K._C[ai]=s; return s
TEN_HIEN=dict(neuer='Neuer',lampard='Lampard'); t0=-.45
V_=None
for ai in sys.argv[1:]:
    s=tao(ai); ghi=Ghi(24,1080,1920); t1=.22 if ai=='neuer' else .34; n_=int(round((t1-t0)*24))+1
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',f'{OUT}/{ai}.mp4'],stdin=subprocess.PIPE)
    V=[]
    for i in range(n_):
        t=t0+i/24
        O=np.zeros((1920,1080,3),np.float32); O[:]=(62,128,66); O[:600]=(60,40,32); cv2.line(O,(0,1220),(1080,1220),(230,230,230),4)
        pm,bx,v=KHUNG[ai]; K.SAU=lambda O_:K.bong(O_,ai,t,bx,pm,v=v); K.ve(O,ai,t,bx,pm)
        Q,tr=K.LAST
        ghi.nguoi(i,TEN_HIEN[ai],{a:Q[K.I[a]] for a in TEN},pm=pm,tranh=tr)
        c,R=K.LASTB; ghi.bong(i,c,R)
        if abs(t)<1/48: ghi.cham(i,TEN_HIEN[ai],'P')
        o=O.clip(0,255).astype('u1'); p.stdin.write(o.tobytes()); V.append(cv2.resize(o[300:1800],(360,500)))
        cv2.imwrite(f'{OUT}/{ai}-{i:02d}.jpg',o[300:1800])
    p.stdin.close(); p.wait()
    while len(V)%6: V.append(np.zeros_like(V[0]))
    cv2.imwrite(f'{OUT}/{ai}-to.jpg',np.vstack([np.hstack(V[i:i+6]) for i in range(0,len(V),6)]))
    ghi.luu(f'{OUT}/khop-{ai}.json')
