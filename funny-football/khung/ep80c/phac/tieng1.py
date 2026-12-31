# tiếng tạm phần 1: python3 tieng1.py ra.wav   (giọng máy Kokoro ở /tmp/vt, tiếng sân có sẵn trong toon2)
import numpy as np, subprocess, sys, soundfile as sf
R=48000; N=int(28.9*R); M=np.zeros(N+R*3); B='/home/user/obstacle-game/funny-football/toon2/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def add(x,t,k=1.): i=int(t*R); x=x[:len(M)-i]; M[i:i+len(x)]+=x*k
def nz(x): return x/(abs(x).max()+1e-9)
def fd(x,a=.05,b=.2): x=x.copy(); n=int(a*R); m=int(b*R); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
c=nz(rd(B+'ep34/snd/crowd.mp3')); x=int(.5*R); bed=np.zeros(N)
for t in np.arange(0,28.9,2.3):
    s=fd(c,.5,.5); i=int(t*R); s=s[:N-i]; bed[i:i+len(s)]+=s
lv=np.interp(np.arange(N)/R,[0,3.7,5.2,5.3,5.8,8.2,11,14.9,18,20.4,20.7,23.5,23.7,26.7,27.6,28.9],[.16,.10,.10,.03,.14,.16,.14,.17,.15,.10,.02,.02,.12,.12,.05,.05]); M[:N]+=bed*lv
roar=nz(rd(B+'sfx/el/goal_roar.mp3')); add(fd(roar[:int(3*R)],.03,1.4),8.35,.42)
wh=nz(rd(B+'ep34/snd/whistle.mp3')); i=np.where(abs(wh)>.1)[0][0]; add(fd(wh[i:i+int(.6*R)],.005,.1),15.25,.3)
add(nz(rd(B+'sfx/ooh_crowd.wav')),23.55,.45); add(fd(roar[:int(1.0*R)],.02,.3),26.7,.28)
rng=np.random.default_rng(3)
def kick(t,k=.7): n=int(.09*R); y=np.arange(n)/R; add(nz(np.sin(6.28*95*y)*np.exp(-y*38)+.5*rng.normal(size=n)*np.exp(-y*120)),t,k)
kick(6.95,.35); kick(8.2,.8); kick(21.85,.32); kick(23.55,.28)
for t in(20.55,20.8,21.05,21.3): kick(t,.10)
for t in(18.35,18.65,18.95): kick(t,.16)
V=[('dan1',.05),('br1',2.8),('dan2',4.95),('dan3',10.6),('ma1',13.3),('ma1',14.35),('dan4',16.95),('ro1',24.0),('dan5',25.3)]
for n,t in V: x=rd(f'/tmp/vt/{n}.wav'); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.17; add(x,t,1.)
M=np.tanh(M[:N]*1.25)*.85; sf.write(sys.argv[1],M,R)
