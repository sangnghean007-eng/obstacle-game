"""Ronaldo in the yellow of the final, from loose pieces (S52) with the faces of S30. Writes cut/RN_*.png and cut/RH_*.png; Ron()(F,z,x,y,arms,...)"""
from ao import *; from eng import Sp,draw,ss
CUT='/tmp/cut3/cut/'
def ld3(n): return cv2.imread(CUT+n+'.png',-1)[...,[2,1,0,3]].copy()
def fillpoly(a,P,col): T=np.zeros(a.shape[:2],'f4'); cv2.fillPoly(T,[np.int32(P)],1,cv2.LINE_AA); return put(a,[(T*(a[...,3]>0),np.array(col,float))])
def nassr(a,x,y,z):
    """Al-Nassr crest, simplified: gold and blue shield with a small map-like shape"""
    s=np.array([(-.5,-.55),(0,-.68),(.5,-.55),(.5,.15),(0,.72),(-.5,.15)])*z+[x,y]; a=fillpoly(a,s,(22,34,84)); c=(s-[x,y])*.82+[x,y]; a=fillpoly(a,c,(246,206,40)); a=fillpoly(a,np.array([(-.3,-.32),(.32,-.36),(.22,.02),(.02,.34),(-.2,.05)])*z+[x,y],(36,84,190)); return a
def yellow(a,wipe=(),items=(),stripes=None,cuff=True):
    b=vang(a,list(wipe),[],stripes); c=a[...,:3].astype(int); gre=(c[...,1]>c[...,0]+8)&(c[...,1]>c[...,2])&(c[...,0]<110); o=b[...,:3].astype(float); g=c[...,1]/90.
    o[gre]=(np.array([236,190,30.])*np.clip(g,.62,1.1)[...,None])[gre]; b[...,:3]=np.clip(o,0,255).astype('u1'); return put(b,text(a.shape,list(items))) if items else b
