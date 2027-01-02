# Cat 4 dang khoi to Gemini, ghep mat goc da duyet vao. python3 ghep_mat.py to.jpg thu_muc_ra
import sys,numpy as np,cv2,time
t0=time.time(); S=2688/2000; G='/mnt/project-files/kho/ronaldo-mat-goc/'
to=cv2.imread(sys.argv[1]); out=sys.argv[2]
def nen(im,seed,tol):
    m=np.zeros((im.shape[0]+2,im.shape[1]+2),np.uint8); im2=cv2.copyMakeBorder(im,1,1,1,1,cv2.BORDER_CONSTANT,value=seed)
    m=np.zeros((im2.shape[0]+2,im2.shape[1]+2),np.uint8)
    cv2.floodFill(im2,m,(0,0),0,(tol,)*3,(tol,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4)
    return 255-m[2:-2,2:-2]
bg=np.median(to[:40,:40].reshape(-1,3),0)
A=nen(to,tuple(map(float,bg)),14)
# ke ho kin giua tay va than: to lai theo mau nen
kin=(np.abs(to.astype(int)-bg).max(2)<9).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(kin,cv2.MORPH_OPEN,np.ones((3,3))))
for i in range(1,n):
    if st[i,4]>250: A[l==i]=0
rgba=np.dstack([to,A])
def dau(f,poly,top,chin,k):
    im=cv2.imread(G+f); a=nen(im,(255,255,255),12)
    P=np.array(poly,float); q=np.zeros(a.shape,np.uint8); cv2.fillPoly(q,[np.int32(P*k)],255)
    return np.dstack([im,np.minimum(a,q)]),np.array(top,float)*k,np.array(chin,float)*k
k1,k2=1872/600,3720/600
nghieng=dau('mat-goc-DA-DUYET.png',[(40,0),(460,0),(460,290),(392,335),(335,322),(262,385),(180,428),(110,432),(62,408),(48,300)],(255,32),(108,428),k1)
thang=dau('nhin-thang-chuan.png',[(x-533,y) for x,y in [(660,0),(910,0),(910,212),(868,222),(852,268),(818,298),(785,308),(752,298),(730,262),(708,225),(660,212)]],(252,32),(252,305),k2)
cui=[]
for f in ('bt_mim','bt_rang_1'):
    im=cv2.imread(f'/mnt/project-files/kho/may-ve/hoc-mat/{f}.png'); cui.append((np.dstack([im,cv2.erode(nen(im,(255,255,255),30),np.ones((5,5)))]),np.array((290,68),float),np.array((240,575),float)))
# moi dang: khung cat, dinh dau, cam, mat goc
F=[((60,215,410,1080),(250,230),(248,347),thang),((525,305,1090,1075),(648,319),(628,443),cui[0]),
   ((975,180,1545,1080),(1346,192),(1334,292),cui[1]),((1535,80,1950,1080),(1752,172),(1752,287),thang)]
for i,((x0,y0,x1,y1),top,chin,(h,ht,hc)) in enumerate(F,1):
    top=np.array(top)*S; chin=np.array(chin)*S; H=np.linalg.norm(chin-top)
    c=rgba.copy()
    e=np.zeros(A.shape,np.uint8); mid=(top+chin)/2; co=any(h is q[0] for q in cui)
    cv2.ellipse(e,(int(mid[0]),int(mid[1]-.08*H)),(int(.46*H),int(.52*H)),0,0,360,255,-1)
    yy=np.mgrid[0:A.shape[0],0:A.shape[1]][0]
    hsv=cv2.cvtColor(to,cv2.COLOR_BGR2HSV); ao=((hsv[:,:,0]>=20)&(hsv[:,:,0]<=35)&(hsv[:,:,1]>150)&(hsv[:,:,2]>150)&(A>0)).astype(np.uint8)
    ao=cv2.morphologyEx(ao,cv2.MORPH_OPEN,np.ones((3,3)))
    ao=cv2.dilate(ao,np.ones((9,9)))&((hsv[:,:,2]<110)|(ao>0)).astype(np.uint8)   # ao kem net muc vien co
    if co: cv2.ellipse(e,(int(mid[0]+.06*H),int(mid[1]-.08*H)),(int(.66*H),int(.62*H)),0,0,360,255,-1); e[yy>chin[1]+(.30 if h is cui[0][0] else .04)*H]=0
    if not co: e[yy>chin[1]+.07*H]=0   # giu cam va co cua dang Gemini, mat goc phu len
    c[(e>0)&(ao==0),3]=0
    if co:
        s=H*1.04/np.linalg.norm(hc-ht); hm=hc; dm=chin+[.04*H,-.01*H]
    else:
        s=H*1.05/np.linalg.norm(hc-ht); hm=(ht+hc)/2; dm=mid+[0,-.02*H]
    def da(x,a):
        q=cv2.cvtColor(x,cv2.COLOR_BGR2HSV); return (q[:,:,0]>=3)&(q[:,:,0]<=19)&(q[:,:,1]>55)&(q[:,:,1]<215)&(q[:,:,2]>110)&(a>128)
    L0=cv2.cvtColor(c[:,:,:3],cv2.COLOR_BGR2LAB).astype(float); Lh=cv2.cvtColor(h[:,:,:3],cv2.COLOR_BGR2LAB).astype(float)
    m0=da(c[:,:,:3],c[:,:,3]); d=np.median(Lh[da(h[:,:,:3],h[:,:,3])],0)-np.median(L0[m0],0)
    wm=cv2.GaussianBlur(m0.astype(np.float32),(0,0),1.2)[:,:,None]
    c[:,:,:3]=cv2.cvtColor(np.uint8(np.clip(L0+d*wm,0,255)),cv2.COLOR_LAB2BGR)
    M=np.float32([[s,0,dm[0]-s*hm[0]],[0,s,dm[1]-s*hm[1]]])
    sm=cv2.GaussianBlur(h,(0,0),max(.1,.4/s)); w=cv2.warpAffine(sm,M,(A.shape[1],A.shape[0]),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    a=w[:,:,3:]/255.; old=c[:,:,3:]/255.; na=a+old*(1-a)
    c=np.dstack([np.uint8((w[:,:,:3]*a+c[:,:,:3]*old*(1-a))/np.maximum(na,1e-6)),np.uint8(na[:,:,0]*255)])
    if not co:   # got mau nhon cua co cu thua ra hai ben ham
        sil=(c[:,:,3]>100).astype(np.uint8); op=cv2.morphologyEx(sil,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(.2*H),)*2))
        c[(sil>0)&(op==0)&(a[:,:,0]<.5)&(np.abs(yy-chin[1])<.3*H),3]=0
    if co:   # co chui vao trong co ao
        m=cv2.medianBlur(ao*255,7); m=(m>0)&(A>0)&(yy>chin[1]-.25*H); c[m]=rgba[m]
    o=c[int(y0*S):int(y1*S),int(x0*S):int(x1*S)].copy()
    n,l,st,_=cv2.connectedComponentsWithStats((o[:,:,3]>40).astype(np.uint8))
    o[l!=1+np.argmax(st[1:,4]),3]=0
    o[:,:,3]=cv2.GaussianBlur(cv2.erode(o[:,:,3],np.ones((3,3))),(3,3),0)
    sil=(o[:,:,3]>128).astype(np.uint8); vien=(sil>0)&(cv2.erode(sil,np.ones((5,5)))==0)
    o[vien,:3]=(o[vien,:3]*.3+np.array((20,18,25))*.7).astype(np.uint8)
    cv2.imwrite(f'{out}/dang-{i}.png',o)
print('xong',round(time.time()-t0,1),'s')
