"""A 4.4 s scene made only from the store: no new drawing.   python3 vi-du.py out.mp4   (copy this file to start an episode)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,subprocess; from multiprocessing import Pool
from kho import Roi,San,hinh; from roi import draw,Sp,ss,shadow
FPS=60; END=4.4; D=np.pi/180
def ball(F,x,y,r,a):
    p=(int(x),int(y)); cv2.circle(F,p,int(r),(20,20,24),-1,cv2.LINE_AA); cv2.circle(F,p,int(r-3),(250,250,250),-1,cv2.LINE_AA)
    for k in range(3): q=a+k*2.094; cv2.circle(F,(int(x+.55*r*np.cos(q)),int(y+.55*r*np.sin(q))),int(r*.24),(40,44,60),-1,cv2.LINE_AA)
KC,KV=.75,2.2
Z={}
HOLD=.45                                                                       # the camera runs with him: he crosses the screen at 45 % of his speed
def go(r,F,c): r(F,c,dx=-(1-HOLD)*(r.A(c)[0]-r.A(r.key)[0]))
def once(k,f):
    if k not in Z: Z[k]=f()
    return Z[k]
def cross(t):                                                                 # 0-1.5 Rooney crosses at .75
    r=once('r',lambda:Roi('rooney-mu-8','sut-vo-le',scale=.31,ground=1640,x=560)); s=once('ot',lambda:San('old-trafford-ngay-goc')); c=1.2+(t-KC); F=s.at(1.25,.28+.06*t,.62)
    if c<0: c=0
    fly=max(0,t-KC); b=(655+900*fly,1615-900*fly+500*fly*fly) if fly else (655-70*(KC-t),1615)
    ball(F,b[0],b[1],34-8*min(1,fly),7*t); go(r,F,c); return F
def volley(t):                                                                # 1.5-3.0 Ronaldo meets it at 2.2
    u=t-1.5; r=once('v',lambda:Roi('ronaldo-mu-7','sut-vo-le',scale=.36,ground=1780,x=470)); F=once('ot',lambda:San('old-trafford-ngay-goc')).at(1.5,.55+.05*u,.60); c=max(0,1.2+(t-KV)); w=t-KV
    b=(585-420*(-w),1730-900*min(1.1,-w)*(1+w*.5)) if w<0 else (585+520*w,1730-1500*w+300*w*w)
    go(r,F,c); ball(F,b[0],b[1],40-16*np.clip(w*1.5,0,1),9*t); return F
def joy(t):                                                                   # 3.0-4.4 the two of them
    u=t-3; a=once('j',lambda:Sp((lambda h:h)(hinh('wink-A41_3').copy()),(-hinh('wink-A41_3').shape[1]/2,-hinh('wink-A41_3').shape[0]))); F=once('ot',lambda:San('old-trafford-ngay-goc')).at(2.2,.42+.05*u,.33); hh=a.m[0].shape[0]; z=1000/a.m[0].shape[1]*(1+.05*u)
    draw(F,a,z,540,1980-16*abs(np.sin(6.5*u)),rot=.02*np.sin(6.5*u),pose=lambda X,Y:((1-ss(-hh,-.2*hh,Y))*.02*hh*np.sin(9*u),0*Y)); return F
def film(i): t=i/FPS; return (cross if t<1.5 else volley if t<3 else joy)(t).tobytes()
if __name__=='__main__':
    cv2.setNumThreads(1); q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p',sys.argv[1]],stdin=-1)
    with Pool(4) as p:
        for b in p.imap(film,range(int(END*FPS)),chunksize=6): q.stdin.write(b)
    q.stdin.close(); q.wait()
