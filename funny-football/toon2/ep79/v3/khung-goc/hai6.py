# hai dong doi 2 va 25 om dau (Z-Image hai1): sua ao dung tran, mau ve K6 -> goc/K6-8.png
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
k=1.875; W,H=1080,1920
o=cv2.resize(cv2.imread('/tmp/w/hai1.png'),(W,H),interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(o,(0,0),2); o=np.clip(o*1.5-b*.5,0,255).astype(np.uint8)
hs=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); Y,X=np.mgrid[0:H,0:W]; x,y=X/k,Y/k
xanh=((hs[...,0]>88)&(hs[...,0]<125)&(hs[...,1]>70)&(hs[...,2]>40))
def vung(ds):
    m=np.zeros((H,W),np.uint8); [cv2.fillPoly(m,[np.int32(np.array(p)*k)],1) for p in ds]; return m
# co, bo tay xanh -> vang; so 25 nguc va ong quan trai -> vang
vien=vung([[(147,318),(216,318),(216,332),(147,332)],[(28,322),(62,322),(62,392),(28,392)],[(310,315),(346,315),(346,368),(310,368)],[(413,326),(462,326),(462,366),(398,366),(398,334),(413,334)],[(520,322),(540,322),(540,366),(520,366)],[(334,344),(366,344),(366,384),(334,384)]])
so=vung([[(428,386),(478,386),(478,434),(428,434)],[(480,614),(514,614),(515,676),(480,676)]])
vang=((hs[...,0]>18)&(hs[...,0]<34)&(hs[...,1]>130)&(hs[...,2]>110)).astype(np.uint8); gan=cv2.dilate(cv2.morphologyEx(vang,cv2.MORPH_OPEN,np.ones((15,15))),np.ones((61,61)))
nl,lb,st,_=cv2.connectedComponentsWithStats((xanh&(vien>0)&(gan>0)).astype(np.uint8)); mm=np.isin(lb,[j for j in range(1,nl) if st[j,4]>60]).astype(np.uint8); m=cv2.morphologyEx(cv2.dilate(mm,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((5,5))); v=o.astype(np.float32)
f=cv2.GaussianBlur(m.astype(np.float32),(0,0),1)[...,None]; lum=v.max(2,keepdims=True); den=((hs[...,2]<46)&(m==0))[...,None]; vg=np.array([34,212,244])*np.clip(.55+lum/330,.6,1); v=np.where(den,v,v*(1-f)+vg*f)
o=v.clip(0,255).astype(np.uint8); m=cv2.dilate(((cv2.cvtColor(o,cv2.COLOR_BGR2HSV)[...,0]>40)&(so>0)&(o[...,0]>50)).astype(np.uint8),np.ones((11,11)))*so
yl=np.float32([34,205,240]); o=cv2.inpaint(o,m,5,cv2.INPAINT_TELEA); v=o.astype(np.float32); f=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]; nn=cv2.GaussianBlur(v,(0,0),12); _g=((v[...,2]>150)&(v[...,1]>130)&(v[...,0]<110)&(m==0)&(so>-1)).astype(np.float32)
_w=cv2.GaussianBlur(_g,(0,0),11)[...,None]+1e-4; nv=cv2.GaussianBlur(v*_g[...,None],(0,0),11)/_w; v=v*(1-f)+nv*f
# ong quan trai cua 25: to lai ca manh, vien va co ben ngoai
_c=v[int(612*k):int(684*k),int(526*k):int(540*k)].copy(); v[int(612*k):int(684*k),int(511*k):int(525*k)]=_c
_p=np.zeros((H,W),np.float32); cv2.fillPoly(_p,[np.int32(np.array([(478,600),(508,600),(514,683),(482,683)])*k)],1.,cv2.LINE_AA); _p=cv2.GaussianBlur(_p,(0,0),3.5)[...,None]*(x[...,None]<516); _t=np.clip((x-(496+(y-606)*.07))/3,0,1)[...,None]; _L=np.median(v[int(640*k):int(662*k),int(420*k):int(440*k)].reshape(-1,3),0); _Q=v[int(612*k):int(676*k),int(466*k):int(479*k)].reshape(-1,3); _L2=np.median(_Q[_Q[:,2]>215],0); _yy=((y-600)/83)[...,None]; print(_L,_L2); _e=np.clip((x-(489+(y-600)*.06)+4*np.sin((y-600)/19))/2.2,0,1)[...,None]; mau=_L2*(1-_e)+_L2*np.float32([.62,.76,.83])*_e; v=v*(1-_p)+mau*_p
_l=np.zeros((H,W),np.float32); cv2.polylines(_l,[np.int32(np.array([(506.5,580),(508.5,604),(510.5,625),(513,652),(515.5,684)])*k*16)],False,1.,4,cv2.LINE_AA,4); _l=_l[...,None]; v=v*(1-_l)+np.float32([18,18,14])*_l
# huy hieu quan
_h=np.zeros((H,W),np.float32); cv2.circle(_h,(int(392.5*k),int(669.5*k)),int(14.5*k),1.,-1); _h=cv2.GaussianBlur(_h,(0,0),2)[...,None]; v=v*(1-_h)+_L*_h
def dat(a,cx,cy,w,goc=0,bong=True):
    """a: RGBA float da nhan alpha hoac L; cx,cy,w theo he 576"""
    global v; h_,w_=a.shape[:2]; s=w*k/w_; M=cv2.getRotationMatrix2D((w_/2,h_/2),goc,s); M[0,2]+=cx*k-w_/2; M[1,2]+=cy*k-h_/2; q=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),max(.01,.42/s)),M,(W,H)); al=q[...,3:]; sh=np.clip(cv2.GaussianBlur(v,(0,0),3).max(2,keepdims=True)/240,.65,1.03); v=v*(1-al)+q[...,:3]*255*sh
