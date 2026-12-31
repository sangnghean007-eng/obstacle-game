"""Ghép người đã tách vào nền và cho cử động nhẹ. Mỗi người = 1 ảnh RGBA + 1 bảng số (tọa độ theo ảnh gốc của người đó).
Nguoi(anh, chan=(x,y) điểm giữa hai chân, cao_px=chiều cao trong ảnh, cao_m=chiều cao thật tương ứng, **bang)
 tho=(y_vai,y_thắt,biên_m,chu_kỳ)  ngực thở   dau=dict(tam=(x,y) khớp cổ, hop=(x0,y0,x1,y1))  xoay đầu
 dua=(x,y,y_trên,y_dưới)  đung đưa cả thân quanh điểm ngồi   mat=[(cx,cy,rx,ry,da BGR)]  hai mắt
 lich: hàm t -> dict(dau=độ, dua=độ, mi=(trái,phải) 0..1, vai=mét, ham=mét)   ham=(x,y,rx,ry): hàm run   de=[(x,y,rx)]: bóng sát đế giày
Canh(nen, HOR, CAM).khung(danh sách (nguoi,X,s), t, may=(cx,cy,phóng)): X điểm trên hình, s điểm/mét; chân tự rơi đúng mặt cỏ."""
import cv2,numpy as np
muot=lambda x,a,b: (lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def KH(t,P):                                                                # nội suy mềm qua các mốc
    for (a,u),(b,v) in zip(P,P[1:]):
        if t<=b: k=muot(t,a,b) if b>a else 1; return u+(v-u)*k
    return P[-1][1]
def nhay(t,luc,xuong=.07,giu=.04,len_=.12):                                 # một cái chớp: 0..1
    d=t-luc; return float(muot(d,0,xuong)*(1-muot(d,xuong+giu,xuong+giu+len_)))
class Nguoi:
    def __init__(s,anh,chan,cao_px,cao_m,lich=lambda t:{},tho=None,dau=None,dua=None,mat=(),ham=None,bong=None,de=()):
        a=cv2.imread(anh,-1) if isinstance(anh,str) else anh; a=a.astype(np.float32); al=a[...,3:]/255; s.rgb=a[...,:3]; s.al=al; s.a=np.dstack([a[...,:3]*al,a[...,3:]]); s.h,s.w=a.shape[:2]
        s.chan,s.pm,s.lich,s.tho,s.dau,s.dua,s.mat,s.ham=chan,cao_px/cao_m,lich,tho,dau,dua,mat,ham
        k=.25; Y,X=np.mgrid[0:s.h*k:1,0:s.w*k:1].astype(np.float32); s.X,s.Y,s.k=X/k,Y/k,k
        s.bong=bong or (.55,.11); s.de=de
    def ve_mat(s,mi):
        a=s.a
        if max(mi)<.02: return a
        a=a.copy()
        for (cx,cy,rx,ry,da),k in zip(s.mat,mi):
            if k<.02: continue
            x0,x1,y0,y1=int(cx-rx*1.35),int(cx+rx*1.35),int(cy-ry*1.5),int(cy+ry*1.5); F=4; z=np.zeros(((y1-y0)*F,(x1-x0)*F),np.uint8); c=lambda x,y:(int((x-x0)*F),int((y-y0)*F))
            cv2.ellipse(z,c(cx,cy),(int(rx*1.05*F),int(ry*1.08*F)),0,0,360,255,-1,cv2.LINE_AA); T=np.linspace(-1,1,40); mep=cy-ry+2*ry*k*np.ones(40); mep=mep+ry*(.35-.55*k)*(T*T)*(1 if k<.6 else .2)+ry*.12*(1-T*T)*k
            P=np.r_[[c(cx-rx*1.4,cy-ry*2)],[c(cx+T_*rx*1.08,m) for T_,m in zip(T,mep)],[c(cx+rx*1.4,cy-ry*2)]]; q=np.zeros_like(z); cv2.fillPoly(q,[np.int32(P)],255,cv2.LINE_AA); lid=np.minimum(z,q)
            e=np.zeros_like(z); cv2.polylines(e,[np.int32(P[1:-1])],False,255,max(2,int(ry*.2*F)),cv2.LINE_AA); g=lambda i:cv2.resize(i,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
            r=a[y0:y1,x0:x1,:3]; r[:]=r*(1-g(lid))+np.array(da,np.float32)*g(lid); r[:]=r*(1-g(e))+np.array((16,12,16),np.float32)*g(e)
        return a
    def dat(s,O,X,chan_y,sm,cam,t):                                         # O: khung đang ghép (float, BGR)
        L=dict(dau=0,dua=0,mi=(0,0),vai=0,ham=0); L.update(s.lich(t)); dx=np.zeros_like(s.X); dy=np.zeros_like(s.X)
        def xoay(cx,cy,g,w):
            r=np.deg2rad(g); x,y=s.X-cx,s.Y-cy; return (x*(np.cos(r)-1)-y*np.sin(r))*w,(x*np.sin(r)+y*(np.cos(r)-1))*w
        if s.tho:
            yv,yt,b,ck=s.tho; q=np.sin(2*np.pi*t/ck); w=1-muot(s.Y,yv,yt); dy-=w*(b*q-L['vai'])*s.pm; m=np.exp(-((s.Y-(yv*.65+yt*.35))/(.32*(yt-yv)))**2); dx+=(s.X-s.chan[0])*m*.014*q
        if s.dau:
            x0,y0,x1,y1=s.dau['hop']; e=s.dau.get('mep',.12*(x1-x0)); w=muot(s.X,x0-e,x0+e)*(1-muot(s.X,x1-e,x1+e))*(1-muot(s.Y,y1-e*2,y1+e)); a,b=xoay(*s.dau['tam'],L['dau'],w); dx+=a; dy+=b
        if s.ham: x,y,rx,ry=s.ham; dy+=np.exp(-((s.X-x)/rx)**2-((s.Y-y)/ry)**2)*L['ham']*s.pm
        if s.dua: x,y,yt,yd=s.dua; a,b=xoay(x,y,L['dua'],1-muot(s.Y,yt,yd)); dx+=a; dy+=b
        if hasattr(s,'them'): s.them(t,dx,dy)                                  # nét mặt có thời gian (mày, khóe miệng...)
        # nghịch đảo trường dời bằng ba vòng lặp
        ix,iy=dx.copy(),dy.copy()
        for _ in range(3): mx,my=((s.X-ix)*s.k).astype(np.float32),((s.Y-iy)*s.k).astype(np.float32); ix=cv2.remap(dx,mx,my,1,borderMode=cv2.BORDER_REPLICATE); iy=cv2.remap(dy,mx,my,1,borderMode=cv2.BORDER_REPLICATE)
        H,W=O.shape[:2]; cx,cy,z=cam; f=sm/s.pm*z; ox=W/2+(X-cx)*z-s.chan[0]*f; oy=H/2+(chan_y-cy)*z-s.chan[1]*f
        x0,y0,x1,y1=max(0,int(ox)-6),max(0,int(oy)-6),min(W,int(ox+s.w*f)+6),min(H,int(oy+s.h*f)+6)
        if x1<=x0 or y1<=y0: return
        U,V=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); u=((U-ox)/f).astype(np.float32); v=((V-oy)/f).astype(np.float32); a,b=u*s.k,v*s.k
        u2=u-cv2.remap(ix,a,b,1,borderMode=cv2.BORDER_REPLICATE); v2=v-cv2.remap(iy,a,b,1,borderMode=cv2.BORDER_REPLICATE); src=s.ve_mat(L['mi'])
        if f<.6: g=cv2.GaussianBlur(src,(0,0),.32/f); 
        else: g=src
        p=cv2.remap(g,u2,v2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); R=O[y0:y1,x0:x1]; R[:]=R*(1-p[...,3:]/255)+p[...,:3]
    def bong_co(s,O,X,chan_y,sm,cam,HOR,ngoi=False):                        # bóng dẹt trên cỏ, mép mềm
        H,W=O.shape[:2]; cx,cy,z=cam; z_=np.zeros((H//2,W//2),np.float32); a,b=s.bong; c=(int((W/2+(X-cx)*z)/2),int((H/2+(chan_y-cy)*z)/2)); cv2.ellipse(z_,c,(max(1,int(a*sm*z/2)),max(1,int(b*sm*z/2))),0,0,360,1.,-1); m=cv2.resize(cv2.GaussianBlur(z_,(0,0),max(1,.035*sm*z/2)),(W,H))[...,None]*.45; O[:]=O*(1-m)+O*np.array((.38,.45,.35),np.float32)*m
        f=sm/s.pm*z; z_[:]=0
        for x,y,rx in s.de: cv2.ellipse(z_,(int((W/2+(X-cx)*z+(x-s.chan[0])*f)/2),int((H/2+(chan_y-cy)*z+(y-s.chan[1])*f)/2)),(max(1,int(rx*f/2)),max(1,int(rx*f*.17/2))),0,0,360,1.,-1)     # bóng sát đế
        m=cv2.resize(cv2.GaussianBlur(z_,(0,0),max(.8,.008*sm*z/2)),(W,H))[...,None]*.8; O[:]=O*(1-m)+O*np.array((.28,.33,.26),np.float32)*m
class Canh:
    def __init__(s,nen,HOR,CAM,W=1080,H=1920): s.n=cv2.imread(nen).astype(np.float32) if isinstance(nen,str) else nen; s.HOR,s.CAM,s.W,s.H=HOR,CAM,W,H; s.q=s.n.shape[1]/W
    def nenkhung(s,cam,rung=None):
        cx,cy,z=cam; U,V=np.meshgrid(np.arange(s.W,dtype=np.float32),np.arange(s.H,dtype=np.float32)); u=cx+(U-s.W/2)/z; v=cy+(V-s.H/2)/z
        if rung is not None: a,b=rung(u,v); u,v=u+a,v+b
        g=s.n; f=z/s.q
        if f<.8:
            if not hasattr(s,'mo'): s.mo=cv2.GaussianBlur(s.n,(0,0),.45*s.q)
            g=s.mo
        return cv2.remap(g,(u*s.q).astype(np.float32),(v*s.q).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    def khung(s,ds,t,cam=(540,960,1.),rung=None):
        O=s.nenkhung(cam,rung); ds=sorted(ds,key=lambda d:d[2])
        for n,X,sm in ds: n.bong_co(O,X,s.HOR+s.CAM*sm,sm,cam,s.HOR); n.dat(O,X,s.HOR+s.CAM*sm,sm,cam,t)
        return O.clip(0,255).astype(np.uint8)
