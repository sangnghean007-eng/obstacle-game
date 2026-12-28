"""Front figures from Gemini's loose pieces: trunk, two upper arms with their sleeve, two forearms. Angles in degrees: 0 hangs, 90 straight out, 180 up (both sides mirrored)."""
import cv2,numpy as np
from eng import Sp,draw
D=np.pi/180
def ld(n): return cv2.imread(f'cut/{n}.png',-1)[...,[2,1,0,3]].copy()
O=[(100,200),(310,200),(520,30),(860,200),(1050,200)]                    # corner of each piece on the sheet
S=dict(L=(570,322),R=(750,318)); AS=dict(L=(222,320),R=(923,320)); AE=dict(L=(199,478),R=(946,478)); FE=dict(L=(396,480),R=(1134,480)); FH=dict(L=(390,290),R=(1138,290))
W0=-6
q=lambda p,i:(4*(np.array(p,float)-O[i]))
class Loose:
    def __init__(s,k,skin,bodies=None):
        b=ld(k+'_2'); s.skin=tuple(int(v) for v in np.median(ld(k+'_1')[1000:1100,330:400,:3].reshape(-1,3),0)); s.B=[Sp(x,(0,0)) for x in ([b]+(bodies(b) if bodies else []))]
        s.U={n:Sp(ld(f'{k}_{i}'),-q(AS[n],i)) for n,i in (('L',0),('R',3))}; s.F={n:Sp(ld(f'{k}_{i}'),-q(FE[n],i)) for n,i in (('L',1),('R',4))}
    def __call__(s,F,z,x,y,ang,rot=0,b=0,pose=None,bot=(660,560),back=('L','R'),dark=1.):
        """trunk point bot (sheet) on the screen at x,y; ang {arm:(upper,fore)} absolute"""
        c,g=np.cos(rot),np.sin(rot); P0=q(bot,2); at=lambda p:np.array([x,y])+z*np.array([c*(p[0]-P0[0])-g*(p[1]-P0[1]),g*(p[0]-P0[0])+c*(p[1]-P0[1])])
        if pose is not None and hasattr(pose,'sh'): pass
        def arm(n):
            sg=1 if n=='L' else -1; u,f=[a*D for a in ang[n]]; o=at(q(S[n],2)); d0=np.array(AE[n],float)-AS[n]; L=4*np.hypot(*d0); a0=np.arctan2(d0[1],d0[0]); a1=np.pi/2+sg*u+rot; e=o+z*L*np.array([np.cos(a1),np.sin(a1)])
            h0=np.array(FH[n],float)-FE[n]; b0=np.arctan2(h0[1],h0[0]); b1=np.pi/2+sg*f+rot
            draw(F,s.F[n],z,e[0],e[1],rot=b1-b0,dark=dark); draw(F,s.U[n],z,o[0],o[1],rot=a1-a0,dark=dark)
            v=np.array([np.cos(b1),np.sin(b1)]); w=np.array([np.cos(a1),np.sin(a1)]); P=[tuple(int(i) for i in np.rint(p)) for p in (e-w*z*4*(26+W0),e+w*z*4*2,e+v*z*4*(34+W0))]
            for p,k in zip(P[:2],P[1:]): cv2.line(F,p,k,s.skin,int(z*4*46),cv2.LINE_AA)
        for n in back: arm(n)
        o=at((0,0)); draw(F,s.B[b],z,o[0],o[1],rot=rot,pose=pose,dark=dark)
        for n in 'LR':
            if n not in back: arm(n)
if __name__=='__main__':
    A=Loose('S52',(233,165,118)); B=Loose('S53',(243,190,170)); L=[]
    for M in (A,B):
        for g in (dict(L=(8,12),R=(8,12)),dict(L=(45,120),R=(45,120)),dict(L=(90,100),R=(90,100)),dict(L=(135,150),R=(135,150)),dict(L=(165,172),R=(30,100))):
            F=np.full((1920,1080,3),(120,180,110),'u1'); M(F,.40,540,1500,g); L.append(cv2.resize(F[400:1700],(400,481),interpolation=3))
    cv2.imwrite('t.jpg',np.vstack([np.hstack(L[:5]),np.hstack(L[5:])])[...,::-1])
