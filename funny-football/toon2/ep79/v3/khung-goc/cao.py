# canh cao: tach nguoi khoi phong hong cua Canva, dat len san, may lia theo bong; ra nH.npy 72 khung
import cv2,numpy as np
from canhcao import px,bong
from quay import vebong
from sancao import WW,HH
Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
F=lambda n:cv2.imread(f'h9/{Rn(int(n))+1:03d}.png').astype(np.float32)
def khoa(a):
    m=np.minimum(a[...,0],a[...,2])-a[...,1]; al=1-np.clip((m-42)/80,0,1); al=np.clip((al-.36)/.6,0,1)
    d=np.clip(m-14,0,None)*(a[...,2]>70); b=a.copy(); b[...,0]-=d; b[...,2]-=d*.9; return np.dstack([b.clip(0,255),al*255])
def lon(al,k=1):
    o_=cv2.morphologyEx((al>90).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); n,l,s,_=cv2.connectedComponentsWithStats(o_); i=1+np.argsort(-s[1:,4])[:k]; return cv2.dilate(np.isin(l,i).astype(np.uint8),np.ones((5,5)))
def lay(n,box,k=1):
    x0,y0,x1,y1=box; c=khoa(F(n))[y0:y1,x0:x1]; c[...,3]*=lon(c[...,3],k); ys,xs=np.where(c[...,3]>120); return c,(xs.min(),ys.min(),xs.max(),ys.max())
_c96={}
def lay96(n):
    if n not in _c96:
        import tach96; c=tach96.tach(n); ys,xs=np.where(c[...,3]>120); _c96[n]=(c,(xs.min(),ys.min(),xs.max(),ys.max()))
    return _c96[n]
def chuoi(ns,box,cao,k=1,lat=False,ham=None,tay=False):
    """tra ve danh sach (anh da co, moc x tam, moc y chan)"""
    C=[lay96(n) if tay else lay(n,box,k) for n in ns]; H=np.median([b[3]-b[1] for _,b in C]); s=cao/H
    cx=np.array([(c[...,3].sum(0)*np.arange(c.shape[1])).sum()/c[...,3].sum() for c,_ in C]); cx=np.convolve(np.pad(cx,6,'edge'),np.ones(13)/13,'valid'); d=np.array([b[3] for _,b in C],float); N=len(d); day=np.array([d[max(0,i-7):i+8].max() for i in range(N)]); day=np.convolve(np.pad(day,4,'edge'),np.ones(9)/9,'valid')
    R=[]
    for i,(c,b) in enumerate(C):
        if ham: c=ham(c,i)
        x,y=cx[i]*s,day[i]*s; p=c.copy(); p[...,:3]*=p[...,3:]/255; p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        if lat: p=p[:,::-1]; x=p.shape[1]-x
        R.append((p,x,y,(b[3]-b[1])*s))
    return R
def catgiay(c,i):
    # giay cua nguoi chay phia tren cham vao toc: cat ngay tren dinh toc
    h=cv2.cvtColor(c[...,:3].clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); da=(h[...,0]<18)&(h[...,1]>70)&(h[...,2]>150)&(c[...,3]>200); da[:25]=0; da[:,:380]=0
    r=np.where(cv2.morphologyEx(da.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)))[:260].sum(1)>42)[0]
    if len(r): c[:max(0,r[0]-35),:,3]=0
    c[...,3]*=lon(c[...,3],2); return c
def dan(o,t,X,Y):
    p,x,y,h=t; M=np.float32([[1,0,X-x],[0,1,Y-y]]); x0,y0=int(np.floor(X-x)),int(np.floor(Y-y)); fx,fy=X-x-x0,Y-y-y0; hh,ww=p.shape[:2]; p=cv2.warpAffine(p,np.float32([[1,0,fx],[0,1,fy]]),(ww+1,hh+1)); a,b=max(0,x0),max(0,y0); c,d=min(WW,x0+ww+1),min(HH,y0+hh+1)
    if c<=a or d<=b: return
    q=p[b-y0:d-y0,a-x0:c-x0]; o[b:d,a:c]=o[b:d,a:c]*(1-q[...,3:]/255)+q[...,:3]

