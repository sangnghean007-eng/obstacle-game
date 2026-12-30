# tam san goc cao dung hinh hoc may quay tran that; toan canh 3413x1920 (= 960x540 x3.5556)
import cv2,numpy as np
from may3d import chieu
q=np.load('/tmp/v8/may3d.npy'); S=4.7; X0,Y0=15.,92.; WW,HH=3760,1920
def p(X): return (chieu(q,X)-[X0,Y0])*S
def dagiac(o,X,mau,a=1.):
    m=np.zeros(o.shape[:2],np.float32); cv2.fillPoly(m,[np.int32(p(X)*16)],1.,cv2.LINE_AA,4); m=m[...,None]*a; o[:]=o*(1-m)+np.float32(mau)*m
def vach(o,a,b,r=.12,mau=(238,242,240),cong=None):
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]])*r/2; t=np.linspace(0,1,30)[:,None]; L=a+(b-a)*t; X=np.r_[L+n,(L-n)[::-1]]; dagiac(o,np.c_[X,np.zeros(len(X))],mau,.93)
def nen(kd=None):
    o=np.zeros((HH,WW,3),np.float32); o[:]=(30,24,22)
    # co: soc song song vach goi, rong 5.5 m
    ref=cv2.imread('/tmp/v8/goc/K6-2.png')[1500:1900]; 
    dagiac(o,[(-75,-6,0),(60,-6,0),(60,60,0),(-75,60,0)],(50,104,82))
    for i in range(0,10,2): dagiac(o,[(-75,i*5.5,0),(60,i*5.5,0),(60,(i+1)*5.5,0),(-75,(i+1)*5.5,0)],(60,122,98))
    dagiac(o,[(-75,-6,0),(60,-6,0),(60,0,0),(-75,0,0)],(47,97,78))
    r=np.random.default_rng(2); n=cv2.resize(r.normal(0,1,(HH//10,WW//22)).astype(np.float32),(WW,HH),interpolation=2)+.6*cv2.resize(r.normal(0,1,(HH//4,WW//9)).astype(np.float32),(WW,HH),interpolation=2)
    o+=n[...,None]*np.float32([2.2,4,3])
    # vet co ve but
    for _ in range(0):
        X=(r.uniform(-34,45),r.uniform(-4,45),0); x,y=p([X])[0]
        if 0<x<WW and 0<y<HH:
            s=r.uniform(4,9)
            for j in range(3): cv2.line(o,(int((x+j*4)*8),int(y*8)),(int((x+j*4+r.uniform(-3,3))*8),int((y-s)*8)),(34,92,58),1,cv2.LINE_AA,3)
    # vach
    vach(o,(-34,0),(34,0)); vach(o,(-34,0),(-34,45)); vach(o,(34,0),(34,45)) 
    for x,y in ((20.16,16.5),(9.16,5.5)):
        vach(o,(-x,0),(-x,y)); vach(o,(x,0),(x,y)); vach(o,(-x,y),(x,y))
    t=np.linspace(np.arcsin(5.5/9.15),np.pi-np.arcsin(5.5/9.15),40); c=np.c_[9.15*np.cos(t),11+9.15*np.sin(t)]
    for a,b in zip(c,c[1:]): vach(o,a,b)
    dagiac(o,[(.15*np.cos(a),11+.15*np.sin(a),0) for a in np.linspace(0,6.3,12)],(238,242,240))
    # bang quang cao sau vach goi: y=-4.5, cao 1.1; dan chu Mojaz
    n_=48; ds=np.linspace(-76,52,n_+1); chu=chubang()
    for a,b in zip(ds,ds[1:]):
        s0=np.float32([(0,0),(chu.shape[1],0),(chu.shape[1],chu.shape[0]),(0,chu.shape[0])]); d0=p([(a,-4.5,1.15),(b,-4.5,1.15),(b,-4.5,0),(a,-4.5,0)]).astype(np.float32); M=cv2.getPerspectiveTransform(s0,d0); w=cv2.warpPerspective(chu,M,(WW,HH),flags=cv2.INTER_AREA); m=cv2.warpPerspective(np.ones(chu.shape[:2],np.float32),M,(WW,HH))[...,None]; o=o*(1-m)+w*m
    L=p([(x,-4.5,z) for z in (1.15,0) for x in (-90,60)]); 
    for a,b in ((0,1),(2,3)): cv2.line(o,tuple(np.int32(L[a])),tuple(np.int32(L[b])),(24,22,22),5,cv2.LINE_AA)
    # khan dai: phia tren mep bang
    Y,X=np.mgrid[0:HH,0:WW]; a,b=L[0],L[1]; ye=a[1]+(X-a[0])*(b[1]-a[1])/(b[0]-a[0]); m=np.clip(ye-Y-3,0,1)[...,None]
    if kd is not None: o=o*(1-m)+kd*m
    for z0,z1,c,d in ((0,1.5,(60,214,240),6),): A,B=p([(-34,0,z0),(-34,0,z1)]); cv2.line(o,tuple(np.int32(A)),tuple(np.int32(B)),(20,20,20),d+4,cv2.LINE_AA); cv2.line(o,tuple(np.int32(A)),tuple(np.int32(B)),c,d,cv2.LINE_AA); cv2.fillPoly(o,[np.int32(p([(-34,0,1.5),(-33.5,0,1.35),(-34,0,1.15)]))],c,cv2.LINE_AA)
    return khung_thanh(o)
def khung_thanh(o):
    """cot 12 cm, luoi hop sau 2 m"""
    g=[(-3.66,0,0),(-3.66,0,2.44),(3.66,0,2.44),(3.66,0,0)]; m=np.zeros(o.shape[:2],np.float32)
    def day(a,b,d,al):
        A,B=p([a,b]); d=2; cv2.line(m,tuple(np.int32(A*16)),tuple(np.int32(B*16)),al,d,cv2.LINE_AA,4)
    # luoi luc giac nhu cac goc da khoa: canh 13 cm
    z=2.; e=.15; r3=3**.5
    def mat(U,V,f,al):
        for i in range(int(U/(1.5*e))+2):
            for j in range(int(V/(r3*e))+2):
                cx=i*1.5*e; cy=(j+.5*(i%2))*r3*e; P=[(cx+e*np.cos(t),cy+e*np.sin(t)) for t in np.arange(0,4)*np.pi/3]
                for a,b in zip(P,P[1:]):
                    if all(-.02<=u<=U+.02 and -.02<=v<=V+.02 for u,v in (a,b)): day(f(*a),f(*b),1,al)
    mat(7.32,2.0,lambda u,v:(-3.66+u,-z,v),.6)
    for sx in (-3.66,3.66): mat(z,2.44,lambda u,v:(sx,-u,min(v,2.44-.22*u)),.6)
    day((-3.66,-z,2.),(3.66,-z,2.),1,.9); day((-3.66,-z,0),(3.66,-z,0),1,.7)
    for sx in (-3.66,3.66): day((sx,0,2.44),(sx,-z,2.),1,.9); day((sx,-z,2.),(sx,-z,0),1,.8); day((sx,0,0),(sx,-z,0),1,.7)
    for x in np.linspace(-3.66,3.66,12): day((x,0,2.44),(x,-z,2.0),1,.45)
    o=o*(1-m[...,None])+np.float32([226,232,234])*m[...,None]
    for d,mau in ((19,(20,18,18)),(13,(244,246,246))):
        for a,b in zip(g,g[1:]): A,B=p([a,b]); cv2.line(o,tuple(np.int32(A*16)),tuple(np.int32(B*16)),mau,d,cv2.LINE_AA,4)
    return o
def chubang():
    from PIL import Image,ImageDraw,ImageFont
    i=Image.new('RGB',(720,215),(238,236,236)); f=ImageFont.truetype(FA,150); ImageDraw.Draw(i).text((360,92),'موجز',font=f,fill=(196,44,96),anchor='mm'); return np.array(i)[...,::-1].astype(np.float32)
import subprocess; FA=subprocess.run("fc-list :lang=ar file | head -1",shell=True,capture_output=True,text=True).stdout.split(':')[0].strip()
if __name__=='__main__':
    print(FA); o=nen(); cv2.imwrite('/tmp/v8/sancao.png',o.clip(0,255).astype(np.uint8)); cv2.imwrite('/tmp/v8/z.jpg',cv2.resize(o.clip(0,255).astype(np.uint8),None,fx=.6,fy=.6,interpolation=3))
