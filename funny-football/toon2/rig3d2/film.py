"""python3 film.py <w> <samples> <outdir> <frame...|a:b:step>"""
import sys,os,time;sys.path.insert(0,'/root/w/r3')
from world import *
from scipy.interpolate import PchipInterpolator
FPS=30;N=213
def K(*kv):
    t=[a for a,_ in kv];v=np.array([np.atleast_1d(b) for _,b in kv],float);p=PchipInterpolator(t,v,axis=0)
    def f(x):r=p(np.clip(x,t[0],t[-1]));return float(r[0]) if len(r)==1 else r
    return f
def flick(t,ts,d=.16):
    """blinks"""
    return max([max(0,1-abs(t-a)/(d/2)) for a in ts]+[0])
# distance between them, and how far Rooney trails
RX=K((0,.50),(2.4,.44),(4.2,.335),(5.6,.32),(6.2,.27),(7.1,.25));RT=K((0,.85),(1.6,.60),(3.2,.22),(4.4,.02),(5.6,.02),(6.25,.62),(7.1,.85))
# camera: azimuth from straight ahead (deg, + = Ronaldo's side), distance, height, look-at (x, y ahead, z), lens
CAZ=K((0,34),(1.3,16),(2.6,-8),(4.2,-14),(5.55,-4),(6.05,3),(7.1,6))
CD=K((0,6.4),(1.3,5.6),(2.6,4.7),(4.2,4.2),(5.55,3.75),(6.05,2.9),(7.1,2.5))
CH=K((0,.55),(1.4,.8),(2.6,1.15),(4.2,1.5),(5.55,1.62),(7.1,1.72))
CL=K((0,(.02,.30,1.03)),(1.4,(.0,.25,1.10)),(2.6,(0,.1,1.20)),(4.2,(.0,0,1.40)),(5.55,(.0,0,1.50)),(6.05,(.10,.25,1.56)),(7.1,(.12,.35,1.58)))
CZ=K((0,62),(2.6,62),(4.2,66),(5.55,66),(7.1,66))
# --- Ronaldo
rY=K((0,-.75),(.9,-.80),(1.25,-.10),(1.75,-.05),(2.1,-.80),(3.2,-.85),(3.7,-.35),(4.1,-.95),(5.5,-1.0),(5.95,.30),(7.1,.36))
rP=K((0,.02),(2.6,.0),(4.1,-.06),(5.5,-.06),(5.95,.05),(7.1,.02));rR=K((0,0),(5.6,0),(6.1,.12),(7.1,.16))
rG=K((0,-.45),(.9,-.45),(1.2,.05),(1.75,0),(2.0,-.5),(3.3,-.45),(3.6,.1),(4.0,-.35),(5.5,-.35),(5.85,.05),(7.1,.0))
rFear=K((0,.7),(1.2,.35),(2.1,.9),(3.5,.7),(4.2,1),(5.4,1),(5.8,0),(7.1,0));rOpen=K((0,.25),(1.2,.12),(2.2,.45),(3.4,.25),(4.3,.5),(5.0,.38),(5.4,.45),(5.8,.0),(7.1,0));rSm=K((0,0),(5.7,0),(6.1,.75),(7.1,1.0))
rWink=K((0,0),(6.12,0),(6.24,1),(6.62,1),(6.78,0),(7.1,0))
# --- Rooney
wY=K((0,.62),(1.5,.55),(1.9,.35),(2.4,.7),(4.1,.95),(5.6,1.0),(6.0,.85),(7.1,.80));wP=K((0,.05),(4.1,-.03),(5.6,-.06),(7.1,0));wR=K((0,-.06),(2.0,.06),(4.2,-.10),(5.6,-.12),(6.2,0),(7.1,.04))
wG=K((0,.38),(1.6,.45),(4.1,.32),(7.1,.32));wAng=K((0,1),(5.7,1),(6.2,0),(7.1,0));wO=K((0,.35),(.3,.62),(.6,.25),(.95,.55),(1.35,.2),(2.0,.12),(2.8,.10),(3.4,.55),(3.8,.2),(4.2,.1),(4.8,.5),(5.2,.2),(5.6,.1),(6.2,.05),(6.6,.75),(7.1,.80))
SNARL=K((0,.7),(5.6,.9),(6.1,0),(7.1,0))
def acting(t):
    f=rFear(t);bl_=flick(t,(1.02,1.98,3.45,5.72));w=rWink(t);s_=rSm(t)
    r={'eyebrows-left-up':.75*f-.0,'eyebrows-right-up':.75*f+.55*w,'eyebrows-left-inner-up':.6*f,'eyebrows-right-inner-up':.6*f,'eye-left-opened-up':.8*f,'eye-right-opened-up':.8*f,'mouth-open':.75*rOpen(t),'mouth-depression-retraction':.35*f,'eye-left-closure':max(bl_,w),'eye-right-closure':max(bl_,.12*s_),'mouth-corner-puller':s_,'eyebrows-left-down':.7*w}
    a=wAng(t);b2=flick(t,(1.75,3.05,5.9));sh=1-a
    n={'eyebrows-left-down':1.15*a,'eyebrows-right-down':1.15*a,'nose-compression':.6*a,'mouth-open':.8*wO(t),'mouth-upward-retraction':.5*SNARL(t),'eye-left-slit':.35*a,'eye-right-slit':.35*a,'eye-left-closure':b2,'eye-right-closure':b2,'eyebrows-left-up':1.1*sh,'eyebrows-right-up':1.1*sh,'eye-left-opened-up':sh,'eye-right-opened-up':sh}
    return r,n
if __name__=='__main__':
    w,s,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];fr=[]
    for a in sys.argv[4:]:
        q=[int(x) for x in a.split(':')];fr+=list(range(*q)) if len(q)>1 else q
    os.makedirs(out,exist_ok=True);fr=[f for f in fr if not os.path.exists(f'{out}/f{f:04d}.png')];t0=time.time()
    sc=bl.reset();bl.sun(3.4,(50,0,28),3,(.50,.68,1),.8);W=World();R=Actor('por');E=Actor('eng')
    for f in fr:
        t=f/FPS;Y=14-5.35*t;x=RX(t);r,n=acting(t);tr=RT(t);j=lambda a,b,c:c*math.sin(t*a+b)
        R.pose(f,np.array([x,Y-tr/2+j(3.1,0,.03),0]),r,rY(t)+j(9,1,.03),rP(t)+j(11,0,.025),rR(t)+j(7,2,.03),(rG(t),.0))
        E.pose(f+7,np.array([-x+.03,Y+tr/2,0]),n,wY(t)+j(10,0,.03),wP(t)+j(12,1,.03),wR(t)+j(8,0,.04),(wG(t),.0))
        W.tick(t);az=math.radians(CAZ(t));d=CD(t);l=CL(t);L_=(l[0],Y-l[1],l[2]);C_=(L_[0]+d*math.sin(az)+j(5,0,.015),L_[1]-d*math.cos(az),CH(t)+j(19.8,0,.012))
        c=bl.cam(sc,C_,L_,CZ(t),w,w*16//9);c.data.dof.use_dof=True;c.data.dof.focus_distance=d*(1 if t<5.7 else .97);c.data.dof.aperture_fstop=4 if t<5.6 else 9
        bl.render(sc,f'{out}/f{f:04d}.png',s,int(os.environ.get('THR',0)))
    print('done',len(fr),round(time.time()-t0))
