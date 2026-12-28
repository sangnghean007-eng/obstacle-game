"""Sewing the puppets: no joint line may show. The outline is taken off every piece round its joints, all pieces are laid down together, and ONE new outline is drawn round the whole man.
  P = khau('rooney-mu-8')    pieces without joint outlines;    L = To(F,x,y,size) -> L.put(piece...) ... L.ink(width) puts the finished man on F"""
import os,numpy as np,cv2
from eng import Sp,ss
from roi import cast,J,UP,THI,_l,SHEET,_C
from roi import K,_cap
INK=np.array([17,15,19]); INKF=INK.astype('f4'); BAND=27; _S={}
lum=lambda a:a[...,:3].astype('f4')@np.float32([.3,.59,.11])
def _near(a,bad,soft=5,src=None):
    """every bad pixel takes the colour of the nearest good one (src = where colours may be taken from)"""
    g=~bad if src is None else src&~bad
    if not bad.any() or not g.any(): return a
    _,lb=cv2.distanceTransformWithLabels((~g).astype('u1'),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); t=np.zeros((lb.max()+1,3),'u1'); t[lb[g]]=a[...,:3][g]; f=t[lb]; f=cv2.GaussianBlur(f,(0,0),soft); o=a.copy(); o[...,:3][bad]=f[bad]; return o
def _depth(a): return cv2.distanceTransform(cv2.copyMakeBorder((a[...,3]>127).astype('u1'),1,1,1,1,cv2.BORDER_CONSTANT,value=0),cv2.DIST_L2,5)[1:-1,1:-1]
def _open(a,cs,lines=()):
    """take the outline off inside circles cs [(x,y,r)]; it thins out over the next third. lines: circles where drawn creases go too"""
    d=_depth(a); Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; q=np.full(d.shape,-1.,'f4')
    for x,y,r in cs: q=np.maximum(q,1-np.clip((np.hypot(X-x,Y-y)-r)/(.34*r),0,1))
    bad=(d<BAND)&(d>=BAND*(1-q))&(q>0); bad|=(d<BAND)&(q>=1)
    for x,y,r in lines: m=(np.hypot(X-x,Y-y)<r)&(d>0); k=lum(a); med=np.median(k[m&(d>BAND)]); e=cv2.dilate(((k<med-38)&m).astype('u1'),np.ones((9,9)))>0; bad|=e&m
    al=a[...,3].copy(); o=a.copy(); o[al<128,:3]=0; bad|=(al<128); o=_near(o,bad,5,(d>=BAND)&(lum(a)>(75 if np.median(lum(a)[d>BAND])>75 else -1))); o[...,3]=al; return o
def _fringe(a):
    """bits of the pale blue drawing paper left on the edge"""
    d=_depth(a); c=a[...,:3].astype(int); m=(d<13)&(a[...,3]>0)&(c[...,2]>c[...,0]+9)&(lum(a)>120); o=a.copy(); o[...,:3][m]=INK; return o
def _smooth(a,s=8,y1=10**6):
    """an edge without steps"""
    p=cv2.copyMakeBorder(a[...,3],30,30,30,30,cv2.BORDER_CONSTANT,value=0).astype('f4'); b=np.clip((cv2.GaussianBlur(p,(0,0),s)-127)*s/1.8+127,0,255)[30:-30,30:-30]; o=_near(a,a[...,3]<200,1); y=np.arange(a.shape[0])[:,None]; o[...,3]=np.where(y<y1,b,a[...,3]).astype('u1'); return o
def _tidy(a,y0):
    """loose ends of laces"""
    k=cv2.morphologyEx(a[...,3],cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27))); o=a.copy(); o[y0:,:,3]=np.minimum(a[y0:,:,3],k[y0:]); return o
# ---------- the same man in the shirt of one match: name -> (sheet of, what changes)
BIEN={'ronaldo-fulham-2006':'ronaldo-mu-7','rooney-fulham-2006':'rooney-mu-8','queudrue-fulham-4':'pearce-fulham-19',
      'christanval-fulham-5':'pearce-fulham-19','saha-fulham-2006':'rooney-mu-8','scholes-fulham-2006':'rooney-mu-8'}
MU06=('ronaldo-fulham-2006','rooney-fulham-2006','saha-fulham-2006','scholes-fulham-2006')
DA={'christanval':(124,82,60),'saha':(134,88,64)}; TOC_={'christanval':(34,28,27),'saha':(30,25,24),'scholes':(176,92,44)}          # skin and hair where they differ from the sheet
for a_,b_ in BIEN.items(): SHEET[a_]=SHEET[b_]
WHITE=(244,244,242); YB=466                                                      # height of the armband on the upper arm
def _long(a,i,who):
    """long sleeve: skin and short cuff become shirt, white cuff at the wrist; black armband (match photos of 20 Aug 2006: Ronaldo left arm, Rooney right arm)"""
    h,w=a.shape[:2]; Y,X=np.mgrid[:h,:w]; d=_depth(a); red=np.array([206,30,38.]); o=a.copy(); y0,y1=dict([(2,(300,9999)),(4,(290,9999)),(3,(-1,560)),(5,(-1,600))])[i]; m=(Y>y0)&(Y<y1)&(d>17); f=np.clip((Y-y0)/70.,0,1)[...,None] if y0>0 else 1.
    row=np.array([np.where(a[y,:,3]>127)[0][[0,-1]] if (a[y,:,3]>127).any() else (0,w) for y in range(h)]); u=(X-row[:,:1])/np.maximum(1,row[:,1:]-row[:,:1]); sh=1-.24*ss(.32,.12,u)-.0*u; c=red*sh[...,None]
    if i in(2,4): keep=a[...,:3].astype(float); isred=(keep[...,0]-keep[...,1]>95)&(keep[...,1]<85); f=np.where(isred[...,None],f,1.); c=keep*(1-f)+c*f
    o[...,:3]=np.where(m[...,None],c,o[...,:3]).astype('u1')
    if i in(3,5):
        k=(Y>=y1)&(Y<y1+44)&(d>17); o[...,:3][k]=WHITE; k=((np.abs(Y-y1)<5)|(np.abs(Y-y1-46)<6))&(d>0); o[...,:3][k]=INK
    else:
        q=(Y<430)&(d>17)&((a[...,1]>75)|(lum(a)<34)); o=_near(o,cv2.dilate(q.astype('u1'),np.ones((15,15)))>0,4,(d>30)&(np.abs(o[...,0].astype(int)-200)<30)&(o[...,1]<60))      # the maker's logo and seams near the joint
    o[...,3]=a[...,3]; return o
