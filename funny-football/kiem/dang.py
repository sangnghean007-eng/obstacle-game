"""Watches every figure's body: does he run without getting anywhere, does he hold one pose?   python3 dang.py film.mp4 [--do]   (--do: print what was measured for each man)
Same free models as kho/dokhop (they find 26 joints on drawn men too), about 3 s of machine time for 1 s of film on 4 cores.
TAI-CHO  legs take steps as in a run while the man stays where he is against the scenery and does not grow or shrink
GIU-DANG no limb, trunk or head changes its angle: swaying the whole cut-out does not count as moving"""
import sys,os,glob,numpy as np,cv2
from multiprocessing import get_context
MO=os.path.join(os.environ.get('KIEM_MODELS',os.path.expanduser('~/.cache/kiem')),'nguoi'); B='https://huggingface.co/Tau-J/RTMPose/resolve/main/rtmposev1/onnx_sdk/'
TEN=dict(d='yolox_m_8xb8-300e_humanart-c2c7a14a',p='rtmpose-m_simcc-body7_pt-body7-halpe26_700e-256x192-4d3e73dd_20230605'); W,H,HZ=540,960,12
def tai():
    import urllib.request,zipfile; os.makedirs(MO,exist_ok=True)
    for f in TEN.values():
        if not glob.glob(f'{MO}/{f}/**/end2end.onnx',recursive=True): z=f'{MO}/{f}.zip'; urllib.request.urlretrieve(B+f+'.zip',z); zipfile.ZipFile(z).extractall(f'{MO}/{f}'); os.remove(z)
def init():
    global N,P; import onnxruntime as o; cv2.setNumThreads(1)
    def net(k): q=o.SessionOptions(); q.intra_op_num_threads=1; q.log_severity_level=3; return o.InferenceSession(glob.glob(f'{MO}/{TEN[k]}/**/end2end.onnx',recursive=True)[0],q,providers=['CPUExecutionProvider'])
    N,P=net('d'),net('p')
def men(F):
    r=640/H; q=np.full((640,640,3),114,'u1'); t=cv2.resize(F,None,fx=r,fy=r,interpolation=cv2.INTER_AREA); q[:t.shape[0],:t.shape[1]]=t; o=N.run(None,{N.get_inputs()[0].name:q.transpose(2,0,1)[None].astype('f4')}); d=np.asarray(o[0]); d=d.reshape(-1,d.shape[-1]); s=d[:,4] if d.shape[1]>4 else np.asarray(o[1]).ravel(); K=[]
    for i in np.argsort(-s):
        if s[i]<.45: break
        b=d[i,:4]/r
        if b[3]-b[1]>.13*H and all((max(0,min(b[2],k[2])-max(b[0],k[0]))*max(0,min(b[3],k[3])-max(b[1],k[1])))<.6*min((b[2]-b[0])*(b[3]-b[1]),(k[2]-k[0])*(k[3]-k[1])) for k in K): K.append(b)
    return K
def joints(F,b):
    w,h=192,256; c=np.array([(b[0]+b[2])/2,(b[1]+b[3])/2]); s=max((b[2]-b[0])*1.25/w,(b[3]-b[1])*1.25/h); q=cv2.warpAffine(F,np.array([[1/s,0,w/2-c[0]/s],[0,1/s,h/2-c[1]/s]]),(w,h),flags=cv2.INTER_AREA).astype('f4')
    q=(q-np.float32([123.675,116.28,103.53]))/np.float32([58.395,57.12,57.375]); x,y=P.run(None,{P.get_inputs()[0].name:q.transpose(2,0,1)[None]}); x,y=x[0],y[0]; return np.stack([(x.argmax(1)/2-w/2)*s+c[0],(y.argmax(1)/2-h/2)*s+c[1],np.minimum(x.max(1),y.max(1))],1).astype('f4')
def nhin(a):                                                                  # one frame: the men, and how the scenery moved since the frame before
    F,G=a; D=men(F); J=[joints(F,b) for b in D]; T=np.eye(3); ro=G is None
    if G is not None:
        x,y=[cv2.cvtColor(q,cv2.COLOR_RGB2GRAY) for q in(G,F)]; m=np.full((H,W),255,'u1')
        for b in D: m[max(0,int(b[1])-15):int(b[3])+15,max(0,int(b[0])-15):int(b[2])+15]=0
        p=cv2.goodFeaturesToTrack(x,500,.005,8,mask=m)
        if p is not None and len(p)>11:
            q,s,_=cv2.calcOpticalFlowPyrLK(x,y,p,None,winSize=(31,31),maxLevel=4); g=s.ravel()>0
            if g.sum()>11:
                M,_=cv2.estimateAffinePartial2D(p[g],q[g],ransacReprojThreshold=2)
                if M is not None: T[:2]=M; ro=True
    return D,J,T,ro,co(F,G,T,D)
