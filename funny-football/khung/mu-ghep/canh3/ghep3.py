# nối 3a+3b+3c: chữ, tiếng. python 3/ghep3.py ra.mp4 (chạy trong thư mục dung; khung ở /tmp/c3/f3a,f3b,f3c)
import sys,os,glob; sys.path.insert(0,'.')
from khungdung import *
import subprocess,soundfile as sf
R=48000; V='../tieng-tam/'; B='/home/user/obstacle-game/funny-football/toon2/'; ra=sys.argv[1]; G='/tmp/c3/g3'
os.makedirs(G,exist_ok=True); [os.remove(f) for f in glob.glob(G+'/*')]
F=[]; [F.extend((c,i/24,p) for i,p in enumerate(sorted(glob.glob(f'/tmp/c3/f3{c}/*.png')))) for c in 'abc']; T1=55/24; T2=T1+41/24
for n,(c,t,p) in enumerate(F):
    O=cv2.imread(p).astype(np.float32)
    if c=='a':
        chu(O,"23'",150,130,VANG,k=nay(t,.04))
        if .1<t<.98: chu(O,'MAGUIRE',1650,74,x=290,k=nay(t,.1)); chu(O,'REINILDO',1650,74,x=790,k=nay(t,.22))
    elif c=='b':
        a=1. if t<.58 else 0; k=nay(t,.10) if a else (nay(t,1.13)*1.22 if t>1.13 else 0); q=np.exp(-(t%.9)*6)*8*np.sin(t*60)
        if k: chu(O,'“REF!”',255,170,VANG,x=540+q,k=k)
    else:
        if t>=.30: chu(O,'PENALTY!',265,176,VANG,k=nay(t,.30))
    cv2.imwrite(f'{G}/{n:04d}.jpg',O.clip(0,255).astype(np.uint8),[1,96])
L=len(F)/24; N=int(L*R); M=np.zeros(N+4*R)
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def add(x,t,k=1.): i=int(t*R); x=x[:len(M)-i]; M[i:i+len(x)]+=x*k
nz=lambda x:x/(abs(x).max()+1e-9); rng=np.random.default_rng(3)
def fd(x,a=.02,b=.2): x=x.copy(); n=int(a*R); m=int(b*R); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
cr=nz(rd(B+'ep34/snd/crowd.mp3'))[5*R:5*R+int((L+.1)*R)]; tt=np.arange(len(cr))/R
M[:len(cr)]+=cr*np.interp(tt,[0,1.9,2.1,T1+.55,T1+.62,T1+1.08,T1+1.2,T2+.3,T2+.5,L],[.20,.20,.34,.24,.05,.05,.24,.28,.58,.5])
def cu(t,k,f=95,d=38,n0=.5): n=int(.2*R); y=np.arange(n)/R; add(nz(np.sin(6.28*f*y)*np.exp(-y*d)+n0*rng.normal(size=n)*np.exp(-y*90)),t,k)
for t in(.1,.36,.62): cu(t,.20,170,60,.8)                                       # vỗ ngực
cu(1.80,.35,80,30,.6); cu(2.02,.95,58,16,.35)                                   # gối, cả người xuống cỏ
for t in(.10,.31,.50,1.25,1.42,1.60): cu(T1+t,.42,85,34,.9)                     # đập cỏ
def coi(t,d,k): n=int(d*R); y=np.arange(n)/R; x=(np.sin(6.28*3050*y+2.2*np.sin(6.28*34*y))+.5*np.sin(6.28*3420*y))*(.75+.25*np.sin(6.28*34*y)); add(fd(nz(x),.01,.06),t,k)
coi(T2+.08,.12,.22); coi(T2+.26,.55,.26)
add(fd(nz(rd(B+'sfx/ooh_crowd.wav'))[:int(1.1*R)],.02,.4),T2+.42,.35)
def noi(n,t,k=1.,b=9): x=rd(V+n+'.wav')[:int(b*R)]; x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.18; add(x,t,k)
subprocess.run(['ffmpeg','-v','error','-y','-i',V+'dan3.wav','-af','atempo=1.14','/tmp/c3/dan3n.wav']); V_=V; V='/tmp/c3/'; noi('dan3n',.0); V=V_; noi('ma1',T1+.04,1.05); noi('ma1',T1+1.10,1.5)
M=np.tanh(M[:N]*1.25)*.85; sf.write('/tmp/c3/g3.wav',M,R)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',G+'/%04d.jpg','-i','/tmp/c3/g3.wav','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',ra]); print(L,T1,T2)
