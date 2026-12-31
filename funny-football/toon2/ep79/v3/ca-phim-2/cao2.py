# goc cao ban 2 (57 khung): nguoi ve thang vao khung hinh o do net cao; may lia nhanh roi day sat Ronaldo
import cv2,numpy as np,sys,os,pickle
from cao import khoa
import cao
from cao import lay,chuoi,vebong,WW,HH,lon
from canhcao import px,CHO
from scipy.interpolate import PchipInterpolator as P
N=57; JC=11; R=2
A={c[0]:c for c in CHO}; S=lambda k:A[k][3]*4.7; P0=lambda k:px(*A[k][1:3])
Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
G=lambda n:cv2.imread(f'h13/{Rn(int(n))+1:03d}.png').astype(np.float32)
def may(j):
    K=[0,8,18,26,33,42,56]; return [float(P(K,v)(j)) for v in ([3140,3130,2900,2330,1800,1530,1452],[1010,1005,950,880,830,800,800],[1.20,1.21,1.22,1.24,1.36,1.75,2.30])]
def maybong(j,J):
    x,y,z=may(j)
    if j<=JC: return x,y,z
    b=lambda k:bongbay(k,J)[0]; f=lambda k:.5+(b(k)-may(k)[0])*may(k)[2]/1080; m=J.get('dan',.84); g=float(P([JC,17,23,40,N-1],[f(JC),.80,m,m-.04,f(N-1)])(j)); return b(j)-(g-.5)*1080/z,y,z
def lay13(n,box):
    x0,y0,x1,y1=box; c=khoa(G(n))[y0:y1,x0:x1]; c[...,3]*=lon(c[...,3],1); ys,xs=np.where(c[...,3]>120); return c,(xs.min(),ys.min(),xs.max(),ys.max())
def day(ns,box,cao_,ham=None,giua=True):
    """nhu chuoi nhung tu clip moi; cao gap doi"""
    C=[lay13(n,box) for n in ns]; H=np.median([b[3]-b[1] for _,b in C]); s=cao_*R/H
    cx=np.array([(c[...,3].sum(0)*np.arange(c.shape[1])).sum()/c[...,3].sum() for c,_ in C]); cx=np.convolve(np.pad(cx,6,'edge'),np.ones(13)/13,'valid') if giua else np.full(len(C),cx.mean())
    d=np.array([b[3] for _,b in C],float); K=len(d); da=np.array([d[max(0,i-7):i+8].max() for i in range(K)]); da=np.convolve(np.pad(da,4,'edge'),np.ones(9)/9,'valid'); O=[]
    for i,(c,b) in enumerate(C):
        if ham: c=ham(c,i)
        p=c.copy(); p[...,:3]*=p[...,3:]/255; p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); O.append((p.astype(np.float32),cx[i]*s,da[i]*s,(b[3]-b[1])*s/R))
    return O
def giaytoi(c,i):
    # giay nguoi toc xoan: mau toi co dinh
    v=c[...,:3]; h=cv2.cvtColor(v.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); ys=np.where((c[...,3]>120).any(1))[0]; m=((h[...,0]>19)&(h[...,0]<95)&(h[...,1]>45)&(c[...,3]>60)).astype(np.uint8); m[:int(ys.min()+.72*(ys.max()-ys.min()))]=0
    m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))).astype(np.float32),(0,0),.8)[...,None]; g=v.max(2,keepdims=True); c[...,:3]=v*(1-m)+np.float32([52,46,44])*(g/170).clip(.25,1.3)*m; return c
def bong(o,cx,cy,w):
    p=int(w*1.3)+24; x0,y0=max(0,int(cx)-p),max(0,int(cy)-90); x1,y1=min(1080,int(cx)+p),min(1920,int(cy)+90)
    if x1-x0<4 or y1-y0<4: return
    z=o[y0:y1,x0:x1]; m=np.zeros(z.shape[:2],np.float32)
    for dx,dy,a in ((-.42,.02,.30),(.42,-.03,.30),(0,0,.35)):
        t=np.zeros(z.shape[:2],np.float32); cv2.ellipse(t,(int((cx+dx*w-x0)*8),int((cy+dy*w-y0)*8)),(int(w*.62*8),int(w*.12*8)),0,0,360,1.,-1,cv2.LINE_AA,3); m=1-(1-m)*(1-a*cv2.GaussianBlur(t,(0,0),7))
    z*=1-m[...,None]*np.float32([.55,.62,.6])
