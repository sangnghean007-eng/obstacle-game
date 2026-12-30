"""dien.py [names]: the acts of the new scenes, every frame (30 a second) a bent whole drawing -> m/uon/<act>_<nn>.webp + m/uon/uon.json"""
from uon import *
import time
def K(t,*k):                                                # keys (t,v) with soft joins
    if t<=k[0][0]: return k[0][1]
    for (a,u),(b,v) in zip(k,k[1:]):
        if t<b: x=(t-a)/(b-a); x=x*x*(3-2*x); return u+(v-u)*x
    return k[-1][1]
s_=np.sin; pi2=2*np.pi
def wob(t,f=1.1,a=1.,p=0.): return a*s_(pi2*f*t+p)
# drawings: name, joints put by hand (pixels of the padded 1100 high picture are found from the drawing: x*k+px, y*k+py)
A={}
def act(n,png,dur,fn,**kw): A[n]=(png,dur,fn,kw)
# Bruno shoots at the camera: weight on the left boot, arms whip round
act('sh1','BS_1',.40,lambda t:dict(trunk=K(t,(0,-7),(.28,3),(.40,6)),head=K(t,(0,4),(.4,-3)),La=K(t,(0,-16),(.4,8)),Ra=K(t,(0,-10),(.4,14)),Lf=K(t,(0,-10),(.4,6)),dx=K(t,(0,40),(.40,-8)),dy=K(t,(0,-14),(.2,12),(.4,4)),Lk=(K(t,(0,0),(.16,-14),(.4,2)),K(t,(0,10),(.16,-22),(.4,0)))))
act('sh2','BS_2',.18,lambda t:dict(trunk=K(t,(0,-3),(.18,-6)),head=K(t,(0,2),(.18,-3)),La=K(t,(0,-8),(.18,8)),Ra=K(t,(0,10),(.18,-6)),dy=K(t,(0,8),(.18,-4)),Rk=(K(t,(0,-4),(.18,2)),K(t,(0,16),(.18,-4)))))
act('sh3','BS_3',.45,lambda t:dict(trunk=K(t,(0,5),(.14,-3),(.45,3)),head=K(t,(0,8),(.15,-3),(.45,0)),La=K(t,(0,10),(.16,-8),(.45,6)),Ra=K(t,(0,-10),(.16,8),(.45,-4)),dy=K(t,(0,10),(.13,-9),(.45,8)),Rk=(K(t,(0,0),(.45,-10)),K(t,(0,20),(.14,-14),(.45,40)))))
# he roars: down into the knees, up, fists pump
act('roar','BS_4',.90,lambda t:dict(trunk=K(t,(0,7),(.16,-4),(.9,-1))+wob(t,2.6,1.5),head=K(t,(0,16),(.17,-9),(.9,-3))+wob(t,5.2,1.6),La=K(t,(0,16),(.16,-10),(.9,-2))+wob(t,2.6,7),Ra=K(t,(0,-16),(.16,10),(.9,2))-wob(t,2.6,7),Lf=wob(t,2.6,9,.6),Rf=-wob(t,2.6,9,.6),dy=K(t,(0,70),(.17,-14),(.34,10),(.9,16))+wob(t,2.6,7)))
# Maguire points three times, Yoro hands it on
def mag(t): j=sum(np.exp(-((t-c)/.085)**2) for c in (.22,.62,1.02,1.62)); return dict(trunk=1.5+3*j+wob(t,.8,1),head=2+6*j,La=-6-6*j+wob(t,1,2),Lf=10-14*j,Ra=wob(t,1.1,4),Rf=wob(t,1.1,4,1),dx=8*j,dy=8+7*j+wob(t,1.6,3))
act('mag','LD_3',1.95,mag)
def yor(t): j=K(t,(.10,0),(.30,1),(.75,.55),(.95,1),(1.3,.3),(1.55,1.1),(1.95,.7)); return dict(trunk=-2-3*j+wob(t,.9,1),head=K(t,(0,0),(.3,7),(.8,-4),(1.1,8),(1.95,2)),La=-9*j,Lf=-16*j,Ra=8*j,Rf=16*j,dy=16-14*j+wob(t,1.5,3),dx=-6*j)
act('yor','LD_4',1.95,yor)
# Roefs hangs the washing: a peg every .13 s, up on his toes; then he presents it
def peg(t): j=abs(s_(pi2*t/.30)); return dict(trunk=K(t,(0,-6),(1.1,5))+2*j,head=-3*j,La=6*j+wob(t,3.3,4),Lf=-10*j,Ra=5*j+wob(t,3.3,4,2),Rf=-9*j,dy=16-22*j,dx=K(t,(0,-14),(1.1,14)))
act('peg','RW_1',1.35,peg)
act('pre','RW_2',1.35,lambda t:dict(trunk=K(t,(0,7),(.22,-3),(1.35,-1))+wob(t,.8,.8),head=K(t,(0,-6),(.25,5),(.8,-2),(1.35,5)),La=K(t,(0,40),(.24,-7),(.5,3),(1.35,0))+wob(t,1.4,3),Lf=K(t,(0,30),(.26,-10),(.55,4),(1.35,-6)),dy=K(t,(0,26),(.24,-5),(1.35,6))+wob(t,1.5,2)))
def lau(t): j=.5+.5*s_(pi2*4.4*t); return dict(trunk=K(t,(0,4),(.3,-3),(1.7,2))+1.6*j,head=K(t,(0,8),(.3,-4),(1.7,2))+4*j,La=K(t,(0,24),(.25,-3),(1.7,2))+2*j,Lf=wob(t,2.2,5),Ra=-3*j,Rf=3*j,dy=6+10*j,dx=wob(t,.9,6))
act('lau','RW_3',1.75,lau)
# Lammens with the one clean cloth: looks up, sighs, drops his shoulders
act('lam','RW_4',2.55,lambda t:dict(trunk=K(t,(0,0),(.7,-2),(1.2,1),(2.5,2)),head=K(t,(0,-3),(.5,4),(1.1,-2),(1.5,-10),(2.5,-6)),La=K(t,(0,0),(.62,-9),(1.1,0),(2.5,1))+wob(t,.9,1.5),Ra=K(t,(0,0),(.62,3),(1.2,0))+wob(t,.9,1.5,1),Lf=K(t,(.2,0),(.62,-14),(1.1,0)),dy=K(t,(0,6),(.62,-3),(1.15,18),(2.5,14))+wob(t,.6,2)))
# Lammens dives (from behind the net), then lies there and looks back at the balls
act('div','LO_1',1.0,lambda t:dict(trunk=K(t,(0,14),(.35,-3),(1,4)),head=K(t,(0,10),(.35,-8),(1,4)),Ra=K(t,(0,46),(.30,-8),(1,8)),Rf=K(t,(0,24),(.30,-4),(1,6)),La=K(t,(0,-14),(.4,8)),Lk=(K(t,(0,50),(.35,0)),K(t,(0,26),(.35,-10),(1,4))),Rk=(K(t,(0,70),(.35,0)),K(t,(0,-20),(.35,0),(1,-10)))),H=620,pad=(.3,.3))
act('lie','LO_2',1.6,lambda t:dict(trunk=K(t,(0,9),(.2,-2),(1.6,1)),head=K(t,(0,8),(.18,-4))+sum(9*np.exp(-((t-c)/.05)**2) for c in(.42,.68,.93,1.2)),dy=K(t,(0,16),(.2,0)),Lk=(0,K(t,(0,-34),(.24,0))+sum(-12*np.exp(-((t-c)/.06)**2) for c in(.55,1.0)))),H=600,pad=(.3,.3))
if __name__=='__main__':
    J=json.load(open(M+'uon/uon.json')) if os.path.exists(M+'uon/uon.json') else {}; R=[]
    for n in sys.argv[1:] or A:
        t0=time.time(); png,dur,fn,kw=A[n]; q=Doll(png,**kw); N=int(round(dur*30))+1; F=[q.frame(fn(i/30)) for i in range(N)]; j=save(n,F); fx=[(q.J['La'][0]+q.J['Ra'][0])/2,q.foot]; j.update(ax=round(float(fx[0]-j['x0']),1),ay=round(float(q.foot-j['y0']),1),k=q.k); J[n]=j; print(n,j,round(time.time()-t0,1))
        S=[show(F[int(round(i))]) for i in np.linspace(0,N-1,8)]; h,w=S[0].shape[:2]; R.append(cv2.resize(np.hstack(S),(int(w*8*300/h),300),interpolation=3))
        json.dump(J,open(M+'uon/uon.json','w'))
    w=max(r.shape[1] for r in R); cv2.imwrite('/tmp/d.jpg',np.vstack([cv2.copyMakeBorder(r,0,4,0,w-r.shape[1],cv2.BORDER_CONSTANT) for r in R]))
