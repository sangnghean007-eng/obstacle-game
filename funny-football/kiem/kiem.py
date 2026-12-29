"""Checks a finished film before anybody sees it.   python3 kiem.py film.mp4 [film.json] [--sheet faults.jpg] [--json out.json]
Exit 0 = may be exported, 1 = faults, 2 = the check itself failed. Run cai.sh once per container first.

film.json (every key optional, but without "cover" and "script" those two checks are reported as NOT DONE):
  cover    path of the thumbnail (relative to film.json)
  script   every spoken word in order, as one text
           its first sentence must be a question put to the viewer, heard within the first second, with words on screen (MO-DAU)
  bang     path of the ticked list of the owner's demands (bang.py makes it)
  nguon    path of the table that says where every figure's movement comes from (nguon.py makes it)
  soi      optional: path of the table of the men looked at on the enlarged sheets (default <film>.soi.json beside the film; manh.py makes it, trial scenes too)
  allow    [[from, to, "GIAT", "reason"], ...]   a fault looked at and accepted on purpose; it is still printed, with its reason
"""
import sys,os,json,subprocess,tempfile,re,difflib,argparse,time
import numpy as np, cv2, bang, nguon, manh, pickle
from multiprocessing import Pool
MODELS=os.environ.get('KIEM_MODELS',os.path.expanduser('~/.cache/kiem'))
W,H=270,480; TOP=0

# ---------- pictures
def caption(im):
    """Letters: white or yellow shapes ringed by black, at least 12 px high (48 px in the film). Mask with their outline, and the bare letters' boxes."""
    r,g,b=im[...,0],im[...,1],im[...,2]
    core=((im.min(2)>=232)|((r>=225)&(g>=170)&(g<=232)&(b<=95))).astype('u1')
    n,lab,st,_=cv2.connectedComponentsWithStats(core,connectivity=4); out=np.zeros((H,W),'u1'); boxes=[]; dark=im.max(2)<60
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if h<11 or w<3 or h>130 or a<30: continue
        x0,y0,x1,y1=max(0,x-4),max(0,y-4),min(W,x+w+4),min(H,y+h+4); c=(lab[y0:y1,x0:x1]==i).astype('u1')
        ring=(cv2.dilate(c,np.ones((7,7),'u1'))-cv2.dilate(c,np.ones((3,3),'u1'))).astype(bool)&(core[y0:y1,x0:x1]==0)
        if ring.sum()>12 and dark[y0:y1,x0:x1][ring].mean()>.62: boxes.append((x,y,w,h)); out[y0:y1,x0:x1]|=c
    keep=[]                                                                   # letters come in rows: a lone blob is not a word
    for q in boxes:
        if any(p is not q and abs(p[1]+p[3]/2-q[1]-q[3]/2)<.5*max(p[3],q[3]) and max(p[0]-q[0]-q[2],q[0]-p[0]-p[2])<1.2*max(p[3],q[3]) and .5<p[3]/q[3]<2 for p in boxes): keep.append(q)
        else: out[q[1]:q[1]+q[3],q[0]:q[0]+q[2]]=0
    return cv2.dilate(out,np.ones((7,7),'u1')),keep