QB=cv2.imread('/tmp/v8/bong_sach.png',-1).astype(np.float32)
VB={0:(989,1350),1:(971,1350),2:(950,1350),3:(929,1350),4:(909,1352),5:(887,1354),6:(865,1358),7:(843,1362),8:(823,1366),9:(801,1371),10:(778,1378),11:(755,1385),12:(733,1394),13:(713,1401),14:(686,1412),15:(666,1420),16:(644,1427),17:(781,1341),18:(907,1261)}
def ota_clip(n):
    a=F(n)
    if n in VB:
        x,y=VB[n]; r=107; R_=cv2.getRotationMatrix2D((QB.shape[1]/2,QB.shape[0]/2),n*14,2*r/QB.shape[0]); R_[:,2]+=[x-QB.shape[1]/2,y-QB.shape[0]/2]; q=QB.copy(); q[...,:3]*=q[...,3:]/255; w=cv2.warpAffine(q,R_,(1080,1920),flags=cv2.INTER_AREA)
        h=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2HSV); chan=((h[...,1]>110)&(h[...,2]>70)&(h[...,0]>18)&(h[...,0]<62)).astype(np.uint8); chan=cv2.morphologyEx(chan,cv2.MORPH_OPEN,np.ones((7,7))) if n>=16 else chan*0; chan=cv2.dilate(chan,np.ones((5,5))); al=w[...,3:]/255*(1-cv2.GaussianBlur(chan.astype(np.float32),(0,0),1)[...,None]); a=a*(1-al)+w[...,:3]/np.maximum(w[...,3:]/255,1e-3)*al
    c=khoa(a); c[...,3]*=lon(c[...,3],2 if n<=10 else 1)
    if n>18: 
        pass
    # chu va huy hieu tren nguc: soi guong tai cho de sau khi lat ca nguoi van doc xuoi
    # xoa chu in nguoc cua clip, in lai bang mau in da duyet (toa do trong khung da soi guong)
    from scipy.interpolate import PchipInterpolator as P
    y=c[:, ::-1,:3].copy(); K=[2,6,10,14,17,19,22,25]; n_=min(max(n,2),25)
    v=lambda t:float(P(K,t)(n_)); ox,oy=1080-800,480
    H=(v([120,118,120,126,133,144,158,166]),v([158,173,203,210,213,213,210,190])); N=(v([240,247,262,275,283,295,307,312]),v([178,200,230,233,225,223,212,190])); C=(v([203,198,212,232,252,260,282,292]),v([270,293,325,328,315,313,300,280])); g=v([-7,-7,-8,-10,-13,-14,-17,-20])
    u=y[...,0]-y[...,2]; X=np.zeros(u.shape,np.uint8); t=np.zeros(u.shape,np.uint8)
    cv2.ellipse(X,(int(H[0]+ox),int(H[1]+oy)),(30,48),0,0,360,1,-1)
    cv2.ellipse(t,(int(N[0]+ox),int(N[1]+oy)),(32,22),20,0,360,1,-1); q=cv2.boxPoints(((C[0]+ox,C[1]+oy),(160,54),g)); cv2.fillPoly(t,[q.astype(int)],1)
    X|=cv2.dilate((t>0).astype(np.uint8)*((u>-45)&(y[...,0]>48)).astype(np.uint8),np.ones((5,5)))
    W=(slice(oy+60,oy+440),slice(ox,ox+440)); y[W]=cv2.inpaint(y[W].clip(0,255).astype(np.uint8),X[W],5,cv2.INPAINT_TELEA)
    def dat(ten,cx,cy,w,goc):
        i=cv2.imread(ten,-1).astype(np.float32); i=cv2.resize(i,(int(w),int(w*i.shape[0]/i.shape[1])),interpolation=cv2.INTER_AREA); i[...,:3]*=i[...,3:]/255; M=cv2.getRotationMatrix2D((i.shape[1]/2,i.shape[0]/2),-goc,1); M[:,2]+=[cx+ox-i.shape[1]/2,cy+oy-i.shape[0]/2]; j=cv2.warpAffine(i,M,(1080,1920)); l_=cv2.GaussianBlur(y[...,2],(0,0),5)[...,None]/225; y[:]=y*(1-j[...,3:]/255)+j[...,:3]*np.clip(l_,.6,1.05)
    dat('kafd.png',*C,126,g); dat('huy-hieu.png',N[0]+4,N[1]-2,46,3); dat('nike.png',H[0]+4,H[1]+4,46,-6)
    c[...,:3]=y[:, ::-1]
    return c
