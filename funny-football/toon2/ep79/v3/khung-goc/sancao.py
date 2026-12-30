# tam san goc cao dung hinh hoc may quay tran that; toan canh 3413x1920 (= 960x540 x3.5556)
import cv2,numpy as np
from may3d import chieu
q=np.load('/tmp/v8/may3d.npy'); S=4.7; X0,Y0=215.,92.; WW,HH=2820,1920
def p(X): return (chieu(q,X)-[X0,Y0])*S
def dagiac(o,X,mau,a=1.):
    m=np.zeros(o.shape[:2],np.float32); cv2.fillPoly(m,[np.int32(p(X)*16)],1.,cv2.LINE_AA,4); m=m[...,None]*a; o[:]=o*(1-m)+np.float32(mau)*m
def vach(o,a,b,r=.12,mau=(238,242,240),cong=None):
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]])*r/2; t=np.linspace(0,1,30)[:,None]; L=a+(b-a)*t; X=np.r_[L+n,(L-n)[::-1]]; dagiac(o,np.c_[X,np.zeros(len(X))],mau,.93)
def nen(kd=None):
    o=np.zeros((HH,WW,3),np.float32); o[:]=(30,24,22)
    # co: soc song song vach goi, rong 5.5 m
    ref=cv2.imread('/tmp/v8/goc/K6-2.png')[1500:1900]; 
    dagiac(o,[(-45,-6,0),(60,-6,0),(60,60,0),(-45,60,0)],(52,128,84))
    for i in range(0,10,2): dagiac(o,[(-45,i*5.5,0),(60,i*5.5,0),(60,(i+1)*5.5,0),(-45,(i+1)*5.5,0)],(62,146,98))
    dagiac(o,[(-45,-6,0),(60,-6,0),(60,0,0),(-45,0,0)],(50,120,82))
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
    n_=36; ds=np.linspace(-44,52,n_+1); chu=chubang()
    for a,b in zip(ds,ds[1:]):
        s0=np.float32([(0,0),(chu.shape[1],0),(chu.shape[1],chu.shape[0]),(0,chu.shape[0])]); d0=p([(a,-4.5,1.15),(b,-4.5,1.15),(b,-4.5,0),(a,-4.5,0)]).astype(np.float32); M=cv2.getPerspectiveTransform(s0,d0); w=cv2.warpPerspective(chu,M,(WW,HH),flags=cv2.INTER_AREA); m=cv2.warpPerspective(np.ones(chu.shape[:2],np.float32),M,(WW,HH))[...,None]; o=o*(1-m)+w*m
    L=p([(x,-4.5,z) for z in (1.15,0) for x in (-60,60)]); 
    for a,b in ((0,1),(2,3)): cv2.line(o,tuple(np.int32(L[a])),tuple(np.int32(L[b])),(24,22,22),5,cv2.LINE_AA)
    # khan dai: phia tren mep bang
    Y,X=np.mgrid[0:HH,0:WW]; a,b=L[0],L[1]; ye=a[1]+(X-a[0])*(b[1]-a[1])/(b[0]-a[0]); m=np.clip(ye-Y-3,0,1)[...,None]
    if kd is not None: o=o*(1-m)+kd*m
    return khung_thanh(o)
def khung_thanh(o):
    """cot 12 cm, luoi hop sau 2 m"""
    g=[(-3.66,0,0),(-3.66,0,2.44),(3.66,0,2.44),(3.66,0,0)]; m=np.zeros(o.shape[:2],np.float32)
    def day(a,b,d,al):
        A,B=p([a,b]); d=2; cv2.line(m,tuple(np.int32(A*16)),tuple(np.int32(B*16)),al,d,cv2.LINE_AA,4)
    z=2.; n=22
    for i in range(n+1):
        x=-3.66+7.32*i/n; day((x,-z,0),(x,-z,2.0),1,.6); day((x,0,2.44),(x,-z,2.0),1,.6) if i%4==0 else 0
    for j in range(9): h=2.0*j/8; day((-3.66,-z,h),(3.66,-z,h),1,.6)
    for j in (3,): t=j/6; day((-3.66,-z*t,2.44-.44*t),(3.66,-z*t,2.44-.44*t),1,.6)
    for sx in (-3.66,3.66):
        for j in range(7): t=j/6; day((sx,-z*t,0),(sx,-z*t,2.44-.44*t),1,.6)
        for j in range(8): h=j/8; day((sx,0,2.44*h),(sx,-z,2.0*h),1,.6)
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
