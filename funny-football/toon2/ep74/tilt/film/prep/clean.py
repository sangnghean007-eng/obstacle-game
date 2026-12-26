# after parts.py: fill pinholes, cut a tight near arm and near leg with SAM, paint the body behind them with LaMa
import cv2,numpy as np,onnxruntime as r
from scipy import ndimage as nd
import sys
def fill(a):
    hole=nd.binary_fill_holes(a[...,3]>40)&(a[...,3]<=250); n,l=cv2.connectedComponents((hole&~(a[...,3]>250)).astype(np.uint8)); 
    lab,c=np.unique(l,return_counts=True); k=np.isin(l,[i for i,q in zip(lab,c) if i and q<160])&nd.binary_erosion(nd.binary_fill_holes(a[...,3]>40),iterations=3)
    b=cv2.inpaint(a[...,:3].copy(),cv2.dilate(k.astype(np.uint8),np.ones((5,5))),3,cv2.INPAINT_TELEA); a=a.copy(); m=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0; a[m,:3]=b[m]; a[k,3]=255; return a
def norm(n,a): cv2.imwrite(f'm/{n}.png',a)
for n in ['h_scream','h_grit','h_stun','h_hope','luiz','mull']: norm(n,fill(cv2.imread(f'm/{n}.png',-1)))

rg=cv2.imread('rgba.png',-1); C=lambda n:cv2.imread(f'm/{n}.png',-1); CR=rg[0:1000,270:740].copy(); back=C('c_back'); front=C('c_front'); H_,W_=1000,470
if CR[...,3].shape!=(H_,W_): raise SystemExit(CR.shape)
def pl(P): m=np.zeros((H_,W_),np.uint8); cv2.fillPoly(m,[np.int32(P)],1); return m
glove=[(94,456),(114,449),(132,449),(150,449),(154,440),(140,420),(139,408),(150,402),(164,407),(176,430),(182,442),(190,455),(196,465),(214,470)]
arm=pl(glove+[(222,485),(250,476),(300,476),(323,469),(333,450),(355,452),(385,466),(404,490),(393,512),(371,537),(347,559),(310,560),(262,550),(215,536),(190,532),(170,530),(150,536),(125,537),(106,545),(94,535),(90,500)])
leg=pl([(227,598),(208,610),(196,625),(185,642),(185,672),(177,680),(178,698),(168,722),(164,752),(162,790),(160,822),(154,842),(140,862),(132,873),(118,884),(113,892),(125,905),(110,922),(70,955),(66,985),(80,1000),(115,1000),(158,985),(170,968),(200,953),(216,945),(219,925),(215,900),(208,870),(212,846),(238,800),(262,756),(272,722),(300,732),(318,700),(328,682),(326,640),(305,610),(282,594)])
def tight(m,keep):
    a=np.zeros((H_,W_,4),np.uint8); a[...,:3]=CR[...,:3]; L=CR[...,:3].max(2); sat=L.astype(int)-CR[...,:3].min(2); d=cv2.distanceTransform(m,cv2.DIST_L2,3); open_=(m>0)&(L>95)&(sat<46)&(d<13)&~keep
    n,l=cv2.connectedComponents(open_.astype(np.uint8),connectivity=4); hit=np.unique(l[(d<2)&open_]); bad=np.isin(l,hit[hit>0]); m2=(m>0)&~bad; m2=nd.binary_opening(m2,iterations=1); a[...,3]=np.minimum(cv2.GaussianBlur(m2.astype(np.float32)*255,(0,0),.7),CR[...,3]); return a
Y,X=np.mgrid[:H_,:W_]
A=tight(arm,(X>215)|(X<200)&(Y<500)); G=tight(leg,(Y<960)); norm('c_arm',A); norm('c_leg',G)
h=front.copy(); h[(Y>395)|((X>90)&(Y>386)),3]=0; norm('c_hand',h)
# body behind arm and leg
bk=back.copy(); shin=(Y>735)&(X>166)&(X<262)|(Y>770)&(X>150)&(X<330)|(Y>835)&(X>112); bk[shin&(cv2.dilate(leg,np.ones((9,9)))>0)|(Y>770)&(X>112),3]=0; bk[(Y>693)&(X>164)&(X<258),3]=0
mk=cv2.dilate(np.maximum(arm*(X>196),leg),np.ones((13,13))); mk=((mk>0)|(X<200)&(X>150)&(Y<760))
y0,x0=290,150; S=480; crop=np.zeros((S,S,3),np.uint8)+150; msk=np.zeros((S,S),np.uint8); w=min(S,W_-x0); crop[:,:w]=bk[y0:y0+S,x0:x0+w,:3]; al=np.zeros((S,S)); al[:,:w]=bk[y0:y0+S,x0:x0+w,3]; crop[al<128]=(150,150,150); msk[:,:w]=mk[y0:y0+S,x0:x0+w]
i5=cv2.resize(crop,(512,512),interpolation=cv2.INTER_CUBIC); m5=cv2.resize(msk,(512,512),interpolation=0)
o=r.InferenceSession('/tmp/m/lama.onnx').run(None,{'image':(i5[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None].copy(),'mask':(m5>0).astype(np.float32)[None,None]})[0][0].transpose(1,2,0)[...,::-1]
if o.max()<=2: o=o*255
o=cv2.resize(o.clip(0,255).astype(np.uint8).copy(),(S,S),interpolation=cv2.INTER_AREA); q=bk[y0:y0+S,x0:x0+w]; mm=(msk[:,:w]>0); q[mm,:3]=o[:,:w][mm]; bk[(Y>937)|(Y>926)&(X>74),3]=0; bk[(X>112)&(X<150)&(Y>770),3]=0; norm("c_back",bk)
def nrm(n):
    a=C(n); m=(a[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); R=60.; z=np.sqrt(np.minimum(d,R)*(2*R-np.minimum(d,R))); z=cv2.GaussianBlur(z.astype(np.float32),(0,0),6)+cv2.GaussianBlur(cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),3)*.10
    gx=cv2.Sobel(z,5,1,0)/8; gy=cv2.Sobel(z,5,0,1)/8; N=np.dstack([-gx,-gy,np.ones_like(z)]); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite(f'm/{n}_n.jpg',((N[...,::-1]*.5+.5)*255).astype(np.uint8),[1,92])
[nrm(n) for n in ['c_arm','c_leg','c_hand','c_back']]; co=C('c_col'); co[:,:214,3]=0; co[372:,:,3]=0; norm('c_col',co); nrm('c_col'); co[:345,:236,3]=0; norm('c_col2',co)
for n in ['c_col','c_col2']: open(f'm/{n}_n.jpg','wb').write(open('m/c_back_n.jpg','rb').read())
row=[]
for n in ['c_back','c_arm','c_leg','c_hand']:
    a=C(n); al=a[...,3:]/255.; row.append((a[...,:3]*al+np.array([200,60,200])*(1-al)).astype(np.uint8)[250:])
cv2.imwrite('g1.jpg',np.hstack(row))
