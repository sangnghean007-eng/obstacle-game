"""Captain's band that goes round the sleeve, and two laughing team-mates. python3 sua6.py"""
import cv2,numpy as np,json,ron
from ron import ld3,yellow
from mat import Z,bez,fill,line,skin
p=ld3('S52_3'); q=yellow(p); Y,X=np.mgrid[:p.shape[0],:p.shape[1]]; r=q[...,3]>200; row=np.where(r[520])[0]; xc,hw=(row.min()+row.max())/2,(row.max()-row.min())/2; u=np.clip((X-xc)/hw,-1,1)
v=Y+.12*X-46*np.sqrt(1-u*u)+46*.6; bd=(v>455)&(v<618)&r&(q[...,0]>90); sh=np.clip(1.08-.42*np.abs(u-.0)**2.2,.5,1.1)[...,None]; q[bd,:3]=(np.array([34,84,205.])*sh).clip(0,255).astype('u1')[bd]
for y0 in(455,618): e=(np.abs(v-y0)<7.5)&r; q[e,:3]=(12,24,88)
c=np.array([xc+10,0]); 
import PIL.Image as I,PIL.ImageDraw as D,PIL.ImageFont as F
im=I.new('L',(p.shape[1],p.shape[0]),0); D.Draw(im).text((xc+8,540-.12*xc+18),'C',font=F.truetype('/tmp/kho/ma/bangers.ttf',118),fill=255,anchor='mm'); m=(np.array(im)/255.*bd)[...,None]; q[...,:3]=(q[...,:3]*(1-m)+248*m).astype('u1')
cv2.imwrite('cut/RN_3.png',q[...,[2,1,0,3]])
def laugh(n,cx,cy,w,h,brow,rx,ry,beard=None):
    a=cv2.imread(f'cut/RH_{n}.png',-1); al=a[...,3].copy(); H,W=a.shape[:2]; Y,X=np.mgrid[:H,:W].astype('f4'); up=sum(k*np.exp(-((X-x)/34)**2-((Y-y)/26)**2) for x,y,k in brow); a=cv2.remap(a,X,(Y+up).astype('f4'),cv2.INTER_LINEAR); B=cv2.resize(a,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)
    if beard is None: skin(B,cx,cy,rx,ry,None)
    U=bez((cx-w,cy-h*.35),(cx,cy-h*.02),(cx+w,cy-h*.42)); L=bez((cx+w,cy-h*.42),(cx+4,cy+h*1.75),(cx-w,cy-h*.35)); fill(B,np.vstack([U,L]),(30,18,74)); fill(B,np.vstack([bez((cx-w*.5,cy+h*.45),(cx,cy+h*.1),(cx+w*.5,cy+h*.42)),bez((cx+w*.5,cy+h*.42),(cx,cy+h*.78),(cx-w*.5,cy+h*.45))]),(92,92,214)); fill(B,np.vstack([bez((cx-w*.9,cy-h*.3),(cx,cy),(cx+w*.9,cy-h*.36)),bez((cx+w*.72,cy-h*.02),(cx,cy+h*.3),(cx-w*.72,cy+h*.02))]),(244,248,250)); line(B,U,5); line(B,L,5)
    a=cv2.resize(B,(W,H),interpolation=cv2.INTER_AREA); a[...,3]=al; cv2.imwrite(f'cut/RH_{n}V.png',a); o=json.load(open('cut/off.json')); o[n+'V']=o[n]; json.dump(o,open('cut/off.json','w'))
