"""bo khop chung cho moi to nhan vat da tach bang tach.py.
MAU[...] = danh sach bo phan ve tu SAU ra TRUOC: ten:(manh, cha, goc xoay tren to, dau kia tren to, cho gan tren manh cha)  toa do theo to rong 1344 (xem <ten>_xem.jpg)
Goc TUYET DOI, do: 0 = buong thang xuong, + = ngon chi quay sang PHAI man hinh, 90 = ngang phai, 180 = len troi. Than va dau: 0 = nhu tranh ve.
  N=Nguoi('T52','truoc'); N(F,x,y,z,{'than':4,'dau':..,'canhL':-60,'cangL':-150,...})   x,y = goc cua than (hong) tren man hinh, z = ti le (0.30: than cao khoang 700 px)
  python3 khop.py T52 truoc  -> t.jpg 5 dang thu"""
import cv2,numpy as np,sys,os,json
from eng import Sp,draw
D=np.pi/180
MAU=dict(
 truoc=dict(canhL=(0,'than',(222,318),(199,482),(572,322)),cangL=(1,'canhL',(396,482),(390,300),(199,482)),canhR=(3,'than',(923,318),(946,482),(752,318)),cangR=(4,'canhR',(1134,482),(1138,300),(946,482)),than=(2,None,(668,600),(668,250),None)),
 sau=dict(canhL=(4,'than',(705,257),(724,378),(268,256)),cangL=(5,'canhL',(810,376),(820,560),(724,378)),dauiL=(6,'than',(931,272),(928,440),(314,512)),cangcL=(8,'dauiL',(1180,416),(1174,600),(928,440)),dauiR=(6,'than',(931,272),(928,440),(384,512)),cangcR=(7,'dauiR',(1051,416),(1043,600),(928,440)),than=(1,None,(348,512),(348,190),None),dau=(0,'than',(138,216),(150,120),(352,190)),canhR=(2,'than',(540,262),(526,488),(430,260)),cangR=(3,'canhR',(615,380),(646,560),(526,488))))
def dien(K,t):
    """K=[(giay,{goc})]: noi muot cac tu the (khong vot qua, khong giat); goc thieu o mot moc thi noi qua moc do"""
    from anim import mchip
    R={}
    for k in {k for _,a in K for k in a}:
        T,V=zip(*[(u,a[k]) for u,a in K if k in a]); R[k]=V[0] if len(T)==1 else mchip(np.array(T,float),np.array(V,float),t) if len(T)>2 else V[0]+(V[1]-V[0])*float((lambda u:u*u*(3-2*u))(np.clip((t-T[0])/(T[1]-T[0]),0,1)))
    return R
