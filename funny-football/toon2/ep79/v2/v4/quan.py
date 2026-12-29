"""quần đùi là MỘT chiếc liền: hông và hai ống tính chung một hình, uốn theo góc đùi từng khung; sọc, nếp, viền đi theo vải"""
import numpy as np,cv2
_r=np.random.default_rng(7); _N=cv2.GaussianBlur(np.tile(_r.random((512,512)).astype('f4'),(2,2)),(0,0),5)[256:768,256:768]; _N=(_N-_N.mean())/_N.std()
def _nh(u,v): return cv2.remap(_N,np.mod(u,511).astype('f4'),np.mod(v,511).astype('f4'),cv2.INTER_LINEAR)
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def smin(a,b,k): h=np.clip(k-np.abs(a-b),0,None)/k; return np.minimum(a,b)-h*h*k*.25
def cap(X,Y,p,q,r0,r1):
    d=q-p; l=max(np.hypot(*d),1e-3); e=d/l; u=(X-p[0])*e[0]+(Y-p[1])*e[1]; v=(X-p[0])*-e[1]+(Y-p[1])*e[0]; w=np.clip(u/l,0,1); return np.hypot(u-w*l,v)-(r0+(r1-r0)*w),u,v,l
VANG=dict(nen=(22,200,252),toi=(12,163,232),dam=(10,112,176),sang=(95,226,255),soc=(38,62,78),vien=(14,26,30),ria=(205,238,250))
def quan(F,O,W,e,H,G,k,M=VANG,rW=140,rH=118,ro=102,rg=86,hem=.64,xa='T',gan='P',sang=1.,soc=44,toi=.84,vien=None,hieu=None,nhan=1.):
    """W: giữa cạp, e: hướng lên của thân, H/G: khớp háng và gối {T,P} (điểm màn hình trừ O), k: cỡ"""
    O=np.array(O,float); W=O+W; H={s:O+H[s] for s in H}; G={s:O+G[s] for s in G}; e=np.array(e)/np.hypot(*e); a=np.array([-e[1],e[0]])
    P=np.array([W,*H.values(),*[H[s]+(G[s]-H[s])*hem for s in H]]); m=170*k; x0,y0=np.maximum(np.floor(P.min(0)-m),0).astype(int); x1,y1=np.minimum(np.ceil(P.max(0)+m),[F.shape[1],F.shape[0]]).astype(int)
    if x1<=x0 or y1<=y0: return
    Y,X=np.mgrid[y0:y1,x0:x1].astype('f4'); mid=sum(H.values())/2
    dw=np.abs((X-W[0])*a[0]+(Y-W[1])*a[1]); hw=cap(X,Y,W-e*4*k,mid,rW*k*.80,rH*k)[0]; hb=(X-W[0])*e[0]+(Y-W[1])*e[1]; hong=np.maximum(smin(hw,np.maximum(dw-rW*k,np.maximum(hb,-hb-26*k)),70*k),hb)
    pa=(X-W[0])*a[0]+(Y-W[1])*a[1]; pb=-hb
    lop=F[y0:y1,x0:x1]
    for s in (xa,gan):
        far=s==xa; d=G[s]-H[s]; l=max(np.hypot(*d),1e-3); l0=l*hem; u=d/l; n=np.array([-u[1],u[0]])*-1.                      # n trùng a khi chân thẳng theo thân
        c,al,v,_=cap(X,Y,H[s],H[s]+u*l0,ro*k,rg*k); la=(X-H[s][0])*n[0]+(Y-H[s][1])*n[1]
        cong=al-l0-8*k*np.cos(np.clip(la/(rg*k),-1,1)*1.57)+3*k*np.sin(la/(17*k)+(1 if far else 0))                       # gấu quần hơi cong
        ong=np.maximum(np.maximum(np.abs(v)-(ro+(rg-ro)*np.clip(al/l0,0,1))*k,-al),cong); ong=smin(ong,np.hypot(X-H[s][0],Y-H[s][1])-ro*k*.96,20*k); ong=np.maximum(ong,cong)
        D=smin(hong,ong,70*k); D=np.maximum(D,np.where(al>l0*.35,cong,-1e3)); A=np.clip(.5-D,0,1)
        w=sm(-60*k,95*k,al)*sm(60*k,-20*k,ong); off=float((H[s]-W)@a); S=(pa*(1-w)+(la+off)*w)/k; T=(pb*(1-w)+(al+float((W-H[s])@e))*w)/k; ph=0 if far else 190
        # khối tròn: sáng từ trên trái
        gx=cv2.Sobel(cv2.GaussianBlur(D,(0,0),6*k),-1,1,0,ksize=3)/8; gy=cv2.Sobel(cv2.GaussianBlur(D,(0,0),6*k),-1,0,1,ksize=3)/8; b=np.clip(1+D/(62*k),0,1); L_=-(gx*.60+gy*.80)*b*b
        nep=_nh(S*.42+ph,T*.13+ph)*.55+_nh(S*.2+T*.22+90+ph,T*.09-S*.05)*.45; gio=L_+.20*np.maximum(nep,-.8)
        C=np.empty(D.shape+(3,),'f4'); C[:]=M['nen']
        for t0,t1,co in ((-.22,-.33,'toi'),(-.56,-.70,'dam'),(.40,.52,'sang')): z=sm(t0,t1,gio)[...,None] if t1>t0 else (1-sm(t1,t0,gio))[...,None]; C+=(np.array(M[co],'f4')-C)*z*(1. if co!='sang' else .8)
        kh=sm(.95,1.35,_nh(S*.75+40+ph,T*.10+S*.06+ph)+.35*sm(35,0,np.abs(T-60)))*.75; C+=(np.array(M['dam'],'f4')-C)*kh[...,None]          # nếp gấp nét cọ
        if soc:
            q=np.abs((S+soc*.5+2.2*_nh(S*0+ph,T*.25))%soc-soc*.5); C+=(np.array(M['soc'],'f4')-C)*(np.clip(1.9+.7*_nh(S*.05,T*.4)-q,0,1)*.88)[...,None]
        if vien is not None: z=np.clip((16*k-np.abs(cong+20*k))/1.2+.5,0,1)*(cong>-60*k); C+=(np.array(vien,'f4')-C)*z[...,None]
        if far: C*=(1-(1-toi)*sm(-.2,.5,w))[...,None]
        ria=np.clip((D+9*k)/2.,0,1)*sm(.18,.5,-(gx*.8+gy*.6)); C+=(np.array(M['ria'],'f4')-C)*(ria*.85*(1 if far else np.where(hong<0,sm(-60*k,0,hong)*0+sm(-30*k,0,hong)*(al>0),1)))[...,None]
        net=np.clip((D+4.5*k)/1.6,0,1)                                                                                   # nét viền
        net=np.maximum(net*(.55+.45*sm(-20*k,30*k,al)),np.clip((cong+6.5*k)/1.6,0,1)*(al>l0*.35)); 
        if not far: net=net*np.where(hong<0,sm(-70*k,-5*k,hong),1)
        C+=(np.array(M['vien'],'f4')-C)*np.clip(net,0,1)[...,None]
        lop[:]=lop*(1-A[...,None])+C*sang*A[...,None]
        if hieu and not far:
            for net_ in hieu: cv2.polylines(lop,[np.int32([((H[s]+n*x*k+u*y*k-[x0,y0])*8) for x,y in net_])],False,(238,236,232),max(1,int(round(6.5*k))),cv2.LINE_AA,3)
XANH=dict(nen=(120,60,4),toi=(82,39,1),dam=(36,16,0),sang=(150,86,14),soc=(0,0,0),vien=(16,8,3),ria=(240,205,140))
