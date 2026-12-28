"""Sound of vi-du.py: the narration already recorded for Ep78 (mu2.mp3) + stadium made by code. 0 credits.   python3 tieng.py <funny-football folder>"""
import sys,os; K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,sys.argv[1]+'/khung/audio')
from lib import *
D=9.05; C=.1; M=np.zeros((int(R*D),2)); at=lambda t:t+C; x=t_(D)
bed=crowd(D,.3)*np.interp(x,[0,at(1.4),at(3.2),at(3.55),at(3.75),at(5.2),at(7),D],[.16,.22,.36,.30,.9,.75,.5,.42]); add(M,bed,0,.8)
add(M,take('cheer_crowd'),at(3.62),.75); add(M,crowd(3.2,1.)*np.exp(-t_(3.2)*.7),at(3.60),.7)
add(M,steps(1.8,7),at(0),.28,-.3); add(M,steps(.75,7),at(2.5),.35,.2)
for a,k,p in ((1.86,.8,-.25),(3.24,1.,.2)): add(M,thump(80,.22),at(a),k,p); add(M,swish(.35),at(a),.35,p)
add(M,whoosh(1.25,380,1100),at(1.9),.28); add(M,swish(.6),at(3.58),.7,.2); add(M,thump(48,.6),at(3.6),.8)
for c in (4.95,6.72,7.74): add(M,whoosh(.3,300,1500),at(c-.16),.22)
finish(K+'/vi-du.wav',M,[(voice(K+'/mu2.mp3',5.74),at(0),.95)],[(0,-2),(at(3.2),-1.5),(at(3.6),0),(D,-1.5)])
subprocess.run(['ffmpeg','-v','error','-y','-i',K+'/vi-du.wav','-af','volume=-3.3dB',K+'/v2.wav'],check=True); os.replace(K+'/v2.wav',K+'/vi-du.wav')      # to about -14 LUFS
