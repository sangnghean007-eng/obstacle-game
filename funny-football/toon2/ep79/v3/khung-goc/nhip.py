# nhip cham lai (khoang 2,9 s): A 16, K 12, B 10, E 21, D 28. Khong lap khung: moi khung la mot thoi diem rieng
import cv2,numpy as np,sys
import ghep5 as g, c3
W,H=1080,1920
def vA(k): return np.interp(k,[138,160],[302,281]),np.interp(k,[138,160],[246,341])
def sachA(k):
    o=g.sac(k); x,y=vA(k); m=np.zeros((H,W),np.uint8); cv2.circle(m,(int(x),int(y)),96,1,-1); y0,y1,x0,x1=max(0,int(y)-150),int(y)+150,int(x)-190,int(x)+190
    q=o[y0:y1,x0:x1].clip(0,255).astype(np.uint8); mm=m[y0:y1,x0:x1]; p=cv2.inpaint(q,mm,9,cv2.INPAINT_TELEA).astype(np.float32); p=cv2.GaussianBlur(p,(0,0),6)
    v=np.roll(o,-230,1)[y0:y1,x0:x1]; p=p+(v-cv2.GaussianBlur(v,(0,0),6)); f=cv2.GaussianBlur(mm.astype(np.float32),(0,0),2.5)[...,None]; o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-f)+p*f; return o
def roi(u):
    a=np.array([378.,95.,97.]); b=np.array([281.,341.,82.]); w=u**1.12; r=a+(b-a)*w; return r
def A(n=16):
    ks=138+21*np.linspace(0,1,n+1)**1.12; R=[]
    for i in range(n):
        o=sachA(ks[i]); s=0
        for j in range(12): u=(i+.5*j/11)/n; x,y,r=roi(u); s=s+c3.bong(o,(x,y),r,-10-95*u)
        u=i/(n-1); R.append(g.net(g.may(s/12,1.02+.22*u,540+20*u,960-330*u)))
    return R
