# goal-1 figures: f2/*.png (crops.py) -> repaired, layered m/*.png with normal maps
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
C=lambda n:cv2.imread(f'f2/{n}.png',-1)
def hair(q,x0,y0,x1,y1,col=(.10,.14,.20)):   # cyan left between hairs -> hair colour
    c=q[y0:y1,x0:x1]; b,g,r=[c[...,i].astype(int) for i in range(3)]; sat=c[...,:3].max(2).astype(int)-c[...,:3].min(2); seed=(sat*255<130*c[...,:3].max(2).astype(int))&(b-r>14)&(b>=g-6)&(g>60)&(c[...,3]>0); m=(cv2.dilate(seed.astype(np.uint8),np.ones((3,3)))>0)&(sat*255<150*c[...,:3].max(2).astype(int))&(b-r>-8)&(b>=g-14); L=c[...,:3].mean(2)[m]; c[m,:3]=np.stack([L*k+o for k,o in zip(col,(12,15,22))],1).clip(0,255); c[m,3]=(c[m,3]*np.clip(1.15-L/235,.12,1)).astype(np.uint8)
def paint(q,m,r=4): q[...,:3]=cv2.inpaint(q[...,:3].copy(),cv2.dilate(m.astype(np.uint8),np.ones((3,3))),r,cv2.INPAINT_TELEA)
def box(q,x0,y0,x1,y1): m=np.zeros(q.shape[:2],bool); m[y0:y1,x0:x1]=True; return m
def grey(q,x0,y0,x1,y1,P=None):   # lime smears on the grey shirt
    c=q[y0:y1,x0:x1]; h=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2HSV); m=(h[...,0]>24)&(h[...,0]<48)&(h[...,1]>18)&(h[...,1]<115); m&=~(cv2.dilate(((h[...,1]>150)&(h[...,0]>24)&(h[...,0]<48)).astype(np.uint8),np.ones((5,5)))>0); g=c[...,:3].max(2)*.93; c[m,:3]=np.stack([g[m]]*3,1).astype(np.uint8)
def nrm(n,a):
    cv2.imwrite(f'm/{n}.png',a); m=(a[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); R=60.; z=np.sqrt(np.minimum(d,R)*(2*R-np.minimum(d,R))); z=cv2.GaussianBlur(z.astype(np.float32),(0,0),6)+cv2.GaussianBlur(cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),3)*.10
    gx=cv2.Sobel(z,5,1,0)/8; gy=cv2.Sobel(z,5,0,1)/8; N=np.dstack([-gx,-gy,np.ones_like(z)]); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite(f'm/{n}_n.jpg',((N[...,::-1]*.5+.5)*255).astype(np.uint8),[1,92]); print(n,a.shape[1],a.shape[0])
def poly(q,P,f=.7): m=np.zeros(q.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(P)],255,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),f)
def withA(q,m): b=q.copy(); b[...,3]=(b[...,3].astype(int)*m.astype(int)//255).astype(np.uint8); return b
def solid(q,k=600):   # only the biggest piece and what touches it
    n,l,st,_=cv2.connectedComponentsWithStats((q[...,3]>30).astype(np.uint8)); q[~np.isin(l,[i for i in range(1,n) if st[i,4]>k]),3]=0; return q
# --- the relaxed keeper
q=C('c_calm'); hair(q,100,0,440,345); m=box(q,413,236,445,262)&(q[...,:3].max(2)<120); paint(q,m,4); grey(q,85,320,260,470); grey(q,400,320,510,450); nrm('k_calm',solid(q))
q=C('c_sit'); hair(q,140,0,470,350); hair(q,640,690,720,740); grey(q,140,360,540,600); nrm('k_sit',solid(q))
q=C('c_dive'); hair(q,330,0,640,200); grey(q,560,220,860,470); nrm('k_dive',solid(q))
# --- defenders
def scrib(q,x0,y0,x1,y1): c=q[y0:y1,x0:x1,:3]; med=np.median(c.reshape(-1,3),0); m=np.zeros(q.shape[:2],bool); m[y0:y1,x0:x1]=np.abs(c.astype(int)-med).sum(2)>45; paint(q,m,4)
import importlib,crops0
q=crops0.get('8',3); hair(q,0,0,q.shape[1],530,(.12,.20,.34)); hair(q,440,690,530,800,(.5,.6,.8)); scrib(q,400,514,430,530); q[box(q,455,740,495,775)&(q[...,0].astype(int)-q[...,2]>25),3]=0; nrm('l_sing',solid(q,2000))
q=crops0.get('8',1); hair(q,0,0,q.shape[1],440); scrib(q,348,533,382,546); nrm('dante',solid(q,2000))
# --- Muller: ball off, body / near leg apart
q=C('m_kick'); q[(poly(q,[(0,570),(170,570),(166,690),(110,716),(110,760),(0,760)],0.01)>0)&(np.hypot(*(np.indices(q.shape[:2])[::-1]-np.array([84,658])[:,None,None]))<78),3]=0
hair(q,370,0,680,240,(.20,.32,.46)); m=box(q,466,642,490,662)&(q[...,:3].min(2)>70); paint(q,m,4)
H,W=q.shape[:2]; Y,X=np.mgrid[:H,:W]; piv=(505,618); disc=np.hypot(X-piv[0],Y-piv[1])<70
under=(Y-530>(X-520)*.86+6)            # below the shirt hem
near=(poly(q,[(100,600),(300,560),(405,540),(505,520),(530,540),(560,580),(575,618),(560,665),(515,688),(480,684),(440,656),(330,700),(280,770),(100,790)],.01)>0)&((X<505)|disc)&(under|(X<520))
leg=withA(q,cv2.GaussianBlur((near*255).astype(np.uint8),(0,0),.8)); nrm('m_leg',solid(leg))
bod=q.copy(); keep=~near|(disc&(X>470)); bod[~keep,3]=0
# round, plain dark hip where the near thigh was
cap=(np.hypot(X-520,Y-618)<66)&under; bod[cap&near,:3]=(22,20,20); bod[cap&near,3]=255; bod[near&~cap,3]=0; rim=cv2.dilate((bod[...,3]>128).astype(np.uint8),np.ones((3,3)))
nrm('m_body',solid(bod,3000))
row=[]
for n in ['k_calm','k_sit','k_dive','l_sing','dante','m_body','m_leg']:
    a=cv2.imread(f'm/{n}.png',-1); al=a[...,3:]/255.; v=(a[...,:3]*al+np.array([200,60,200])*(1-al)).astype(np.uint8); s=700/max(v.shape[:2]); v=cv2.resize(v,None,fx=s,fy=s,interpolation=3); p=np.zeros((700,700,3),np.uint8); p[:v.shape[0],:v.shape[1]]=v; row.append(p)
row.append(row[0]*0); cv2.imwrite('g1.jpg',np.vstack([np.hstack(row[:4]),np.hstack(row[4:])]))
