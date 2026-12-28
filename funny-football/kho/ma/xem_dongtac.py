"""python3 ma/xem_dongtac.py [out.mp4] : preview of every puppet and every movement (index pictures + one video)."""
import sys,os; K=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,K)
import numpy as np,cv2,subprocess; from multiprocessing import Pool
from kho import Roi; from roi import SHEET,man,low,REST; from dongtac import MOVES
G=(120,170,110); FPS=60; WHO=list(SHEET)
def one(n):
    F=np.full((1920,1080,3),G,'u1'); P=dict(REST,lean=8,RS=-30,RE=40,LS=30,LE=30,RH=22,RK=6,LH=-20,LK=18); man(F,540,1700-low(P)*.36,.36,P,n); cv2.imwrite(f'{K}/muc-luc/_{n}.png',cv2.resize(F,(405,720),interpolation=cv2.INTER_AREA)[...,::-1])
A=None
def fr(i):
    global A
    if A is None: cv2.setNumThreads(1); A=[(m,Roi(WHO[k%len(WHO)],m,scale=.3,ground=1650,x=540,still=m!='nga-ve')) for k,m in enumerate(MOVES)]
    O=[]
    for m,r in A:
        F=np.full((1920,1080,3),G,'u1'); r(F,(i/FPS)%max(1.,r.end if m not in('chay','di-bo','dung-cho') else 4.16)); c=cv2.resize(F,(360,640),interpolation=cv2.INTER_AREA); cv2.rectangle(c,(0,0),(360,34),(0,0,0),-1); cv2.putText(c,m,(8,25),0,.75,(255,214,0),2,cv2.LINE_AA); c[:,-2:]=0; O.append(c)
    return np.vstack([np.hstack(O[j:j+3]) for j in range(0,9,3)]).tobytes()
if __name__=='__main__':
    with Pool(4) as p: p.map(one,WHO)
    if len(sys.argv)>1:
        q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p',sys.argv[1]],stdin=-1)
        with Pool(4) as p:
            for b in p.imap(fr,range(int(4.16*FPS)),chunksize=4): q.stdin.write(b)
        q.stdin.close(); q.wait()
