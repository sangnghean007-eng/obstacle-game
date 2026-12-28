"""Real video -> joints. Finds every man in every frame and his 26 joints, follows him, and takes the camera's own movement out. CPU only.
  python3 do.py clip.mp4 out.npz [start second] [seconds]          (weights: python3 do.py --tai)
out.npz: tr = one row per man and frame (frame, man, 26 joints x, y, score), H = frame -> first frame (the camera taken out), ball = frame, x, y, score"""
import sys,os,numpy as np,cv2
MO=os.environ.get('MO','/tmp/mo'); B='https://huggingface.co/Tau-J/RTMPose/resolve/main/rtmposev1/onnx_sdk/'; W=dict(p='rtmpose-m_simcc-body7_pt-body7-halpe26_700e-256x192-4d3e73dd_20230605',d='yolox_m_8xb8-300e_humanart-c2c7a14a')
def tai():
    import urllib.request,zipfile,glob; os.makedirs(MO,exist_ok=True)
    for f in W.values():
        if not glob.glob(f'{MO}/{f}/**/end2end.onnx',recursive=True): urllib.request.urlretrieve(B+f+'.zip',f'{MO}/{f}.zip'); zipfile.ZipFile(f'{MO}/{f}.zip').extractall(f'{MO}/{f}')
def net(k):
    import onnxruntime as o,glob; q=o.SessionOptions(); q.intra_op_num_threads=4; return o.InferenceSession(glob.glob(f'{MO}/{W[k]}/**/end2end.onnx',recursive=True)[0],q,providers=['CPUExecutionProvider'])
def find(N,F,tiles):
    """men in one frame. The picture is looked at in overlapping tiles, enlarged: a man on television is often only 60 pixels tall"""
    R=[]; h,w=F.shape[:2]; n,m=tiles; tw,th=w/(1+.8*(n-1)),h/(1+.8*(m-1))
    for i in range(n):
        for j in range(m):
            x0,y0=int(i*.8*tw),int(j*.8*th); T=F[y0:int(y0+th),x0:int(x0+tw)]; r=min(640/T.shape[0],640/T.shape[1]); q=np.full((640,640,3),114,'u1'); t=cv2.resize(T,None,fx=r,fy=r); q[:t.shape[0],:t.shape[1]]=t[:640,:640]
            o=N.run(None,{N.get_inputs()[0].name:q.transpose(2,0,1)[None].astype('f4')}); d=np.asarray(o[0]); d=d.reshape(-1,d.shape[-1]); s=d[:,4] if d.shape[1]>4 else np.asarray(o[1]).ravel()
            for b,c in zip(d[:,:4],s):
                if c>.35: e=[b[0]/r+x0,b[1]/r+y0,b[2]/r+x0,b[3]/r+y0]; cut=(b[0]<3 and i>0)or(b[2]>T.shape[1]*r-3 and i<n-1)or(b[1]<3 and j>0)or(b[3]>T.shape[0]*r-3 and j<m-1); R.append([*e,c*(.5 if cut else 1)])
    if not R: return np.zeros((0,5))
    R=np.array(R); R=R[np.argsort(-R[:,4])]; K=[]
    for b in R:
        A=(b[2]-b[0])*(b[3]-b[1]); ok=True
        for k in K:
            I=max(0,min(b[2],k[2])-max(b[0],k[0]))*max(0,min(b[3],k[3])-max(b[1],k[1])); a=(k[2]-k[0])*(k[3]-k[1])
            if I>.6*min(A,a) or I>.45*(A+a-I): ok=False; break
        if ok: K.append(b)
    return np.array(K)
def grass(F,b):
    """does he stand on grass? spectators and photographers are left out"""
    h,w=F.shape[:2]; m=(b[2]-b[0])*.5; q=F[int(np.clip(b[3]-m,0,h-2)):int(np.clip(b[3]+m*.6,2,h)),int(np.clip(b[0]-m,0,w-2)):int(np.clip(b[2]+m,2,w))].astype(int).reshape(-1,3); return ((q[:,1]>q[:,0]-4)&(q[:,1]>q[:,2]+14)).mean()>.45