def make():
    import os; os.makedirs('cut',exist_ok=True); w=lambda n,a:cv2.imwrite(f'cut/{n}.png',a[...,[2,1,0,3]])
    a=ld3('S52_2'); gold=(a[...,0].astype(int)-a[...,2]>70)&(a[...,1]>120); sw=np.zeros(a.shape[:2],bool); sw[1195:1300,370:560]=1; sw&=gold
    xs=list(range(130,1050,58)); b=yellow(a,[[(365,1190),(560,1190),(560,1300),(365,1300)],[(790,1125),(955,1125),(955,1330),(790,1330)],[(590,1320),(810,1320),(810,1570),(590,1570)]],[('KAFD',590,1500,215,0,BLU)],(xs,0,[(60,960),(1080,960),(1010,2140),(200,2140)]))
    b[sw,:3]=(32,62,150); b=nassr(b,800,1205,112)
    y,x=np.mgrid[:a.shape[0],:a.shape[1]]; k=np.zeros(a.shape[:2],'u1'); cv2.fillPoly(k,[np.int32([(0,0),(1120,0),(1120,880),(800,868),(772,930),(690,1072),(660,1062),(500,985),(440,900),(420,858),(0,880)])],1); sk=k>0; b[sk&(y<868),3]=0; c=a[...,:3].astype(int); gr=(c[...,1]>c[...,0]+8)
    hd=sk&(y<868); b[sk&~hd,:3]=(206,140,100); w('RN_2',b)
    for i in (0,3):
        p=ld3(f'S52_{i}'); q=yellow(p)
        if i==3:                                                                    # captain's band on his left arm
            Y,X=np.mgrid[:p.shape[0],:p.shape[1]]; r=(np.abs(q[...,:3].astype(int)-YEL).max(2)<95); bd=(Y+.12*X>470)&(Y+.12*X<600)&(q[...,3]>200)&(q[...,0]>90); q[bd,:3]=(28,70,176)
        w(f'RN_{i}',q)
    for i in (1,4):
        p=ld3(f'S52_{i}'); c=p[...,:3].astype(int); d=cv2.distanceTransform((p[...,3]>120).astype('u1'),cv2.DIST_L2,5); Y,X=np.mgrid[:p.shape[0],:p.shape[1]]; ln=(d>17)&(c[...,0]<222)&(Y<640); ln=cv2.dilate(ln.astype('u1'),np.ones((5,5)))>0; p[ln&(d>12),:3]=(236,176,132)             # back of the hand: no palm lines
        if i==4: bd=(Y>525)&(Y<625)&(p[...,3]>200)&(c.max(2)>90); p[bd,:3]=(246,246,244); e=((np.abs(Y-525)<5)|(np.abs(Y-625)<5))&(p[...,3]>200); p[e,:3]=(20,17,20)
        w(f'RN_{i}',p)
    for i,n in (('2','S30_2'),('3','S30_3'),('6','S30_6'),('10','S30_10'),('9','S30_9'),('1','S1_1'),('Y','S50_2'),('T','S50_0')):
        h=rd(n) if n[:3] in('S30','S1_') else ld3(n); y0=0; P=HP[i][0]; k=np.zeros(h.shape[:2],'u1'); cv2.fillPoly(k,[np.int32(P)],1); h[k==0]=0; c=h[...,:3].astype(int); Y,X=np.mgrid[:h.shape[0],:h.shape[1]]; nk=Y>HP[i][1][1]-240
        h[nk&(c[...,1]>c[...,0]+8)&(c[...,2]<120)]=0; h[nk&(c[...,0]-c[...,1]>70)&(c[...,1]<70)]=0
        if i=='1':                                                                  # the face of the wink film; he looks up at the giant
            for e,(cx,cy) in (([(547,423),(560,408),(575,399),(600,398),(613,408),(624,423),(600,433),(580,436),(560,431)],(571,409)),([(728,429),(742,410),(765,399),(786,400),(800,416),(807,427),(790,438),(770,438),(750,432)],(757,410))):
                m=np.zeros(h.shape[:2],'u1'); cv2.fillPoly(m,[np.int32(e)],1); q_=h.copy(); q_[m>0]=(250,248,244,255); cv2.circle(q_,(cx,cy),18,(28,19,16,255),-1,cv2.LINE_AA); cv2.circle(q_,(cx-5,cy-5),5,(245,245,245,255),-1,cv2.LINE_AA); h=np.where(m[...,None]>0,q_,h)
        if i=='1':                                                                  # worried: the inner ends of the brows go up, the mouth opens a little
            Y_,X_=np.mgrid[:h.shape[0],:h.shape[1]].astype('f4'); up_=sum(k_*np.exp(-((X_-x_)/46)**2-((Y_-y_)/30)**2) for x_,y_,k_ in ((628,378,24),(728,378,24),(520,372,-16),(808,362,-14))); h=cv2.remap(h,X_,(Y_+up_).astype('f4'),cv2.INTER_LINEAR); cv2.ellipse(h,(674,632),(50,21),0,0,360,(22,14,16,255),-1,cv2.LINE_AA); cv2.ellipse(h,(674,624),(38,8),0,0,360,(244,242,238,255),-1,cv2.LINE_AA)
        if i=='T':
            m=np.zeros(h.shape[:2],'f4'); cv2.fillPoly(m,[np.int32([(2196,640),(2222,735),(2150,852),(2040,898),(1960,882),(1925,810),(1914,752),(1950,742),(1990,762),(2058,752),(2098,800),(2150,770),(2172,690)])],1,cv2.LINE_AA); cv2.ellipse(m,(2008,794),(44,15),0,0,360,0,-1,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),1.6)*(h[...,3]>200)*(lum_(h)>90); h=put(h,[(m*.93,np.array([42,30,27.]))])
        n_,lb,st,_=cv2.connectedComponentsWithStats((h[...,3]>100).astype('u1')); h[lb!=1+st[1:,4].argmax()]=0; ys,xs=np.where(h[...,3]>0); o=(xs.min(),ys.min()); w(f'RH_{i}',h[ys.min():ys.max()+1,xs.min():xs.max()+1]); OFF[i]=[int(v) for v in o]
    import json; json.dump(OFF,open('cut/off.json','w'))
