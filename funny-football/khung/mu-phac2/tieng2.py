# tiếng tạm phần 2: python3 tieng2.py ra.wav   (giọng máy Kokoro ở cùng thư mục, tiếng sân có sẵn trong toon2)
import numpy as np, subprocess, sys, soundfile as sf
R=48000; N=int(23.9*R); M=np.zeros(N+R*3); B='/home/user/obstacle-game/funny-football/toon2/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def add(x,t,k=1.): i=int(t*R); x=x[:len(M)-i]; M[i:i+len(x)]+=x*k
def nz(x): return x/(abs(x).max()+1e-9)
def fd(x,a=.05,b=.2): x=x.copy(); n=int(a*R); m=int(b*R); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
c=nz(rd(B+'ep34/snd/crowd.mp3')); x=int(.5*R); bed=np.zeros(N)
for t in np.arange(0,23.9,2.3):
    s=fd(c,.5,.5); i=int(t*R); s=s[:N-i]; bed[i:i+len(s)]+=s
lv=np.interp(np.arange(N)/R,[0,2.3,5,6,7.2,7.6,9,9.8,11.2,11.7,12.9,14.5,16,18,19.3,20.3,20.6,21.4,21.6,22.4,23.9],[.12,.10,.10,.13,.18,.15,.16,.18,.18,.20,.10,.08,.14,.20,.16,.12,.02,.02,.03,.18,.18]); M[:N]+=bed*lv
rng=np.random.default_rng(3); ooh=nz(rd(B+'sfx/ooh_crowd.wav')); roar=nz(rd(B+'sfx/el/goal_roar.mp3'))
def kick(t,k=.7): n=int(.09*R); y=np.arange(n)/R; add(nz(np.sin(6.28*95*y)*np.exp(-y*38)+.5*rng.normal(size=n)*np.exp(-y*120)),t,k)
def cot(t,k=.5): n=int(.28*R); y=np.arange(n)/R; add(nz(sum(np.sin(6.28*f*y)*np.exp(-y*d) for f,d in((410,16),(1130,24),(2300,40)))),t,k)
kick(2.95,.6); kick(6.6,.3); kick(7.15,.75); kick(9.13,.75); kick(9.75,.45); kick(11.25,.4); cot(11.65)
for t,k in((7.55,.28),(9.85,.32),(11.75,.42)): add(fd(ooh[:int(1.1*R)],.02,.5),t,k)
kick(16.3,.3); kick(19.42,.45); kick(21.42,.85); add(fd(roar[:int(1.6*R)],.02,.3),22.42,.42)
V=[('ra1',.7),('dan6',2.35),('dan7',5.68),('dan7a',7.72),('dan7b',9.12),('dan7c',11.45),('dan8',16.05),('br2',18.25),('dan9',19.32),('dan10',22.42)]
import os; Dm=os.path.dirname(os.path.abspath(__file__))
for n,t in V: x=rd(f'{Dm}/{n}.wav'); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.17; add(x,t,1.)
M=np.tanh(M[:N]*1.25)*.85; sf.write(sys.argv[1],M,R)
