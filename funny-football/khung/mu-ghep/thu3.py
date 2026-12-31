from ghep import *
import os; D=os.path.dirname(os.path.abspath(__file__))+'/nguoi/'
def lb(t):
    g=nhay(t,1.7,.05,.03,.09)
    return dict(dau=.9*np.sin(t*1.1-.4),vai=KH(t,[(0,0),(.5,0),(1.6,.022)]),mi=(.46*g,.14*g),ham=.0015*np.sin(t*9)*muot(t,2.4,3))
B0=Nguoi(D+'bruno3.png',(450,2775),2700,1.85,lb,tho=(700,1500,.0085,1.9),dau=dict(tam=(440,650),hop=(200,-60,620,600),mep=80),mat=[(285,342,30,20,(112,148,205)),(405,341,33,20,(112,148,205))],ham=(350,540,110,60),bong=(.42,.085),de=[(225,2735,170),(680,2795,90)])
def lr(t): b=nhay(t,.8); return dict(dua=2.2*np.sin(t*2.4),dau=2.4*np.sin(t*2.4-.7),mi=(0,0))
R=Nguoi(D+'roefs3.png',(700,1960),1784,1.,lr,dua=(330,1780,1050,1750),bong=(.5,.1),de=[(330,1800,260),(980,2140,200),(1420,2010,200)])