def co(F,G,T,D):
    """does the grass beside and under his feet slide away, once the camera's move is taken out? 0 = it lies still, about 1 = it is other grass. A chase from behind keeps the stands still but the grass runs"""
    if G is None: return [np.nan]*len(D)
    m=np.ones((H,W),bool); x,y=[cv2.GaussianBlur(cv2.cvtColor(q,cv2.COLOR_RGB2GRAY),(0,0),1.) for q in(G,F)]; x=cv2.warpAffine(x,T[:2],(W,H),borderMode=cv2.BORDER_REPLICATE).astype('f4'); y=y.astype('f4'); R=[]
    for b in D: z=b[3]-b[1]; m[max(0,int(b[1]-.03*z)):int(b[3]+.03*z),max(0,int(b[0]-.05*z)):int(b[2]+.05*z)]=False
    for b in D:
        z=b[3]-b[1]; p=slice(int(max(0,b[3]-.06*z)),int(min(H,b[3]+.14*z))),slice(int(max(0,b[0]-.35*z)),int(min(W,b[2]+.35*z))); q=m[p]
        if q.sum()<400: R.append(np.nan); continue
        u,v=x[p][q],y[p][q]; e=(v-v.mean())-(u-u.mean()); R.append(float(np.median(abs(e))/(np.median(abs(v-np.median(v)))+1.5)))
    return R
def them(a): F,b=a; return joints(F,b)
def vet(film,cuts=()):
    """-> list of tracks: t (seconds), Z (n,26,3 joints), X (hip against the scenery, pixels), S (body size in pixels)"""
    c=cv2.VideoCapture(film); fps=c.get(5); st=max(1,round(fps/HZ)); A=[]; i=0
    while c.grab():
        if i%st==0: A.append(cv2.resize(c.retrieve()[1],(W,H),interpolation=cv2.INTER_AREA)[...,::-1].copy())
        i+=1
    n=len(A); hz=fps/st; canh=np.searchsorted(sorted(cuts),np.arange(n)/hz+1e-3,'right'); o=get_context('spawn').Pool(os.cpu_count() or 4,init)
    with o:
        R=o.map(nhin,((A[i],A[i-1] if i and canh[i]==canh[i-1] else None) for i in range(n)),chunksize=4); V=[]; song=[]
        for i,(D,J,T,_,E) in enumerate(R):
            song=[v for v in song if canh[i]==canh[v['k'][-1]] and i-v['k'][-1]<=hz]; for_=[]
            for v in song: v['b_']=np.array([*(T@[*v['b_'][:2],1])[:2],*(T@[*v['b_'][2:],1])[:2]])                     # where he would be if he stood still
            for a,v in enumerate(song):
                for m,b in enumerate(D):
                    z=max(b[3]-b[1],v['b_'][3]-v['b_'][1]); d=np.hypot(*((b[:2]+b[2:]-v['b_'][:2]-v['b_'][2:])/2))/z
                    if d<.35+.05*(i-v['k'][-1]) and .6<(b[3]-b[1])/(v['b_'][3]-v['b_'][1])<1.7: for_.append((d,a,m))
            ua,um=set(),set()
            for d,a,m in sorted(for_):
                if a in ua or m in um: continue
                ua.add(a); um.add(m); v=song[a]; v['k'].append(i); v['b'].append(D[m]); v['j'].append(J[m]); v['c'][i]=E[m]; v['b_']=np.array(D[m])
            for m in range(len(D)):
                if m not in um: v=dict(k=[i],b=[D[m]],j=[J[m]],c={i:E[m]},b_=np.array(D[m])); V.append(v); song.append(v)
        V=[v for v in V if len(v['k'])>=.5*hz]; can=[]
        for v in V:                                                           # frames where the finder lost him: look again where he must be
            for a,b,p,q in zip(v['k'],v['k'][1:],v['b'],v['b'][1:]):
                for i in range(a+1,b): u=(i-a)/(b-a); can.append((v,i,np.array(p)*(1-u)+np.array(q)*u,0))
            for a,b,d in((v['k'][0],v['b'][0],-1),(v['k'][-1],v['b'][-1],1)):  # and just before he was found, just after he was lost
                b=np.array(b,float)
                for i in range(a+d,a+d*(round(.5*hz)+1),d):
                    if not 0<=i<n or canh[i]!=canh[a]: break
                    M=R[i][2] if d>0 else np.linalg.inv(R[i+1][2]); b=np.array([*(M@[*b[:2],1])[:2],*(M@[*b[2:],1])[:2]]); can.append((v,i,b,d))
        cu=[(v,dict(zip(v['k'],v['j']))) for v in V]; dut=set()
        for (v,i,b,d),j in zip(can,o.map(them,((A[i],b) for _,i,b,_ in can),chunksize=8)):
            if d and ((id(v),d) in dut or j[:17,2].mean()<.55 or any(q is not v and i in z and np.hypot(*(z[i][19,:2]-j[19,:2]))<.25*(b[3]-b[1]) for q,z in cu)): dut.add((id(v),d)); continue
            v['k'].append(i); v['j'].append(j)
    G=[np.eye(3)]
    for i in range(1,n): G.append(G[-1]@np.linalg.inv(R[i][2]))
    out=[]
    for v in V:
        e=np.argsort(v['k']); k=np.array(v['k'])[e]; Z=np.array(v['j'])[e]; I=np.linalg.inv(G[k[0]]); X=np.array([(I@G[a]@[*z[19,:2],1])[:2] for a,z in zip(k,Z)]); g=np.array([np.hypot(*(I@G[a])[:2,0]) for a in k])
        d=lambda a,b:np.hypot(*(Z[:,a,:2]-Z[:,b,:2]).T); S=(d(18,19)+np.maximum(d(11,13)+d(13,15),d(12,14)+d(14,16)))*1.25; out.append(dict(t=k/hz,Z=Z,X=X,S=S,g=g,hz=hz,ro=np.mean([R[a][3] for a in k]),co=np.array([v['c'].get(a,np.nan) for a in k])))
    return out
