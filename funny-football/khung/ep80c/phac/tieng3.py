# tiếng tạm phần 3: python3 tieng3.py ra.wav   (giọng máy Kokoro ở /tmp/vt, tiếng sân có sẵn trong toon2)
import numpy as np, subprocess, sys, soundfile as sf
R=48000; N=int(15.5*R); M=np.zeros(N+R*3); B='/home/user/obstacle-game/funny-football/toon2/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def add(x,t,k=1.): i=int(t*R); x=x[:len(M)-i]; M[i:i+len(x)]+=x*k
def nz(x): return x/(abs(x).max()+1e-9)
def fd(x,a=.05,b=.2): x=x.copy(); n=int(a*R); m=int(b*R); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
c=nz(rd(B+'ep34/snd/crowd.mp3')); x=int(.5*R); bed=np.zeros(N)
for t in np.arange(0,15.5,2.3):
    s=fd(c,.5,.5); i=int(t*R); s=s[:N-i]; bed[i:i+len(s)]+=s
lv=np.interp(np.arange(N)/R,[0,1.9,2.2,2.25,5.0,5.1,6.7,10,11.7,15.5],[.2,.18,.18,.015,.015,.16,.14,.10,.12,.10]); M[:N]+=bed*lv
roar=nz(rd(B+'sfx/el/goal_roar.mp3')); add(fd(roar[int(1*R):int(3.2*R)],.05,.6),0,.2)
rng=np.random.default_rng(3)
def kick(t,k=.7): n=int(.09*R); y=np.arange(n)/R; add(nz(np.sin(6.28*95*y)*np.exp(-y*38)+.5*rng.normal(size=n)*np.exp(-y*120)),t,k)
kick(8.8,.4)
for t in(10.6,10.8,11.0,11.35,11.7): kick(t,.12)
kick(14.0,.15)
V=[('dan11',.1),('ra2',5.3),('dan12',6.85),('dan13',11.95)]
for n,t in V: x=rd(f'/tmp/vt/{n}.wav'); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.17; add(x,t,1.)
M=np.tanh(M[:N]*1.25)*.85; sf.write(sys.argv[1],M,R)
