"""Sound of pha-chay.py: every boot is heard when it lands, each man in his own rhythm. 0 credits.   python3 tieng-chay.py <funny-football folder>"""
import sys,os,importlib.util; K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,sys.argv[1]+'/khung/audio')
from lib import *
q=importlib.util.spec_from_file_location('pha',K+'/../pha-chay.py'); P=importlib.util.module_from_spec(q); q.loader.exec_module(P)
C=P.COV; D=P.END+C; at=lambda t:t+C; M=np.zeros((int(R*D),2)); x=t_(D)
add(M,crowd(D,.35)*np.interp(x,[0,at(P.KR-.8),at(P.KR),at(P.KV-.25),at(P.KV+.1),D],[.2,.3,.5,.42,.95,1.]),0,.85); add(M,take('ooh_crowd'),at(P.KV-.1),.5)
for m,k,pan,f in ((P.roo,.30,-.35,105),(P.pea,.34,-.5,72),(P.ron,.42,.2,95)):
    for s in m.steps('R')+m.steps('L'): add(M,norm(thump(f,.1)),at(s),k,pan); add(M,norm(bp(nz(.09),1500,6000))*np.exp(-t_(.09)*40),at(s),k*.35,pan)
for a,k,pan in ((P.KR,.9,-.3),(P.KV,1.,.1)): add(M,thump(80,.22),at(a),k,pan); add(M,swish(.35),at(a),.4,pan)
add(M,whoosh(P.KV-P.KR,380,1100),at(P.KR),.28); v=K+'/mu2.mp3'
finish(K+'/pha-chay.wav',M,[(voice(v,5.74,7.24),at(.15),.95),(voice(v,7.30,8.22),at(P.KR-.22),.95),(voice(v,8.24,9.30),at(P.KV-.75),.95)],[(0,-4),(at(P.KR-.4),-6),(at(P.KR),-1.5),(at(P.KV-.5),-5),(at(P.KV),0),(D,-.5)])
subprocess.run(['ffmpeg','-v','error','-y','-i',K+'/pha-chay.wav','-af','volume=-2.6dB',K+'/v2.wav'],check=True); os.replace(K+'/v2.wav',K+'/pha-chay.wav')
