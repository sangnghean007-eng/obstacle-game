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
def mag(t): j=sum(np.exp(-((t-c)/.075)**2) for c in (.16,.40,.64))*(t<.78); r=K(t,(.80,0),(.98,1),(1.3,.75),(1.87,.9)); return dict(trunk=3+5*j-13*r+wob(t,1.1,1),head=2+7*j-9*r+r*8*s_(pi2*2.6*t),La=-4-9*j+52*r,Lf=12-18*j+16*r,Ra=5*j-3*r+wob(t,1.1,3),Rf=-3*r,dx=16*j-30*r,dy=6+8*j+4*r+wob(t,1.6,3),Rk=(-34*r,-8*np.sin(np.pi*r)),Lk=(18*j*0,0))
act('mag','LD_3',1.95,mag)
def yor(t): r=K(t,(0,0),(.25,1),(.76,.8)); j=sum(np.exp(-((t-c)/.085)**2) for c in (.92,1.22,1.54))+.4*(t>.8); return dict(trunk=(4*r if t<.78 else -5-6*j)+wob(t,.9,1),head=(8*r if t<.78 else -4-7*j),La=(-10*r if t<.78 else 6*j),Lf=(-16*r if t<.78 else 10*j),Ra=(12*r if t<.78 else 10+24*j),Rf=(18*r if t<.78 else -8-26*j),dy=10-10*r*(t<.78)+wob(t,1.5,3)+5*j,dx=(8*r if t<.78 else -14-16*j),Rk=((0,0) if t<.78 else (-44*min(1,(t-.78)/.12+.3),0)))
act('yor','LD_4',1.95,yor)
# Roefs hangs the washing: a peg every .13 s, up on his toes; then he presents it
def peg(t): u=max(0,t-.10)/.38; j=abs(s_(np.pi*u)); q=s_(np.pi*u); return dict(trunk=K(t,(0,-5),(1.1,3))+2*j,head=-3*j,La=5*j+wob(t,2.6,3),Lf=-8*j,Ra=4*j+wob(t,2.6,3,2),Rf=-7*j,dy=12-16*j,Lk=(26*s_(2*np.pi*u*.5),-16*j),Rk=(-22*s_(2*np.pi*u*.5),-26*max(0,s_(2*np.pi*u*.5))))
act('peg','RW_1',1.35,peg)
act('pre','RW_2',1.35,lambda t:dict(trunk=K(t,(0,7),(.22,-3),(1.35,-1))+wob(t,.8,.8),head=K(t,(0,-6),(.25,5),(.8,-2),(1.35,5)),La=K(t,(0,40),(.24,-7),(.5,3),(1.35,0))+wob(t,1.4,3),Lf=K(t,(0,30),(.26,-10),(.55,4),(1.35,-6)),dy=K(t,(0,26),(.24,-5),(1.35,6))+wob(t,1.5,2)))
def lau(t): j=.5+.5*s_(pi2*4.4*t); return dict(trunk=K(t,(0,4),(.3,-3),(1.7,2))+1.6*j,head=K(t,(0,8),(.3,-4),(1.7,2))+4*j,La=K(t,(0,24),(.25,-3),(1.7,2))+2*j,Lf=wob(t,2.2,5),Ra=-3*j,Rf=3*j,dy=6+10*j,dx=wob(t,.9,6))
act('lau','RW_3',1.75,lau)
# Lammens with the one clean cloth: looks up, sighs, drops his shoulders
act('lam','RW_4',2.55,lambda t:dict(trunk=K(t,(0,0),(.7,-2),(1.2,1),(2.5,2)),head=K(t,(0,-3),(.5,4),(1.1,-2),(1.5,-10),(2.5,-6)),La=K(t,(0,0),(.62,-9),(1.1,0),(2.5,1))+wob(t,.9,1.5),Ra=K(t,(0,0),(.62,3),(1.2,0))+wob(t,.9,1.5,1),Lf=K(t,(.2,0),(.62,-14),(1.1,0)),dy=K(t,(0,6),(.62,-3),(1.15,18),(2.5,14))+wob(t,.6,2)))
# Lammens dives (from behind the net), then lies there and looks back at the balls
act('div','LO_1',1.0,lambda t:dict(trunk=K(t,(0,14),(.35,-3),(1,4)),head=K(t,(0,10),(.35,-8),(1,4)),Ra=K(t,(0,46),(.30,-8),(1,8)),Rf=K(t,(0,24),(.30,-4),(1,6)),La=K(t,(0,-14),(.4,8)),Lk=(K(t,(0,50),(.35,0)),K(t,(0,26),(.35,-10),(1,4))),Rk=(K(t,(0,70),(.35,0)),K(t,(0,-20),(.35,0),(1,-10)))),H=620,pad=(.3,.3))
act('lie','LO_2',1.6,lambda t:dict(trunk=K(t,(0,9),(.2,-2),(1.6,1)),head=K(t,(0,8),(.18,-4))+sum(v*np.exp(-((t-c)/.09)**2) for c,v in((.22,-15),(.42,12),(.66,-14),(.90,13),(1.16,-12),(1.38,10))),Ra=wob(t,1.5,4),dy=K(t,(0,16),(.2,0)),Lk=(0,K(t,(0,-34),(.24,0))+sum(-12*np.exp(-((t-c)/.06)**2) for c in(.55,1.0)))),H=600,pad=(.3,.3))
# Isidor lunges and misses; hands on his head; the two of them nose to nose
act('lun','AS_1',1.05,lambda t:dict(trunk=K(t,(0,10),(.22,-4),(.55,-9),(1.0,-15)),head=K(t,(0,6),(.24,-5),(.5,9),(.75,14),(1.0,10)),La=K(t,(0,18),(.24,-10),(.45,-24),(.65,8),(.85,-20),(1.0,-8)),Ra=K(t,(0,-18),(.24,10),(.45,22),(.65,-10),(.85,16),(1.0,4)),Lf=K(t,(.24,0),(.5,-14),(.75,12),(1.0,-6)),Rf=K(t,(.24,0),(.5,14),(.75,-10),(1.0,8)),dy=K(t,(0,-26),(.2,6),(.55,20),(1.0,62)),Lk=(0,0),Rk=(0,0)),H=760,pad=(.25,.25))
act('hor','AS_2',.85,lambda t:dict(trunk=K(t,(0,-3),(.2,3),(.8,-2)),head=K(t,(0,2),(.18,-2),(.8,1.5))+wob(t,5.5,1.),La=K(t,(0,3),(.18,-3),(.8,1))+wob(t,5.5,1.),Ra=K(t,(0,-3),(.18,3),(.8,-1))-wob(t,5.5,1.),dy=K(t,(0,-10),(.2,14),(.8,26)),dx=wob(t,2.4,7)))
act('stB','AS_3',2.2,lambda t:dict(trunk=K(t,(0,-3),(.35,-1),(.62,6),(1.0,5),(1.32,-5),(1.65,-4),(1.9,1),(2.2,2))+wob(t,.75,.6),head=K(t,(0,-3),(.4,2),(.62,-3),(1.0,-2),(1.32,5),(1.7,2),(2.2,0)),La=K(t,(0,0),(.4,-3),(.62,12),(1.05,6),(1.32,-3),(1.8,0),(2.2,4)),Ra=K(t,(0,0),(.4,-3),(.62,10),(1.05,5),(1.32,-3),(1.8,0),(2.2,4)),Lf=wob(t,3.1,3),Rf=wob(t,3.1,3),dy=0))
act('stI','AS_4',2.2,lambda t:dict(trunk=K(t,(0,3),(.4,1),(.66,6),(1.0,5),(1.28,-6),(1.65,-5),(1.9,-1),(2.2,-2))+wob(t,.7,.6,2),head=K(t,(0,3),(.42,-1),(.66,-5),(1.0,-3),(1.28,3),(1.7,1),(2.2,0)),La=K(t,(0,0),(.42,2),(.66,4),(1.02,2),(1.28,-12),(1.8,-2),(2.2,-4)),Ra=K(t,(0,0),(.42,2),(.66,4),(1.02,2),(1.28,-10),(1.8,-2),(2.2,-4)),Lf=wob(t,2.9,3),Rf=wob(t,2.9,3),dy=0))
# 3 May 2014: Larsson, number 10 and a third man run and shout; Giggs rubs his neck
def rn(f,p,A=15,B=20,**k):
    def g(t): s=s_(pi2*f*t+p); c=s_(pi2*f*t+p+1.3); return dict(trunk=2*c+k.get('tr',0),head=3*s_(pi2*f*t*.5+p),La=7*s,Ra=-7*s,Lf=5*c,Rf=-5*c,Lk=(A*s,B*c),Rk=(-A*s,-B*c),dy=-9*abs(s_(pi2*f*t+p)))
    return g
