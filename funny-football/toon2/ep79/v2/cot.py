# bóng dội cột, cận cảnh. TH = lúc chạm
from chung import *
from bong import dat,rot
S=cv2.imread('P2.png'); TH=.30; PX=300; PW=150
def plate():
    c=cv2.resize(S[352:548,380:700],(1200,1500),interpolation=2); B=np.zeros((2000,1200,3),'f4'); B[:]=(46,24,6); B[0:1500]=c*.8; g=cv2.resize(S[1130:1390,300:640],(1200,620),interpolation=2)*1.0; B[1380:]=g; B=cv2.GaussianBlur(B,(0,0),17); 
    return B
PL=plate(); rng=np.random.default_rng(2); DR=[(rng.uniform(-1.25,1.25),rng.uniform(500,1900),rng.uniform(3,8)) for _ in range(46)]
def frame(t,T=1.15):
    d=t-TH; hit=np.exp(-max(d,0)/.16) if d>=0 else 0; vib=hit*9*np.cos(d*52)
    sx,sy=(hit*20*np.sin(d*71),hit*15*np.cos(d*63)); M=np.float32([[1,0,-60+sx*.5+10*t],[0,1,-40+sy*.5]]); F=cv2.warpAffine(PL,M,(W,H),flags=1,borderMode=1)
    # lưới mờ sau cột
    for k in range(-2,16):
        x=k*62-20; cv2.line(F,(int(x+vib*.3),0),(int(x-120+vib*.3),H),(150,140,130),3,16) if x<PX else 0
        y=k*130; cv2.line(F,(0,int(y+20)),(PX,int(y-10)),(150,140,130),3,16)
    # cột: trụ tròn, viền mực, ba mảng sáng
    u=(xx-PX-vib*np.sin(np.pi*np.clip(yy/H*.9+.05,0,1)))/PW; q=np.clip(.5+(1-np.abs(u))*PW,0,1); col=np.where((u>-.55)[...,None],np.array([250,248,246],'f4'),np.array([205,196,186],'f4')); col=np.where((u<-.82)[...,None],np.array([165,152,140],'f4'),col); col=np.where((u>.80)[...,None],np.array([222,214,206],'f4'),col); col=np.where((np.abs(u)>.955)[...,None],np.array([16,12,10],'f4'),col); F=over(F,col,q)
    r=330; Xh=PX+PW+r*.80; Yh=930
    if d<0: X,Y=Xh-5200*d,Yh-900*d*.9; sq=None
    else:
        X=Xh+20+1050*d*(1-.25*d); Y=Yh+150*d+500*d*d; k=1-.24*np.exp(-d/.035)*(1 if d<.12 else 0)+.06*np.exp(-d/.12)*np.sin(d*40); sq=(0,k)
    if d<0:
        for i in range(1,9): z=np.zeros((H,W),'f4'); cv2.circle(z,(int(X+i*62),int(Y-i*10)),int(r*(1-.03*i)),1,-1,16); F=F*(1-.09*z[...,None])+245*.09*z[...,None]
    dat(F,X,Y,r,rot((0,.25,1),(d*13 if d<0 else -d*5.5))@rot((1,2,.3),.5),sq=sq)
    if d>=0:
        cx,cy=PX+PW-6,Yh
        if d<.13:   # sao va đập, nét mực
            k=d/.13; L=F.copy()
            for i in range(17):
                an=2*np.pi*i/17+.13*np.sin(i*7); r0=(120+330*k)*(1+.2*np.sin(i*2.3)); r1=r0+(210*(1-k)+20)*(1+.4*np.sin(i*3.1)); w_=.035*(1-k)+.006; p=lambda rr,aa:(cx+rr*np.cos(aa),cy+rr*np.sin(aa)); cv2.fillPoly(L,[np.int32([p(r0,an-w_),p(r1,an),p(r0,an+w_)])],(255,255,255),16)
            F=L; F=F+(255-F)*(.55*max(0,1-d/.045))
            dat(F,X,Y,r,rot((0,.25,1),(-d*5.5))@rot((1,2,.3),.5),sq=sq)
        for an,v,s in DR:
            z=v*d*(1-.35*d); x,y=cx+z*np.cos(an),cy+z*np.sin(an)+900*d*d; s_=s*(1-ss(.35,.8,d))
            if s_>1: cv2.circle(F,(int(x),int(y)),int(s_),(250,250,250),-1,16); cv2.circle(F,(int(x),int(y)),int(s_),(30,24,20),2,16)
    M=np.float32([[1.05,0,-27+sx],[0,1.05,-48+sy]]); return np.clip(cv2.warpAffine(F,M,(W,H),flags=1,borderMode=1),0,255).astype('u1')

def nho(t):
    """cột đứng một mình, máy đẩy chậm tới, vệt sáng chạy dọc, Bounou mờ phía sau đi ngang"""
    z=1+.10*t; M=np.float32([[z,0,-60-22*t+(1-z)*540],[0,z,-40+(1-z)*960]]); F=cv2.warpAffine(PL,M,(W,H),flags=1,borderMode=1); from san import KI,KA
    s=2.3; bx=790-10*np.sin(t*4); h,w=KA.shape; T=np.float32([[-s,0,bx+w*s/2],[0,s,640+10*np.sin(t*9)]]); b=cv2.GaussianBlur(np.dstack([KI*KA[...,None],KA*255]),(0,0),4.5).astype('f4'); q=cv2.warpAffine(b,T,(W,H),flags=1); F=F*(1-q[...,3:]/255)+q[...,:3]*.92
    P=300+26*t; w_=PW*(1+.16*t); 
    for k in range(-2,8): x=k*70+20*t; cv2.line(F,(int(x),0),(int(x-120),H),(150,140,130),3,16) if x<P-w_+40 else 0
    for k in range(16): cv2.line(F,(0,int(k*130*z)),(int(P),int(k*130*z-26)),(150,140,130),3,16)
    u=(xx-P)/w_; q=np.clip(.5+(1-np.abs(u))*w_,0,1); col=np.where((u>-.55)[...,None],np.array([250,248,246],'f4'),np.array([205,196,186],'f4')); col=np.where((u<-.82)[...,None],np.array([165,152,140],'f4'),col); col=np.where((u>.80)[...,None],np.array([222,214,206],'f4'),col); col=np.where((np.abs(u)>.955)[...,None],np.array([16,12,10],'f4'),col)
    col=col*(.86+.14*np.exp(-((yy-(1900-1500*t)+u*60)/230)**2))[...,None]; return np.clip(over(F,col,q),0,255)
if __name__=='__main__': cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(nho(float(v)),None,fx=.3,fy=.3,interpolation=3) for v in sys.argv[1:]]))
