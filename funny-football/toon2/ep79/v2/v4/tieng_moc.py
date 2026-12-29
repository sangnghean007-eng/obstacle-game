import sys,os; sys.path.insert(0,'/tmp/snd'); os.chdir('/tmp/snd')
from lib import *
# phim: 0 = giây 14.25 của giọng; đá 2.17, dội cột 2.85, cờ 3.97, cột 5.12, hết 6.9
T=6.9; n=int(R*T); M=np.zeros((n,2)); env=np.interp(np.arange(n)/R,[0,1.2,2.1,2.8,3.0,3.8,5.0,5.2,6.9],[.6,.8,1.3,1.5,1.9,1.1,.8,.45,.35])
for p in (.35,-.35): add(M,fade(crowd(T,.35),.02,.15)*env,0,.12,p)
add(M,whoosh(.7,500,1500),1.45,.12,.3); add(M,thump(105,.16),2.16,.85); add(M,fade(lp(nz(.1),2600)*np.exp(-t_(.1)*40),.001,.02),2.16,.4); add(M,whoosh(.6,1800,600),2.2,.20,-.3)
t=t_(1.3); ring=sum(a*np.sin(6.283*f*t)*np.exp(-t*d) for f,a,d in ((212,1,4.2),(566,.7,5.5),(1090,.42,8),(1830,.22,12))); add(M,fade(ring,.001,.1),2.87,.34,-.2); add(M,thump(82,.25),2.86,.9)
add(M,thump(65,.25),2.56,.45); add(M,fade(lp(nz(.3),900)*np.exp(-t_(.3)*14),.004,.05),2.56,.3)
add(M,fade(crowd(1.3,.8)*np.exp(-t_(1.3)*1.6),.04,.2),2.92,.20)
for a in (4.02,4.2,4.42): add(M,swish(.22),a,.13,.4)
for i in range(5): add(M,fade(lp(nz(.12),1500)*np.exp(-t_(.12)*32),.002,.02)+.5*thump(80,.12)[:int(R*.12)],.05+i*.244,.16,0)
add(M,whistle(.42),4.12,.07,.3)
v=voice('/tmp/v3/v.mp3',14.25,21.1); finish('/tmp/v4/moc.wav',M,[(v,0.0,.62)])