def joints(N,F,b):
    w,h=192,256; c=np.array([(b[0]+b[2])/2,(b[1]+b[3])/2]); s=max((b[2]-b[0])*1.25/w,(b[3]-b[1])*1.25/h); M=np.array([[1/s,0,w/2-c[0]/s],[0,1/s,h/2-c[1]/s]]); q=cv2.warpAffine(F,M,(w,h),flags=cv2.INTER_CUBIC if s<1 else cv2.INTER_AREA).astype('f4')
    q=(q-np.float32([123.675,116.28,103.53]))/np.float32([58.395,57.12,57.375]); x,y=N.run(None,{N.get_inputs()[0].name:q.transpose(2,0,1)[None]}); x,y=x[0],y[0]; X,Y=x.argmax(1)/2,y.argmax(1)/2; return np.stack([(X-w/2)*s+c[0],(Y-h/2)*s+c[1],np.minimum(x.max(1),y.max(1))],1)
def camera(A,B_,ma):
    """how the camera moved between two frames, from the grass lines, boards and stands; men are masked out"""
    p=cv2.goodFeaturesToTrack(A,900,.004,7,mask=ma)
    if p is None or len(p)<12: return np.eye(3),0
    q,st,_=cv2.calcOpticalFlowPyrLK(A,B_,p,None,winSize=(25,25),maxLevel=4); g=st.ravel()>0; H,i=cv2.findHomography(q[g],p[g],cv2.RANSAC,1.5); return (np.eye(3),0) if H is None else (H,int(i.sum()))
def run(f,out,t0=0.,sec=4.,tiles=None):
    N,P=net('d'),net('p'); c=cv2.VideoCapture(f); fps=c.get(5); c.set(0,t0*1000); tr=[]; HH=[np.eye(3)]; act={}; nid=0; A=None; inl=[]
    for k in range(int(sec*fps)):
        ok,F=c.read()
        if not ok: break
        F=F[...,::-1].copy(); h,w=F.shape[:2]; G=cv2.cvtColor(F,cv2.COLOR_RGB2GRAY); D=find(N,F,tiles or ((3,2) if w>700 else (2,1))) if k%3==0 or not act else np.array([[*q,1] for q in last.values()]); D=D[[grass(F,b) for b in D]] if len(D) else D; ma=np.full(G.shape,255,'u1')
        for b in D: ma[max(0,int(b[1])-6):int(b[3])+6,max(0,int(b[0])-6):int(b[2])+6]=0
        ma[:int(h*.12),:int(w*.45)]=0
        if A is not None: H,n=camera(A,G,pm); inl.append(n); HH.append(HH[-1]@H)
        A,pm=G,ma; J=[joints(P,F,b) for b in D]; new={}; iH=np.linalg.inv(HH[-1])                              # follow: where he would be, seen by this frame's camera
        pairs=[]
        for i,(o,v,j,l) in act.items():
            g=iH@np.array([*(o+v*(k-l)),1]); g=g[:2]/g[2]
            for m,q in enumerate(J): z=D[m][3]-D[m][1]; pairs.append((np.hypot(*(q[19,:2]-g))/z,i,m))
        ui,um=set(),set()
        for d,i,m in sorted(pairs):
            if d<.45 and i not in ui and m not in um: ui.add(i); um.add(m); new[i]=m
        for m in range(len(J)):
            if m not in um: new[nid]=m; nid+=1
        for i,m in new.items():
            g=HH[-1]@np.array([*J[m][19,:2],1]); g=g[:2]/g[2]; o=act.get(i); v=np.zeros(2) if o is None else .7*o[1]+.3*(g-o[0])/max(1,k-o[3]); act[i]=(g,v,m,k); tr.append(np.concatenate([[k,i],J[m].ravel()]))
        last={}
        for i,m in new.items(): q=J[m][J[m][:,2]>.3]; q=q if len(q)>5 else J[m]; a,b=q[:,:2].min(0),q[:,:2].max(0); z=.10*(b-a)+2; last[i]=[*(a-z),*(b+z)]
        act={i:a for i,a in act.items() if k-a[3]<fps*.4}
    np.savez_compressed(out,tr=np.array(tr,'f4'),H=np.array(HH),fps=fps,size=(w,h),clip=f,t0=t0); print(f'{len(HH)} khung, {nid} vet nguoi, {len(tr)/len(HH):.1f} nguoi moi khung, diem bam may quay {np.median(inl):.0f}')
if __name__=='__main__':
    if sys.argv[1]=='--tai': tai()
    else: run(sys.argv[1],sys.argv[2],*map(float,sys.argv[3:5]))