def K():
    import dongchan as d
    C=d.C; tg=[]; vl=[]
    for k,(g0,g1,b0,b1,l,rg) in enumerate(d.K):
        if b0 is None: b0=b1=(1290+(k-6)*330+0.,420-60*(k-6),1.35,1.05)
        for t,gg,b in ((k,g0,b0),(k+.66,g1,b1)): tg.append(t); vl.append((gg,*b,l,*rg))
    vl=np.array(vl,float); f=lambda t:[float(np.interp(t,tg,vl[:,j])) for j in range(vl.shape[1])]
    ts=[0,.62,1.22,2.0,2.45,2.95,3.45,3.95,4.45,5.0,5.6,6.2,6.8]; R=[]
    for i in range(12):
        a,b=ts[i],ts[i]+(ts[i+1]-ts[i])*.6; cham=a>=1.9 and a<3.5; N=1 if cham else 24; s=0
        z=1.03+.012*a; rx,ry=f(a)[6:8]; n_=cv2.warpAffine(C.n.astype(np.float32),np.float32([[z,0,W/2*(1-z)+rx],[0,z,H/2*(1-z)+ry]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        for j in range(N):
            v=f(a+(b-a)*(j/(N-1) if N>1 else .5)); c_,m=d.chan(v[0],v[5]); m=m[...,None]; o=n_*(1-m)+c_*m; x,y,sz,be=v[1:5]
            if x<1500:
                im,e=C.bong((x,y),be,170 if cham else -28,-20+4*a,sz); sh=np.roll(cv2.GaussianBlur(e[...,0],(0,0),16),(14,-20),(0,1))*(.6 if v[5]>5 else .25); o=o*(1-(sh*m[...,0])[...,None]); o=o*(1-e)+im*e
            s=s+o
        o=s/N; R.append(cv2.warpAffine(o,np.float32([[1,0,rx*.5],[0,1,ry*.5]]),(W,H),borderMode=cv2.BORDER_REPLICATE))
    return R
def B(): return g.doanB(14,14)[:10]
def E(n=17,cham=7):
    """sau luoi: Ronaldo roi tiep that (canh 1, khung 50..72), 96 chay, Bounou quay theo bong, Mane doi chan"""
    import doanE2 as e
    D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); Y1,X1=np.mgrid[0:H,0:W].astype(np.float32)
    def lam(F,M):
        G_=[cv2.resize(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),None,fx=.5,fy=.5) for x in F]; h,w=F[0].shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); fl={}
        def at(p):
            a=min(len(F)-2,int(p)); u=p-a
            if a not in fl: fl[a]=cv2.GaussianBlur(cv2.resize(D.calc(G_[a],G_[a+1],None),(w,h))*2,(0,0),2)
            s=-u if u<.5 else 1-u; j=a if u<.5 else a+1; mx,my=X+fl[a][...,0]*s,Y+fl[a][...,1]*s; return cv2.remap(F[j],mx,my,1),cv2.remap(M[j],mx,my,1)
        return at
    r8=np.load('/tmp/v8/ron8.npz'); RM=[(np.clip((m/255.-.55)/.35,0,1)*255).astype(np.uint8) for m in r8['m']]; RM=[m*np.uint8(l_==1+st[1:,4].argmax()) for m in RM for _,l_,st,_c in [cv2.connectedComponentsWithStats((m>60).astype(np.uint8))]]
    for i in range(12,25):
        h_=cv2.cvtColor(r8['f'][i],cv2.COLOR_BGR2HSV) if i==12 else cv2.cvtColor(RF_[i],cv2.COLOR_BGR2HSV); RF_=r8['f'] if i==12 else RF_
        z=((h_[...,0]<92)&(h_[...,1]>85)&(h_[...,2]>55)).astype(np.uint8); z=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((9,9))); N_,l_,st,_=cv2.connectedComponentsWithStats(z); z=np.isin(l_,[j for j in range(1,N_) if st[j,4]>900]).astype(np.uint8); z=cv2.dilate(cv2.morphologyEx(z,cv2.MORPH_CLOSE,np.ones((35,35))),np.ones((11,11))); z[:,700:]=1; RM[i]=RM[i]*z
    ron=lam(list(r8['f']),RM)
    c9=np.load('/tmp/v8/chay96.npz'); CF,CM=list(c9['a']),[m.copy() for m in c9['am']]
    for i in range(16,len(CM)): CM[i][:, int(np.interp(i,[16,34],[388,334])):]=0
    chay=lam(CF,CM); mb=lam(list(e.Q['b'][None]) if 0 else [e.Q['b']]*2,[e.Q['bm']]*2)
    ph=np.load('phuD.npz'); mane=lam(list(ph['b']),list(ph['bm']))
    ss=lambda a,b,x: (lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
    def manef(p,v):
        f,m=mane(p); h,w=m.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); hong=np.exp(-((Y-560)/230)**2); dx=-15*v*hong-6*v*ss(560,200,Y); dy=5*v*ss(860,500,Y); tay=ss(150,360,Y)*ss(620,470,Y)*(ss(150,95,X)-ss(310,365,X)); dx=dx-26*v*tay; dy=dy-34*v*np.abs(tay); X,Y=(X-dx).astype(np.float32),(Y-dy).astype(np.float32); return cv2.remap(f,X,Y,1),cv2.remap(m,X,Y,1)
    def bounou(o,i):
        """dau theo bong: sang phai toi luc cham cot roi ha xuong theo bong; vai phai va tay phai nhich len muon"""
        a=g.em(np.clip((i+1)/8,0,1)); t=(i-cham)/30; q=g.em(np.clip((t-.10)/.26,0,1)); ph_=g.em(np.clip((t-.06)/.28,0,1))
        cao=np.clip((1640-Y1)/560,0,1)**1.3; dx=26*a*cao-34*q*cao; dy=-5*a*cao+10*q*ss(1500,1150,Y1)
        X,Y=X1-dx,Y1-dy
        # dau quay quanh co (288,1165)
        wd=ss(1172,1120,Y); go=np.radians(9*a-17*q)*wd; cx,cy=278,1165; x,y=X-cx,Y-cy; X,Y=cx+x*np.cos(go)+y*np.sin(go)-7*(a-1.6*q)*wd,cy-x*np.sin(go)+y*np.cos(go)-7*q*wd
        X,Y=X.astype(np.float32),Y.astype(np.float32); f=cv2.remap(TN,X,Y,1); m=cv2.remap(TM,X,Y,1)[...,None]; o=e.bong_do(o,268,1652,235,13,.55)
        for (F_,M_,vx,vy,goc) in ((PN,PM,366,1232,2+20*ph_),(LN,LM,172,1232,-(2+7*ph_))):
            go=np.radians(goc); x,y=X-vx,Y-vy; u_,v_=(vx+x*np.cos(go)-y*np.sin(go)).astype(np.float32),(vy+x*np.sin(go)+y*np.cos(go)).astype(np.float32); fa=cv2.remap(F_,u_,v_,1); ma=cv2.remap(M_,u_,v_,1)[...,None]; o=o*(1-ma)+fa
        return o*(1-m)+f
    Yb=np.clip(Y1,0,1485); bp=(X1>340+np.maximum(0,Yb-1290)*.42)&(Y1>1240)&(Y1<1485); bt=(X1<196-np.maximum(0,Yb-1290)*.42)&(Y1>1240)&(Y1<1485); kp=(bp&(Y1>1286-(X1-345)*.25)); kt=(bt&(Y1>1286-(190-X1)*.25))
    mt=e.BM*(1-(kp|kt)); PM,LM=e.BM*bp,e.BM*bt; TM=mt.astype(np.float32); PM=PM.astype(np.float32); LM=LM.astype(np.float32); TN,PN,LN=[(e.BN*q[...,None]).astype(np.float32) for q in (TM,PM,LM)]
    def san(i):
        u=i/(n-1); o=e.NM.copy(); f,m=chay(1+30*u); s=.42*(1+.05*u); x9,y9=196+44*u,1212+7*u; o=e.bong_do(o,x9+6,y9,58,9); o=e.lop(o,f,m,s,x9-215*s,y9-905*s+0)
        v=g.em(np.clip((i-cham+1)/8,0,1)); f,m=manef(2+17*u,v); s=.405; o=e.bong_do(o,778-3*v,1186,64,8,.4); o=e.lop(o,f,m,s,772-230*s-3*v,1186-872*s)
        p=22*u**.92; f,m=ron(p); o=e.bong_do(o,470,1392,300,17,.5); return e.lop(o,f,m,e.SR,e.XR-40-120*e.SR,e.YR)
    T0,GI,TB=cham/30+.02,.1,.27
    def vt(t):
        A_,C_=(415.,490.,46.),(755.,632.,78.)
        if t<0: u=np.clip(1+t/T0,0,1); q=u**1.25; return A_[0]+(C_[0]-A_[0])*q,A_[1]+(C_[1]-A_[1])*q-95*np.sin(np.pi*u),A_[2]+(C_[2]-A_[2])*q
        if t<GI: return C_
        u=(t-GI)/TB; return C_[0]-150*u**4.5,C_[1]+735*u**1.45,C_[2]-26*u**.7
    BEP=[.90,.84,.93]; R=[]
    for i in range(n):
        t=(i-cham)/30; tt=max(0,t); dx=(17*np.exp(-tt*6)*np.cos(tt*62) if t>=0 else 0); nen=e.cotlen(san(i),dx); trong=0<=t<GI-1e-6; M=1 if trong else 20; s=0
        for j in range(M):
            x,y,r=vt(t+(.5/30)*(j/max(1,M-1)))
            if trong:
                b=BEP[min(2,i-cham)]; x=x+dx*.6; mm=np.float32([[b,0,(x+r+4)*(1-b)],[0,2-b-.05,y*(1-(2-b-.05))]]); c=np.zeros((H,W),np.float32); cv2.circle(c,(int(x+14),int(y)),int(r),1.,-1,cv2.LINE_AA); q=c3.bong(nen,(x+14,y),r,40+6*(i-cham)); s=nen*(1-cv2.warpAffine(c,mm,(W,H))[...,None])+cv2.warpAffine(q*c[...,None],mm,(W,H))
            else: s=s+c3.bong(nen,(x,y),r,(40-420*t if t<0 else 60+620*(t-GI)))
        o=bounou(s/M,i)
        o=e.E0.luoi(o,i/30,24*np.exp(-tt*5) if t>=0 else 0); q=np.exp(-tt*13) if t>=0 else 0; u=i/(n-1)
        R.append(g.net(g.may(o,1.10+.16*g.em(min(1,i/(cham+1)))+.03*u,545+22*g.em(min(1,i/cham)),950,15*q*np.cos(tt*95),11*q*np.sin(tt*85+.6) if t>=0 else 0),.25))
    return R
def D():
    import doanD3 as d; return d.doan(28)
if __name__=='__main__':
    for t in sys.argv[1:]:
        F=np.array([f.clip(0,255).astype(np.uint8) for f in globals()[t]()]); np.save(f'/tmp/v8/n{t}.npy',F); print(t,F.shape,flush=True); r=[cv2.resize(f,(270,480),interpolation=3) for f in F]
        while len(r)%8: r.append(r[0]*0)
        cv2.imwrite(f'z{t}.jpg',np.vstack([np.hstack(r[i:i+8]) for i in range(0,len(r),8)]))