act('lar','L4_1',2.75,rn(1.5,0))
act('wic','L4_2',2.75,rn(1.6,1.1))
act('ma3','L4_3',2.75,rn(1.55,2.3))
act('gig','L4_4',2.75,lambda t:dict(trunk=K(t,(0,0),(.8,-1.5),(1.6,1),(2.7,2)),head=K(t,(0,0),(.5,5),(1.1,2),(1.5,9),(2.7,6))+wob(t,.6,1.2),La=wob(t,1.7,2.4),Ra=wob(t,1.7,2.4,.5),Lf=wob(t,1.7,3),Rf=wob(t,1.7,3),dy=0))
act('lak','LK_1',2.55,lambda t:dict(trunk=K(t,(0,0),(.7,2),(1.0,-3),(1.45,3),(2.0,-2),(2.5,1)),head=K(t,(0,-3),(.6,5),(.9,-6),(1.45,-9),(1.7,2),(1.9,-6),(2.1,2),(2.5,-6)),La=K(t,(0,7),(.45,-4),(.8,3),(1.05,8),(1.4,7),(1.7,-3),(2.5,2)),Ra=K(t,(0,-7),(.45,4),(.8,-3),(1.05,-8),(1.4,-7),(1.7,3),(2.5,-2)),dy=0))
# Rashford on his knees at the flag: slides, sinks back, roars, beats the air with his arms
act('ras','VJ_3',2.40,lambda t:dict(trunk=K(t,(0,-9),(.35,5),(.75,2),(1.0,-7),(1.25,6),(1.55,3),(1.8,-6),(2.05,5),(2.4,2))+wob(t,2.1,1),head=K(t,(0,-8),(.4,9),(.75,3),(1.0,-8),(1.25,8),(1.55,4),(1.8,-7),(2.05,7),(2.4,2)),La=K(t,(0,-18),(.35,8),(.75,2),(1.0,14),(1.25,-14),(1.55,-6),(1.8,12),(2.05,-12),(2.4,0)),Ra=K(t,(0,16),(.35,-8),(.75,-2),(1.0,-14),(1.25,12),(1.55,4),(1.8,-14),(2.05,12),(2.4,0)),Lf=K(t,(.7,0),(1.0,14),(1.25,-10),(1.8,14),(2.05,-8)),Rf=K(t,(.7,0),(1.0,-14),(1.25,10),(1.8,-14),(2.05,8)),dy=K(t,(0,-12),(.3,8),(.75,4),(1.0,14),(1.25,-6),(1.55,3),(1.8,12),(2.05,-4),(2.4,4))),H=860,pad=(.25,.2))
if __name__=='__main__':
    J=json.load(open(M+'uon/uon.json')) if os.path.exists(M+'uon/uon.json') else {}; R=[]
    for n in sys.argv[1:] or A:
        t0=time.time(); png,dur,fn,kw=A[n]; q=Doll(png,**kw); N=int(round(dur*30))+1; F=[q.frame(fn(i/30)) for i in range(N)]; j=save(n,F); fx=[(q.J['La'][0]+q.J['Ra'][0])/2,q.foot]; j.update(ax=round(float(fx[0]-j['x0']),1),ay=round(float(q.foot-j['y0']),1),k=q.k); J[n]=j; print(n,j,round(time.time()-t0,1))
        S=[show(F[int(round(i))]) for i in np.linspace(0,N-1,8)]; h,w=S[0].shape[:2]; R.append(cv2.resize(np.hstack(S),(int(w*8*300/h),300),interpolation=3))
        json.dump(J,open(M+'uon/uon.json','w'))
    w=max(r.shape[1] for r in R); cv2.imwrite('/tmp/d.jpg',np.vstack([cv2.copyMakeBorder(r,0,4,0,w-r.shape[1],cv2.BORDER_CONSTANT) for r in R]))
