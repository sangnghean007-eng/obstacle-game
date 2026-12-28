"""Sound of bung-toc.py: each boot when it lands, crowd rising. 0 credits.   python3 tieng-toc.py <funny-football folder>"""
import sys,os,importlib.util; K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,sys.argv[1]+'/khung/audio')
from lib import *
q=importlib.util.spec_from_file_location('bt',K+'/../bung-toc.py'); P=importlib.util.module_from_spec(q); q.loader.exec_module(P)
D=P.END; M=np.zeros((int(R*D),2)); x=t_(D); add(M,crowd(D,.35)*np.interp(x,[0,D],[.4,1.]),0,.85)
for m,k,pan,f in ((P.roo,.5,0,105),(P.bro,.36,-.5,85)):
    for s in m.steps('R')+m.steps('L'):
        if s<D-.12: add(M,norm(thump(f,.09)),s,k,pan); add(M,norm(bp(nz(.09),1500,6000))*np.exp(-t_(.09)*40),s,k*.4,pan)
for s in P.TC:
    if s<D-.2: add(M,norm(thump(150,.08)),s,.6)
finish(K+'/bung-toc.wav',M,[],[(0,-2),(D,-1)])