def mane(c,i):
    # nguoi chay thu nhat doi ao vang, da sam
    b=c[...,:3].clip(0,255).astype(np.uint8); h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); v=b.astype(np.float32)
    ao=((h[...,0]>98)&(h[...,0]<128)&(h[...,1]>120)&(h[...,2]>40)).astype(np.float32); ao=cv2.GaussianBlur(ao,(0,0),.8)[...,None]; k=np.clip(v[...,0:1]/178.,.25,1.08); v=v*(1-ao)+np.float32([48,196,238])*k*ao
    da=((h[...,0]<22)&(h[...,1]>70)&(h[...,2]>70)).astype(np.float32); da=cv2.GaussianBlur(da,(0,0),.8)[...,None]; v=v*(1-da)+np.float32([44,62,104])*np.clip(v[...,2:3]/205.,.35,1.15)*da
    return np.dstack([v,c[...,3]])
def bong(o,cx,cy,w):
    p=int(w*1.3)+24; x0,y0=max(0,int(cx)-p),max(0,int(cy)-60); x1,y1=min(WW,int(cx)+p),min(HH,int(cy)+60)
    if x1-x0<4 or y1-y0<4: return
    z=o[y0:y1,x0:x1]; m=np.zeros(z.shape[:2],np.float32)
    for dx,dy,a in ((-.42,.02,.30),(.42,-.03,.30),(0,0,.35)):
        t=np.zeros(z.shape[:2],np.float32); cv2.ellipse(t,(int((cx+dx*w-x0)*8),int((cy+dy*w-y0)*8)),(int(w*.62*8),int(w*.12*8)),0,0,360,1.,-1,cv2.LINE_AA,3); m=1-(1-m)*(1-a*cv2.GaussianBlur(t,(0,0),5))
    z*=1-m[...,None]*np.float32([.55,.62,.6])
def may(j):
    from scipy.interpolate import PchipInterpolator as P
    K=[0,14,30,50,66,71]; return [float(P(K,v)(j)) for v in ([3130,3120,2760,1960,1500,1450],[1010,1000,930,860,800,790],[1.20,1.21,1.14,1.12,1.20,1.23])]