OFF={}; lum_=lambda a:a[...,:3].astype('f4')@np.array([.3,.59,.11],'f4')
_p=[(20,0),(560,0),(560,560),(515,655),(494,692),(440,768),(345,832),(292,850),(246,792),(222,742),(200,690),(20,640)]
HP={'1':([(300,0),(900,0),(900,560),(808,640),(790,800),(735,905),(643,1000),(530,900),(440,800),(425,620),(300,540)],(643,1000),1.06),**{k:(_p,(292,850),1.2) for k in ('2','3','6','10')},'9':([(100,0),(749,0),(749,480),(600,480),(548,600),(540,640),(500,690),(420,745),(325,783),(295,730),(292,640),(180,620),(100,500)],(325,783),1.22),
 'Y':([(1860,250),(2380,250),(2380,700),(2262,740),(2240,800),(2236,860),(2228,900),(2155,975),(2085,915),(2035,868),(1950,870),(1860,700)],(2155,975),1.27),'T':([(1840,250),(2350,250),(2350,700),(2242,745),(2232,840),(2225,900),(2145,985),(2070,940),(2015,903),(1950,885),(1870,650),(1840,450)],(2145,985),1.25)}
def quy():
    """the trunk with whole thighs and round knees under the shorts: he kneels, seen from the front. The knees rest on the grass at drawing y 2930"""
    b=cv2.imread('/tmp/ep79/cut/RN_2.png',-1)[...,[2,1,0,3]].copy(); h,w=b.shape[:2]; b=cv2.copyMakeBorder(b,0,140,0,0,cv2.BORDER_CONSTANT,value=0); c=b[...,:3].astype(int); Y,X=np.mgrid[:h+140,:w]; ye=(c[...,0]>150)&(c[...,1]>120)&(c[...,2]<110)&(b[...,3]>120); ye=cv2.morphologyEx(ye.astype('u1'),cv2.MORPH_OPEN,np.ones((9,9),'u1')); n_,lb,st,_=cv2.connectedComponentsWithStats(ye); ye=np.isin(lb,1+np.where(st[1:,4]>20000)[0]).astype('u1'); keep=cv2.dilate(ye,np.ones((45,45),'u1'))>0; b[(Y>2440)&~keep]=0; k=np.zeros_like(b); o=(17,15,19,255)
    for x0,x1,kx,sg in ((197,520,352,-1),(676,985,832,1)):
        cv2.ellipse(k,(kx+sg*150,2872),(128,58),0,0,360,o,-1,cv2.LINE_AA); cv2.ellipse(k,(kx+sg*150,2872),(116,46),0,0,360,(240,200,36,255),-1,cv2.LINE_AA)
        def leg(g): t=np.linspace(0,1,30); l=x0+(kx-122-x0)*t**1.5; r=x1+(kx+122-x1)*t**1.5; y=2420+t*400; a=np.linspace(np.pi,0,30); return np.int32(np.vstack([np.stack([l-g,y],1),np.stack([kx+(122+g)*np.cos(a),2820+(100+g)*np.sin(a)],1),np.stack([r+g,y],1)[::-1]]))
        cv2.fillPoly(k,[leg(13)],o,cv2.LINE_AA); T=np.zeros(k.shape[:2],'u1'); cv2.fillPoly(T,[leg(0)],255,cv2.LINE_AA); m=T[...,None]/255.; sk=np.full(k.shape[:2]+(3,),(236,172,128),float); sh=np.clip((kx-62-X+22*np.sin(Y/90.))/16,0,1)[...,None]; sk=sk*(1-sh)+np.array([206,138,98.])*sh; sd=np.clip((2620-Y)/90.,0,1)[...,None]*.25; sk*=1-sd; k[...,:3]=(k[...,:3]*(1-m)+sk*m).astype('u1')
        for a0,a1,rx,ry,cy in ((200,300,66,58,2796),(30,120,60,52,2800)): cv2.ellipse(k,(kx,cy),(rx,ry),0,a0,a1,(176,112,76,255),8,cv2.LINE_AA)
    a=b[...,3:]/255.; k[...,:3]=(k[...,:3]*(1-a)+b[...,:3]*a).astype('u1'); k[...,3]=np.maximum(k[...,3],b[...,3]); return k
