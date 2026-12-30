# canh_moc.py: cú móc bóng của Ronaldo, 5 cú máy từ clip/cu-moc-1.mp4. python3 canh_moc.py ra.mp4 [wav] | --soi sheet.jpg fps t0 t1 [rộng]
import sys; from phim import *; import luoi79 as lu,tach
f='cu-moc-1.mp4'; END=6.45; CH,CO=2.95,3.4666                                  # chạm chân, trúng cột
C=[(0.,f,[(0,.03),(1.12,1.14),(1.74,2.05),(2.25,2.55)],[(0,1.02,540,940),(1.0,1.05,560,930),(1.7,1.12,610,880),(2.25,1.24,690,820)]),
   (2.25,f,[(0,3.2),(.70,4.57),(.74,4.6),(.85,4.75)],[(0,1.02,540,960),(.85,1.05,530,930)],[(.71,14)]),
   (3.1,f,[(0,8.0),(.35,8.42),(.42,8.55),(1.1,9.55)],[(0,1.02,540,960),(1.1,1.10,600,900)],[(.367,18)]),
   (4.2,f,[(0,5.85),(.55,6.75)],[(0,1.16,560,1130),(.55,1.24,620,1180)],[(.20,16)]),
   (4.75,f,[(0,11.11),(.40,11.41)],[(0,1.02,540,960),(.40,1.07,565,930)]),
   (5.15,f,[(0,12.25),(.25,12.72),(.6,13.45)],[(0,1.66,755,580),(.6,1.72,758,570)]),
   (5.75,f,[(0,13.45),(.25,13.75),(.7,14.7)],[(0,2.76,884,350),(.7,2.95,890,335)])]
CAP=[dict(at=2.50,a=0,b=.57,words=[('OVERHEAD',.0),('\n*KICK.',.22)],x=745,y=1400,size=160,hold=.0),dict(at=3.62,a=0,b=1.05,words=[('*THE',.0),('*POST!',.10)],x=470,w=640,y=150,size=200,hold=.03),dict(at=5.79,a=0,b=.7,words=[('*OFFSIDE.',0.)],x=305,w=560,y=1395,size=190,hold=0)]
_b=np.asarray(Image.open('/tmp/v8/bong_goc.png').convert('RGB')).astype(np.float32); K=427/381.; BX,BY,BR=182*K,203*K,150*K   # tâm, bán kính bóng mẫu (px ảnh 427)
def bong(o,x,y,r,q,vet=None):
    """vẽ quả bóng của tranh gốc; vet=(dx,dy) kéo vệt mờ theo hướng bay"""
    def lop(x,y):
        s=r/BR; M=cv2.getRotationMatrix2D((BX,BY),q,s); M[:,2]+=[x-BX,y-BY]; m=np.zeros(_b.shape[:2],np.float32); cv2.circle(m,(int(BX*16),int(BY*16)),int((BR+5)*16),1,-1,cv2.LINE_AA,4)
        g=cv2.GaussianBlur(_b,(0,0),max(.01,.42/s)) if s<.6 else _b; return cv2.warpAffine(g*m[...,None],M,(W,H),flags=cv2.INTER_LINEAR),cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR)
    if vet is None: a,m=lop(x,y)
    else:
        n=33; a=0; m=0
        for i in range(n): p,k=lop(x-vet[0]*i/n,y-vet[1]*i/n); a=a+p/n; m=m+k/n
    m=m[...,None]; o[:]=o*(1-m)+a
