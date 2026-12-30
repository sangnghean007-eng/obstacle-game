# K6-4 ban 2: bong nam tren mu ban chan, nen lay tu K6-2 (cung troi, khan dai, den), 3 lop roi de lam dong
import cv2,numpy as np
W,H=1080,1920
# --- nen
k=cv2.imread('goc/K6-2q.png'); m=np.zeros((H,W),np.uint8)
hop=[[(20,380),(110,290),(320,290),(330,470),(160,480),(420,650),(470,740),(620,690),(450,600),(430,510),(520,510),(700,590),(820,590),(830,440),(990,440),(990,600),(1060,1010),(1080,1210),(960,1190),(960,900),(660,990),(480,1050),(330,1110),(130,1220),(10,1220),(20,1120),(280,1010),(400,900),(380,800),(200,690),(30,600)]]
cv2.fillPoly(m,[np.array(hop[0])],255); m=cv2.dilate(m,np.ones((31,31)))
hk=cv2.cvtColor(k,cv2.COLOR_BGR2HSV); vg=((hk[...,0]>10)&(hk[...,0]<75)&(hk[...,1]>95)&(hk[...,2]>70)).astype(np.uint8); vg[1040:]=0; m=np.maximum(m,cv2.dilate(vg,np.ones((25,25)))*255); m[500:1000,380:1080]=np.maximum(m[500:1000,380:1080],cv2.dilate((m[500:1000,380:1080]),np.ones((25,25))))
km=k[:,::-1]; mm=m[:,::-1]; n=k.copy(); s=(m>0)&(mm==0); n[s]=km[s]; con=((m>0)&(mm>0)).astype(np.uint8)*255
q=cv2.inpaint(cv2.resize(n,(270,480),interpolation=cv2.INTER_AREA),cv2.dilate(cv2.resize(con,(270,480)),np.ones((3,3))),6,cv2.INPAINT_TELEA); q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
a=cv2.GaussianBlur(con.astype(np.float32)/255,(0,0),6)[...,None]; n=(n*(1-a)+q*a).astype(np.uint8)
n[1415:1452]=(228,224,226)                              # bang trang, vet hong
for x in range(-60,1100,150): cv2.line(n,(x,1444),(x+60,1424),(170,70,225),9); cv2.circle(n,(x+92,1434),8,(170,70,225),-1)
rng=np.random.default_rng(2)
for _ in range(260):                                    # ao vang nhat cua co dong vien
    x,y=int(rng.integers(0,W)),int(rng.choice([rng.integers(1090,1220),rng.integers(1290,1400)])); cv2.circle(n,(x,y),6,(120,205,225),-1)
M=cv2.getRotationMatrix2D((540,1250),4,1.3); M[1,2]+=40
n=cv2.warpAffine(n,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); n=cv2.GaussianBlur(n,(0,0),11)
# --- chan, bong tu ban ve lai
z=cv2.resize(cv2.imread('/tmp/w/chan2.png'),(W,H),interpolation=cv2.INTER_LANCZOS4)
b=cv2.GaussianBlur(z,(0,0),1.6); z=np.clip(z*1.6-b*.6,0,255).astype(np.uint8)
f=cv2.imread('goc/K6-4nhap.png')
S=1.5; bc=(int(517*S),int(368*S)); br=int(177*S)
np.savez('chanlop.npz',n=n)
hs=cv2.cvtColor(z,cv2.COLOR_BGR2HSV)
bm=np.zeros((H,W),np.float32); cv2.ellipse(bm,(bc,(2*br*.957,2*br*1.012),0),1.,-1,cv2.LINE_AA)
nen=cv2.GaussianBlur(z,(0,0),1); 
# mat na chan: GrabCut tu mat na cu
g=np.load('mchan.npy'); 
import chanm; am=chanm.a
gc=np.full((H,W),cv2.GC_BGD,np.uint8); gc[cv2.dilate((am>.5).astype(np.uint8),np.ones((25,25)))>0]=cv2.GC_PR_BGD; gc[am>.5]=cv2.GC_PR_FGD; gc[cv2.erode((am>.5).astype(np.uint8),np.ones((15,15)))>0]=cv2.GC_FGD
np.savez('chanlop.npz',n=n,z=z,bm=bm,am=am,gc=gc)
