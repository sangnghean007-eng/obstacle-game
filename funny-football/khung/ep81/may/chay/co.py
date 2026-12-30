"""co.py: the new heads (HU Bruno, HV Isidor) made into sprites: hair cleaned, one skin colour, a polo collar painted round the base of the neck. mk(tag,i) -> picture (premultiplied float), pivot, chin"""
import cv2,numpy as np
from scipy.ndimage import gaussian_filter1d
M='/home/user/obstacle-game/funny-football/khung/ep81/m/'
ISI=np.array([1.05,1.00,.91],'f4')
def da(f,al=None):                                          # Isidor's skin, one colour in every sheet (b g r, 0-255)
    b,g,r=f[...,0],f[...,1],f[...,2]; k=np.clip((r-b-28)/25,0,1)*np.clip((g-b*.98)/12,0,1)*np.clip((r*.86-g)/10,0,1)*np.clip((r-60)/40,0,1); k=cv2.GaussianBlur(k.astype('f4'),(0,0),1.2)[...,None]; return f*(1-k)+np.clip(f*ISI,0,255)*k
CO=dict(HU=dict(c=(38,22,205),d=(22,12,140),tr=True),HV=dict(c=(170,96,236),d=(120,52,190),tr=False))
#            chin y, neck x0..x1 of the collar, drop of the back
P=dict(HU={1:(884,(395,790)),2:(850,(310,712)),3:(890,(190,620)),4:(806,(196,545))},HV={1:(838,(330,702)),2:(828,(338,724)),3:(850,(250,590)),4:(846,(268,664))})
def rd(P,n=3):
    for _ in range(n): Q=np.roll(P,-1,0); P=np.stack([P*.80+Q*.20,P*.20+Q*.80],1).reshape(-1,2)
    return P
def mk(t,i):
    a=cv2.imread(f'{M}{t}_{i}.png',-1).astype('f4'); H,W=a.shape[:2]; f=a[...,:3]; f=da(f) if t=='HV' else np.clip(f*np.array([1.06,1.02,.99],'f4'),0,255); A=a[...,3]/255
    r=7; op=cv2.morphologyEx((A>.5).astype('u1'),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(2*r+1,)*2)); so=cv2.GaussianBlur(op.astype('f4'),(0,0),2.6); A=np.minimum(A,np.clip((so-.35)/.4,0,1))
    chin,(x0,x1)=P[t][i]; D=170; f=cv2.copyMakeBorder(f,0,D,60,60,cv2.BORDER_REPLICATE); A=cv2.copyMakeBorder(A,0,D,60,60,cv2.BORDER_CONSTANT); x0+=60; x1+=60; x1=min(x1,W+52)
    a=np.dstack([f*A[...,None],A*255]); xs=np.arange(x0,x1+1); on=A[:H]>.5; bt=np.array([np.where(on[:,x])[0].max() if on[:,x].any() else np.nan for x in xs]); ok=~np.isnan(bt); bt=np.interp(xs,xs[ok],bt[ok]); rt=(i in(3,4) and t=='HU')     # rt: looks right, body still runs left
    w=x1-x0; u=(xs-x0)/w; base=gaussian_filter1d(np.minimum(bt,H-1),12); S=4
    top=base-34-10*np.sin(np.pi*u); bot=base+20+16*np.sin(np.pi*u)
    big=np.zeros(((H+D)*S//2,(W+120)*S//2,4),'f4'); k=S/2; q=lambda x,y:np.c_[x,y]*k
    c=CO[t]; band=np.r_[q(xs,top),q(xs[::-1],bot[::-1])]; e=lambda P,col,th=-1:(cv2.fillPoly(big,[np.int32(P*8)],(*col,255),cv2.LINE_AA,3) if th<0 else cv2.polylines(big,[np.int32(P*8)],False,(*col,255),th,cv2.LINE_AA,3))
    ink=(14,10,12); cl=lambda P:np.r_[P,P[:1]]
    e(band,c['c']); e(cl(band),ink,int(7*k))
    # near flap: folds down from the band, its point hangs over the shirt
    g=lambda s:np.array([x0+s*w,np.interp(x0+s*w,xs,bot)]); tp=lambda s:np.array([x0+s*w,np.interp(x0+s*w,xs,top)])
    fl=np.array([tp(.20)+[0,14],g(.10)+[-6,56],g(.34)+[6,66],g(.72)+[0,22],g(.97)+[0,2],tp(.97)+[0,14],tp(.6)+[0,14]]); fl=rd(fl); e(fl*k,c['c']); 
    if c['tr']: 
        L=np.array([g(.10)+[0,44],g(.33)+[4,54],g(.72)+[0,11],g(.96)+[0,-7]]); e(L*k,(245,245,245),int(9*k)); L2=L-[0,13]; e(L2*k,(20,16,18),int(5*k))
    else: L=np.array([g(.12)+[0,42],g(.33)+[4,52],g(.72)+[0,11],g(.96)+[0,-7]]); e(L*k,c['d'],int(4*k))
    e(cl(fl)*k,ink,int(7*k)); fr=np.array([tp(.02)+[0,10],g(.0)+[-16,30],g(.09)+[-4,50],tp(.17)+[0,16]]); e(fr*k,c['d']); e(cl(fr)*k,ink,int(7*k))
    big=cv2.resize(big,(W+120,H+D),interpolation=cv2.INTER_AREA); al=big[...,3:]/255; a=big*np.dstack([np.ones_like(al)]*4)+a*(1-al)
    return a,((x0+x1)/2-.04*w,float(base.mean())),chin
if __name__=='__main__':
    R=[]
    for t in('HU','HV'):
        L=[]
        for i in range(1,5): a,p,c=mk(t,i); z=(a[...,:3]+np.array([70,120,60])*(1-a[...,3:]/255)).clip(0,255).astype('u1').copy(); cv2.circle(z,(int(p[0]),int(p[1])),9,(255,255,0),-1); cv2.line(z,(0,c),(90,c),(255,255,0),4); L.append(cv2.copyMakeBorder(z,0,1230-z.shape[0],0,920-z.shape[1],cv2.BORDER_CONSTANT))
        R.append(np.hstack(L))
    cv2.imwrite('/tmp/u.jpg',cv2.resize(np.vstack(R),None,fx=.45,fy=.45,interpolation=3))
