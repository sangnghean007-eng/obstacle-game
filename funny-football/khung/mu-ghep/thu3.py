import os
from ghep import *
D=os.path.dirname(os.path.abspath(__file__))+'/nguoi/'
def lb(t):
    g=nhay(t,1.7,.05,.03,.09)
    return dict(dau=.9*np.sin(t*1.1-.4),vai=KH(t,[(0,0),(.5,0),(1.6,.022)]),mi=(.46*g,.14*g),ham=.0015*np.sin(t*9)*muot(t,2.4,3))
B0=Nguoi(D+'bruno3.png',(450,2775),2700,1.85,lb,tho=(700,1500,.0085,1.9),dau=dict(tam=(440,650),hop=(200,-60,620,600),mep=80),mat=[(285,342,30,20,(112,148,205)),(405,341,33,20,(112,148,205))],ham=(350,540,110,60),bong=(.42,.085),de=[(225,2735,170),(680,2795,90)])
import sys; sys.path.append('/mnt/project-files/mu-sunderland/sau-tran/lam-lai/bong'); from bong import bong as ve_bong
class Roefs(Nguoi):                                                         # than + bóng lăn + tay trên vỗ bóng
    def __init__(s,*a,**k): super().__init__(*a,**k); s.tay=s.pre(cv2.imread(D+'r_tay.png',-1)); s.than=s.pre(cv2.imread(D+'r_than.png',-1)); s.mb=cv2.imread(D+'r_mb.png',0).astype(np.float32)[...,None]/255
    def pre(s,a): a=a.astype(np.float32); return np.dstack([a[...,:3]*a[...,3:]/255,a[...,3:]])
    def ve_mat(s,mi):
        t=s.t; r=188; x0,y0=479,492; a=s.than.copy(); q=1.0*np.sin(t*4.6)
        b=ve_bong(2*r,(.55+.10*q,.5+.22*q,.15),vien=.036).astype(np.float32)[...,[2,1,0,3]]; m=s.mb[y0:y0+2*r,x0:x0+2*r]*b[...,3:]/255; p=a[y0:y0+2*r,x0:x0+2*r]; p[:]=p*(1-m)+np.dstack([b[...,:3],np.full(b.shape[:2],255,np.float32)])*m
        g=cv2.warpAffine(s.tay,cv2.getRotationMatrix2D((900,735),-22*vo(t),1),(s.w,s.h),flags=cv2.INTER_LINEAR); return a*(1-g[...,3:]/255)+g
def vo(t):                                                                  # nhấc tay rồi vỗ xuống
    v=0
    for l in (.55,.87,1.95,2.27,2.59,3.45): d=t-l; v=max(v,float(muot(d,0,.15)*(1-muot(d,.17,.25))))
    return v
def lr(t): R.t=t; return dict(dua=3.6*np.sin(t*2.3+.3),dau=4.2*np.sin(t*4.6),mi=(0,0))
R=Roefs(D+'roefs3.png',(640,1660),1569,1.,lr,dua=(260,1450,820,1430),dau=dict(tam=(400,560),hop=(260,-60,720,560),mep=70),bong=(.5,.1),de=[(270,1500,230),(860,1805,190),(1220,1705,190)])