class Nguoi:
    def __init__(s,ten,mau,d='cut'):
        s.B=MAU[mau] if isinstance(mau,str) else mau; s.S={}; s.m={}; s.vai={}
        for k,(i,cha,p,q,g) in s.B.items():
            a=cv2.imread(f'{d}/{ten}_{i}.png',-1)[...,[2,1,0,3]]; o=np.load(f'{d}/{ten}_{i}.npy').astype(float); pv=4*np.array(p,float)-o; s.S[k]=Sp(a,-pv); v=np.array(q,float)-p; s.vai[k]=np.arctan2(v[0],v[1])/D if cha and k!='dau' else 0.
            if k.startswith('cang'):                                     # mau ngay o khop: phu kin duong vien khuyu, goi (tay dai thi ra mau ao)
                x,y=np.clip(pv.astype(int),30,None); w=a[y-24:y+24,x-24:x+24]; w=w[w[...,3]>250][:,:3]; s.m[k]=tuple(int(c) for c in np.median(w,0))
    def khop(s,x,y,z,A):
        """vi tri man hinh va goc cua tung bo phan"""
        R={}
        for k in sorted(s.B,key=lambda k:s._sau(k)):
            i,cha,p,q,g=s.B[k]; goc=A.get(k,s.vai[k]) if cha else A.get(k,0.)
            r=-(goc-s.vai[k])*D
            if cha is None: P=np.array([x,y],float)
            else:
                P0,r0=R[cha]; v=4*z*(np.array(g,float)-s.B[cha][2]); c,n=np.cos(r0),np.sin(r0); P=P0+[c*v[0]-n*v[1],n*v[0]+c*v[1]]
            R[k]=(P,r)
        return R
    def _sau(s,k): return 0 if s.B[k][1] is None else 1+s._sau(s.B[k][1])
    def __call__(s,F,x,y,z,A,pose={},sau=(),truoc=(),dark={}):
        """sau, truoc: bo phan ep ve sau cung / truoc cung; pose[k]=ham bien dang cua eng.draw"""
        R=s.khop(x,y,z,A); L=[k for k in s.B if k in sau]+[k for k in s.B if k not in sau and k not in truoc]+[k for k in s.B if k in truoc]
        for k in L:
            P,r=R[k]; draw(F,s.S[k],z,P[0],P[1],rot=r,pose=pose.get(k),dark=dark.get(k,1.))
            con=next((c for c in s.B if s.B[c][1]==k and c in s.m),None)
            if con and con.startswith('cang') and L.index(con)<L.index(k): s._phu(F,R,k,con,z)
            if k in s.m and L.index(s.B[k][1])<L.index(k): s._phu(F,R,s.B[k][1],k,z)
        return R
    def _phu(s,F,R,canh,cang,z):
        """xoa duong vien bo tron o khop bang net mau da (hoac mau ao) doc theo hai xuong"""
        P,r=R[cang]; w=s.vai[cang]; e=lambda k,sg:(lambda i,c,p,q,g:(np.array(q,float)-p)*sg)(*s.B[k]); 
        def huong(k,sg): v=e(k,sg); v=v/np.hypot(*v); c,n=np.cos(R[k][1]),np.sin(R[k][1]); return np.array([c*v[0]-n*v[1],n*v[0]+c*v[1]])
        b=s.beo(cang); a,f=huong(canh,-1),huong(cang,1); Q=[tuple(int(t) for t in np.rint(u)) for u in (P+a*z*4*b*.55,P,P+f*z*4*b*.75)]
        for u,v in zip(Q[:2],Q[1:]): cv2.line(F,u,v,s.m[cang],max(1,int(z*4*b*1.52)),cv2.LINE_AA)
    def beo(s,k):
        """nua be ngang cua chi tai khop (px tren to), do tren manh"""
        if not hasattr(s,'_b'): s._b={}
        if k not in s._b: sp=s.S[k]; a=sp.m[0][...,3]; y=int(np.clip(-sp.o[1],0,a.shape[0]-1)); s._b[k]=(a[y]>128).sum()/8
        return s._b[k]
if __name__=='__main__':
    ten,mau=sys.argv[1:3]; N=Nguoi(ten,mau); T=[]
    G=[{},dict(canhL=-50,cangL=-120,canhR=50,cangR=120),dict(canhL=-90,cangL=-90,canhR=90,cangR=90,than=4),dict(canhL=-140,cangL=-165,canhR=140,cangR=165,than=-5),dict(canhL=-100,cangL=120,canhR=100,cangR=-120)] if mau=='truoc' else [{},dict(than=6,dauiR=40,cangcR=0,dauiL=-30,cangcL=-60,canhR=-40,cangR=20,canhL=40,cangL=100),dict(than=-6,dauiR=-45,cangcR=-110,dauiL=12,cangcL=4,canhR=60,cangR=90,canhL=-50,cangL=-20),dict(than=-10,dauiR=75,cangcR=70,dauiL=-8,cangcL=-14,canhR=-50,cangR=-10,canhL=70,cangL=80),dict(than=0,canhR=130,cangR=160,canhL=-130,cangL=-160)]
    if mau=='truoc': G[0]=dict(canhL=-8,cangL=-4,canhR=8,cangR=4)
    for A in G: F=np.full((1920,1080,3),(120,180,110),'u1'); N(F,540,1500 if mau=='truoc' else 1050,.36 if mau=='truoc' else .42,A); T.append(cv2.resize(F,(432,768),interpolation=3))
    cv2.imwrite('t.jpg',np.hstack(T)[...,::-1])
