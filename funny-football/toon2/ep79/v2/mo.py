import sys,os,subprocess
sys.argv=[sys.argv[0]]+sys.argv[1:]
from multiprocessing import Pool
import numpy as np,cv2
cv2.setNumThreads(1)
D='/tmp/v3/'; C1,C2,T=2.30,4.72,6.45
def anh(i):
    t=i/30.
    if t<C1-1e-6: return song.frame(i)
    from chu import ghi,W_,Y_
    if t<C2-1e-6: 
        F=goc2.frame(t-C1).astype('f4'); b=np.where(F.min(2,keepdims=True)>205,F,0); b[330:]=0; F+=.9*cv2.GaussianBlur(b,(0,0),26)*np.array([1.2,1.,.8])
        g=np.linspace(0,1,1920)[:,None,None]; F*=1.05-.30*np.clip((g-.55)/.45,0,1)-.0; ghi(F,((('TEN MEN AGAINST NINE',Y_),) if t<4.2 else (('ONE PENALTY',Y_),)),112,40,(t-C1-.1)/.13 if t<4.2 else (t-4.2)/.13); return np.clip(F,0,255).astype('u1')
    F=goc3.frame(t-C2,1.75).astype('f4'); ghi(F,(('TO WIN THE CUP',Y_),),128,1560,(t-5.16)/.13); return np.clip(F,0,255).astype('u1')
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); out=sys.argv[3]
    if a/30<C1: os.chdir('/tmp/v2'); sys.path.insert(0,'/tmp/v2'); sys.path.insert(0,D); sys.argv=['x','n']; import song
    else: os.chdir(D); import goc2,goc3
    with Pool(2 if a/30<C1 else 2) as p:
        P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p {out}'.split(),stdin=-1)
        for f in p.imap(anh,range(a,b),chunksize=2): P.stdin.write(f.tobytes())
        P.stdin.close(); P.wait()