def part(a):
    path,n,i0,i1,fps=a; cv2.setNumThreads(1); A=np.memmap(path,'u1','r',shape=(n,H,W,3)); step=max(1,round(fps/10))
    Y=cv2.FaceDetectorYN.create(MODELS+'/yunet.onnx','',(540,960),.6); R=[]; pL=None; near=max(4,round(fps*.17))
    lo,hi=max(0,i0-1-near),min(n,i1+near); C={i:caption(np.array(A[i])) for i in range(lo,hi)}   # words fade in and out: a word counts from .17 s before to .17 s after it is fully there
    def words(i): return cv2.dilate(np.maximum.reduce([C[j][0] for j in range(max(lo,i-near),min(hi,i+near+1))]),np.ones((13,13),'u1'))
    for i in range(max(0,i0-1),i1):
        im=np.array(A[i]); m,bx=C[i]; L=cv2.cvtColor(im,cv2.COLOR_RGB2LAB); r=dict(i=i,cap=float((m>0).mean()),box=[min(b[0] for b in bx),min(b[1] for b in bx),max(b[0]+b[2] for b in bx),max(b[1]+b[3] for b in bx)] if bx else None)
        if pL is not None:
            d=cv2.absdiff(L,pL).max(2); ok=1-words(i); d=np.minimum(d,90)*ok
            q=cv2.resize(d,(W//2,H//2),interpolation=cv2.INTER_AREA).astype('f4'); o=cv2.resize(ok,(W//2,H//2),interpolation=cv2.INTER_AREA).astype('f4')
            r['mean']=float(q.sum()/max(1,o.sum())); r['frac']=float((q>10).sum()/max(1,o.sum())); r['win']=cv2.blur(q,(31,31))[8::16,8::16].astype('f4')
        if i%step==0:
            z=Y.detect(cv2.resize(im[...,::-1],(540,960)))[1]; r['face']=[]
            for f in ([] if z is None else z):
                x,y,w,h=[float(v)/2 for v in f[:4]]
                if h<.07*H: continue
                x0,y0,x1,y1=[int(v) for v in (max(0,x+.1*w),max(0,y+.12*h),min(W,x+.9*w),min(H,y+.95*h))]; c=m[y0:y1,x0:x1]; r['face'].append([x,y,w,h,float((c>0).mean()) if c.size else 0.])
            r['mask']=cv2.resize(m,(W//2,H//2),interpolation=cv2.INTER_NEAREST)>0
        pL=L; r['ok']=np.packbits(cv2.resize(1-words(i),(W//2,H//2),interpolation=cv2.INTER_NEAREST))
        if i>=i0: R.append(r)
    return R
def look(film):
    p=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate','-of','json',film],stdout=-1,check=True).stdout)['streams'][0]
    a,b=p['r_frame_rate'].split('/'); fps=int(a)/int(b); D=tempfile.mkdtemp(dir='/dev/shm' if os.path.isdir('/dev/shm') and os.statvfs('/dev/shm').f_bavail*os.statvfs('/dev/shm').f_frsize>4e9 else None); raw=D+'/f'
    subprocess.run(['ffmpeg','-v','error','-i',film,'-an','-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24',raw],check=True)
    n=os.path.getsize(raw)//(W*H*3); k=os.cpu_count() or 4; e=[round(n*j/(k*3)) for j in range(k*3+1)]
    with Pool(k) as P: R=[r for q in P.map(part,[(raw,n,e[j],e[j+1],fps) for j in range(k*3)],chunksize=1) for r in q]
    return p,fps,n,raw,R
def camera(a,b):
    """How the scenery moved between two frames: (matching points, scale, shift as a share of the width, matrix)."""
    m=[cv2.resize(255*(1-cv2.dilate((caption(x)[0]>0).astype('u1'),np.ones((9,9),'u1'))),(540,960),interpolation=0) for x in(a,b)]; g=[cv2.resize(cv2.cvtColor(x,cv2.COLOR_RGB2GRAY),(540,960)) for x in(a,b)]
    S=cv2.SIFT_create(1500,contrastThreshold=.02); (ka,da),(kb,db)=[S.detectAndCompute(x,y) for x,y in zip(g,m)]; no=(0,0.,9.,None)
    if da is None or db is None or min(len(ka),len(kb))<20: return no
    M=[q[0] for q in cv2.BFMatcher().knnMatch(da,db,k=2) if len(q)==2 and q[0].distance<.75*q[1].distance]
    if len(M)<8: return no
    T,k=cv2.estimateAffinePartial2D(np.float32([ka[q.queryIdx].pt for q in M]),np.float32([kb[q.trainIdx].pt for q in M]),ransacReprojThreshold=4)
    if T is None: return no
    c=T@[270,480,1]-[270,480]; P=[ka[q.queryIdx].pt for q,z in zip(M,k.ravel()) if z]; cells=len({(int(x//90),int(y//96)) for x,y in P})   # a score bar that stays through a cut fills few cells; scenery fills many
    return int(k.sum()) if cells>=12 else 0,float(np.hypot(T[0,0],T[1,0])),float(np.hypot(*c)/540),T
def left(a,b,T,ok):
    """What still differs once the camera move and a change of light (flash, fade) are taken out, per window."""
    if T is not None: T=T.copy(); T[:,2]/=2; a=cv2.warpAffine(a,T,(W,H),borderMode=cv2.BORDER_REPLICATE)
    x,y=[cv2.GaussianBlur(cv2.cvtColor(z,cv2.COLOR_RGB2LAB),(0,0),1.2).astype('f4') for z in(a,b)]
    for c in range(3):                                                        # light: b = k*a + o, fitted on the half of the picture that agrees best
        u,v=x[::4,::4,c].ravel(),y[::4,::4,c].ravel(); w=ok[::4,::4].ravel()>0; k,o=1.,float(np.median((v-u)[w])) if w.any() else 0.
        for _ in range(4):
            e=np.abs(k*u+o-v); q=w&(e<=np.median(e[w])) if w.any() else w
            if q.sum()<50 or u[q].std()<2: break
            k,o=np.polyfit(u[q],v[q],1)
        if .3<k<3: x[...,c]=np.clip(k*x[...,c]+o,0,255)
    d=np.minimum(np.abs(x-y).max(2),90)*ok; return cv2.blur(cv2.resize(d,(W//2,H//2),interpolation=cv2.INTER_AREA),(31,31))[8::16,8::16]
def jumps(R,A,fps,plan=None,LIM=15):
    """One frame far above the frames beside it. Whole picture new = cut; scenery stays = a figure jumped.  -> cuts, [(frame, size, window)], [(frame, why)]"""
    n=len(R); w=np.zeros((n,)+R[1]['win'].shape,'f4'); mean=np.zeros(n); frac=np.zeros(n)
    for r in R[1:]: w[r['i']]=r['win']; mean[r['i']]=r['mean']; frac[r['i']]=r['frac']
    wide=np.stack([cv2.dilate(q,np.ones((3,3),'u1')) for q in w]); cuts=[0]; J=[]; Q=[]; k=max(2,round(fps/20))
    for i in range(1,n):
        nb=[j for j in range(max(1,i-k),min(n,i+k+1)) if j!=i]; big=frac[i]>.60 and mean[i]>14 and mean[i]>1.7*np.median(mean[nb])
        q=wide[nb]; base=np.maximum(1.8*np.median(q,0),1.2*q.max(0)); ex=w[i]-base
        if not big and (ex.max()<LIM or i<k): continue
        a,b=np.array(A[i-1]),np.array(A[i]); c=camera(a,b); same=c[0]>=60 and abs(c[1]-1)<.05
        if (big or frac[i]>.3) and not same: cuts.append(i); continue
        dl=b.astype('i2').mean(2)-a.mean(2)
        if abs(dl.mean())>18 and (dl*np.sign(dl.mean())>4).mean()>.75: continue     # a flash over the whole picture, on purpose
        ex=left(a,b,c[3] if same and c[2]<.6 else None,cv2.resize(np.unpackbits(R[i]['ok']).reshape(H//2,W//2),(W,H),interpolation=cv2.INTER_NEAREST))-base; at=np.unravel_index(ex.argmax(),ex.shape)
        if big and c[2]>.05 or big and i/fps<.12:                              # same framing, other place: planned cut or fault?
            if i/fps<.12 or plan is None or any(abs(i/fps-t)<=1.5/fps for t in plan): cuts.append(i); plan is None and i/fps>=.12 and Q.append((i,'same framing before and after: a cut, or a jump?')); continue
        if ex.max()>=LIM and i>=k: J.append((i,float(ex.max()),at))
    cuts=[c for j,c in enumerate(cuts) if j==0 or j+1==len(cuts) or c/fps<.12 or cuts[j+1]-c>.05*fps]   # one or two frames of flash between two shots is one cut
    return cuts,J,Q

# ---------- stiff figures: the limbs, face and cloth must move, not only the whole cut-out
def _stiff(a):
    path,n,fps,s0,s1,faces,oks=a; cv2.setNumThreads(1); A=np.memmap(path,'u1','r',shape=(n,H,W,3)); D=cv2.DISOpticalFlow_create(1); st=max(1,round(fps/10)); lag=2*st; Y,X=np.mgrid[0:H,0:W].astype('f4'); out=[]
    g=lambda i:cv2.cvtColor(np.array(A[i]),cv2.COLOR_RGB2GRAY)
    def bend(fl,ok,x0,x1,y0,y1,unit):                                         # movement left after the best rigid move of that region, in % of the face height
        m=ok[y0:y1,x0:x1]; u=fl[y0:y1,x0:x1][m][::7]; P=np.c_[X[y0:y1,x0:x1][m],Y[y0:y1,x0:x1][m],np.ones(m.sum())][::7]
        if len(P)<60: return None
        k=np.ones(len(P),bool)
        for _ in range(3): C=np.linalg.lstsq(P[k],u[k],rcond=None)[0]; e=np.hypot(*(P@C-u).T); k=e<=np.quantile(e,.6)+1e-3
        return 100*float(np.quantile(e,.97))/unit
    for i in range((s0+st-1)//st*st,s1-lag,lag):
        fl=D.calc(g(i),g(i+lag),None); ok=cv2.resize(np.unpackbits(oks[i]).reshape(H//2,W//2),(W,H),interpolation=cv2.INTER_NEAREST)>0
        F=[q for q in faces[i] if q[3]>.085*H]; v=[bend(fl,ok,*[int(q) for q in (max(0,x-1.1*w),min(W,x+2.1*w),max(0,y-.4*h),min(H,y+4*h))],h) for x,y,w,h,_ in F]; v=[q for q in v if q is not None]
        out.append((i/fps,'face',max(v)) if v else (i/fps,'all',bend(fl,ok,0,W,0,H,60) or 0.))
    return out
def stiff(R,raw,n,fps,cuts,FACE=6.,ALL=1.,LONG=.8):
    e=cuts+[n]; step=max(1,round(fps/10)); jobs=[]
    for a,b in zip(e,e[1:]):
        if b-a>LONG*fps: r=range((a+step-1)//step*step,b,2*step); jobs.append((raw,n,fps,a,b,{i:R[i]['face'] for i in r},{i:R[i]['ok'] for i in r}))
    with Pool(os.cpu_count() or 4) as P: S=P.map(_stiff,jobs,chunksize=1)
    out=[]
    for q in S:
        for kind,lim in (('face',FACE),('all',ALL)):
            run=[]
            for t,k,v in q+[(1e9,'','')]:
                if k==kind and v<=lim: run.append((t,v)); continue
                if run and run[-1][0]+.2-run[0][0]>=LONG-.01: out.append((run[0][0],run[-1][0]+.2,kind,float(np.mean([v for _,v in run]))))
                run=[]
    return out

# ---------- sound
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TENS='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def say(n): return ONES[n] if n<20 else (TENS[n//10]+(' '+ONES[n%10] if n%10 else '')) if n<100 else (ONES[n//100]+' hundred'+(' '+say(n%100) if n%100 else '')) if n<1000 else str(n)
def words(s): s=re.sub(r'\b\d{1,3}\b',lambda m:say(int(m[0])),s.lower().replace('’',"'")); return re.findall(r"[a-zà-ÿ0-9]+",s.replace("'",''))
def sound(film,script):
    out=[]; j=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=index','-of','json',film],stdout=-1).stdout)
    if not j.get('streams'): return [('LOI','TIENG',0,0,'phim không có tiếng')],{}
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',film,'-vn','-af','ebur128=peak=true','-f','null','-'],stderr=-1).stderr.decode(); e=e[e.rindex('Summary:'):]; f=lambda k:float(re.search(k+r':\s+(-?[\d.]+|-inf)',e)[1]); I,L,P=f('I'),f('LRA'),f('Peak')
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',film,'-vn','-ac','2','-ar','48000','-f','f32le','-'],stdout=-1).stdout,'f4').reshape(-1,2); info=dict(loudness=I,range=L,peak=P)
    if abs(I+14)>1.5: out.append(('LOI' if I<-17 or I>-9 else 'NHAC','TIENG',0,0,f'độ to {I:.1f} LUFS, cần khoảng -14'))
    if P>0: out.append(('LOI','TIENG',0,0,f'đỉnh {P:.1f} dB, sẽ vỡ tiếng (cần dưới -1)'))
    elif P>-.5: out.append(('NHAC','TIENG',0,0,f'đỉnh {P:.1f} dB, nên dưới -1'))
    if L<3: out.append(('NHAC','TIENG',0,0,f'to nhỏ chỉ chênh {L:.1f} LU: nghe đều đều'))
    c=(np.abs(x)>=.9995).any(1).astype('i1'); k=np.diff(np.r_[0,c,0]); a,b=np.where(k==1)[0],np.where(k==-1)[0]; z=a[(b-a)>=4]
    if len(z)>2: out.append(('LOI','TIENG',float(z[0]/48000),float(z[-1]/48000),f'{len(z)} chỗ tiếng bị cắt đỉnh (rè)'))
    h=480; r=np.sqrt((x[:len(x)//h*h].reshape(-1,h*2)**2).mean(1)); q=np.r_[0,(r<10**(-50/20)).astype('i1'),0]; k=np.diff(q)
    for a,b in zip(np.where(k==1)[0],np.where(k==-1)[0]):
        if b-a>35: out.append(('LOI' if b-a>80 else 'NHAC','LANG',a/100,b/100,f'im hẳn {(b-a)/100:.1f} giây'))
    D=MODELS+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
    import sherpa_onnx
    m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',film,'-vn','-ac','1','-ar','16000','-f','f32le','-'],stdout=-1).stdout,'f4'); A=sherpa_onnx.OfflineRecognizer.from_transducer(D+'encoder.int8.onnx',D+'decoder.int8.onnx',D+'joiner.int8.onnx',D+'tokens.txt',num_threads=os.cpu_count() or 4,model_type='nemo_transducer')
    s=A.create_stream(); s.accept_waveform(16000,m); A.decode_stream(s); T,ts=s.result.tokens,s.result.timestamps; W_=[]
    for a,t in zip(T,ts):
        if a.startswith(' ') or not W_: W_.append([a.strip(),t])
        else: W_[-1][0]+=a
    heard=[(q,t) for a,t in W_ for q in words(a)]; info['heard']=s.result.text.strip(); info['words']=heard
    if heard and heard[0][1]>.6: out.append(('NHAC','LOI-DOC',0,heard[0][1],f'lời đầu tiên đến giây {heard[0][1]:.1f} mới có'))
    if script:
        w=words(script); hw=[a for a,_ in heard]; miss=[]; ok=0
        for op,a,b,c,d in difflib.SequenceMatcher(None,w,hw,autojunk=False).get_opcodes():
            if op=='equal': ok+=b-a; continue
            A_,B_=''.join(w[a:b]),''.join(hw[c:d])
            if op=='replace' and difflib.SequenceMatcher(None,A_,B_).ratio()>=.6: ok+=b-a; continue   # Gerard for Gerrard is the listener's spelling, not a fault
            miss.append((heard[min(c,len(heard)-1)][1] if heard else 0,' '.join(w[a:b]),' '.join(hw[c:d])))
        info['match']=ok/max(1,len(w))
        for t,a,b in miss: out.append(('LOI' if len(a.split())>=3 else 'NHAC','LOI-DOC',t,t,(f'kịch bản "{a}", nghe ra "{b or "(không nghe thấy)"}"' if a else f'nghe thừa "{b}"')))
    return out,info

# ---------- the opening: a question put to the viewer
HOI=re.compile(r"\b(you|your|you're|you've|you'd|you'll|remember|guess)\b",re.I)
def opening(script,heard,R,fps):
    m=re.match(r'[^.!?…]*[.!?…]*',script.strip()); q=m[0].strip(); w=words(q); out=[]
    if '?' not in q: out.append((0,f'câu đọc đầu tiên phải là câu hỏi cho người xem, hiện là "{q[:60]}"'))
    elif not HOI.search(q): out.append((0,f'câu hỏi đầu "{q[:60]}" chưa hỏi thẳng người xem (cần you, your, remember hoặc guess)'))
    if out or not w: return out
    best=max(((difflib.SequenceMatcher(None,''.join(w),''.join(a for a,_ in heard[i:i+len(w)])).ratio(),-i) for i in range(min(len(heard),12))),default=(0,0))
    if best[0]<.6: return [(0,f'không nghe thấy câu hỏi đầu "{q[:60]}" ở đầu phim')]
    i=-best[1]; a=heard[i][1]; b=max(a+.5,heard[min(len(heard),i+len(w))-1][1]+.3)
    if i>0: out.append((0,f'có lời khác trước câu hỏi đầu: "{" ".join(x for x,_ in heard[:i])}"'))
    if a>1: out.append((a,f'câu hỏi đầu đến giây {a:.1f} mới có, cần trong 1 giây đầu'))
    z=[bool(r['box']) for r in R if max(a,.12)<=r['i']/fps<=b]
    if sum(z)<.6*max(1,len(z)): out.append((a,f'câu hỏi đầu không có chữ trên màn hình cùng lúc (chỉ {100*sum(z)/max(1,len(z)):.0f}% thời gian)'))
    return out

# ---------- everything together
def check(film,data=None,sheet=None,thu=False):
    t0=time.time(); base=os.path.dirname(os.path.abspath(data)) if data else ''; K=json.load(open(data)) if data else {}; F=[]; add=lambda *a:F.append(a)
    snd=subprocess.Popen([sys.executable,os.path.abspath(__file__),'--sound',film],stdin=-1,stdout=-1); snd.stdin.write((K.get('script') or '').encode()); snd.stdin.close(); p,fps,n,raw,R=look(film); T=n/fps
    A=np.memmap(raw,'u1','r',shape=(n,H,W,3))
    try:
        if (p['width'],p['height'])!=(1080,1920): add('LOI','CO-HINH',0,0,f"{p['width']}x{p['height']}, cần 1080x1920")
        cuts,J,Q=jumps(R,A,fps,K.get('cuts'))
        dg=subprocess.Popen([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'dang.py'),film,json.dumps([c/fps for c in cuts if c]),raw+'.v','--json'],stdout=-1)
        for i,e,_ in J: add('LOI' if e>=17 else 'NHAC','GIAT',i/fps,i/fps,f'nhân vật nhảy dáng trong 1 khung (mức {e:.0f})')
        for i,_ in Q: add('NHAC','GIAT',i/fps,i/fps,'cắt nhưng khung cảnh gần như cũ: cố ý cắt, hay bị giật?')
        for a,b,k,v in stiff(R,raw,n,fps,cuts): add('LOI' if k=='face' and b-a>=2 else 'NHAC','DO',a,b,f'nhân vật đơ, chỉ trôi cả khối (mức {v:.0f})' if k=='face' else 'cả khung hình gần như đứng yên')
        e=[c for c in cuts if c/fps>=.12]+[n]; e=[0]+e
        run=[]
        for a,b in list(zip(e,e[1:]))+[(0,10**9)]:
            if (b-a)/fps<.6: run.append((a,b)); continue
            if len(run)>=4: add('NHAC','NGAN',run[0][0]/fps,run[-1][1]/fps,f'{len(run)} cảnh ngắn liền nhau: chỉ đúng nếu cố ý cắt dồn')
            else:
                for x,y in run: add('LOI' if (y-x)/fps<.3 else 'NHAC','NGAN',x/fps,y/fps,f'cảnh chỉ {(y-x)/fps:.2f} giây, khó kịp xem')
            run=[]
        # words over faces: a face the words touch, or one that vanishes behind them
        st=max(1,round(fps/10)); bad={}; last=[]; cs=set(cuts); 
        for i in range(0,n,st):
            if any(c in cs for c in range(i-st+1,i+1)): last=[]
            now=R[i]['face']; m=R[i]['mask']; hit=0.
            for q in now: hit=max(hit,q[4])
            for q in last:
                if not any(abs(f[0]+f[2]/2-q[0]-q[2]/2)<f[2] and abs(f[1]+f[3]/2-q[1]-q[3]/2)<f[3] for f in now):
                    x,y,w,h=[int(v/2) for v in q[:4]]; z=m[max(0,y):y+h,max(0,x):x+w]; hit=max(hit,float(z.mean()) if z.size else 0)
            if now: last=now
            if hit>.10: bad[i]=hit
        run=[]
        for i in sorted(bad)+[10**9]:
            if run and i-run[-1]>2*st:
                if len(run)>=3: add('LOI' if max(bad[j] for j in run)>.2 else 'NHAC','CHE-MAT',run[0]/fps,run[-1]/fps,f'chữ che {100*max(bad[j] for j in run):.0f}% khuôn mặt')
                run=[]
            run.append(i)
        # words: cut by the edge, or missing for long
        edge=[r['i'] for r in R if r['box'] and (r['box'][0]<4 or r['box'][2]>W-4)]
        run=[]
        for i in edge+[10**9]:
            if run and i-run[-1]>.3*fps:
                if len(run)>.3*fps: add('NHAC','CHU',run[0]/fps,run[-1]/fps,'chữ sát mép màn hình')
                run=[]
            run.append(i)
        g=0
        for r in R+[dict(i=n,box=1)]:
            if r['box']:
                if (r['i']-g)/fps>4: add('NHAC','CHU',g/fps,r['i']/fps,f"{(r['i']-g)/fps:.1f} giây không có chữ")
                g=r['i']
        if not any(r['box'] for r in R): add('LOI','CHU',0,T,'cả phim không có chữ')
        # the thumbnail
        if K.get('cover'):
            c=cv2.imread(os.path.join(base,K['cover']))
            if c is None: add('LOI','BIA',0,0,'không mở được ảnh bìa '+K['cover'])
            else:
                h,w=c.shape[:2]; s=max(1080/w,1920/h); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,w=c.shape[:2]; c=c[(h-1920)//2:(h-1920)//2+1920,(w-1080)//2:(w-1080)//2+1080]; c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA)[...,::-1]
                need=max(1,round(.1*fps)-1); same=0
                while same<min(n,3*need) and cv2.absdiff(np.array(A[same]),c).mean()<9: same+=1
                if same<need: add('LOI','BIA',0,.1,f'0,1 giây đầu không phải ảnh bìa (chỉ khớp {same}/{need} khung)')
        elif not thu: add('CHUA','BIA',0,0,'chưa kiểm: film.json không ghi "cover"')
        z=dg.stdout.read()
        if dg.wait(): raise RuntimeError('phần kiểm dáng người bị lỗi')
        D,vet=json.loads(z); F+=[tuple(q) for q in D]
        goc=os.path.splitext(film)[0]; q,N=manh.lam(film,pickle.load(open(raw+'.v','rb')),goc); F+=q
        for t,why in manh.bang_soi(film,N,os.path.join(base,K['soi']) if K.get('soi') else goc+'.soi.json'): add('LOI','SOI',t,t,why)
        if K.get('nguon'):
            for l,a,b,why in nguon.soat(film,os.path.join(base,K['nguon']),T,vet): add(l,'NGUON',a,b,why)
        else: add('CHUA','NGUON',0,0,'chưa có bảng nguồn chuyển động: film.json không ghi "nguon"')
        z=snd.stdout.read()
        if snd.wait(): raise RuntimeError('phần kiểm tiếng bị lỗi')
        s,info=json.loads(z); F+=s; heard=info.pop('words',[])
        if K.get('script') and not thu:
            for t,why in opening(K['script'],heard,R,fps): add('LOI','MO-DAU',t,t,why)
        if K.get('bang'):
            for t,why in bang.soat(film,os.path.join(base,K['bang']),T): add('LOI','BANG',t,t,why)
        elif not thu: add('CHUA','BANG',0,0,'chưa đánh dấu các yêu cầu của chủ kênh: film.json không ghi "bang"')
        if not K.get('script') and not thu: add('CHUA','LOI-DOC',0,0,'chưa so với kịch bản: film.json không ghi "script"')
        out=[]
        for lv,k,a,b,why in F:
            if thu and lv=='LOI' and k in('TIENG','LANG','CHU','LOI-DOC'): lv='NHAC'          # a trial scene may still be without sound or words
            z=next((q for q in K.get('allow',[]) if q[2]==k and k not in('MO-DAU','BANG','NGUON','SOI','ONG-QUAN') and q[0]-.02<=a and b<=q[1]+.02),None) if lv in('LOI','NHAC') else None
            out.append(dict(level='CHO-QUA' if z else lv,kind=k,start=round(a,2),end=round(b,2),why=why+(f' | cho qua: {z[3]}' if z else '')))
        out.sort(key=lambda q:({'LOI':0,'NHAC':1,'CHUA':2,'CHO-QUA':3}[q['level']],q['start']))
        if sheet:
            O=[]
            for q in [q for q in out if q['level'] in('LOI','NHAC') and q['kind'] in('GIAT','DO','CHE-MAT','NGAN','TAI-CHO','GIU-DANG','ONG-QUAN','MAU-DA','HO-DUI')][:40]:
                i=min(n-1,round(q['start']*fps)); a,b=(i-1,i) if q['kind']=='GIAT' else (i,max(i,min(n-1,round(q['end']*fps)-1))) if q['kind']!='CHE-MAT' else (i,(i+min(n-1,round(q['end']*fps)))//2)
                im=np.hstack([A[max(0,a)],A[b]]).copy(); cv2.rectangle(im,(0,455),(540,480),(0,0,0),-1); cv2.putText(im,f"{q['kind']} {q['start']:.2f} {q['level']}",(6,474),0,.6,(255,70,70) if q['level']=='LOI' else (255,220,0),2); im[:,-3:]=(255,0,0); O.append(cv2.resize(im,(250,222),interpolation=cv2.INTER_AREA))
            if O: O+=[O[0]*0]*(-len(O)%8); cv2.imwrite(sheet,np.vstack([np.hstack(O[i:i+8]) for i in range(0,len(O),8)])[...,::-1])
    finally:
        [os.remove(q) for q in(raw,raw+'.v') if os.path.exists(q)]; os.rmdir(os.path.dirname(raw))
    return dict(film=os.path.basename(film),seconds=round(T,2),fps=round(fps,2),cuts=[round(c/fps,2) for c in cuts],sound=info,faults=out,took=round(time.time()-t0))
if __name__=='__main__':
    if sys.argv[1:2]==['--sound']: print(json.dumps(sound(sys.argv[2],sys.stdin.read()))); sys.exit()
    P=argparse.ArgumentParser(); P.add_argument('film'); P.add_argument('data',nargs='?'); P.add_argument('--sheet'); P.add_argument('--json'); P.add_argument('--thu',action='store_true'); a=P.parse_args()
    try: cv2.setNumThreads(1); r=check(a.film,a.data,a.sheet,a.thu)
    except Exception as e:
        import traceback; traceback.print_exc(); print('MAY KIEM HONG, phim CHUA duoc kiem:',e); sys.exit(2)
    if a.json: json.dump(r,open(a.json,'w'),ensure_ascii=False,indent=1)
    c=lambda l:sum(q['level']==l for q in r['faults']); print(f"{r['film']}: {r['seconds']} giây, {len(r['cuts'])} cảnh, độ to {r['sound'].get('loudness')} LUFS"+(f", lời khớp {100*r['sound']['match']:.0f}%" if 'match' in r['sound'] else '')+f". Kiểm hết {r['took']} giây.")
    for q in r['faults']: print(f"  {q['level']:7} {q['kind']:8} {q['start']:6.2f}"+(f"-{q['end']:.2f}" if q['end']>q['start'] else '      ')+f"  {q['why']}")
    print(f"=> {c('LOI')} LỖI, {c('NHAC')} chỗ cần nhìn lại, {c('CHO-QUA')} cho qua có lý do."+(' KHÔNG ĐƯỢC XUẤT.' if c('LOI') else ' Được xuất.')+(f' Còn {c("CHUA")} mục chưa kiểm.' if c('CHUA') else '')); sys.exit(1 if c('LOI') else 0)
