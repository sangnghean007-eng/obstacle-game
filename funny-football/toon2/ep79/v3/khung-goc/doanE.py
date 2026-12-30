import cv2,numpy as np,c3
from ghep5 import may,net,co,em
W,H=1080,1920; N=cv2.imread('/tmp/v8/goc/K6-7.png').astype(np.float32); k=1.875
cot=np.zeros((H,W),np.float32); cv2.fillPoly(cot,[np.array([(int(x*k),int(y*k)) for x,y in [(443,86),(483,86),(483,911),(443,911)]],np.int32)],1.); cot=cv2.GaussianBlur(cot,(0,0),1)
r_=np.arange(W); trai=N.copy(); 
for x in range(int(441*k),int(486*k)): trai[:,x]=N[:,x-int(48*k)] if x<int(464*k) else N[:,min(W-1,x+int(46*k))]
trai[:int(150*k),:]=N[:int(150*k),:]
def cotrung(o,dx):
    if abs(dx)<.3: return o
    Y=np.arange(H)[:,None]; a=np.sin(np.clip((Y/k-90)/(905-90),0,1)*np.pi)            # cot cong giua, hai dau giu
    o2=o*(1-cot[...,None])+trai*cot[...,None]; X_=np.repeat(np.arange(W)[None].astype(np.float32),H,0)-(a*dx).astype(np.float32); Yy=np.repeat(Y.astype(np.float32),W,1)
    c=cv2.remap(o*cot[...,None],X_,Yy,cv2.INTER_LINEAR); m=cv2.remap(cot,X_,Yy,cv2.INTER_LINEAR)[...,None]; return o2*(1-m)+c
def luoi(o,t,gio=0):
    """luoi luc giac ngay truoc ong kinh, mo nhe, rung khi cot bi trung"""
    s=88; L=[]; S=1; m=np.zeros((H,W),np.float32); e=m.copy(); h=s*np.sqrt(3)
    def w(p): x,y=p; g=gio*np.exp(-np.hypot(x-880,y-900)/900); return (int((x+3*np.sin(y/190+t*2)+g*np.sin(y/90-t*50))*16),int((y+2*np.sin(x/170+t*1.7)+g*.7*np.sin(x/80-t*46))*16))
    for i in range(-2,int(W/h)+2):
        for j in range(-1,int(H/(1.5*s))+2):
            cx=i*h+(j%2)*h/2+62; cy=j*1.5*s-10; v=[(cx,cy-s),(cx+h/2,cy-s/2),(cx+h/2,cy+s/2),(cx,cy+s)]
            for a,b in zip(v,v[1:]):
                n=4; q=np.array([w((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)) for u in np.linspace(0,1,n)],np.int32); cv2.polylines(e,[q],False,1.,10,cv2.LINE_AA,4); cv2.polylines(m,[q],False,1.,6,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(m,(0,0),1.8)[...,None]*.62; e=cv2.GaussianBlur(e,(0,0),2.2)[...,None]*.28; o=o*(1-e)+30*e; return o*(1-m)+np.array([238,240,242])*m
A=(330.,1010.,24.); C=(441*k-66,930.,72.); R=(120.,1250.,128.)       # bong: chan Ronaldo, mep trong cot, bat ra ve phia may
def vitri(t):
    """t giay; trung cot luc 0"""
    if t<0:  u=np.clip(1+t/.15,0,1); g=u**1.7; return A[0]+(C[0]-A[0])*g,A[1]+(C[1]-A[1])*g-90*np.sin(np.pi*u)*(1-u*.4),A[2]+(C[2]-A[2])*g
    if t<.045: return C
    u=(t-.045)/.24; g=u**1.1; return C[0]+(R[0]-C[0])*g,C[1]+(R[1]-C[1])*g-40*np.sin(np.pi*min(1,u)),C[2]+(R[2]-C[2])*g
TM=(150*k,740*k)
def thumon(o,a):
    """Bounou nhin theo bong: than nhich sang phai, dau nghieng, chan dung yen"""
    if a<=0: return o
    x0,x1,y0,y1=0,int(290*k),int(560*k),int(915*k); Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); cao=np.clip((890*k-Y)/(300*k),0,1)**1.3; rong=np.clip((285*k-X)/(60*k),0,1); q=cv2.remap(o,(X-26*a*cao*rong).astype(np.float32),(Y+7*a*cao*rong).astype(np.float32),cv2.INTER_LINEAR); o=o.copy(); o[y0:y1,x0:x1]=q; return o
def doanE(n=10,cham=4):
    out=[]
    for i in range(n):
        t=(i-cham)/30; o=N.copy(); dx=13*np.exp(-max(0,t)*11)*np.cos(max(0,t)*95) if t>=0 else 0
        o=cotrung(thumon(o,em(np.clip((i+1)/9,0,1))),dx); s=0; M=1 if 0<=t<.045 else 24
        for j in range(M):
            x,y,r=vitri(t+(.5/30)*(j/max(1,M-1))); 
            if 0<=t<.045: # bep ngang vao cot
                q=c3.bong(o*0+o,(x+14,y),r,40); mm=cv2.getRotationMatrix2D((x+r,y),0,1); mm=np.float32([[.88,0,(x+r+4)*(1-.88)],[0,1.06,y*(1-1.06)]]); a=np.zeros((H,W),np.float32); cv2.circle(a,(int(x+14),int(y)),int(r),1.,-1,cv2.LINE_AA); s=s+o*(1-cv2.warpAffine(a,mm,(W,H))[...,None])+cv2.warpAffine(q*a[...,None],mm,(W,H))
            else: s=s+c3.bong(o,(x,y),r,(40-600*t if t<0 else 40+900*t))
        o=s/M; o=luoi(o,i/30,22*np.exp(-max(0,t)*7) if t>=0 else 0); g=np.exp(-max(0,t)*15) if t>=0 else 0; u=i/(n-1)
        z=1.33+.10*em(u); out.append(net(may(o,z,545+25*em(min(1,i/cham)),985,14*g*np.cos(t*120),10*g*np.sin(t*105)),.3))
    return out
if __name__=='__main__':
    F=np.array(doanE()).clip(0,255).astype(np.uint8); np.save('/tmp/v8/segE.npy',F); r=[cv2.resize(f,(240,427),interpolation=cv2.INTER_AREA) for f in F]+[np.zeros((427,240,3),np.uint8)]*6
    cv2.imwrite('/tmp/v8/z.jpg',np.vstack([np.hstack(r[:8]),np.hstack(r[8:])]))
