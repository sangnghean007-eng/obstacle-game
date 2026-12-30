# canh_hull.py: tình huống Hull 2-0, 5 cú máy từ clip hull-2.mp4. python3 canh_hull.py ra.mp4 [wav] | --soi sheet.jpg fps t0 t1
import sys; from phim import *; import luoi,bongbay as bb,aohull
f='hull-2.mp4'; END=4.6; NET=1.60
C=[(0.,f,[(0,.75),(.60,1.32)],[(0,1.0,540,960),(.60,1.08,640,800)]),
   (.60,f,[(0,5.0),(.30,5.33),(.36,5.37),(.365,5.95),(.50,6.20)],[(0,1.24,520,560),(.30,1.36,520,520),(.50,1.30,560,560)],[(.30,18)]),
   (1.10,f,[(0,1.55),(.24,2.60),(.50,3.75),(1.05,4.08)],[(0,1.0,540,960),(1.05,1.0,540,960)],[(.50,14)]),
   (2.15,f,[(0,10.85),(.45,11.5),(.75,12.3),(1.35,13.1)],[(0,1.0,540,960),(.35,1.03,520,960),(.75,1.72,400,1000),(1.35,1.84,400,1000)]),
   (3.50,f,[(0,7.27),(1.10,9.35)],[(0,1.04,540,960),(1.10,1.16,540,860)])]
CAP=[dict(at=.05,a=0,b=.50,words=[('HULL.',.0)],y=1360,size=190,hold=.02),dict(at=1.63,a=0,b=.48,words=[('*TWO-NIL.',0.)],y=190,size=200,hold=.02)]
# bảng điện tử trên khán đài (toạ độ khung nguồn ở giây 12.0), bám theo khán đài bằng điểm ảnh
TX=[0,365,695,892,1080]; TOP=[248,292,330,343,349]; BOT=[306,347,378,397,398]
def bang():
    L=2200; im=Image.new('RGB',(L,120),(14,15,20)); d=ImageDraw.Draw(im); d.rectangle((0,0,L,7),fill=(70,74,84)); d.rectangle((0,112,L,120),fill=(40,42,50))
    F_=font(96); s='HULL  2 - 0'; q='MAN UTD'; x=60
    while x<L: 
        d.text((x,60),s,font=F_,fill=(255,184,30),anchor='lm'); x+=F_.getlength(s)+34; d.text((x-0,60),q,font=F_,fill=(245,245,245),anchor='lm'); x+=F_.getlength(q)+130
    a=np.asarray(im).astype(np.float32); X,Y=np.meshgrid(np.arange(W),np.arange(H)); t=np.interp(np.arange(W),TX,TOP)[None]; b=np.interp(np.arange(W),TX,BOT)[None]
    v=(Y-t)/(b-t)*120; m=((v>0)&(v<119)).astype(np.float32); o=cv2.remap(a,(X*1.98+10).astype(np.float32),v.astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR); return o,cv2.GaussianBlur(m,(0,0),1.)[...,None]
BO,BM=bang(); G0=None; HM={}
def bam(k):
    global G0
    S_=src(f); g=lambda i:cv2.cvtColor(S_[i],cv2.COLOR_RGB2GRAY)
    if G0 is None: q=g(360); m=np.zeros_like(q); m[:430]=255; m[560:760,130:560]=0; G0=(q,cv2.goodFeaturesToTrack(q,500,.01,9,mask=m))
    if k not in HM:
        p,s,_=cv2.calcOpticalFlowPyrLK(G0[0],g(k),G0[1],None,winSize=(41,41),maxLevel=4); ok=s[:,0]==1; M,_=cv2.estimateAffinePartial2D(G0[1][ok],p[ok],ransacReprojThreshold=2.); HM[k]=M
    return HM[k]
def cam_M(C,i,v):
    z,x,y=lerp(C[i][3],v); 
    if len(C[i])>4:
        for h,k in C[i][4]:
            d=v-h
            if d>=0: x+=k*np.exp(-d*14)*np.sin(d*95); y+=k*np.exp(-d*14)*np.cos(d*80)
    z=max(z,1.); hx,hy=W/2/z,H/2/z; x=clip(x,hx,W-hx); y=clip(y,hy,H-hy); return np.float32([[z,0,540-z*x],[0,z,960-z*y]])
def over(o,t,i,v):
    if i in (0,2):                                                          # lưới thật trước máy
        d=t-NET; ph=0. if d<0 else (1-np.exp(-d*30))*(.95+.35*np.exp(-d*7)*np.cos(d*21))
        if i==2:
            S_=src(f); k=int(round(lerp(C[2][2],v)[0]*30)); o[:]=bb.sach(S_,k); u=min(1,v/.50); D=1/(1/48+(1/205-1/48)*u); e=max(0,v-.50)        # khoảng cách giảm đều: to dần tự nhiên
            x,y=640-95*u**1.6,560+250*u**1.5; r=D+(38*(1-np.exp(-e*16)) if e else 0); y+=2100*max(0,e-.10)**2
            gx,gy=x-10,1330+430*u; sh=np.zeros((H,W),np.float32); cv2.ellipse(sh,(int(gx),int(gy)),(int(r*.8),int(r*.16)),0,0,360,1,-1); o[:]=o*(1-.28*cv2.GaussianBlur(sh,(0,0),4)[...,None]*(u<.75))
            o[:]=bb.ve(o,x,y,r,-70*(1-u)-e*25,S_)
        n=luoi.luoi(o,545,820,max(0,ph),r=470,t=t,day=4); o[:]=n
    if i==3:
        k=int(round(lerp(C[3][2],v)[0]*30)); M=cam_M(C,i,v)@np.vstack([bam(k),[0,0,1]]); a=cv2.warpAffine(BO,M,(W,H)); m=cv2.warpAffine(BM,M,(W,H)); m=m[...,None] if m.ndim==2 else m; o[:]=o*(1-m)+a*m
        pass
    if i==1 and v>=.362:                                                    # bóng bật về phía máy, to dần
        k=int(round(lerp(C[1][2],v)[0]*30)); n_=bb.can(src(f),max(178,k)); u=clip((v-.362)/.138); x=808-90*u; y=350+560*u**1.2; r=1/(1/112+(1/440-1/112)*u); o[:]=cv2.warpAffine(bb.ve(n_,x,y,r,-20-50*u,src(f)).astype(np.float32),cam_M(C,i,v),(W,H),flags=cv2.INTER_LINEAR)
    if i==1: name(o,t,.62,'MENDY',215,300); name(o,t,.66,'MAGUIRE',870,1010)
    caption(o,t,CAP)
class AO(list):                                                              # khung lấy ra là áo đã sửa
    def __getitem__(s,n):
        if n not in s.d: s.d[n]=np.clip(aohull.ao(s.g,n),0,255).astype(np.uint8)
        return s.d[n]
_g=src(f); _a=AO(range(len(_g))); _a.g=_g; _a.d={}; F[f]=_a
if __name__=='__main__':
    if sys.argv[1]=='--soi':
        fp,a,b=map(float,sys.argv[3:6]); L=[]
        for t in np.arange(a,b,1/fp): o,i,v=khung(C,t); over(o,t,i,v); L.append(cv2.resize(np.clip(o,0,255).astype(np.uint8),(236,420),interpolation=cv2.INTER_AREA))
        n=8; 
        while len(L)%n: L.append(np.zeros_like(L[0]))
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(L[k:k+n]) for k in range(0,len(L),n)]),cv2.COLOR_RGB2BGR))
    else: render(C,END,over,sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None)
