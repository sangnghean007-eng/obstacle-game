"""The men who walk and kick, on recorded steps of real people (CMU motion capture), a different person for each; sewn figures. Used by film.py"""
import nguoi,numpy as np
nguoi.TAKE={k:nguoi.TAKE[k] for k in nguoi.TAKE.files}                             # in memory: the workers must not share one open file
from nguoi import Nguoi,KIEU,TOC
for w,c,t in (('ronaldo-nassr-7',1.87,('104_48','104_37')),('alhassan-nassr-19',1.76,('35_24','35_22')),('alnemer-nassr-30',1.80,('16_46','16_45')),('dawsari-hilal-29',1.75,('09_06','09_03'))): KIEU[w]=dict(cao=c,takes=t,nhip=1.25,nga=0,dau=0,tay=1.05,dui=1.,ngang=1.)
TOC['alnemer']=dict(hz=4.75,v=7.4,lean=21,dui=60,gap=126,tay=(-86,50,72,88),dau=3); TOC['alhassan']=dict(hz=4.5,v=7.4,lean=18,dui=62,gap=130,tay=(-80,48,70,90),dau=0)
Z={}
def both(a,b,c,d,H): return [(q,[(a,0,60,100),(b,1,*h),(c,1,h[0]+3,h[1]-4),(d,1,*h)]) for q,h in H.items()]
HEAD=dict(R=(125,228),L=(108,222))                                                # upper arm, forearm: hands on the head
CHAY={'7':dict(sec=2.4,toc=[(0,3.6),(.45,5.6),(.8,5.2),(1.2,3.4),(2.4,3.0)],sut=.80,pha=.0),'30':dict(sec=2.9,toc=[(0,1.2),(.35,3.2),(.8,5.0),(1.02,4.2),(1.14,1.3),(1.28,.25),(2.9,.2)],sut=1.1,pha=.3)}   # a real run-up: he speeds up into the ball
PLAN={'7':('ronaldo-nassr-7','10_03',1.2),'19':('alhassan-nassr-19','10_02',1.1),'30':('alnemer-nassr-30','11_01',1.05)}
def kicker(k):
    if k not in Z:
        w,t,r=PLAN[k]; n=Nguoi(w,[(t,0,None,r)]); K=int(np.gradient(n.T['RS']).argmax())/60
        arm=[('R',[(K+.35,0,60,100),(K+.62,1,150,172),(9,1,158,178)])] if k=='7' else both(K+.50,K+.80,K+1.2,9,HEAD)
        n=Nguoi(w,[(t,0,None,r)],arm=arm,seed=int(k)); n.K=K
        if k in CHAY:
            c=CHAY[k]; pl=[('toc',c['sec'],dict(toc=c['toc'],sut=c['sut'],pha=c['pha']))]; n=Nguoi(w,pl,seed=3); K=n.sut_; arm=[('R',[(K+.32,0,60,100),(K+.60,1,150,172),(9,1,158,178)])] if k=='7' else both(K+.50,K+.80,K+1.2,9,HEAD); n=Nguoi(w,pl,arm=arm,seed=3); n.K=K
        n.sh=-n.toe('R',K)[0]-.04; Z[k]=n; print(k,'kick',round(K,2),'left after',round(n.end-K,2),'before',round(K,2))
    return Z[k]
def walker(w='alhassan-nassr-19',plan=(('07_12',0,None,1.),),arm=None,key='walk'):
    if key not in Z: Z[key]=Nguoi(w,list(plan),arm=arm,seed=5)
    return Z[key]
def put(F,C,n,t,dx,d): X=float(n._i(n.x,t))+dx; n.draw(F,lambda x,h:C(x+dx,d,h)[:2],t,C(X,d,0)[2]); return C(X,d,0)
def kick(F,C,k,t,hit,d=11.): n=kicker(k); return put(F,C,n,min(n.end,max(0,n.K+t-hit)),n.sh,d)
def joy(F,C,t,x,d): import doan; n=walker(doan.A['h16'][0],(('chay',1.6),),('R',[(0,.8,140,168),(.2,1,150,175),(9,1,158,180)]),'joy'); return put(F,C,n,t,x,d)
def walk(F,C,t,x_end,t_end,d=11.2): n=walker(); return put(F,C,n,max(0,t),x_end-float(n._i(n.x,t_end)),d)