PA=PC=PD=None
def sach(o,i,k):
    """xoá bóng của máy và hơi thở (đêm tháng 5 ở Jeddah không có hơi thở trắng)"""
    global PA,PC,PD
    S_=src(f)
    if i==0 and k<=42:
        if PA is None: PA=np.median(S_[44:70:3,:470],0).astype(np.float32)
        d=np.abs(S_[k][:470].astype(np.float32)-PA).max(2); y0=max(0,int(np.interp(k,[0,9,18,30,42],[418,299,191,63,15]))); x0=int(np.interp(k,[0,20,42],[528,570,630])); m=np.zeros((470,W),np.float32); cv2.circle(m,(x0,y0),52,1,-1); m=cv2.GaussianBlur(m,(0,0),4)[...,None]; o[:470]=o[:470]*(1-m)+PA*m
    if i==1 and 112<=k<=141:
        P=S_[104].astype(np.float32); Q=S_[146].astype(np.float32); y=np.interp(k,[116,124,130,136,139],[-90,-25,95,202,215]); x=np.interp(k,[120,130,136],[270,238,200]); m=np.zeros((H,W),np.float32); cv2.circle(m,(int(x),int(y)),158,1,-1); m[330 if k>=134 else 345:]=0; m=cv2.GaussianBlur(m,(0,0),7)[...,None]; o[:]=o*(1-m)+Q*m
    if i==2:
        if k<257: return
        y0,y1,x0,x1=540,850,430,850
        if PC is None: PC=np.median(np.stack([S_[j][y0:y1,x0:x1] for j in(316,318,320,322,324)]),0).astype(np.float32); PC[:,110:]=np.median(np.stack([S_[j][y0:y1,x0+110:x1] for j in(244,247,250)]),0)
        q=o[y0:y1,x0:x1]; d=q-PC; v=(d.min(2)>1)&(d.max(2)-d.min(2)<45)&(q.max(2)-q.min(2)<60)&(q.max(2)>60)&~((q[...,0]-q[...,2]>22)&(np.arange(x1-x0)[None]<70))
        n=((np.abs(d).max(2)>22)&~v).astype(np.uint8); X_=np.arange(x1-x0)[None]; Y_=np.arange(y1-y0)[:,None]; n|=((q.max(2)<78)&(q.max(2)-q.min(2)<22)&(X_<60)&(Y_>165)).astype(np.uint8); n|=((X_<14)&(Y_>150)&((q.max(2)<78)|(q[...,0]-q[...,2]>12))).astype(np.uint8); n[:, 135:]=0; n=cv2.morphologyEx(n,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n=cv2.morphologyEx(cv2.copyMakeBorder(n,0,9,9,0,cv2.BORDER_REPLICATE),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))[:-9,9:]
        c,lb,st,_=cv2.connectedComponentsWithStats(n); ok=np.zeros_like(n)
        for j in range(1,c):
            if st[j,4]>90 and (st[j,0]<=1 or st[j,1]+st[j,3]>=y1-y0-1): ok[lb==j]=1
        ct,_=cv2.findContours(ok,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(ok,ct,-1,1,-1); ok=cv2.dilate(ok,np.ones((3,3),np.uint8))
        m=cv2.GaussianBlur(1-ok.astype(np.float32),(0,0),.8); r=np.ones_like(m); r[-40:]=np.linspace(1,0,40)[:,None]; yt=np.interp(k,[257,262,264,285],[185,140,95,60]); r[:]*=np.clip((np.arange(y1-y0)[:,None]-np.where(np.arange(x1-x0)>48,yt,max(yt,132))[None])/10,0,1); m=(m*r)[...,None]; o[y0:y1,x0:x1]=q*(1-m)+PC*m
    if i==5 and k<411:
        if PD is None:
            g=lambda j:cv2.cvtColor(S_[j],cv2.COLOR_RGB2GRAY); ms=np.zeros((H,W),np.uint8); ms[60:420,430:1000]=255; ms[640:700,430:660]=255; PD={'b':S_[432].astype(np.float32),'g':g(432),'f':g,'p':cv2.goodFeaturesToTrack(g(432),500,.01,7,mask=ms)}
        if k not in PD:
            p,s,_=cv2.calcOpticalFlowPyrLK(PD['g'],PD['f'](k),PD['p'],None,winSize=(31,31),maxLevel=3); ok=s[:,0]==1; PD[k]=cv2.estimateAffinePartial2D(PD['p'][ok],p[ok],ransacReprojThreshold=1.5)[0]
            if k<396:
                j=min(k,380)
                if j<k: sach(S_[j].astype(np.float32).copy(),i,j)
                if j==k:
                    gg=lambda a:cv2.cvtColor(a[430:690,600:690].astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32); W0=cv2.warpAffine(PD['b'],PD[k],(W,H)); PD['d',k]=np.array(cv2.phaseCorrelate(gg(W0),gg(S_[k]),cv2.createHanningWindow((90,260),cv2.CV_32F))[0])
                PD[k][:,2]+=PD['d',j]*min(1,(396-k)/16)
        B=cv2.warpAffine(PD['b'],PD[k],(W,H)); m=np.zeros((H,W),np.float32); m[400:690,380:600]=1; m=cv2.GaussianBlur(m,(0,0),14)[...,None]*clip((411-k)/8); o[:]=o*(1-m)+B*m
    if i>=4 and k<=396:
        y0,y1,x0,x1=540,800,690,900; q=o[y0:y1,x0:x1]; hs=cv2.cvtColor(np.clip(q,0,255).astype(np.uint8),cv2.COLOR_RGB2HSV); m=((hs[...,0]<23)&(hs[...,1]>125)&(hs[...,2]>150)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1)[...,None]; o[y0:y1,x0:x1]=q*(1-m)+np.array([236,212,62],np.float32)*np.clip(q.max(2,keepdims=True)/235,.6,1.05)*m    # cờ lúc hạ: cùng một màu vàng
def dep(o,q0,z):
    """ép bóng dẹt vào cột: chỉ lấy vùng bóng của q0, nén ngang quanh mép cột"""
    m=np.zeros((H,W),np.float32); cv2.circle(m,(830,690),46,1,-1,cv2.LINE_AA); M=np.float32([[z,0,874*(1-z)],[0,1.07,-690*.07]]); mm=cv2.warpAffine(m,M,(W,H))[...,None]; return o*(1-mm)+cv2.warpAffine(q0*m[...,None],M,(W,H))
def nguon(o,i,v,k):
    """mọi thứ vẽ trên khung nguồn (trước khi máy quay phóng)"""
    sach(o,i,k)
    if i==0:
        x=528+118*v; y=62+356*((v-1.25)/1.25)**2; r_=30+7*v; g=np.exp(-((np.arange(W)[None]-x)**2+(np.arange(H)[:,None]-y)**2)/(2*(r_*1.45)**2))[...,None]*.42; o[:]=o*(1-g)+np.array([235,240,250],np.float32)*g; bong(o,x,y,r_,v*300)
        lu_=lu.sau(o,v); o[:]=lu_
    if i==1:
        d=v-(CH-2.25); L=max(0,58*(1-((v-.72)/.36)**2))                    # bật khỏi cỏ 0,36 giây trước lúc chạm bóng
        if L>0:
            m,_=tach.mot(k); m=m.astype(np.float32)[...,None]/255; ng=o.copy(); nen=tach.mot(k)[1].astype(np.float32); lo=cv2.dilate(m[...,0],np.ones((19,19)))[...,None]; nn=o*(1-lo)+nen*lo
            co=nn[1700:1920].copy(); w=np.clip(np.arange(220)/40,0,1)[:,None,None]; nn[1700:1920]=co*(1-.45*w*L/58)+cv2.GaussianBlur(np.minimum(co+26,np.array([112,132,66],np.float32)),(0,0),1.2)*(.45*w*L/58)
            M=np.float32([[1,0,0],[0,1,-L]]); mm=cv2.warpAffine(m,M,(W,H))[...,None]; o[:]=nn*(1-mm)+cv2.warpAffine(ng,M,(W,H),borderMode=cv2.BORDER_REPLICATE)*mm
        yc=374-L
        if d<=0: u=clip(v/(CH-2.25)); bong(o,430-159*u,40+(yc-40)*u**1.7,78,-150+310*u)
        elif d<=.040: bong(o,271,yc,78,160)
        elif d<.30: e=(d-.04)*30; bong(o,290+235*e,yc-8-34*e,78-1.5*e,160-60*e,vet=(150,-22))
    if i==2:
        d=v-(CO-3.1); X=np.arange(W)
        if d<0: u=clip(v/(CO-3.1)); bong(o,150+(822-150)*u,250+(690-250)*u**1.1,30+13*u,400*v,vet=(62*(u>.05),44*(u>.05)))
        else:
            e=max(0,d-.034); q0=o.copy(); bong(q0,830-655*(1-np.exp(-e*4.2))-120*e,690-430*e*2.2+520*e*e,43-22*e,80+500*e,vet=(-34*np.exp(-e*4),-26*np.exp(-e*4)) if e>.03 else None); z=.86 if e==0 else 1.; o[:]=q0 if z==1 else dep(o,q0,z)
            a=8*np.exp(-d*10)*np.sin(d*47+.5); w=np.clip((X-835)/22,0,1)*np.clip((1012-X)/22,0,1); mx=(X-a*w)[None].repeat(H,0).astype(np.float32); my=np.arange(H)[:,None].repeat(W,1).astype(np.float32); o[:]=cv2.remap(o,mx,my,cv2.INTER_LINEAR)
            if d<.10:                                                       # tia va chạm ngắn
                g=np.zeros((H,W),np.uint8); r0,r1=62+d*420,112+d*620
                for q in (98,118,140,220,242,262): c,s=np.cos(np.radians(q)),np.sin(np.radians(q)); cv2.line(g,(int(866+c*r0),int(690+s*r0)),(int(866+c*r1),int(690+s*r1)),255,5,cv2.LINE_AA)
                g=(g/255.)[...,None]*(1-d/.10); o[:]=o*(1-g)+250*g
        o[:]=lu.hong(o,v,d if d>=0 else None)
def anh(t):
    i=max(k for k,c in enumerate(C) if c[0]<=t+1e-6); a,_,tm,cam=C[i][:4]; v=t-a; s=lerp2(tm,v); S_=src(f); k=min(len(S_)-1,max(0,int(round(s*30)))); o=S_[k].astype(np.float32).copy(); nguon(o,i,v,k)
    z,x,y=lerp(cam,v)
    for h,m in (C[i][4] if len(C[i])>4 else ()):
        d=v-h
        if d>=0: x+=m*np.exp(-d*14)*np.sin(d*47+.6); y+=m*np.exp(-d*14)*np.cos(d*80)
    hx,hy=W/2/z,H/2/z; x=clip(x,hx,W-hx); y=clip(y,hy,H-hy); M=np.float32([[z,0,540-z*x],[0,z,960-z*y]]); o=np.clip(cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
    if z>2: o=np.clip(o+.6*(o-cv2.GaussianBlur(o,(0,0),3.)),0,255)
    if i==5: X,Y=np.meshgrid(np.arange(W),np.arange(H)); g=np.clip((Y-1130)/420,0,1); o=cv2.remap(o,X.astype(np.float32),(Y+6*np.sin(6.283*v/1.15)*g*g*(3-2*g)).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if i==0: name(o,t,.30,'RONALDO',*NM(v,z,x,y),b=1.8)
    caption(o,t,CAP); return np.clip(o,0,255).astype(np.uint8)
def NM(v,z,x,y): return (540+z*(np.interp(v,[0,.5,1.0,1.8],[830,800,800,820])-x), 960+z*(300-y))
def lerp2(K,t):
    x=[p[0] for p in K]; return float(np.interp(t,x,[p[1] for p in K]))
if __name__=='__main__':
    if sys.argv[1]=='--soi':
        fp,a,b=map(float,sys.argv[3:6]); w=int(sys.argv[6]) if len(sys.argv)>6 else 236; L=[]
        for t in np.arange(a,b-1e-6,1/fp): L.append(cv2.resize(anh(t),(w,w*16//9),interpolation=cv2.INTER_AREA)); cv2.putText(L[-1],f'{t:.2f}',(4,w*16//9-8),0,.5,(255,255,255),1)
        n=1880//w
        while len(L)%n: L.append(np.zeros_like(L[0]))
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(L[k:k+n]) for k in range(0,len(L),n)]),cv2.COLOR_RGB2BGR))
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-']+(['-i',sys.argv[2]] if len(sys.argv)>2 else [])+['-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
        for n in range(round(END*30)): p.stdin.write(anh(n/30).tobytes())
        p.stdin.close(); p.wait()