T={n:cv2.imread('/tmp/v8/in-ao/%s.png'%n,-1).astype(np.float32)/255 for n in ('huy-hieu','aroya','kafd','nike','kings-cup')}
for t in T.values(): t[...,:3]*=t[...,3:]
def chu(s,co,w,h,mau=(150,62,24)):
    i=Image.new('L',(w,h)); ImageDraw.Draw(i).text((w//2,h//2),s,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',co),fill=255,anchor='mm'); a=np.array(i).astype(np.float32)/255; return np.dstack([a*mau[0]/255,a*mau[1]/255,a*mau[2]/255,a])
# huy hieu cu tren nguc 25: xoa roi dan bo da duyet
cv_=np.zeros((H,W),np.float32); cv2.circle(cv_,(int(478*k),int(377*k)),int(15*k),1.,-1); cv_=cv2.GaussianBlur(cv_,(0,0),3)[...,None]; v=v*(1-cv_)+nv*cv_
nk=np.zeros((H,W),np.float32); cv2.ellipse(nk,(int(413*k),int(377*k)),(int(13*k),int(8*k)),0,0,360,1.,-1); nk=cv2.GaussianBlur(nk,(0,0),3)[...,None]; v=v*(1-nk)+nv*nk
dat(T['nike'],412,378,19,-4); dat(T['huy-hieu'],474,376,25,-4); dat(T['aroya'],444,383,30,-3); dat(T['kafd'],441,412,72,-3)
dat(T['nike'],494,655,12,-6)
dat(chu('25',120,200,140),394,646,17,4); dat(T['huy-hieu'],393,668,17,4) 
# lung so 2: ten tren so
dat(chu('AL-GHANNAM',100,760,140),190,368,92,1)
# soc xanh manh dut doan
for (x0,y0,x1,y1) in ((424,425,420,548),(462,425,466,548),(140,350,132,600),(238,350,244,600)):
    L=np.zeros((H,W),np.float32); n=int((y1-y0)/9)
    for j in range(n):
        if j%4==3: continue
        a=j/n; c=(j+.8)/n; cv2.line(L,(int((x0+(x1-x0)*a)*k*16),int((y0+(y1-y0)*a)*k*16)),(int((x0+(x1-x0)*c)*k*16),int((y0+(y1-y0)*c)*k*16)),1.,1,cv2.LINE_AA,4)
    L=cv2.GaussianBlur(L,(0,0),.8)[...,None]*.75; v=v*(1-L)+np.float32([130,80,50])*L
# co ve tong K6, ao vang bot choi, khan dai mo nhe
o=v.clip(0,255).astype(np.uint8); hs=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); t=cv2.resize(cv2.imread('goc/K6-2.png'),(W,H)); TT=cv2.cvtColor(t[1480:1900],cv2.COLOR_BGR2LAB).reshape(-1,3).astype(np.float32); L=cv2.cvtColor(o,cv2.COLOR_BGR2LAB).astype(np.float32); co=((hs[...,0]>33)&(hs[...,0]<85)&(hs[...,1]>60)); co[:900]=False; mu,sd=L[co].mean(0),L[co].std(0); g=cv2.cvtColor(((L-mu)*np.minimum(1,TT.std(0)/sd*1.15)+TT.mean(0)).clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
f=cv2.GaussianBlur(co.astype(np.float32),(0,0),1.1)[...,None]; o=(o*(1-f)+g*f).astype(np.uint8)
hs=cv2.cvtColor(o,cv2.COLOR_BGR2HSV).astype(np.float32); a=((hs[...,0]>15)&(hs[...,0]<34)&(hs[...,1]>150)); hs[...,1]=np.where(a,hs[...,1]*.86,hs[...,1]); hs[...,2]=np.where(a,hs[...,2]*.96,hs[...,2]); o=cv2.cvtColor(hs.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
hs=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); gi=vung([[(346,866),(400,866),(400,930),(346,930)],[(452,858),(532,858),(532,914),(452,914)]]); a=((gi>0)&(hs[...,0]>100)&(hs[...,0]<150)&(hs[...,1]>28)&(hs[...,2]>38)).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5)))*(hs[...,2]>38); a=cv2.GaussianBlur(a.astype(np.float32),(0,0),1)[...,None]; lu=(o.max(2,keepdims=True).astype(np.float32)-35)/90; o=(o*(1-a)+np.clip(np.float32([50,205,190])*np.clip(.45+.6*lu,.4,1.12),0,255)*a).astype(np.uint8)
z_=1.065; o=cv2.warpAffine(o,np.float32([[z_,0,-.5*(z_-1)*W],[0,z_,0]]),(W,H),flags=cv2.INTER_LANCZOS4)
cv2.imwrite('goc/K6-8.png',o); cv2.imwrite('z.jpg',np.hstack([cv2.resize(o,(810,1440),interpolation=3),np.vstack([cv2.resize(o[560:860,680:980],(720,720)),cv2.resize(o[560:1020,100:560],(720,720))]),np.vstack([cv2.resize(o[1140:1480,700:1040],(720,720)),cv2.resize(o[1680:1920,660:900],(720,720))])]))