def _marks(a,band):
    """the league's sleeve badge and the black armband, put on last so that no clean-up of the joints eats them"""
    h,w=a.shape[:2]; o=a.copy(); X=np.where(a[270,:,3]>127)[0]; x_=int(X.mean())
    if band: o[YB:YB+64,:,:3]=(24,24,28)
    cv2.rectangle(o,(x_-34,232),(x_+34,312),(*WHITE,255),-1); cv2.circle(o,(x_,264),20,(28,36,92,255),-1,cv2.LINE_AA); cv2.line(o,(x_-24,298),(x_+24,298),(28,36,92,255),8); o[...,3]=a[...,3]; return o
def _curls(a):
    """Ronaldo's hair of August 2006: dark wet curls down over the neck"""
    P_=[(38,300,52),(30,360,46),(52,408,48),(98,424,46),(142,412,42),(170,376,34),(64,462,40),(112,474,36),(150,456,30),(40,430,34)]; pad=40; o=cv2.copyMakeBorder(a,0,0,pad,0,cv2.BORDER_CONSTANT,value=0)
    for g,c in ((13,(17,15,19,255)),(0,(44,33,28,255))): [cv2.circle(o,(x+pad,y),r+g-4,c,-1,cv2.LINE_AA) for x,y,r in P_]
    for x,y,r in P_: cv2.ellipse(o,(x+pad,y),(int(r*.55),int(r*.6)),0,150,320,(92,68,52,255),6,cv2.LINE_AA)
    for x,y,r in ((150,70,60),(230,60,56),(95,130,56),(180,140,54),(270,110,46),(110,220,52),(190,230,48)): cv2.ellipse(o,(x+pad,y),(int(r*.6),int(r*.5)),20,160,330,(92,68,52,255),6,cv2.LINE_AA)
    return o,pad
def _rooney(a):
    """Rooney's hair of August 2006: short, darker brown, a little fuller, high forehead kept"""
    p=44; a=cv2.copyMakeBorder(a,p,0,p,0,cv2.BORDER_CONSTANT,value=0); h,w=a.shape[:2]; Y,X=np.mgrid[:h,:w]; c=a[...,:3].astype(float); m=(a[...,3]>127)&(c[...,0]-c[...,2]>22)&(c[...,0]<172)&(c[...,0]>78)&(c[...,1]<c[...,0]*.93)&(Y<p+385)&(X<p+345)
    n,lb,st,_=cv2.connectedComponentsWithStats(m.astype('u1')); m=lb==1+int(st[1:,4].argmax()); m=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_CLOSE,np.ones((9,9)))>0; c[m]=c[m]*np.array([.70,.60,.55]); a[...,:3]=c.astype('u1'); q=np.array([76,50,35.])
    top=np.zeros((h,w),'u1'); g=np.random.default_rng(3); ct=max(cv2.findContours(((a[...,3]>127)&(Y<p+330)).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0]
    M=ct.mean(0); ct=ct[(ct[:,1]<p+300)&((ct[:,0]<p+200)|(ct[:,1]<p+66))&(ct[:,0]<p+330)]
    for i in range(0,len(ct),7):
        x,y=ct[i]; v=ct[i]-M; v=v/np.hypot(*v); t=np.array([-v[1],v[0]]); L=g.uniform(9,21); e=ct[i]+v*L+t*g.uniform(-4,14); cv2.fillPoly(top,[np.int32([ct[i]-t*13-v*14,e,ct[i]+t*13-v*14])],255)
    ol=cv2.dilate(top,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))); o=np.zeros_like(a); o[ol>0]=(*INK,255); o[top>0]=(*q.astype(int),255); inside=(top>0)&(Y<p+330); f=a[...,3:]/255.; o=(np.dstack([a[...,:3]*f+o[...,:3]*(1-f),np.maximum(a[...,3],o[...,3])])).astype('u1'); o[...,:3][inside&(lum(o)<48)]=q.astype('u1'); return o,p