CUI=.60                                                                                  # he bends over: chest and shorts look shorter from the front
def gap_(b,k=CUI,y0=1080,y1=2440):
    h,w=b.shape[:2]; n=int((y1-y0)*k); m=cv2.resize(b[y0:y1],(w,n),interpolation=cv2.INTER_AREA); return np.vstack([b[:y0],m,b[y1:]])
def dung_():
    """trunk stooping on whole legs with socks and boots"""
    b=quy(); b[2700:]=0; b=cv2.copyMakeBorder(b,0,900,0,0,cv2.BORDER_CONSTANT,value=0); k=np.zeros_like(b); o=(17,15,19,255); T=lambda P,g=0:np.int32(P)
    for x0,x1,ax,sg in ((197,520,330,-1),(676,985,858,1)):
        kx=(x0+x1)/2-sg*4
        def seg(P,c,w=13): cv2.polylines(k,[np.int32(P)],True,o,2*w,cv2.LINE_AA); cv2.fillPoly(k,[np.int32(P)],c,cv2.LINE_AA)
        seg([(ax-96,3440),(ax+96,3440),(ax+110+max(0,sg)*60,3530),(ax+100+max(0,sg)*70,3575),(ax-100+min(0,sg)*70,3575),(ax-110+min(0,sg)*60,3530)],(250,122,40,255))
        seg([(x0,2420),(x1,2420),(kx+118,2860),(kx+108,3000),(kx-108,3000),(kx-118,2860)],(236,172,128,255)); cv2.ellipse(k,(int(kx),2850),(62,54),0,30,150,(176,112,76,255),8,cv2.LINE_AA)
        seg([(kx-112,2960),(kx+112,2960),(kx+122,3130),(ax+78,3460),(ax-78,3460),(kx-122,3130)],(250,217,40,255))
    a=b[...,3:]/255.; k[...,:3]=(k[...,:3]*(1-a)+b[...,:3]*a).astype('u1'); k[...,3]=np.maximum(k[...,3],b[...,3]); return k
def tay(n,X,Y,duoi=0):
    """angles that bring the middle of the hand to (X,Y), drawing pixels from the notch of the collar; the elbow points outwards"""
    from loose import S,q; P0=np.array([680,1080.]); o=q(S[n],2)-P0; d=np.array([X,Y],float)-o; l1,l2=639.,900.; r=np.clip(np.hypot(*d),300,l1+l2-5); sg=1 if n=='L' else -1; th=np.degrees(np.arctan2(-d[0]*sg,d[1]))%360; a=np.degrees(np.arccos((l1*l1+r*r-l2*l2)/(2*l1*r))); u=th+a if duoi else th-a; e=np.array([-sg*np.sin(np.radians(u)),np.cos(np.radians(u))])*l1; v=d-e; f=np.degrees(np.arctan2(-v[0]*sg,v[1]))%360; return u,f