CHI=[(5,7),(7,9),(6,8),(8,10),(11,13),(13,15),(12,14),(14,16),(19,18),(18,17)]
def do(v):
    """one man, second by second: (start, bend = third largest swing of a limb in degrees, steps (0 when his legs are not in the picture), how far he got and how much he grew, in body sizes per second, how much the grass at his feet slid)"""
    Z,t,S,hz=v['Z'],v['t'],v['S'],v['hz']; n=len(t); w=round(hz); m=np.median(S); C=[]
    for a,b in CHI: q=np.degrees(np.unwrap(np.arctan2(Z[:,b,1]-Z[:,a,1],Z[:,b,0]-Z[:,a,0]))); C.append([np.median(q[max(0,i-1):i+2]) for i in range(n)])
    C=np.array(C); hi=(Z[:,15,1]-Z[:,16,1])/S; out=[]
    for i in range(0,n-w+1,max(1,round(.17*hz))):
        q=C[:,i:i+w]; e=np.sort(np.percentile(q,90,axis=1)-np.percentile(q,10,axis=1)); l=hi[i:i+w]; s=np.sign(np.where(abs(l)>.03,l,0)); s=s[s!=0]
        out.append((float(t[i]),float(e[-3]),int((np.diff(s)!=0).sum()) if np.ptp(l)>.25 and np.median(Z[i:i+w,13:17,2],0).min()>.4 else 0,float(np.hypot(*(v['X'][i+w-1]-v['X'][i]))/m),float(abs(np.polyfit(t[i:i+w],np.log(S[i:i+w]*v['g'][i:i+w]),1)[0])),float(np.nanmedian(np.r_[v['co'][i:i+w],np.nan if np.isfinite(v['co'][i:i+w]).any() else 0.]))))
    return out
def loi(film,cuts=(),in_=False,luu=None):
    F=[]; V=[]; Q=vet(film,cuts)
    if luu: import pickle; pickle.dump(Q,open(luu,'wb'))                       # manh.py uses the same tracks
    for v in Q:
        V.append((float(v['t'][0]),float(v['t'][-1])))
        D=do(v); S=float(np.median(v['S'])); x=float(np.median(v['Z'][:,19,0]))/W; cho='bên trái' if x<.36 else 'bên phải' if x>.64 else 'ở giữa'; to=S/H
        if in_: print(f"{v['t'][0]:.1f}-{v['t'][-1]:.1f} {cho} cao {to:.0%}"); [print('   %.1f gap %3.0f  buoc %d  di %.2f  to len %.2f  co %.2f'%q) for q in D]
        for ten,ok in(('TAI-CHO',lambda q:q[2]>=2 and q[3]<.25 and q[4]<.15 and q[5]<.3),('GIU-DANG',lambda q:q[1]<16)):
            run=[]
            for q in D+[None]:
                if q and ok(q) and (not run or q[0]-run[-1]<.4): run.append(q[0]); continue
                if run:
                    a,b=run[0],run[-1]+1.
                    if ten=='TAI-CHO': F.append(('LOI' if v['ro']>.7 else 'NHAC',ten,a,b,f'người {cho} (cao {to:.0%} khung) chân chạy mà người không tới đâu'))
                    elif b-a>=1.3: F.append(('LOI' if b-a>=2 and to>.3 else 'NHAC',ten,a,b,f'người {cho} (cao {to:.0%} khung) giữ nguyên một dáng {b-a:.1f} giây, tay chân không đổi góc'))
                run=[q[0]] if q and ok(q) else []
    return sorted(F,key=lambda q:q[2]),V
if __name__=='__main__':
    import json; cv2.setNumThreads(1); tai(); a=[q for q in sys.argv[1:] if q[:2]!='--']; F,V=loi(a[0],json.loads(a[1]) if len(a)>1 else (),'--do' in sys.argv,a[2] if len(a)>2 else None)
    if '--json' in sys.argv: print(json.dumps([F,V]))
    else: [print(f'{l:5} {k:8} {x:.1f}-{y:.1f}  {w}') for l,k,x,y,w in F]