MIENG={'rooney-fulham-2006':(394,431,434),'rooney-mu-8':(350,387,390),'brown-fulham':(344,410,386),'pearce-fulham-19':(344,410,386),'queudrue-fulham-4':(344,410,386),'christanval-fulham-5':(344,410,386),'saha-fulham-2006':(394,431,434),'scholes-fulham-2006':(394,431,434)}   # corner of the mouth, its line, the lips
def _mieng(a,o,m):
    """the same face breathing hard: the jaw swings down o (0..1) and back, the mouth opens (dark, upper teeth), the cheek stretches softly"""
    xc,ym,xl=m; h,w=a.shape[:2]; a=cv2.copyMakeBorder(a,0,60,0,0,cv2.BORDER_CONSTANT,value=0); Y,X=np.mgrid[:h+60,:w].astype('f4'); jx=ss(xc-95,xl,X)*(X>xc-95); D=46*o*jx; front=X>=xc
    neck=1-ss(xc-60,xc-120,X)*0; vy=np.where(front,D,D*ss(ym-60,ym+60,Y)); low=Y-vy>=ym; U=X+10*o*jx*np.where(front,low,ss(ym-60,ym+40,Y)); src=np.where(front&~low,np.minimum(Y,ym),Y-vy); b=cv2.remap(a,U,src.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    d=lambda x:46*o*float(ss(xc-95,xl,x)); P=np.array([(xc,ym+d(xc)*.5),(xc+12,ym-3),(xl-2,ym-5),(xl-4,ym+4),(xl-12,ym+d(xl)*.55),(xl-10*o-2,ym+d(xl)-2),(xc+14,ym+d(xc+14)+3)],float)
    gap=(front&(Y>=ym)&(Y<ym+D+1)); b[gap]=0; pt=np.int32(P*16); cv2.fillPoly(b,[pt],(92,22,26,255),cv2.LINE_AA,4); t=np.array([(xc+14,ym-2),(xl-6,ym-3),(xl-8,ym+3+10*o),(xc+16,ym+2+6*o)]); cv2.fillPoly(b,[np.int32(t*16)],(250,248,240,255),cv2.LINE_AA,4); hole=(b[...,3]<128)&gap&(X<xl-14); b[hole]=(92,22,26,255); cv2.polylines(b,[pt],True,(17,15,19,255),7,cv2.LINE_AA,4); return b
def _name_do(a,name,num):
    """another name and number on the red shirt"""
    from PIL import Image,ImageDraw,ImageFont
    h,w=a.shape[:2]; Y,X=np.mgrid[:h,:w]; dp=_depth(a); m=(a[...,1]>95)&(dp>24)&(Y>270)&(Y<1010)&(X>90)&(X<640); n,lb,st,_=cv2.connectedComponentsWithStats(m.astype('u1')); m=np.isin(lb,[q for q in range(1,n) if st[q,4]>700 and st[q,3]<520 and not (st[q,3]>330 and st[q,2]<60)]); a=_near(a,cv2.dilate(m.astype('u1'),np.ones((19,19)))>0,6)
    im=Image.new('L',(w,h),0); F_='/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'; f=ImageFont.truetype(F_,int(165*min(1,6/len(name)))); cx,R0=345,760; adv=[f.getlength(c)+4 for c in name]; a0=-sum(adv)/2
    for c,v in zip(name,adv): an=(a0+v/2)/R0; g=Image.new('L',(260,260),0); ImageDraw.Draw(g).text((130,130),c,255,f,anchor='mm'); g=g.rotate(-np.degrees(an),Image.BICUBIC); im.paste(255,(int(cx+R0*np.sin(an)-130),int(365+R0*(1-np.cos(an))-130)),g); a0+=v
    ImageDraw.Draw(im).text((345,690),num,255,ImageFont.truetype(F_,560 if len(num)<2 else 470),anchor='mm'); q=np.array(im)[...,None]/255.; a=a.copy(); a[...,:3]=(a[...,:3]*(1-q)+np.array([250,250,248])*q).astype('u1'); return a
def _da(a,to):
    """another colour of skin, light and shade kept"""
    c=a[...,:3].astype(float); r,g,b=c[...,0],c[...,1],c[...,2]; m=(r-g>22)&(r-g<92)&(r-b>32)&(r-b<122)&(r>92)&(a[...,3]>0); m=cv2.GaussianBlur(cv2.morphologyEx(m.astype('u1'),cv2.MORPH_CLOSE,np.ones((5,5),'u1')).astype('f4'),(0,0),1.2)[...,None]; t=(lum(a)/188.)[...,None]; n=np.clip(np.array(to)*np.clip(t,.35,1.25),0,255); o=a.copy(); o[...,:3]=(c*(1-m)+n*m).astype('u1'); return o
def _name(a,name,num):
    from PIL import Image,ImageDraw,ImageFont
    h,w=a.shape[:2]; Y,X=np.mgrid[:h,:w]; k=lum(a); m=(Y>290)&(Y<960)&(X>70)&(X<700)&(k<200)&~((X>640)&(Y<420)); dp=_depth(a); nn,lb,st_,_c=cv2.connectedComponentsWithStats((m&(dp>14)).astype('u1')); ok=[q for q in range(1,nn) if st_[q,4]>900 and (dp[lb==q].min()>26 or (130<_c[q][0]<600 and 470<_c[q][1]<930))]; m=np.isin(lb,ok); m=cv2.dilate(m.astype('u1'),np.ones((13,13)))>0; m&=(_depth(a)>24); a=a.copy(); a[...,:3][m]=(252,252,253); im=Image.new('L',(w,h),0); F_='/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'; f=ImageFont.truetype(F_,int(165*min(1,5.5/len(name)))); cx,R0=350,760; adv=[f.getlength(c)+4 for c in name]; a0=-sum(adv)/2
    for c,v in zip(name,adv): an=(a0+v/2)/R0; g=Image.new('L',(260,260),0); ImageDraw.Draw(g).text((130,130),c,255,f,anchor='mm'); g=g.rotate(-np.degrees(an),Image.BICUBIC); im.paste(255,(int(cx+R0*np.sin(an)-130),int(365+R0*(1-np.cos(an))-130)),g); a0+=v
    ImageDraw.Draw(im).text((345,690),num,255,ImageFont.truetype(F_,560),anchor='mm'); q=np.array(im)[...,None]/255.; a[...,:3]=(a[...,:3]*(1-q)+np.array([22,20,20])*q).astype('u1'); return a
# ---------- everybody's own body. Lengths and widths in centimetres on the real man; thighs, knees, calves and shorts were read off match photos of 20 Aug 2006 with the ball (22 cm) as the ruler
# dui: hip to knee, cang: knee to ankle, ong: leg of the shorts, bap: bare thigh under the shorts, goi: knee, chan: calf;  vai, eo, mong: shoulders, waist, seat against the drawn trunk;  tay: arm thickness, dau: head
VOC={'rooney':dict(cao=1.76,dui=38.5,cang=40.0,ong=26.5,bap=21.7,goi=15.0,chan=15.1,vai=1.05,eo=1.13,mong=1.10,tay=1.13,dau=.97),      # 1.76 m, 78 kg: short legs, heavy thighs, barrel trunk
     'ronaldo':dict(cao=1.85,dui=43.5,cang=44.5,ong=25.0,bap=19.9,goi=13.7,chan=13.4,vai=1.00,eo=.95,mong=.98,tay=1.00,dau=.90),      # long legs, narrow waist
     'brown':dict(cao=1.75,dui=40.0,cang=41.0,ong=23.5,bap=18.0,goi=12.7,chan=12.4,vai=.92,eo=.92,mong=.95,tay=.92,dau=.96),         # 1.75 m, 66 kg: slight
     'pearce':dict(cao=1.91,dui=44.0,cang=45.0,ong=27.5,bap=22.0,goi=15.0,chan=15.1,vai=1.05,eo=1.10,mong=1.05,tay=1.10,dau=.90),     # 1.91 m, 91 kg: tall and heavy
     'queudrue':dict(cao=1.83,dui=42.0,cang=43.0,ong=25.5,bap=20.4,goi=14.0,chan=14.0,vai=.98,eo=1.00,mong=1.00,tay=1.00,dau=.93),   # 1.83 m, 77 kg
     'christanval':dict(cao=1.85,dui=43.5,cang=45.0,ong=24.5,bap=18.4,goi=13.2,chan=12.4,vai=.96,eo=.93,mong=.97,tay=.94,dau=.90),   # 1.85 m, 73 kg: long and lean (widths estimated from the weight)
     'saha':dict(cao=1.83,dui=43.0,cang=44.0,ong=25.0,bap=19.4,goi=13.6,chan=13.0,vai=1.00,eo=.98,mong=1.02,tay=1.02,dau=.92),       # 1.83 m, 75 kg (estimated the same way)
     'scholes':dict(cao=1.70,dui=38.0,cang=39.0,ong=24.0,bap=18.6,goi=13.4,chan=12.8,vai=.95,eo=1.00,mong=1.00,tay=.98,dau=.98)}     # 1.70 m, 72 kg (estimated the same way)
from roi import SHR,SHL
def vuc(who):
    """the skeleton of this man in drawing units (3428 = his height): J, UP, THI, SHR, SHL and the stretch of each piece"""
    from types import SimpleNamespace as N
    b=VOC.get(who.split('-')[0]) if 'anh' not in who and 'bdn' not in who else None
    if b is None: return N(J=J,THI=THI,SHR=SHR,SHL=SHL,kt=1.,kd=1.,kc=1.,b=None,vai=1.)
    u=19.044/(b['cao']/1.80); kd=b['dui']*u/THI[1]; kc=b['cang']*u/773; kt=(3428-215-(b['dui']+b['cang'])*u-500*b['dau'])/1290
    j={k:np.array([v[0]*(b['vai'] if k in('RS','LS') else b['mong'] if k in('RH','LH') else 1),v[1]*kt]) for k,v in J.items()}
    return N(J=j,THI=THI*[1,kd],SHR=SHR*[1,kc],SHL=SHL*[1,kc],kt=kt,kd=kd,kc=kc,b=b,vai=b['vai'],u=u)
def _nan(a,pv,ys,ks,yk,bone):
    """stretch one piece: rows move by the table yk [(old y, new y)] measured from the pivot, widths grow by ks at the old rows ys, about the bone line"""
    h,w=a.shape[:2]; px,py=pv; o_=np.array([q[0] for q in yk],float); n_=np.array([q[1] for q in yk],float); f=lambda v:np.interp(v,o_,n_)+np.minimum(v-o_[0],0)+np.maximum(v-o_[-1],0)
    ty,by=f(-py),f(h-py); r=np.arange(int(np.floor(ty)),int(np.ceil(by))).astype(float); src=np.interp(r,n_,o_)+np.minimum(r-n_[0],0)+np.maximum(r-n_[-1],0)
    from scipy.interpolate import PchipInterpolator as Pc
    k=Pc(ys,ks)(np.clip(src,ys[0],ys[-1])); m=int(max(0,(max(ks)-1)*w))+4; X=np.arange(w+2*m)-m-px; c=bone*np.clip(src,0,None)
    U=((X[None]-c[:,None])/k[:,None]+c[:,None]+px).astype('f4'); V=np.repeat((src+py)[:,None],w+2*m,1).astype('f4'); f_=a[...,3:]/255.; b=np.dstack([a[...,:3]*f_,a[...,3]]).astype('f4')
    b=cv2.remap(b,U,V,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0); q=b[...,3:]; b[...,:3]=np.where(q>0,b[...,:3]*255/np.maximum(q,1),0); return np.clip(b+.5,0,255).astype('u1'),np.array([px+m,-r[0]],float)
def _than(O,pv,who):
    """O: the sewn pieces of the common drawing -> the same pieces with this man's body"""
    g=vuc(who); b=g.b
    if b is None: return
    w=lambda cm,now:cm/now*g.u/19.044
    kn=w(b['goi'],11.9)
    for k,f,hem in(('th',1.,1.),('thF',1.07,1.10)): O[k],pv[k]=_nan(O[k],pv[k],[-180,-20,380,470,560,640,760],[1.,f*w(b['ong'],22.),f*w(b['ong'],20.2),w(b['bap'],15.3),w(.45*b['bap']+.55*b['goi'],13.0),kn,kn],[(0,0),(430,430*g.kd*hem),(640,640*g.kd)],-12/640)      # the far leg of the shorts a little longer and wider: it shows as soon as that thigh comes forward
    for k in('RSh','LSh'): O[k],pv[k]=_nan(O[k],pv[k],[-110,60,250,420,640,740,800],[kn,kn,w(b['chan'],12.6),w(b['chan'],12.4),1+.5*(w(b['chan'],12.6)-1),1.,1.],[(0,0),(720,720+773*(g.kc-1))],(-27 if k=='RSh' else -15)/773)
    for k in('trunk','ten'):
        if k in O: O[k],pv[k]=_nan(O[k],pv[k],[-1290,-1010,-620,-330,0,200],[1+.4*(b['vai']-1),b['vai'],b['eo'],b['eo'],b['mong'],b['mong']],[(-1290,-1290*g.kt),(0,0)],0.)
    for k in('RU','LU'): O[k],pv[k]=_nan(O[k],pv[k],[-90,600],[b['tay']]*2,[(0,0),(1,1)],0.)
    for k in('RF','LF'): O[k],pv[k]=_nan(O[k],pv[k],[-60,300,480,700],[b['tay'],b['tay'],1+.4*(b['tay']-1),1.],[(0,0),(1,1)],0.)
    for k in list(O):
        if k in('head','gay') or k[:2]=='mo': z=b['dau']; a=O[k]; f=a[...,3:]/255.; q=cv2.resize(np.dstack([a[...,:3]*f,a[...,3]]).astype('f4'),None,fx=z,fy=z,interpolation=cv2.INTER_AREA); q[...,:3]=q[...,:3]*255/np.maximum(q[...,3:],1); O[k]=np.clip(q+.5,0,255).astype('u1'); pv[k]=np.array(pv[k],float)*z
def khau(who,marks=True):
    if (who,marks) in _S: return _S[who,marks]
    import hashlib,pickle,tempfile; cp_=os.path.join(tempfile.gettempdir(),'khau-%s-%d-%s.pkl'%(who,marks,hashlib.md5(open(os.path.abspath(__file__),'rb').read()).hexdigest()[:10]))                     # sewing takes seconds: kept until this file changes
    if os.path.exists(cp_): _S[who,marks]={k:(Sp(a,o),p) for k,(a,o,p) in pickle.load(open(cp_,'rb')).items()}; return _S[who,marks]
    P=cast(who); raw=lambda i:_l(SHEET[who],i); pv={k:v[1] for k,v in P.items()}; far=who.split('-')[0] in('lampard','gerrard','pearce','brown','christanval') or who=='rooney-anh-9'; O={}
    fx=lambda i:_fringe(raw(i))
    ua=lambda i,k,u:_open(_smooth(_cap(fx(i),(111,600),62,False) if i==2 else fx(i)),[(*pv[k],265),(*(pv[k]+u),165)],[(*(pv[k]+u),150)])
    def fx(i,fx0=fx):                                                              # Fulham: the black of the shoulder belongs to the shirt's back, on a turning sleeve it reads as a ball
        a=fx0(i)
        if 'fulham' in who and i in(2,4): d=_depth(a); y=np.arange(a.shape[0])[:,None]; k=lum(a); m=(y<430)&(k<150)&(d>0); c=a[...,:3].astype(int); m&=(c.max(2)-c.min(2)<45); a=_near(a,cv2.dilate(m.astype('u1'),np.ones((9,9)))>0,5,(k>205)&(c.max(2)-c.min(2)<30)&(d>BAND))
        return a
    if who in MU06: fx=(lambda fx1:lambda i:_long(fx1(i),i,who) if i in(2,3,4,5) else fx1(i))(fx)
    if who=='christanval-fulham-5': fx=(lambda fx1:lambda i:_name(fx1(i),'CHRISTANVAL','5') if i==1 else fx1(i))(fx)
    if who in('saha-fulham-2006','scholes-fulham-2006'): fx=(lambda fx1:lambda i:_name_do(fx1(i),*(('SAHA','9') if 'saha' in who else ('SCHOLES','18'))) if i==1 else fx1(i))(fx)
    if who=='queudrue-fulham-4': fx=(lambda fx1:lambda i:_name(fx1(i),'QUEUDRUE','4') if i==1 else fx1(i))(fx)
    O['RU']=ua(2,'RU',UP[0]); O['LU']=ua(4,'LU',UP[1])
    if 'fulham' in who and who.split('-')[0] in('pearce','brown','queudrue','christanval'):       # the end of the short sleeve: one clean line
        for k in('RU','LU'):
            b=O[k]; c=b[...,:3].astype(int); sk=(c[...,0]-c[...,2]>35)&(c[...,0]>170)&(b[...,3]>127); yy=np.arange(b.shape[0])[:,None]; sk&=(yy>330)&(yy<600); xs=np.where(sk.sum(0)>40)[0]; e=np.polyval(np.polyfit(xs,[np.where(sk[:,x])[0].min() for x in xs],1),np.arange(b.shape[1]))-6; sh=(b[...,3]>0)&(yy>e-60)&(yy<e+40)&((lum(b)<150)|(np.abs(yy-e)<20)); b=_near(b,sh&(yy<e),2,(yy<e)&(lum(b)>200)&(c.max(2)-c.min(2)<30)&(b[...,3]>200)); b=_near(b,sh&(yy>=e),2,sk&(yy>e+20)); m=(np.abs(yy-e)<7)&(b[...,3]>0); b[...,:3][m]=INK; O[k]=b
    for i,k in ((3,'RF'),(5,'LF')): O[k]=_open(_smooth(fx(i),8,300),[(*pv[k],165)],[(*pv[k],120)])
    t=_open(_smooth(fx(6)),[(*pv['th'],330),(*(pv['th']+THI),185)]); O['th']=t; g=t.copy(); y=np.arange(t.shape[0])[:,None,None]; g[...,:3]=(t[...,:3]*(1-.14*ss(pv['th'][1]+60,pv['th'][1]+430,y))).astype('u1'); O['thF']=g
    for i,k in ((7,'RSh'),(8,'LSh')):
        a=_tidy(_smooth(fx(7 if far and i==8 else i),8,760),840)
        if k=='LSh': a[...,:3]=(a[...,:3]*(.87 if far else .90)).astype('u1')
        if 'fulham' in who and who.split('-')[0] in('pearce','brown','queudrue','christanval'):                    # white socks with a black part (match photos): calf panel
            y_=np.arange(a.shape[0])[:,None]; row=np.argmax(a[...,3]>127,1)[:,None]; u=np.arange(a.shape[1])[None]-row; m=(y_>335)&(y_<760)&(u>0)&(u<62*np.sin(np.pi*np.clip((y_-335)/425.,0,1))**.6)&(a[...,3]>127); a[...,:3][m]=(30,30,34)
        O[k]=_open(a,[(*pv[k],200)],[(*pv[k],120)])
    # the trunk: neck off (the head's own neck goes down behind the collar), arm hole closed, shorts without lines
    a=fx(1); h,w=a.shape[:2]; c=a[...,:3].astype(int); px,py=pv['trunk']; Y,X=np.mgrid[:h,:w]
    a=_smooth(a); skin=(c[...,0]>185)&(c[...,0]-c[...,2]>45)&(c[...,1]>110)&(c[...,1]<205)&(Y<230)&(a[...,3]>0); n,lb,st,_=cv2.connectedComponentsWithStats(skin.astype('u1')); lb_=1+int(st[1:,4].argmax()); xs=np.where((lb==lb_).any(0))[0]; lo=np.array([np.where(lb[:,x]==lb_)[0].max() for x in xs])
    x0,x1=xs.min(),xs.max(); cut=np.interp(np.arange(w),xs,lo); m=(X>=x0-26)&(X<=x1+26)&(Y<=cut[None]+1); a[m,3]=0
    rs=np.array([px,py])+J['RS']; ls=np.array([px,py])+J['LS']; ar=((X-(rs[0]+52))/112)**2+((Y-(rs[1]+36))/182)**2<1; a[...,:3][ar]=_near(np.where(a[...,3:]>127,a,0),ar,7,(_depth(a)>=BAND)&(X<rs[0]-52)&(np.abs(lum(a)-lum(cv2.medianBlur(a[...,:3],31)))<40))[...,:3][ar]
    a=_open(a,[(rs[0]+20,rs[1],215),(ls[0]-10,ls[1],205)])
    k=lum(a); hem=np.full(w,-1.); shirt=np.median(a[int(py)-160:int(py)-120,int(px)-100:int(px)+100,:3].reshape(-1,3),0); short=np.median(_l(SHEET[who],6)[260:420,150:260,:3].reshape(-1,3),0)
    d1=np.abs(c-shirt).sum(-1); d2=np.abs(c-short).sum(-1); below=(d2<d1)&(k>-1)
    y0=int(py)-330; run=np.zeros((h,w),bool); run[y0:]=below[y0:]; col=np.arange(w)                       # first row from which it is all shorts
    for x in range(w):
        v=np.where(~run[y0:int(py)+40,x]&(d1[y0:int(py)+40,x]<150))[0]; hem[x]=y0+(v.max() if len(v) else 0)
    ok=(a[int(py)-40,:,3]>127); hem=np.interp(col,col[ok],cv2.medianBlur(hem[ok].astype('f4')[None],5)[0]); hem=np.convolve(np.pad(hem,12,'edge'),np.ones(25)/25,'valid')
    st_=(Y>hem[None]+(26 if short.mean()>120 else 4))&(a[...,3]>0); a[...,:3][st_]=short.astype('u1')
    if shirt[0]-shirt[1]>90: m=(Y>py-112)&(X>px+150)&(c[...,0]-c[...,1]>40)&(a[...,3]>0); a[...,:3][cv2.dilate(m.astype('u1'),np.ones((9,9)))>0]=short.astype('u1')      # the shirt's red seam does not run on into the shorts
    rnd=((X-px)/330)**2+((np.maximum(Y,py-60)-(py-60))/205)**2>1; a[rnd&(Y>py-60),3]=0; a[int(py)+150:,:,3]=0; O['trunk']=a
    if shirt.mean()>150: m=(_depth(a)<22)&(a[...,3]>0)&(X<w/2)&(Y>480)&(Y<1010); a[...,:3][m]=INK                      # crumbs in the outline of the white shirt
    hd=fx(0); O['head']=hd
    if 'anh' not in who:                                                           # the letters of the name on their own
        b=O['trunk']; k=lum(b); m=((k<110) if 'fulham' in who and k[500:900,200:500].mean()>120 and shirt.mean()>150 else (b[...,1]>150))&(_depth(b)>24)&(Y>270)&(Y<480)&(X>14)&(X<640); n,lb,st,ce=cv2.connectedComponentsWithStats(m.astype('u1')); g=[q for q in range(1,n) if 900<st[q,4]<60000 and 60<st[q,3]<230 and st[q,1]>272]; e=b.copy(); e[...,3]=cv2.GaussianBlur(cv2.dilate(np.isin(lb,g).astype('u1')*255,np.ones((3,3))),(3,3),0); O['ten']=e; pv['ten']=pv['trunk']
    if who in('rooney-fulham-2006','saha-fulham-2006','scholes-fulham-2006'): O['head'],p_=_rooney(hd); pv['head']=pv['head']+np.array([p_,p_])
    if who=='ronaldo-fulham-2006': O['head'],p_=_curls(hd); pv['head']=pv['head']+np.array([p_,0])
    q_=who.split('-')[0]
    if q_ in TOC_:                                                                 # hair: the dark brown patch at the top and back of the head
        a=O['head']; c=a[...,:3].astype(int); h,w=a.shape[:2]; Y_,X_=np.mgrid[:h,:w]; k=lum(a); m=(a[...,3]>0)&(k>26)&(k<(112 if q_!='christanval' else 95))&(c[...,0]-c[...,2]>10)&(c[...,0]<150)&(Y_<h*.62)&(X_<w*.80); m=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5),'u1'))
        n,lb,st,_=cv2.connectedComponentsWithStats(m); m=(lb==1+int(st[1:,4].argmax())); t=np.clip(k/max(1,np.median(k[m])),.6,1.5)[...,None]; a=a.copy(); a[...,:3]=np.where(m[...,None],np.clip(np.array(TOC_[q_])*t,0,255),a[...,:3]).astype('u1')
        if q_=='christanval': al=a[...,3].copy(); al[:int(h*.55)]=cv2.morphologyEx(al,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(75,75)))[:int(h*.55)]; a[...,3]=np.minimum(al,a[...,3])      # cropped short: no spikes
        O['head']=a
    if q_ in DA:
        for k in('head','RU','LU','RF','LF','th','thF','RSh','LSh'): O[k]=_da(O[k],DA[q_])
    if who in MIENG:
        for q in range(1,6): O[f'mo{q}']=_mieng(O['head'],q/5,MIENG[who]); pv[f'mo{q}']=pv['head']
    if who.split('-')[0] in('pearce','brown','queudrue','christanval'):                              # the back of the head, for the moment he turns it: the back half twice
        a=O['head']; h,w=a.shape[:2]; cx=205; b=np.zeros((h,2*cx,4),'u1'); b[:,:cx]=a[:,:cx]; b[:,cx:]=a[:,:cx][:,::-1]; O['gay']=b; pv['gay']=np.array([cx,pv['head'][1]])
    if marks and who in MU06:
        for q in 'RL': O[q+'U']=_marks(O[q+'U'],(q=='L')==('ronaldo' in who))
    _than(O,pv,who)
    pickle.dump({k:(v,(0,0),pv[k]) for k,v in O.items()},open(cp_+str(os.getpid()),'wb')); os.replace(cp_+str(os.getpid()),cp_)
    _S[who,marks]={k:(Sp(v),pv[k]) for k,v in O.items()}; return _S[who,marks]