HP['YV']=HP['YK']=HP['Y']; HP['TV']=HP['TK']=HP['T']; HP['V']=HP['K']=HP['J']=HP['N']=HP['1']                                                            # joy and tears, painted on the same face (mat.py)
class Ron:
    AT=np.array([660+70,1090-110.])
    def __init__(s,band=True,tape=True):
        import loose; loose.ld=lambda n:cv2.imread(f'/tmp/ep79/cut/{n}.png',-1)[...,[2,1,0,3]].copy(); s.L=loose.Loose('RN',(233,165,118)); s.L.skin=(238,178,133); s.H={}; import json; off=json.load(open('/tmp/ep79/cut/off.json')); off['N']=off['1']
        for i,(_,n,k) in HP.items(): s.H[i]=(Sp(cv2.imread(f"/tmp/ep79/cut/RH_{'1' if i=='N' else i}.png",-1)[...,[2,1,0,3]],np.array(off[i])-np.array(n)-np.array([70,-110.])/k),k)
        b=cv2.imread('/tmp/ep79/cut/RN_2.png',-1)[...,[2,1,0,3]].copy(); m=np.zeros(b.shape[:2],'u1'); cv2.fillPoly(m,[np.int32(np.array([(-.58,-.64),(0,-.78),(.58,-.64),(.58,.18),(0,.83),(-.58,.18)])*112+[800,1205])],255,cv2.LINE_AA); b[...,3]=np.minimum(b[...,3],m); s.hh=Sp(b,(-680,-1080))   # the crest, never under a sleeve
        im=cv2.imread('/tmp/ep79/cut/RH_YV.png',-1)[...,[2,1,0,3]]; _,n,k=HP['YV']; s.H['YV']=(Sp(im[:,::-1].copy(),np.array([n[0]-off['YV'][0]-im.shape[1],off['YV'][1]-n[1]])-np.array([70,-110.])/k),k)   # he looks at Ronaldo
        from loose import q as q_,FE as fe_; s.nam=False; s.FF={n:Sp(loose.ld(f'RN_{i}F'),-q_(fe_[n],i)) for n,i in (('L',1),('R',4))}     # fists
        s.goi=Sp(quy(),(0,0)); s.cui=Sp(gap_(quy()),(0,0)); s.khom=Sp(gap_(dung_(),.78),(0,0)); s.bare=s.L.U['R']
        if not band: a=yellow(ld3('S52_3')); from loose import q,AS; s.L.U['R']=Sp(a,-q(AS['R'],3))
    def __call__(s,F,z,x,y,ang,face=2,rot=0.,tilt=0.,front='LR',flip=False,sx=1.,mid=False,quy_=None,ha=0.,bep=1.):
        """x,y = the notch of the collar on the screen; z screen pixels per drawing pixel"""
        L=s.L; P0=np.array([680,1080.]); c,g=np.cos(rot),np.sin(rot); at=lambda p:np.array([x,y])+z*np.array([c*(p[0]-P0[0])-g*(p[1]-P0[1]),g*(p[0]-P0[0])+c*(p[1]-P0[1])])
        from loose import q as Q; bot=(P0/4+[520,30]); bk=[n for n in 'LR' if n not in front and n in ang] if not mid else []
        class _S: pass
        B=L.B; O=L.__call__
        # body and back arms, then the head, then the front arms
        if bk: L(F,z,x,y,ang,rot=rot,bot=bot,back=tuple(bk)) if False else None
        s._arms(F,z,x,y,ang,rot,bk); o=at((0,0)); draw(F,getattr(s,quy_) if quy_ else B[0],z,o[0],o[1],rot=rot); h=at(s.AT+np.array([0,ha]))
        if mid: s._arms(F,z,x,y,ang,rot,'LR'); front=''                               # hands on the back of his head: arms over the shirt, under the head
        draw(F,s.H[str(face)][0],z*s.H[str(face)][1],h[0],h[1],rot=rot+tilt); s._arms(F,z,x,y,ang,rot,[n for n in front])
    def _vai(s,F,G0,o,z):
        """where sleeve and shirt overlap the drawn edge of the sleeve disappears; the outline round both stays"""
        r=int(250*z); x0,y0=int(o[0])-r,int(o[1])-r; sl=(slice(max(0,y0),max(0,min(F.shape[0],y0+2*r))),slice(max(0,x0),max(0,min(F.shape[1],x0+2*r)))); a,g=F[sl],G0[sl]
        if a.size==0: return
        ye=lambda q:(q[...,0]>185)&(q[...,1]>140)&(q[...,2]<120); e=max(3,int(34*z))|1; sh=cv2.morphologyEx(ye(g).astype('u1'),cv2.MORPH_CLOSE,np.ones((e,e),'u1')); sh=cv2.erode(sh,np.ones((max(3,int(20*z)),)*2,'u1'))
        yy,xx=np.mgrid[sl[0].start:sl[0].start+a.shape[0],sl[1].start:sl[1].start+a.shape[1]]; d=np.hypot(xx-o[0],yy-o[1])/z; new=(np.abs(a.astype(int)-g).max(2)>8); lum=a@np.array([.3,.59,.11]); m=(sh>0)&new&(lum<150)&~((a[...,2]>120)&(a[...,0]<90))&(d<240)&(cv2.dilate(((a[...,2]>70)&(a[...,2].astype(int)>a[...,0]+40)).astype('u1'),np.ones((max(3,int(30*z)),)*2,'u1'))==0); m=cv2.dilate(m.astype('u1'),np.ones((3,3),'u1')); m=cv2.GaussianBlur((m&sh).astype('f4'),(0,0),max(.6,3*z))[...,None]; m=np.clip(m*1.5,0,1); a[:]=(a*(1-m)+np.array([250,217,40.])*m).astype('u1')
    def _arms(s,F,z,x,y,ang,rot,which):
        from loose import S,AS,AE,FE,FH,D,q; L=s.L; P0=np.array([680,1080.]); c,g=np.cos(rot),np.sin(rot)
        for ps in (0,1):
          if ps and len(which): draw(F,s.hh,z,x,y,rot=rot)
          for n in which:
            p=q(S[n],2)-P0; o=np.array([x,y])+z*np.array([c*p[0]-g*p[1],g*p[0]+c*p[1]]); sg=1 if n=='L' else -1; u,f=[a*D for a in ang[n]]; d0=np.array(AE[n],float)-AS[n]; l=4*np.hypot(*d0); a0=np.arctan2(d0[1],d0[0]); a1=np.pi/2+sg*u+rot; e=o+z*l*np.array([np.cos(a1),np.sin(a1)]); h0=np.array(FH[n],float)-FE[n]; b0=np.arctan2(h0[1],h0[0]); b1=np.pi/2+sg*f+rot
            if not ps: G0=F.copy(); draw(F,L.U[n],z,o[0],o[1],rot=a1-a0); s._vai(F,G0,o,z); continue
            draw(F,(s.FF if s.nam else L.F)[n],z,e[0],e[1],rot=b1-b0); v=np.array([np.cos(b1),np.sin(b1)]); w=np.array([np.cos(a1),np.sin(a1)]); P=[tuple(int(i) for i in np.rint(p)) for p in (e-w*z*80,e+w*z*8,e+v*z*112)]
            for p,k in zip(P[:2],P[1:]): cv2.line(F,p,k,L.skin,int(z*4*46),cv2.LINE_AA)
if __name__=='__main__':
    make(); R=Ron(); T=Ron(False); L=[]
    for face,a,r,ti in ((2,dict(L=(20,12),R=(20,12)),0,0),(10,dict(L=(142,238),R=(146,238)),0,.1),(9,dict(L=(8,213),R=(6,211)),0,-.25),('T',dict(L=(60,95),R=(20,12)),0.2,0),('Y',dict(L=(20,12),R=(60,95)),-.2,0),(9,dict(L=(15,25),R=(15,25)),.06,.2),(6,dict(L=(25,150),R=(20,12)),0,0)):
        F=np.full((1920,1080,3),(150,170,200),'u1'); (T if face in ('T','Y') else R)(F,.55,540,1000,a,face,r,ti); L.append(cv2.resize(F[200:1700],(400,556),interpolation=3))
    cv2.imwrite('/tmp/b.jpg',np.hstack(L)[...,::-1])