def dan(o,t,X,Y,z):
    p,x,y,h=t; k=z/R; w_,h_=p.shape[1]*k,p.shape[0]*k; x0,y0=X-x*k,Y-y*k; a,b=int(np.floor(x0)),int(np.floor(y0)); W,H=int(w_)+3,int(h_)+3
    c0,c1,r0,r1=max(0,a),min(1080,a+W),max(0,b),min(1920,b+H)
    if c1<=c0 or r1<=r0: return
    q=cv2.warpAffine(p,np.float32([[k,0,x0-c0],[0,k,y0-r0]]),(c1-c0,r1-r0),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR); o[r0:r1,c0:c1]=o[r0:r1,c0:c1]*(1-q[...,3:]/255)+q[...,:3]
CF=dict(ota=0,mane=72,hai=144,kou=216)     # khung dau moi canh trong clip moi
def nguoi():
    from tach96 import tach
    f=range(N); g=lambda L:[(p.astype(np.float32),x,y,h/R) for p,x,y,h in L]; J=__import__('json').load(open('cao2.json'))
    D={}; full=(0,0,1080,1920)
    D['ota']=day([int(round(np.interp(j,[0,JC,N-1],[J['ota0'],J['otac'],70]))) for j in f],full,S('ota'),giua=False)
    D['mane']=day([J['mane0']+(j*5//4)%66 for j in f],full,60*4.7)
    D['s96']=day([J['hai0']+(j*5//4)%60 for j in f],(560,0,1080,1920),60*4.7); D['rau']=day([J['hai0']+j for j in f],(0,0,556,1920),56*4.7)
    D['kou']=day([J['kou0']+max(0,j-12) for j in f],full,S('kou'))
    D['chan']=g(chuoi([73+j for j in f],(0,300,540,930),S('chan')*R)); D['xoa']=g(chuoi([73+j for j in f],(540,200,1080,948),S('xoa')*R,ham=giaytoi))
    D['ron']=g(chuoi([218+max(0,j-28) for j in f],(0,0,540,960),S('ron')*R)); D['tam']=g(chuoi([218+max(0,j-24)*2 for j in f],(0,960,540,1920),S('tam')*R)); D['bou']=g(chuoi([218+max(0,j-14) for j in f],(540,960,1080,1920),S('bou')*R))
    pickle.dump(D,open('nguoi2.pkl','wb'))
def vitri(j):
    """[(ten,x,y)] tren san"""
    v=np.clip((j-22)/34,0,1); e=1-(1-v)**1.6
    return [('bou',P0('bou')[0]-j*1.6,P0('bou')[1]),('kou',P0('kou')[0]+60+40*e,P0('kou')[1]-4-6*e),('ron',P0('ron')[0]-150+148*e,P0('ron')[1]),('tam',P0('tam')[0]-70-60*e,P0('tam')[1]),
        ('chan',P0('chan')[0]-105+j*5.5,P0('chan')[1]+j*.8),('xoa',P0('xoa')[0]-95+j*2.2,P0('xoa')[1]+60+j*1.2),('rau',P0('rau')[0]-150+j*3,P0('rau')[1]+30+j*.3),
        ('ota',*P0('ota')),('mane',1235-(56-j)*19,1185-(56-j)*1.2),('s96',1285-(56-j)*17,985-(56-j)*.8)]
def bongbay(j,J):
    """(x,y tren man san, y bong do)"""
    ox,oy=P0('ota'); x0,y0=ox+J['bdx'],oy+J['bdy']
    if j<=JC: return x0+(JC-j)*1.2,y0,oy+J['bdy']+10
    u=1-(1-(j-JC)/(N-1-JC))**J.get('ham',1.35); rx,ry=[(x,y) for k,x,y in vitri(N-1) if k=='ron'][0]; x1,y1=rx+44,ry-A['ron'][3]*4.7-74
    return x0+(x1-x0)*u, y0+(y1-y0)*u-4*J.get('vong',430)*u*(1-u), y0+10+(ry+6-y0-10)*u
if __name__=='__main__':
    J=__import__('json').load(open('cao2.json'))
    if '-n' in sys.argv or not os.path.exists('nguoi2.pkl'): nguoi()
    D=pickle.load(open('nguoi2.pkl','rb')); q_=np.load('nen_cao.npz'); T=q_['T'].astype(np.float32); T0=q_['T0'].astype(np.float32)
    crowd=(np.abs(T-T0).max(2)>6).astype(np.uint8); crowd=cv2.erode(crowd,np.ones((9,9))); crowd[900:]=0; cw=cv2.GaussianBlur(crowd.astype(np.float32),(0,0),6); r=np.random.default_rng(1); chop=[(int(r.integers(2,56)),r.uniform(1000,3700),r.uniform(0,300)) for _ in range(26)]
    pha=cv2.resize(r.uniform(0,6.28,(HH//40,WW//34)).astype(np.float32),(WW,HH),interpolation=cv2.INTER_NEAREST); pha=cv2.GaussianBlur(pha,(0,0),5); XX,YY=np.meshgrid(np.arange(WW,dtype=np.float32),np.arange(HH,dtype=np.float32))
    ra=np.lib.format.open_memmap('nH2.npy',mode='r+' if os.path.exists('nH2.npy') else 'w+',dtype=np.uint8,shape=(N,1920,1080,3))
    def ve1(j):
        cx,cy,z=maybong(j,J); w,h=1080/z,1920/z; x0=np.clip(cx-w/2,0,WW-w); y0=np.clip(cy-h/2,0,HH-h); C=lambda x,y:((x-x0)*z,(y-y0)*z)
        # nen: bien dang khan dai roi cat theo may trong mot lan
        u,v=np.meshgrid((np.arange(1080,dtype=np.float32))/z+x0,(np.arange(1920,dtype=np.float32))/z+y0); u=u.astype(np.float32); v=v.astype(np.float32); c=cv2.remap(cw,u,v,cv2.INTER_LINEAR); f=cv2.remap(pha,u,v,cv2.INTER_LINEAR)
        o=cv2.remap(T,u+c*1.2*np.sin(j*.35+f*2),v+c*3.2*np.sin(j*.55+f*3),cv2.INTER_CUBIC)
        for t,x,y in chop:
            d=j-t
            if 0<=d<3 and crowd[int(y),int(x)]: a,b=C(x,y); cv2.circle(o,(int(a),int(b)),(11,6,4)[d],(255,255,255),-1,cv2.LINE_AA)
        V=[(k,*C(x,y)) for k,x,y in vitri(j)]
        for k,x,y in V: bong(o,x,y,D[k][j][3]*.40*z)
        bx,by,gy=bongbay(j,J); a,b=C(bx,gy); bong(o,a,b,24*z); a,b=C(bx,by); rb=(27-6*np.clip((j-JC)/15,0,1))*z*.62
        ve=False
        for k,x,y in sorted(V,key=lambda d:d[2]):
            dan(o,D[k][j],x,y,z)
            if k=='ota' and j<=JC: vebong(o,a,b,rb,-j*14); ve=True
        if not ve: vebong(o,a,b,rb,-j*31)
        ra[j]=o.clip(0,255).astype(np.uint8)
    cv2.setNumThreads(1); L=[int(v) for v in sys.argv[-1].split(',')] if sys.argv[-1][0].isdigit() else range(N); pid=[]
    for w_ in range(4):
        p_=os.fork()
        if p_==0:
            for j in list(L)[w_::4]: ve1(j)
            ra.flush(); os._exit(0)
        pid.append(p_)
    for p_ in pid: os.waitpid(p_,0)