class To:
    """a clear sheet over the picture F where one man is put together"""
    def __init__(s,F,x,y,z): s.F=F; s.z=z; H,W=F.shape[:2]; s.x0,s.x1=int(max(0,x-2300*z)),int(min(W,x+2300*z)); s.y0,s.y1=int(max(0,y-2300*z)),int(min(H,y+2100*z)); s.L=np.zeros((max(0,s.y1-s.y0),max(0,s.x1-s.x0),4),'u1')
    def put(s,sp,sc,x,y,rot=0,pose=None,sx=1.):
        lv=0; x-=s.x0; y-=s.y0; H,W=s.L.shape[:2]
        while lv<3 and sc*(2**(lv+1))<=1.02: lv+=1
        m=sp.m[lv]; k=2**lv; c,n=np.cos(rot),np.sin(rot); A=np.array([[c*sc*k*sx,-n*sc*k,0],[n*sc*k*sx,c*sc*k,0]]); o=sp.o; A[:,2]=[x+(c*o[0]*sx-n*o[1])*sc,y+(n*o[0]*sx+c*o[1])*sc]
        h,w=m.shape[:2]; q=A@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1]]); g=30 if pose is None else int(150*sc)+30; x0,y0=np.maximum(np.floor(q.min(1)).astype(int)-g,0); x1=min(W,int(q[0].max())+g); y1=min(H,int(q[1].max())+g)
        if x1<=x0 or y1<=y0: return
        if pose is None: B=A.copy(); B[:,2]-=[x0,y0]; T=cv2.warpAffine(m,B,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
        else:
            I=np.linalg.inv(np.vstack([A,[0,0,1]]))[:2]; X,Y=np.meshgrid(np.arange(x0,x1,dtype='f4'),np.arange(y0,y1,dtype='f4')); U=(I[0,0]*X+I[0,1]*Y+I[0,2])*k+o[0]; V=(I[1,0]*X+I[1,1]*Y+I[1,2])*k+o[1]; dx,dy=pose(U,V); T=cv2.remap(m,((U-dx-o[0])/k).astype('f4'),((V-dy-o[1])/k).astype('f4'),cv2.INTER_LINEAR)
        R=s.L[y0:y1,x0:x1]
        R[:]=np.minimum(T+((R*(255-T[...,3:].astype('u2'))+127)//255),255).astype('u1')
    def _box(s):
        """only the part of the sheet that holds something"""
        x,y,w,h=cv2.boundingRect((s.L[...,3]>0).astype('u1')); return slice(y,y+h),slice(x,x+w)
    def _ring(s,A,w):
        """(outline-free part 0..255 of the sheet) = everything further than w from the edge"""
        r=max(1.,w*s.z); n=int(r); f=r-n; e=lambda n:cv2.erode(A,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)),borderValue=255); A=np.ascontiguousarray(A); return np.minimum(e(n)*(1-f)+e(n+1)*f,A).astype('f4')
    def part(s): s.back=s.L; s.L=np.zeros_like(s.L)
    def join(s,c,r,w=20.,soft=80,mau=False):
        """a limb put together on its own (part) comes over the body: outlined everywhere except round the joint c, where it melts into what is below"""
        if not s.L.size: s.L=s.back; return
        by,bx=s._box(); T=s.L[by,bx]; B=s.back[by,bx]; s.L=s.back
        if not T.size: return
        A=T[...,3].astype('f4'); E=s._ring(T[...,3],w); under=B[...,3].astype('f4')/255; h,w_=A.shape; Y,X=np.ogrid[:h,:w_]; Y=Y.astype('f4'); X=X.astype('f4'); q=1-np.clip((np.hypot(X-(c[0]-s.x0-bx.start),Y-(c[1]-s.y0-by.start))/s.z-r)/(.38*r),0,1)
        if mau: e=np.abs(T[...,:3].astype('f4')-B[...,:3]).sum(-1); under=under*np.clip(2.2-e/40,0,1)                       # cloth melts into cloth of its own colour only, never into skin
        q=q*q*(3-2*q); d=cv2.distanceTransform((A>127).astype('u1'),cv2.DIST_L2,5)/s.z; k=1-q*under*(1-ss(0,soft,d)); E=E+(A-E)*q*under                      # q: near the joint
        a=(A*k)[...,None]; C=(T[...,:3]*(E/255)[...,None]+INKF*((A-E)/255)[...,None])*k[...,None]; o=np.dstack([C,a])+B*(1-a/255); B[:]=np.clip(o+.5,0,255).astype('u1')
    def ink(s,w=20.):
        if not s.L.size: return
        by,bx=s._box(); T=s.L[by,bx]
        if not T.size: return
        a=T[...,3:].astype('f4'); E=s._ring(T[...,3],w)[...,None]; C=T[...,:3]*(E/255)+INKF*(a-E)/255; R=s.F[s.y0:s.y1,s.x0:s.x1][by,bx]; R[:]=np.clip(C+R*(1-a/255)+.5,0,255).astype('u1')
def bend(piv,at_,ang,soft=75):
    """one drawing bent at a joint: below at_ it turns by ang degrees (ankle), the skin follows softly"""
    b=np.radians(-ang); c,n=np.cos(b),np.sin(b); hx,hy=-np.sin(b/2),np.cos(b/2)
    def f(U,V): u,v=U-at_[0],V-at_[1]; w=ss(-soft,soft,u*hx+v*hy); q=w*b; c_,s_=np.cos(q),np.sin(q); return u-(c_*u+s_*v),v-(-s_*u+c_*v)
    return f
def kiem_khop(who,P=None):
    """looks for joint lines: puts the two pieces of every joint together at many angles and measures the thin dark lines left inside, away from the edge.
    -> {joint: worst per cent of the joint covered by lines}; over 1.5 is a visible seam"""
    from roi import r2,SHR,SHL
    P=P or khau(who,who not in BIEN)                                      # armband and badge are drawn on purpose: measured without them
    R={}; z=.5; g_=vuc(who); THI=g_.THI; J=g_.J
    def look(ps,c,r):
        L=To(np.zeros((1700,1700,3),'u1'),850,850,1.); L.z=z; L.x0=L.y0=0; L.L=np.zeros((1700,1700,4),'u1')
        for n,q,a in ps: sp,pv=P[n][:2]; w=q-z*r2(pv,a); L.put(sp,z,w[0],w[1],rot=-np.radians(a))
        A=L.L[...,3]; g=(L.L[...,:3].astype('f4')@np.float32([.3,.59,.11])+(255-A.astype('f4'))).clip(0,255).astype('u1'); bh=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((25,25),'u1')).astype(int)-g; d=cv2.distanceTransform((A>127).astype('u1'),cv2.DIST_L2,5); Y,X=np.ogrid[:1700,:1700]; m=(np.hypot(X-c[0],Y-c[1])<r*z)&(d>34*z); return 100.*float(((bh>70)&m).sum())/max(1,m.sum())
    o=np.array([850.,850.])
    for k,lo,up,u in (('khuỷu gần','RF','RU',UP[0]),('khuỷu xa','LF','LU',UP[1])): R[k]=max(look([(lo,o,e),(up,o-z*u,0.)],o,140) for e in range(15,136,20))
    for k,lo,up in (('gối gần','RSh','th'),('gối xa','LSh','thF')): R[k]=max(look([(lo,o,-e),(up,o-z*THI,0.)],o,120) for e in range(5,126,20))
    R['háng']=max(look([('thF',o+z*J['LH'],-a),('th',o+z*J['RH'],a),('trunk',o,-8.)],o+np.array([0,75*z]),210) for a in range(-40,61,20))
    R['vai']=max(look([('trunk',o+[0,400],0.),('RU',o+[0,400]+z*J['RS'],a)],o+[0,400]+z*J['RS'],110) for a in range(-60,61,30)); return {k:round(v,1) for k,v in R.items()}