def nen_da(a,x,y,rx,ry): skin(a,x,y,rx,ry,((118,164,232),(118,164,232)))
def vui(n):
    a=cv2.imread(f'cut/RH_{n}.png',-1); al=a[...,3].copy(); H,W=a.shape[:2]; B=cv2.resize(a,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); M=np.zeros(B.shape[:2],'f4')
    med=lambda x,y:tuple(int(v) for v in np.median(a[y-5:y+6,x-5:x+6,:3].reshape(-1,3),0))
    if n=='Y': sk=med(110,190); E=(); S=((108,482,54,34),(46,240,60,28),(200,262,96,36),(128,244,16,20),(150,232,30,20),(262,292,22,18),(150,494,20,18)); cx,cy,w,h=104,472,56,50; br=(((14,232),(44,196),(78,222)),((134,228),(196,190),(250,238)))
    else: sk=med(110,190); E=((62,312),(212,312)); S=((60,298,48,46),(72,300,52,46),(60,268,60,26),(212,298,70,46),(212,276,92,32),(112,270,26,30)); cx,cy,w,h=132,482,54,48; br=(((20,262),(52,228),(88,252)),((150,256),(210,220),(264,266)))
    X,Y=np.meshgrid(np.arange(W*Z)/Z,np.arange(H*Z)/Z)
    for x,y,rx,ry in S: M=np.maximum(M,(((X-x)/rx)**2+((Y-y)/ry)**2<1).astype('f4'))
    if n=='Y': M[(((X-56)/38)**2+((Y-308)/40)**2<1)|(((X-196)/46)**2+((Y-316)/40)**2<1)]=0
    nose=np.zeros_like(M); cv2.fillPoly(nose,[np.int32(np.array(([(98,256),(118,256),(124,330)] if n=='Y' else [(100,335),(110,335),(118,345)])+[(140,420),(40,425),(44,372),(84,330)])*Z)],1); M[nose>0]=0
    ed=cv2.distanceTransform((cv2.resize(cv2.copyMakeBorder(al,1,1,1,1,cv2.BORDER_CONSTANT,value=0)[1:-1,1:-1],(W*Z,H*Z))>100).astype('u1'),cv2.DIST_L2,5); ed[:, :2]=0; M[ed<9*Z]=0
    M=cv2.GaussianBlur(M,(0,0),2.4*Z)[...,None]; B[...,:3]=(B[...,:3]*(1-M)+np.array(sk)*M).astype('u1')
    if n=='T':
        g=np.zeros(M.shape[:2],'f4'); cv2.ellipse(g,(int(132*Z),int(496*Z)),(66*Z,40*Z),0,0,360,1,-1,cv2.LINE_AA); g=cv2.GaussianBlur(g,(0,0),2*Z)[...,None]; B[...,:3]=(B[...,:3]*(1-g)+np.array([33,40,56])*g).astype('u1')
    for x,y in E: line(B,bez((x-34,y+8),(x,y-34),(x+36,y+8)),11); line(B,bez((x-26,y+20),(x,y+8),(x+28,y+20)),3.5,(70,104,170))
    for P in br: line(B,bez(*P),17,(22,24,30))
    U=bez((cx-w,cy-h*.42),(cx,cy-h*.02),(cx+w,cy-h*.50)); L=bez((cx+w,cy-h*.50),(cx+6,cy+h*2.0),(cx-w,cy-h*.42)); fill(B,np.vstack([U,L]),(30,18,74)); fill(B,np.vstack([bez((cx-w*.42,cy+h*.52),(cx,cy+h*.1),(cx+w*.46,cy+h*.48)),bez((cx+w*.46,cy+h*.48),(cx,cy+h*.92),(cx-w*.42,cy+h*.52))]),(92,92,214)); fill(B,np.vstack([bez((cx-w*.92,cy-h*.36),(cx,cy),(cx+w*.92,cy-h*.44)),bez((cx+w*.74,cy-h*.02),(cx,cy+h*.3),(cx-w*.74,cy+h*.02))]),(244,248,250)); line(B,U,6); line(B,L,6)
    r=cv2.resize(B,(W,H),interpolation=cv2.INTER_AREA); r[...,3]=al; r[al==0]=0; cv2.imwrite(f'cut/RH_{n}V.png',r); o=json.load(open('cut/off.json')); o[n+'V']=o[n]; json.dump(o,open('cut/off.json','w'))
vui('Y'); vui('T')
L=[cv2.imread(f'cut/{n}.png',-1) for n in ('RH_Y','RH_YV','RH_T','RH_TV','RN_3')]; cv2.imwrite('/tmp/b.jpg',np.hstack([cv2.resize((a[...,:3]*(a[...,3:]/255)+np.array([90,180,120])*(1-a[...,3:]/255)).astype('u1'),(int(a.shape[1]*700/a.shape[0]),700)) for a in L]))
