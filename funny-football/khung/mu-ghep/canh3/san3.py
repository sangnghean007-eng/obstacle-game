"""Sân bóng dựng theo góc máy thật, nét phẳng Ep78. Mét. x: ngang sân (0 = giữa khung thành), y: từ vạch khung thành ra giữa sân, z: cao.
from san import San;  s=San(cam=(x,y,z), nhin=(x,y,z), goc=độ_dọc);  nen=s.ve();  s.diem((x,y,z)) -> điểm ảnh;  s.cao((x,y),1.85) -> người cao mấy px"""
import cv2,numpy as np,os
T=None
def tex():
    global T
    if T is None: T=cv2.imread(os.environ.get('KHAN','/tmp/san/khan.png'))[...,::-1].copy(); b=int(float(os.environ.get('BIEN','0'))*131); T[2996:3144]=np.roll(T[2996:3144],b,1)     # BIEN: dời chữ trên biển, mét
    return T
rng=np.random.default_rng(5); NZ=[cv2.GaussianBlur(np.pad(rng.normal(size=(1024,1024)).astype('f4'),64,'wrap'),(0,0),s)[64:-64,64:-64] for s in(.8,3,14)]; NZ=[n/n.std() for n in NZ]
def nz(k,u,v): return cv2.remap(NZ[k],(u%1023).astype('f4'),(v%1023).astype('f4'),cv2.INTER_LINEAR)
class San:
    def __init__(s,cam,nhin,goc=40,W=1080,H=1920,ss=2):
        s.c=np.array(cam,float); f=np.array(nhin,float)-s.c; s.f=f/np.linalg.norm(f); r=np.cross(s.f,[0,0,1.]); s.r=r/np.linalg.norm(r); s.u=np.cross(s.r,s.f); s.W,s.H,s.ss=W,H,ss; s.k=H/2/np.tan(np.radians(goc/2))
    def diem(s,p):
        d=np.asarray(p,float)-s.c; z=d@s.f; return np.array([s.W/2+s.k*(d@s.r)/z,s.H/2-s.k*(d@s.u)/z,z])
    def cao(s,p,h=1.85): return s.diem((p[0],p[1],0))[1]-s.diem((p[0],p[1],h))[1]
    def ve(s,khung=True,luoi=True,sang=1.):
        S=s.ss; W,H=s.W*S,s.H*S; X,Y=np.meshgrid((np.arange(W)+.5)/S-s.W/2,s.H/2-(np.arange(H)+.5)/S); D=[s.f[i]*s.k+s.r[i]*X+s.u[i]*Y for i in range(3)]; im=np.zeros((H,W,3),'f4'); im[:]=(9,13,27); best=np.full((H,W),1e9)
        t0=tex(); th,tw=t0.shape[:2]; m=24./th        # khán đài: 24 m cao; bốn mặt quanh sân
        for ax,v in((1,-7.),(1,112.),(0,-41.),(0,41.)):
            t=(v-s.c[ax])/np.where(abs(D[ax])<1e-9,1e-9,D[ax]); a=s.c[1-ax]+t*D[1-ax]; z=s.c[2]+t*D[2]; lo,hi=((-41,41) if ax==1 else(-7,112)); ok=(t>0)&(z>=0)&(z<24)&(a>=lo)&(a<=hi)&(t<best)
            # soi gương mỗi khổ cho liền mép, chữ trên biển không bị ngược
            L=tw*m; q=(a+L*.5+200*L); 
            if (ax==1 and v<50) or (ax==0 and v>0): q=-a+L*.5+200*L
            u=(q%L)/m; w=(24-z)/m; px=s.k*S/np.maximum(t,1e-6)/s.k   # điểm ảnh mỗi mét
            lv=max(0,int(np.log2(max(1,1/m/np.median(px[ok])))) ) if ok.any() else 0; tt=t0
            for _ in range(lv): tt=cv2.pyrDown(tt)
            c=cv2.remap(tt,(u/2**lv).astype('f4'),(w/2**lv).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); im[ok]=c[ok]; best[ok]=t[ok]
        t=-s.c[2]/np.where(D[2]>-1e-6,-1e-6,D[2]); g=(D[2]<0)&(t<best); x=s.c[0]+t*D[0]; y=s.c[1]+t*D[1]; g&=(abs(x)<41)&(y>-7)&(y<112)
        mx=t/S; st=(np.floor((y+200)/5.5)%2); fade=np.clip(.35/np.maximum(mx,1e-3)/40,0,1)
        n=nz(0,x*160,y*160)*np.clip(.012/mx,0,1)*3+nz(1,x*40,y*40)*np.clip(.03/mx,0,1)*2.5+nz(2,x*14,y*14)*2.5
        A,B=np.array([154,185,86.]),np.array([133,167,74.]); C=np.where(st[...,None]>0,A,B)+n[...,None]*np.array([.9,1.,.6])
        # ngọn cỏ đứng: hạt dọc theo màn hình, càng gần càng to
        pm=1/np.maximum(mx,1e-4)/S; q=np.random.default_rng(8)
        for sx,sy,lo,am in((1.5,3.2,70,1.1),(3,7,240,1.2)):
            b=cv2.GaussianBlur(q.normal(size=(H//2,W//2)).astype('f4'),(0,0),sigmaX=sx*S/2,sigmaY=sy*S/2); b=cv2.resize(b/b.std(),(W,H)); C+=(b*np.clip((pm-lo)/lo,0,1)*am)[...,None]*np.array([.8,1.,.55])
        gan=np.clip((t*s.k)/9,0,1)[...,None]; C=C*(.86+.14*gan)
        # vạch vôi 12 cm, mép hơi răng cưa như cỏ
        j=nz(0,x*90,y*90)*.0016; w=.065+np.maximum(0,mx*.45-.02); 
        seg=lambda d,a,lo,hi:(abs(d+j)<w)&(a>=lo-.06)&(a<=hi+.06)
        V=seg(y,x,-34,34)|seg(y-105,x,-34,34)|seg(y-52.5,x,-34,34)|seg(abs(x)-34,y,0,105)
        for f in(y,105-y): V|=seg(f-16.5,x,-20.16,20.16)|seg(abs(x)-20.16,f,0,16.5)|seg(f-5.5,x,-9.16,9.16)|seg(abs(x)-9.16,f,0,5.5)|(np.hypot(x,f-11)<.16)|((abs(np.hypot(x,f-11)-9.15+j)<w)&(f>16.5))
        V|=(abs(np.hypot(x,y-52.5)-9.15+j)<w); nd=(np.floor(y/.35)%2>0); nx=(np.floor(x/.35)%2>0); V|=((abs(x-36+j)<w)&(y>44)&(y<59)&nd)|(((abs(y-44)<w)|(abs(y-59)<w))&(x>36)&(x<41)&nx)     # khu huấn luyện, nét đứt
        C[V]=(238,243,232); im[g]=C[g]
        im=im.clip(0,255).astype('u1').copy(); q=np.random.default_rng(3)     # chùm cỏ có nét
        for _ in range(2600):
            a,b=q.uniform(-34,34),q.uniform(.4,60); p=s.diem((a,b,0))
            if p[2]<.4 or not(0<p[0]<s.W and 0<p[1]<s.H): continue
            e=s.k/p[2]
            if e<45 or e>420 or q.random()>min(1,.10+e/2600): continue
            for j in range(int(q.integers(3,7))):
                x0=p[0]+q.normal()*.05*e; h=q.uniform(.018,.04)*e; d=q.normal()*.012*e
                w=np.linspace(0,1,7); d+=(j-2)*.006*e; pts=np.c_[x0+d*w**2,p[1]-h*w]*S; cv2.polylines(im,[(pts*8).astype('i4')],False,(58,104,34) if q.random()<.7 else (150,196,84),max(1,int(e*.0035*S)),cv2.LINE_AA,3)
        im=im.astype('f4')
        im=cv2.resize((im*sang).clip(0,255).astype('u1'),(s.W,s.H),interpolation=cv2.INTER_AREA)
        return s.gon(im,luoi) if khung else im
    def day(s,im,a,b,r,mau,vien=0):
        A=np.array(a,float);B=np.array(b,float); za=(A-s.c)@s.f;zb=(B-s.c)@s.f; e=.25
        if za<e and zb<e: return
        if za<e: A=A+(B-A)*(e-za)/(zb-za)
        if zb<e: B=B+(A-B)*(e-zb)/(za-zb)
        p,q=s.diem(A),s.diem(B)
        if max(abs(p[:2]).max(),abs(q[:2]).max())>30000: return
        wd=2*r*s.k/((p[2]+q[2])/2)
        P=[tuple(int(round(v*16)) for v in w[:2]) for w in(p,q)]
        if vien: vien=max(1.2,min(vien,wd*.11)); cv2.line(im,P[0],P[1],(26,24,30),max(1,int(round(wd+vien*2))),cv2.LINE_AA,4)
        cv2.line(im,P[0],P[1],mau,max(1,int(round(wd))),cv2.LINE_AA,4)
    def luoi(s,im,y0=0,phinh=None,o=.16,dam=.62):
        """phinh(x,z)->mét: lưới sau bị đẩy ra. Lưới vẽ lên lớp riêng rồi hòa."""
        h=1 if y0==0 else -1; X,Z=3.66,2.44; P=phinh or(lambda x,z:0)
        try:                      # trong khung thành hơi tối, chân lưới có bóng: có chiều sâu
            L=lambda pts:np.int32([s.diem(p)[:2]*8 for p in pts]); b=np.zeros(im.shape[:2],'u1'); cv2.fillPoly(b,[L([(-X,y0,0),(-X,y0,Z),(X,y0,Z),(X,y0,0),(X,y0-h*2,0),(-X,y0-h*2,0)])],70,cv2.LINE_AA,3); cv2.fillPoly(b,[L([(-X,y0-h*1.75,0),(X,y0-h*1.75,0),(X,y0-h*2.1,0),(-X,y0-h*2.1,0)])],150,cv2.LINE_AA,3)
            k=cv2.GaussianBlur(b,(0,0),2).astype('f4')[...,None]/255; im=(im*(1-k*.75)).astype('u1')
        except Exception: pass
        a=im.copy()
        d=lambda z:-(1.0+(1-z/Z)*1.0)      # đáy sâu 2 m, trên sâu 1 m
        for x in np.arange(-X,X+.01,o):
            zz=np.arange(0,Z+.01,.24 if phinh else Z); L=[(x,y0+h*(d(z)-P(x,z)),z) for z in zz]
            for p,q in zip(L,L[1:]): s.day(a,p,q,.006,(236,238,240))
            s.day(a,(x,y0,Z),(x,y0+h*(d(Z)-P(x,Z)),Z),.006,(236,238,240))
        for z in np.arange(0,Z+.01,o):
            xx=np.arange(-X,X+.01,.3 if phinh else 2*X); L=[(x,y0+h*(d(z)-P(x,z)),z) for x in xx]
            for p,q in zip(L,L[1:]): s.day(a,p,q,.006,(236,238,240))
            for sx in(-X,X): s.day(a,(sx,y0,z),(sx,y0+h*d(z),z),.006,(236,238,240))
        for e in np.arange(o,1,o): s.day(a,(-X,y0-h*e,Z),(X,y0-h*e,Z),.006,(236,238,240))
        for sx in(-X,X):
            for e in np.arange(o,2,o): s.day(a,(sx,y0-h*e,0),(sx,y0-h*e,min(Z,(2-e)*Z)),.006,(236,238,240))
        return cv2.addWeighted(a,dam,im,1-dam,0)
    def cot(s,im,y0=0):
        X,Z=3.72,2.5; h=1 if y0==0 else -1; v=max(1.5,s.k/max(1.6,min(q for q in [abs((np.array([x,y0,1])-s.c)@s.f) for x in(-X,0,X)] if q>.5))*.012)
        for sx in(-X,X): s.day(im,(sx,y0-h*1.,Z),(sx,y0-h*2.,0),.025,(200,204,210),v*.6); s.day(im,(sx,y0,Z),(sx,y0-h*1.,Z),.025,(200,204,210),v*.6)
        for a,b in(((-X,y0,0),(-X,y0,Z)),((X,y0,0),(X,y0,Z)),((-X,y0,Z),(X,y0,Z))): s.day(im,a,b,.06,(26,24,30),v)
        for a,b in(((-X,y0,0),(-X,y0,Z)),((X,y0,0),(X,y0,Z)),((-X,y0,Z),(X,y0,Z))): s.day(im,a,b,.06,(246,247,250))
        return im
    def gon(s,im,luoi=True):
        for y0 in(105,0):
            if max((np.array([x,y0,1])-s.c)@s.f for x in(-3.7,0,3.7))>.5: im=s.luoi(im,y0) if luoi else im; im=s.cot(im,y0)
        return im
CANH={ # cảnh trong bảng: camera, nhìn vào, góc, khán giả, dời chữ biển (mét)
 '1a':((.3,2.2,.9),(-.2,12,1.2),31,'lo',0),'1a2':((1.6,20,2.2),(-.3,0,1.2),36,'lo',0),'1b':((1.2,9.5,1.35),(0,13,1.7),36,'lo',0),'1c':((1.6,12.8,1.75),(-.6,0,1.25),21,'lo',0),'1d':((.35,12.8,.28),(0,0,1.),38,'lo',0),
 '2a':((34,30,17),(2,11,0),40,'lo',0),'2b':((1.2,15.5,1.1),(-.6,0,1.5),44,'lo',0),'2c':((-21,9,.9),(-31,1,1.9),38,'vui',0),'2d':((1.9,-3.1,1.0),(-.8,5,1.4),46,'vui',0),
 '3a':((10,6,1.3),(-9,6.6,1.3),30,'lo',0),'3b':((0,9,.25),(3,2,.45),40,'lo',0),'3c':((5,13,.8),(-2,4,1.7),42,'vui',0),
 '4a':((-1,8,2.),(1,14,1.5),42,'lo',0),'4b':((-2.6,6.5,.7),(.3,0,1.45),44,'lo',0),'4c':((4.8,11.4,.3),(-5,11,.6),26,'lo',0),'4d':((1.5,-6,5.2),(-.3,9,0),58,'lo',0),'4e':((3.4,17.2,1.3),(1.55,0,.55),25,'hut',1.13),
 '4h':((27,50,1.4),(41,53,1.6),32,'hut',0),'5a':((10,40,1.4),(-34,45,1.7),24,'hut',0),'5b':((0,40,1.6),(6,105,13),40,'hut',0),'5c':((28,56,1.2),(41,51,1.8),36,'lo',0),
 '6a':((-5.8,-1.3,.5),(.4,3.2,1.55),56,'hut',0),'6b':((3,31,7),(0,3,.6),34,'lo',0),'6c':((.2,-2.6,1.4),(-.3,6,1.5),56,'hut',0),'6d':((-.2,-2.4,1.4),(3.3,.75,1.3),42,'hut',0),
 '7a':((-36,50,18),(-6,40,0),42,'lo',0),'7b':((1.5,13,1.2),(-1,24,1.4),36,'lo',0),'7c':((-2,9,.55),(.5,14,1.2),38,'lo',0),'7d':((-1.5,-3.8,.6),(.6,4,1.45),52,'vui',0),'7e':((3.6,6.8,.5),(-.8,0,1.),38,'vui',0),
 '8a':((18,2.2,.8),(4,2.2,1.4),46,'vui',0),'8c':((22,9,1.5),(31,0,1.7),34,'vui',0),'9a':((2,44,1.),(-2,105,10),42,'vui',0),'9b':((29,47,1.),(41,52,1.8),34,'vui',0),'9c':((3,15.5,1.4),(-1,3,1.45),34,'vui',0)}
if __name__=='__main__':   # python3 san.py thư_mục [mã cảnh...]   ; GAP=2 để vẽ gấp đôi cỡ
    import sys,time; O=sys.argv[1]; os.makedirs(O,exist_ok=True); G=int(os.environ.get('GAP','1'))
    for n,(c,l,g,kh,b) in CANH.items():
        if len(sys.argv)>2 and n not in sys.argv[2:]: continue
        T=None; os.environ['KHAN']=f'/tmp/san/khan-{kh}.png'; os.environ['BIEN']=str(b)
        cv2.imwrite(f'{O}/{n}.png',San(c,l,g,1080*G,1920*G,2 if G==1 else 1).ve(luoi=n!='6d')[...,::-1]); print(n,flush=True)
