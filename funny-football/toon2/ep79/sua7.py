"""Ronaldo's two fists (RN_1F, RN_4F) and two team-mates with their eyes shut (RH_YK, RH_TK). python3 sua7.py"""
import cv2,numpy as np,json
from mat import Z,bez,line
O=(17,15,19,255); SK=(132,176,240,255); DK=(98,138,206,255)          # bgr
for n,mir in (('RN_1',False),('RN_4',True)):
    a=cv2.imread(f'cut/{n}.png',-1); a=a[:,::-1].copy() if mir else a; S=2; b=cv2.resize(a,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); cut=560 if not mir else 515; b[:cut*S]=0; P=lambda *q:np.int32(np.array(q)*S*8)
    ox=0 if not mir else 0; L=lambda p,w,c=O:cv2.polylines(b,[np.int32(p*S*8)],False,c,int(w*S),cv2.LINE_AA,3)
    def blob(p,c,w=15): q=np.int32(np.array(p)*S*8); cv2.polylines(b,[q],True,O,int(2*w*S),cv2.LINE_AA,3); cv2.fillPoly(b,[q],c,cv2.LINE_AA,3)
    def rr(x0,y0,x1,y1,r): t=np.linspace(0,np.pi/2,9); c,s=np.cos(t),np.sin(t); return np.vstack([np.stack([x1-r+r*c,y1-r+r*s],1),np.stack([x0+r-r*s,y1-r+r*c],1),np.stack([x0+r-r*c,y0+r-r*s],1),np.stack([x1-r+r*s,y0+r-r*c],1)])
    keep=b[(cut)*S:].copy(); W0,W1=(255,408); blob(np.vstack([rr(212,372,450,565,60)[:],]),SK); b[cut*S:]=np.where(keep[...,3:]>0,keep,b[cut*S:])
    if not mir: cv2.rectangle(b,(262*S,540*S),(402*S,580*S),SK,-1)
    for i,(x,y) in enumerate(((210,372),(269,352),(329,346),(389,358))): blob(rr(x,y,x+62,y+112,28),SK,9); cv2.ellipse(b,(int((x+31)*S),int((y+84)*S)),(20*S,8*S),0,20,160,DK,5*S,cv2.LINE_AA)
    blob(np.vstack([bez((462,440),(440,492),(300,486)),bez((300,486),(268,508),(300,534)),bez((300,534),(430,560),(470,500))]),SK,10); L(bez((300,494),(318,508),(302,524)),5,DK)
    b=cv2.resize(b,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA); b=b[:,::-1].copy() if mir else b; cv2.imwrite(f'cut/{n}F.png',b)
for n in 'YT':
    a=cv2.imread(f'cut/RH_{n}.png',-1); al=a[...,3].copy(); H,W=al.shape; B=cv2.resize(a,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); X,Y=np.meshgrid(np.arange(W*Z)/Z,np.arange(H*Z)/Z); med=np.median(a[185:196,105:116,:3].reshape(-1,3),0); E=((52,306,38,34),(194,314,48,38)) if n=='Y' else ((66,314,44,32),(212,314,52,30)); M=np.zeros(X.shape,'f4')
    for x,y,rx,ry in E: M=np.maximum(M,(((X-x)/rx)**2+((Y-y)/ry)**2<1).astype('f4'))
    nose=np.zeros_like(M); cv2.fillPoly(nose,[np.int32(np.array(([(88,262),(118,262),(124,330)] if n=='Y' else [(100,338),(110,338),(118,350)])+[(140,420),(40,425),(44,372),(86,322)])*Z)],1); M[nose>0]=0; ed=cv2.distanceTransform((cv2.resize(al,(W*Z,H*Z))>100).astype('u1'),cv2.DIST_L2,5); ed[:,:2]=0; M[ed<9*Z]=0; M=cv2.GaussianBlur(M,(0,0),2*Z)[...,None]; B[...,:3]=(B[...,:3]*(1-M)+med*M).astype('u1')
    for x,y,rx,ry in E: line(B,bez((x-rx*.75,y+2),(x,y+26),(x+rx*.75,y+2)),9); line(B,bez((x-rx*.6,y-14),(x,y-22),(x+rx*.6,y-12)),3.5,(70,104,170))
    r=cv2.resize(B,(W,H),interpolation=cv2.INTER_AREA); r[...,3]=al; r[al==0]=0; cv2.imwrite(f'cut/RH_{n}K.png',r); o=json.load(open('cut/off.json')); o[n+'K']=o[n]; json.dump(o,open('cut/off.json','w'))
if __name__=='__main__':
    L=[cv2.imread(f'cut/{n}.png',-1) for n in ('RN_1F','RN_4F','RH_YK','RH_TK')]; cv2.imwrite('/tmp/b.jpg',np.hstack([cv2.resize((a[...,:3]*(a[...,3:]/255)+np.array([90,180,120])*(1-a[...,3:]/255)).astype('u1'),(int(a.shape[1]*800/a.shape[0]),800)) for a in L]+[cv2.resize(cv2.imread('/tmp/xem/g1.jpg'),(800,800))]))
