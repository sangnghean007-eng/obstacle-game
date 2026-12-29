import sys; sys.path.insert(0,'/tmp/snd'); import os; os.chdir('/tmp/snd')
from lib import *
import subprocess, scipy.io.wavfile as w
M=np.zeros((int(R*5.2),2)); 
for p in (.3,-.3): add(M,fade(crowd(5.2,.25),.05,.3),0,.10,p)
for k in range(9): add(M,fade(lp(nz(.09),900)*np.exp(-t_(.09)*45),.002,.02),.22+k*.45,.05,-.4)
for a,g_ in ((.6,.05),(2.3,.06)): add(M,fade(bp(nz(.9),400,2200)*np.sin(np.pi*np.linspace(0,1,int(R*.9)))**2,.1,.1),a,g_,.2)
M=M/np.abs(M).max()*.25; w.write('/tmp/v2/t.wav',R,(M*32767).astype('int16'))
