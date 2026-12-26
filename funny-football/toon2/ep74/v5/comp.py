import cv2,numpy as np,os
F='/tmp/w/pic/funny-football/toon2/cast/r74/fig/';O='/tmp/w/ai/who/';os.makedirs(O,exist_ok=True)
rd=lambda n:cv2.imread(F+n+'.png',-1)
def sim(p,q):  # q(expr)->p(fig)
    M,_=cv2.estimateAffinePartial2D(np.float32(q),np.float32(p),method=cv2.LMEDS if len(p)>4 else cv2.RANSAC,ransacReprojThreshold=60);return M
def poly(sh,P,f):
    m=np.zeros(sh[:2],np.uint8);cv2.fillPoly(m,[np.int32(P)],255);return cv2.GaussianBlur(m,(0,0),f).astype(np.float32)/255 if f else m/255.
PM=lambda a:np.dstack([a[...,:3].astype(np.float32)*(a[...,3:]/255.),a[...,3:].astype(np.float32)/255.])
def make(out,fig,ex,pf,pe,headcut,jaw,fe=5):
    a=rd(fig);e=rd(ex);H,W=a.shape[:2];M=sim(pf,pe);print(out,'scale',np.hypot(M[0,0],M[0,1]).round(3),'rot',np.degrees(np.arctan2(M[1,0],M[0,0])).round(1))
    E=PM(e)*poly(e.shape,jaw,fe)[...,None]            # expr head without its neck
    PAD=60; T=M.copy();T[1,2]+=PAD
    E=cv2.warpAffine(E,T,(W,H+PAD),flags=cv2.INTER_AREA)
    A=PM(a)*(1-poly(a.shape,headcut,1.2))[...,None]; A=cv2.copyMakeBorder(A,PAD,0,0,0,cv2.BORDER_CONSTANT)
    R=E+A*(1-E[...,3:]); al=R[...,3:]; c=np.where(al>0,R[...,:3]/np.maximum(al,1e-4),0)
    cv2.imwrite(O+out+'.png',np.dstack([c.clip(0,255),al*255]).round().astype(np.uint8))
def base(out,fig): a=rd(fig);cv2.imwrite(O+out+'.png',cv2.copyMakeBorder(a,60,0,0,0,cv2.BORDER_CONSTANT))
B=-50
s_grin=dict(pe=[(355,530),(430,372),(30,130),(582,280)],jaw=[(B,B),(B,720),(60,705),(130,692),(200,690),(290,650),(335,600),(352,545),(420,560),(445,575),(520,560),(700,420),(700,B)])
s_dead=dict(pe=[(385,528),(440,365),(22,130),(580,280)],jaw=[(B,B),(B,720),(130,700),(215,680),(300,640),(355,590),(385,540),(440,560),(520,540),(700,420),(700,B)])
wave=dict(pf=[(535,355),(590,268),(372,80),(687,190)],headcut=[(300,-9),(300,330),(350,400),(400,418),(425,412),(440,380),(500,350),(530,315),(570,335),(590,362),(640,330),(720,200),(720,-9)])
run=dict(pf=[(400,380),(435,262),(152,80),(551,200)],headcut=[(100,-9),(100,480),(215,492),(275,490),(290,440),(360,395),(385,350),(430,365),(462,385),(500,330),(580,200),(580,-9)])
make('w_grin','wave','s_grin',wave['pf'],s_grin['pe'],wave['headcut'],s_grin['jaw'])
make('w_dead','wave','s_dead',wave['pf'],s_dead['pe'],wave['headcut'],s_dead['jaw'])
make('r_grin','run','s_grin',run['pf'],s_grin['pe'],run['headcut'],s_grin['jaw'])
make('m_fake','hide','m_fake',[(505,320),(530,205),(215,180),(568,180)],[(425,540),(500,365),(25,220),(592,250)],
 [(150,-9),(150,360),(285,372),(318,440),(355,462),(390,440),(400,410),(460,360),(495,300),(525,315),(570,260),(620,180),(620,-9)],
 [(B,B),(B,730),(120,722),(210,720),(310,690),(385,630),(425,555),(470,560),(520,520),(700,400),(700,B)])
make('l_no','low','w_no',[(672,350),(692,278),(405,200),(797,200)],[(470,525),(520,410),(20,330),(690,290)],
 [(380,-9),(380,430),(450,455),(505,450),(530,410),(620,360),(655,325),(700,380),(730,430),(770,440),(830,250),(830,-9)],
 [(B,B),(B,770),(200,765),(290,745),(380,680),(440,610),(468,540),(515,600),(570,665),(640,640),(720,500),(720,B)])
for o,f in (('l_calm','low'),('lx_calm','lowx'),('m_calm','hide'),('p_calm','lahm'),('h_calm','hum'),('w_calm','wave'),('r_calm','run')):base(o,f)
import sys
L=['w_grin','w_dead','r_grin','m_fake','l_no'];S=[(250,0,760,620),(250,0,760,620),(80,0,640,640),(150,0,700,620),(330,0,900,660)]
R=[]
for n,(x0,y0,x1,y1) in zip(L,S):
    a=PM(cv2.imread(O+n+'.png',-1)[y0:y1,x0:x1]);b=(a[...,:3]+190*(1-a[...,3:])).astype(np.uint8);R.append(cv2.copyMakeBorder(b,0,660-b.shape[0],0,4,cv2.BORDER_CONSTANT))
cv2.imwrite('/tmp/w/zoom1/comp.jpg',np.hstack(R),[1,92])