N_=72
if __name__=='__main__':
    import sys,os,pickle; from multiprocessing import Pool
    if '-c' in sys.argv or not os.path.exists('nen_cao.npz'):
        from khan import khan; from sancao import nen
        kd=khan(); np.savez('nen_cao.npz',T=nen(kd).clip(0,255).astype(np.uint8),T0=nen(None).clip(0,255).astype(np.uint8))
    q_=np.load('nen_cao.npz'); T=q_['T'].astype(np.float32); T0=q_['T0'].astype(np.float32)
    f=range(N_); A=lambda k:{c[0]:c for c in __import__('canhcao').CHO}[k]; S=lambda k:A(k)[3]*4.7; sc=S('ota')/1175.; ns=[min(2+j,71) for j in f]
    if '-n' in sys.argv or not os.path.exists('nguoi_cao.pkl'):
        # Otavio
        ns=[min(2+j,71) for j in f]; Cs=[ota_clip(n) for n in ns]; H=1175.; sc=S('ota')/H; O=[]
        for c in Cs:
            p=c.copy(); p[...,:3]*=p[...,3:]/255; p=cv2.resize(p,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)[:,::-1]; O.append((p,(1080-545)*sc,1580*sc,300))
        B1=chuoi([73+j for j in range(58)],(0,300,540,930),S('chan'))
        B2=chuoi([73+j for j in range(58)],(540,200,1080,948),S('xoa'))
        B3=chuoi([74+j for j in range(58)],(120,945,1080,1750),S('rau')*1.07,k=2,ham=catgiay)
        Mn=chuoi([72+j for j in f],(0,300,540,930),60*4.7,ham=mane)
        S9=chuoi([min(max(172+j-60,172),183) for j in f],(0,0,1080,1920),60*4.7,tay=True)
        qr=[218+max(0,j-43) for j in f]; qt=[218+max(0,j-43)*2 for j in f]; qb=[218+min(60,max(0,j-22)) for j in f]
        Rk=chuoi(qr,(0,0,540,960),S('ron')); Kk=chuoi(qr,(540,0,1080,960),S('kou')); Tk=chuoi(qt,(0,960,540,1920),S('tam')); Bk=chuoi(qb,(540,960,1080,1920),S('bou'))
        pickle.dump((O,B1,B2,B3,Mn,S9,Rk,Kk,Tk,Bk),open('nguoi_cao.pkl','wb'))
    O,B1,B2,B3,Mn,S9,Rk,Kk,Tk,Bk=pickle.load(open('nguoi_cao.pkl','rb'))
    P0=lambda k:px(*A(k)[1:3])
    ox,oy=P0('ota'); bx,by=VB[18]; b0=np.array([ox+((1080-bx)-(1080-545))*sc,oy+(by-1580)*sc]); g0=np.array([b0[0],oy+4]); gz=np.array([1420.,925.]); bz=np.array([1395.,470.])
    r=np.random.default_rng(1); chop=[(int(r.integers(8,70)),r.uniform(1000,3700),r.uniform(0,300)) for _ in range(26)]
    ra=np.lib.format.open_memmap('nH.npy',mode='r+' if os.path.exists('nH.npy') else 'w+',dtype=np.uint8,shape=(N_,1920,1080,3)); XX,YY=np.meshgrid(np.arange(WW,dtype=np.float32),np.arange(HH,dtype=np.float32))
    crowd=(np.abs(T-T0).max(2)>6).astype(np.uint8); crowd=cv2.erode(crowd,np.ones((9,9))); crowd[900:]=0; cw=cv2.GaussianBlur(crowd.astype(np.float32),(0,0),6)
    pha=cv2.resize(r.uniform(0,6.28,(HH//40,WW//34)).astype(np.float32),(WW,HH),interpolation=cv2.INTER_NEAREST); pha=cv2.GaussianBlur(pha,(0,0),5)
    def ve1(j):
        o=cv2.remap(T,XX+cw*1.2*np.sin(j*.35+pha*2).astype(np.float32),YY+cw*3.2*np.sin(j*.55+pha*3).astype(np.float32),cv2.INTER_LINEAR)
        for t,x,y in chop:
            d=j-t
            if 0<=d<3 and crowd[int(y),int(x)]: cv2.circle(o,(int(x),int(y)),(9,5,3)[d],(255,255,255),-1,cv2.LINE_AA)
        ds=[]
        ds.append((P0('bou')[1],Bk[j],P0('bou')[0]-j*1.6)); v_=np.clip((j-43)/28,0,1); e_=1-(1-v_)**1.6; ds.append((P0('kou')[1]-4,Kk[j],P0('kou')[0]+44-44*e_)); ds.append((P0('ron')[1],Rk[j],P0('ron')[0]-150+86*e_)); ds.append((P0('tam')[1]-4*abs(np.sin(j*.42)),Tk[j],P0('tam')[0]-70-80*e_))
        i=min(j,57); vc=max(0,1-max(0,j-20)/50)
        dx=lambda v:v*(j if j<20 else 20+(j-20)*.9)
        ds+= [(P0('chan')[1]+j*.8,B1[i],P0('chan')[0]-60+dx(5.5)),(P0('xoa')[1]+j*1.2,B2[i],P0('xoa')[0]-30+dx(2.2)),(P0('rau')[1]+30+j*.3,B3[i],P0('rau')[0]-110+dx(5.0))]
        ds.append((oy,O[j],ox)); ds.append((1190-(71-j)*1.2,Mn[j],1130-(71-j)*19)); ds.append((1010-(71-j)*.8,S9[j],1270-(71-j)*19))
        for y,t,x in ds: bong(o,x,y,t[3]*.40) if -100<x<WW+100 else 0
        n=ns[j]
        u=(j-16)/(71-16)
        if u>0:
            u=min(u,1); g=g0+(gz-g0)*u; h0=g0[1]-b0[1]; h1=gz[1]-bz[1]; hg=h0*(1-u)+h1*u+4*560*u*(1-u); bong(o,g[0],g[1],24); bong(o,g[0],g[1],22)
        for y,t,x in sorted(ds,key=lambda d:d[0]): dan(o,t,x,y)
        if u>0:
            xb,yb=g[0]+(bz[0]-gz[0])*u,g[1]-hg; vebong(o,xb,yb,27-6*min(1,u*3),-j*31)
        cx,cy,z=may(j); w,hh=1080/z,1920/z; x0=np.clip(cx-w/2,0,WW-w); y0=np.clip(cy-hh/2,0,HH-hh); ra[j]=cv2.warpAffine(o,np.float32([[z,0,-x0*z],[0,z,-y0*z]]),(1080,1920),flags=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8)
    cv2.setNumThreads(1); ds_=[int(v) for v in sys.argv[-1].split(',')] if sys.argv[-1][0].isdigit() else f
    pid=[]
    for w_ in range(4):
        p_=os.fork()
        if p_==0:
            for j in list(ds_)[w_::4]: ve1(j)
            ra.flush(); os._exit(0)
        pid.append(p_)
    for p_ in pid: os.waitpid(p_,0)
