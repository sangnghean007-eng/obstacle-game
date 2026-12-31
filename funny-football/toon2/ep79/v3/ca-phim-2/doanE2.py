import cv2,numpy as np,c3
from ghep5 import may,net,em
import doanE as E0
W,H=1080,1920; k=1.875
N=cv2.imread('/tmp/v8/goc/nen7.png').astype(np.float32); _b=cv2.imread('/tmp/v8/goc/bn8.png',-1).astype(np.float32); BN,BM=_b[...,:3],_b[...,3]/255
R=np.load('/tmp/v8/ron7b.npz'); RF,RM=R['f'],R['m']; P=np.load('/tmp/v8/phu7.npz'); Q=np.load('/tmp/v8/mane7.npz')
cot=np.zeros((H,W),np.float32); cv2.fillPoly(cot,[np.array([(int(x*k),int(y*k)) for x,y in [(443,86),(483,86),(483,911),(443,911)]],np.int32)],1.); cot=cv2.GaussianBlur(cot,(0,0),1)
NM=N.copy(); a_,b_=int(441*k),int(486*k)                       # nen khong cot
for x in range(a_,b_): NM[int(98*k):int(915*k),x]=N[int(98*k):int(915*k),2*a_-x-1 if x<int(464*k) else min(W-1,2*b_-x+1)]
def lop(o,img,m,s,dx,dy,mo=0):
    M=np.float32([[s,0,dx],[0,s,dy]]); q=cv2.warpAffine(cv2.GaussianBlur(img,(0,0),.38/s),M,(W,H)).astype(np.float32); a=cv2.warpAffine(cv2.GaussianBlur(m,(0,0),.38/s),M,(W,H)).astype(np.float32)/255
    a=np.clip((a-.5)/.42,0,1)[...,None]; 
    if mo: q=cv2.GaussianBlur(q,(0,0),mo); a=cv2.GaussianBlur(a,(0,0),mo)[...,None]
    return o*(1-a)+q*a
def bong_do(o,cx,cy,rx,ry,d=.45):
    a=np.zeros((H,W),np.float32); cv2.ellipse(a,(int(cx),int(cy)),(int(rx),int(ry)),0,0,360,d,-1); return o*(1-cv2.GaussianBlur(a,(0,0),6)[...,None]*np.array([.9,.75,.9]))
SR,XR,YR=.60,132.,330.
def san(i):
    """i khung: nguoi that dang roi"""
    f=i; o=NM.copy(); t=i/30
    o=bong_do(o,250,1212,62,10); o=lop(o,P['a'],P['am'],.42,118+26*t,1212-1185*.42)
    o=bong_do(o,778,1186,66,8,.4); o=lop(o,Q['b'],Q['bm'],.385,772-888*.385,1186-880*.385)
    o=bong_do(o,470,1392,300,17,.5); o=lop(o,RF[f],RM[f],SR,XR-120*SR,YR); return o
def cotlen(o,dx):
    Y=np.arange(H)[:,None]; a=np.sin(np.clip((Y/k-90)/(905-90),0,1)*np.pi); X_=np.repeat(np.arange(W)[None].astype(np.float32),H,0)-(a*dx).astype(np.float32); Yy=np.repeat(Y.astype(np.float32),W,1)
    c=cv2.remap(N*cot[...,None],X_,Yy,cv2.INTER_LINEAR); m=cv2.remap(cot,X_,Yy,cv2.INTER_LINEAR)[...,None]; return o*(1-m)+c
A=(455.,490.,46.); C=(441*k-72,905.,78.); Z=(250.,1240.,132.)
def vitri(t):
    if t<0: u=np.clip(1+t/.15,0,1); g=u**1.35; return A[0]+(C[0]-A[0])*g,A[1]+(C[1]-A[1])*g-60*np.sin(np.pi*u),A[2]+(C[2]-A[2])*g
    if t<.045: return C
    u=(t-.045)/.24; g=u**1.05; return C[0]+(Z[0]-C[0])*g,C[1]+(Z[1]-C[1])*g+70*np.sin(np.pi*min(1,u)),C[2]+(Z[2]-C[2])*g
def bn(o,a):
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); cao=np.clip((1640-Y)/560,0,1)**1.3; d=(X-26*a*cao).astype(np.float32); e=(Y+5*a*cao).astype(np.float32); q=cv2.remap(BN*BM[...,None],d,e,1); m=cv2.remap(BM,d,e,1)[...,None]; o=bong_do(o,268,1652,235,13,.55); return o*(1-m)+q
def khung(i,cham=4,n=10):
    t=(i-cham)/30; dx=13*np.exp(-max(0,t)*11)*np.cos(max(0,t)*95) if t>=0 else 0; nen=cotlen(san(i),dx); a=em(np.clip((i+1)/9,0,1)); s=0; M=1 if 0<=t<.045 else 24
    if t<0.045: nen=bn(nen,a)
    for j in range(M):
        x,y,r=vitri(t+(.5/30)*(j/max(1,M-1)))
        if M==1:
            mm=np.float32([[.88,0,(x+r+4)*(1-.88)],[0,1.06,y*(1-1.06)]]); c=np.zeros((H,W),np.float32); cv2.circle(c,(int(x+14),int(y)),int(r),1.,-1,cv2.LINE_AA); q=c3.bong(nen,(x+14,y),r,40); s=nen*(1-cv2.warpAffine(c,mm,(W,H))[...,None])+cv2.warpAffine(q*c[...,None],mm,(W,H))
        else: s=s+c3.bong(nen,(x,y),r,(40-600*t if t<0 else 40+900*t))
    o=s/M
    if t>=.045: o=bn(o,a)
    o=E0.luoi(o,i/30,22*np.exp(-max(0,t)*7) if t>=0 else 0); g=np.exp(-max(0,t)*15) if t>=0 else 0; u=i/(n-1)
    return net(may(o,1.14+.09*em(u),545+15*em(min(1,i/cham)),950,14*g*np.cos(t*120),10*g*np.sin(t*105)),.25)
if __name__=='__main__':
    import sys
    if len(sys.argv)>1: cv2.imwrite('/tmp/v8/z.jpg',cv2.resize(np.hstack([san(4)*(1-BM[...,None])+BN*BM[...,None],khung(4)]).clip(0,255).astype(np.uint8),None,fx=.72,fy=.72,interpolation=3))
    else:
        F=np.array([khung(i) for i in range(10)]).clip(0,255).astype(np.uint8); np.save('/tmp/v8/segE.npy',F); r=[cv2.resize(f,(324,576),interpolation=3) for f in F]; cv2.imwrite('/tmp/v8/z.jpg',np.vstack([np.hstack(r[:5]),np.hstack(r[5:])]))
