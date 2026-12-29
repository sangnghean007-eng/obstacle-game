import sys,os; sys.path.insert(0,'/tmp/snd'); os.chdir('/tmp/snd')
from lib import *
T=6.47; M=np.zeros((int(R*T),2))
for p in (.35,-.35): add(M,fade(crowd(T,.25),.05,.1)*np.interp(np.arange(int(R*T))/R,[0,2.2,2.4,4.6,4.8,6.4],[.9,1,.7,.55,.32,.2]),0,.13,p)
for a in (2.36,2.76,3.14): add(M,fade(lp(nz(.12),1500)*np.exp(-t_(.12)*32),.002,.02)+.5*thump(80,.12)[:int(R*.12)],a,.16,0)      # bước chân trên cỏ
add(M,fade(bp(nz(.5),500,2600)*np.sin(np.pi*np.linspace(0,1,int(R*.5)))**2,.05,.1),3.2,.10)                                           # thở ra
add(M,thump(120,.12),4.02,.22); add(M,fade(bp(nz(.18),1500,5000)*np.exp(-t_(.18)*20),.01,.05),4.08,.05)                                 # bóng chạm chấm
add(M,fade(lp(nz(.25),500)*np.sin(np.pi*np.linspace(0,1,int(R*.25)))**2,.02,.05),5.85,.5)                                           # nuốt khan
add(M,fade(bp(nz(.7),600,3000)*np.sin(np.pi*np.linspace(0,1,int(R*.7)))**2,.1,.1),5.15,.06)
v=voice('/tmp/v3/v.mp3',0,6.42); finish('/tmp/v3/mo.wav',M,[(v,0.02,.62)])
