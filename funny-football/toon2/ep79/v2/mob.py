import sys,subprocess
A=sys.argv[1:]; sys.argv=['x']
from multiprocessing import Pool
from moc import *
import cot
from chu import ghi,W_,Y_
cv2.setNumThreads(1)
def bang(F):
    cv2.rectangle(F,(250,48),(830,112),(30,16,12),-1); cv2.rectangle(F,(250,48),(264,112),(40,212,255),-1); cv2.rectangle(F,(816,48),(830,112),(225,90,30),-1); return ghi(F,(("AL-NASSR 0-1 AL-HILAL   46'",W_),),46,26)
def anh(i):
    f=i/30.+1e-4
    if f<2.68: F=np.ascontiguousarray(cu_da(f),dtype='f4'); bang(F); ghi(F,(('RONALDO',Y_),),118,120,(f-.25)/.13) if f<1.62 else ghi(F,(('OVERHEAD KICK',Y_),),118,120,(f-1.66)/.13)
    elif f<3.55: F=cot.frame(f-2.55).astype('f4'); ghi(F,(('THE POST!',Y_),),190,240,(f-2.83)/.10)
    elif f<5.12: F=np.ascontiguousarray(viet_vi(f-3.55),dtype='f4'); ghi(F,(('OFFSIDE ANYWAY',W_),),118,120,(f-4.02)/.13)
    else: F=cot.nho(f-5.12); ghi(F,(('REMEMBER',W_),('THAT POST',Y_)),150,240,(f-5.42)/.13)
    return np.clip(F,0,255).astype('u1')
if __name__=='__main__':
    a,b=int(A[0]),int(A[1])
    with Pool(2) as p:
        P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p {A[2]}'.split(),stdin=-1)
        for q in p.imap(anh,range(a,b),chunksize=2): P.stdin.write(q.tobytes())
        P.stdin.close(); P.wait()
