# nối 6a+6b+6c: chữ, tiếng. python ghep6.py ra.mp4 (khung ở /tmp/p1/kh/6a,6b,6c)
import sys,os,glob; sys.path.insert(0,'/tmp/c6'); from nv6 import *
import subprocess,c6a as A6,soundfile as sf
R=48000; V=L+'/tieng-tam/'; B='/home/user/obstacle-game/funny-football/toon2/'; ra=sys.argv[1]; G='/tmp/c6/g6'
os.makedirs(G,exist_ok=True); [os.remove(f) for f in glob.glob(G+'/*')]
F=[]; [F.extend((c,i/24,p) for i,p in enumerate(sorted(glob.glob(f'/tmp/p1/kh/6{c}/*.jpg')))) for c in 'abc']
n1=len(glob.glob('/tmp/p1/kh/6a/*.jpg')); n2=len(glob.glob('/tmp/p1/kh/6b/*.jpg')); T1=n1/24; T2=T1+n2/24
for n,(c,t,p) in enumerate(F):
    O=cv2.imread(p).astype(np.float32)
    if c=='a':
        if 1.02<t<1.86:
            g=rakhung(A6.S.p((*A6.pM(t),1.86)),A6.cam(t)); w_=170; chu(O,'MBEUMO',g[1]-38,62,x=min(g[0],1080-w_),k=nay(t,1.02))
        if t>1.86: chu(O,'OVER!',300,200,VANG,k=nay(t,1.86))
    elif c=='b':
        if .02<t<.95: chu(O,'BRUNO',1570,84,x=850,k=nay(t,.02))
        if t>1.02: chu(O,'SAVED AGAIN!',300,128,VANG,k=nay(t,1.02))
    else:
        if .02<t<.70: chu(O,'MAGUIRE',1690,84,x=540,k=nay(t,.02))
        if t>=.80: chu(O,'POST!',430,210,VANG,k=nay(t,.80),x=500)
    cv2.imwrite(f'{G}/{n:04d}.jpg',O.clip(0,255).astype(np.uint8),[1,96])
D_=len(F)/24; N=int(D_*R); M=np.zeros(N+4*R)
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def add(x,t,k=1.): i=int(t*R); x=x[:len(M)-i]; M[i:i+len(x)]+=x*k
nz=lambda x:x/(abs(x).max()+1e-9); rng=np.random.default_rng(3)
def fd(x,a=.02,b=.2): x=x.copy(); n=int(a*R); m=int(b*R); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
cr=nz(rd(B+'ep34/snd/crowd.mp3'))[5*R:5*R+int((D_+.1)*R)]; tt=np.arange(len(cr))/R
M[:len(cr)]+=cr*np.interp(tt,[0,.9,1.8,1.95,T1-.02,T1+.4,T1+.98,T1+1.1,T2,T2+.4,T2+.78,T2+.95,D_],[.14,.2,.34,.4,.16,.2,.34,.42,.17,.22,.36,.46,.3])
def cu(t,k,f=95,d=38,n0=.5): n=int(.2*R); y=np.arange(n)/R; add(nz(np.sin(6.28*f*y)*np.exp(-y*d)+n0*rng.normal(size=n)*np.exp(-y*90)),t,k)
cu(.95,.55); cu(1.5,.9); cu(T1+.45,.9); cu(T1+1.02,.5,150,55,.9); cu(T2+.45,.55,130,60,.5)
n=int(.32*R); y=np.arange(n)/R; add(nz(sum(a*np.sin(6.28*f*y)*np.exp(-y*d) for f,a,d in((310,1,16),(742,.6,20),(1290,.35,28)))+.5*rng.normal(size=n)*np.exp(-y*120)),T2+.80,.85)     # cột: cong ngắn
oo=nz(rd(B+'sfx/ooh_crowd.wav')); [add(fd(oo[:int(l*R)],.02,.3),t,k) for t,l,k in((1.88,.6,.33),(T1+1.04,.55,.33),(T2+.84,.45,.42))]
def noi(f,t,k=1.,a=0,b=9): x=rd(f)[int(a*R):int(b*R)]; x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.18; add(fd(x,.005,.03),t,k)
noi(V+'dan7a.wav',T1-1.32+.02,1.05); noi(V+'dan7b.wav',T1+.10,1.05); noi(V+'dan7c.wav',T2+.03,1.05)
M=np.tanh(M[:N]*1.25)*.85; sf.write('/tmp/c6/g6.wav',M,R)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',G+'/%04d.jpg','-i','/tmp/c6/g6.wav','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',ra]); print(D_,T1,T2)
