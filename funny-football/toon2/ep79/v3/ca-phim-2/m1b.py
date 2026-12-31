# in ao dau, giay, bong, gang len bon tranh mo dau (to Gemini m1moi.png 2688x1512) -> 4 tranh 1080x1920
import cv2,numpy as np
from nhoA import Q
from nhoB import chuanh
K=2688/1900; o=cv2.imread('m1moi.png').astype(np.float32); G=o.copy()
k5=cv2.imread('goc/K6-5.png')
def trang(x,y,w,h):
    c=cv2.resize(k5[y-h//2:y+h//2,x-w//2:x+w//2],None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC).astype(np.float32); c=cv2.GaussianBlur(c,(0,0),2.5); a=((c.min(2)-105)/70).clip(0,1); return np.dstack([np.full(c.shape,238,np.float32),a*255])
A=cv2.resize(k5[440:940,230:560],None,fx=2,fy=2,interpolation=4)[312:360,466:502].astype(np.float32); A=cv2.resize(A,None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC); H=np.dstack([np.full(A.shape,240,np.float32),((cv2.GaussianBlur(A,(0,0),1.5).min(2)-100)/70).clip(0,1)*255]); PM=trang(408,611,30,22)
def dat(a,x,y,w,g=0,mk=None,alp=.95):
    x*=K;y*=K;w*=K; s=w/a.shape[1]; a=a.astype(np.float32).copy()
    if s<.8: a[...,:3]*=a[...,3:]/255; a=cv2.GaussianBlur(a,(0,0),.42/s)
    else: a[...,:3]*=a[...,3:]/255
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),-g,s); M[:,2]+=[x-a.shape[1]/2,y-a.shape[0]/2]; r=cv2.warpAffine(a,M,(o.shape[1],o.shape[0])); al=r[...,3:]/255*alp; sh=np.clip(cv2.GaussianBlur(G[...,2],(0,0),3)/245,.55,1.05)[...,None] if mk=='vang' else 1
    if mk is not None:
        h=cv2.cvtColor(G.astype(np.uint8),cv2.COLOR_BGR2HSV); m=((h[...,0]>18)&(h[...,0]<34)&(h[...,1]>120)) if mk=='vang' else (G.max(2)<95); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7))); al=al*cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]
    o[:]=o*(1-al)+r[...,:3]*alp*sh*(al/np.maximum(r[...,3:]/255*alp,1e-3))
KF,HH,NK,AR,KC=[Q[k] for k in ('kafd','huy-hieu','nike','aroya','kings-cup')]; B=(30,70,150); W=(240,240,240); V='vang'
def giay(x0,y0,x1,y1,mau):
    x0,y0,x1,y1=[int(v*K) for v in (x0,y0,x1,y1)]; c=o[y0:y1,x0:x1]; h=cv2.cvtColor(c.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); m=((h[...,1]<62)&(h[...,2]>95)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)))); m=np.isin(l,[i for i in range(1,n) if s[i,4]>300])&(m>0); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]; v=c.mean(2,keepdims=True)/205; c[:]=c*(1-m)+np.float32(mau)*v*m
# A: Ronaldo va hai dong doi
dat(KF,246,425,118,0,V); dat(NK,205,385,30,-6,V); dat(HH,290,386,32,0,V); dat(AR,246,398,34,0,V,.85)
dat(chuanh('7',90,B),178,700,12,0,V); dat(HH,176,722,15,0,V); dat(NK,318,728,20,-8,V)
dat(KF,76,520,84,2,V); dat(HH,103,470,20,0,V); dat(KF,408,520,84,-2,V); dat(HH,436,476,20,0,V); dat(NK,376,470,18,-6,V)
giay(85,945,172,1015,(70,205,70)); giay(318,945,402,1015,(70,205,70)); giay(350,890,470,945,(235,238,238))
# B: Al-Hassan 19, bong that, Bounou xa
dat(chuanh('19',90,B),782,556,22,-8,V); dat(HH,779,581,14,-8,V); dat(HH,690,462,20,30,V)
bg=cv2.imread('bong_sach.png',-1).astype(np.float32); ov=np.zeros(o.shape[:2],np.uint8)
hb=cv2.cvtColor(G.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); da=((hb[...,0]<16)&(hb[...,1]>85)&(hb[...,2]>70)); da[int(738*K):]=False; da=cv2.morphologyEx(da.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))); da=cv2.dilate(da,np.ones((5,5)))
tay=o.copy(); dat(bg,661,822,2*98.5,0,None,1.); d_=cv2.GaussianBlur(da.astype(np.float32),(0,0),.8)[...,None]; Y,X=np.mgrid[:o.shape[0],:o.shape[1]]; vung=((X>int(570*K))&(X<int(670*K))&(Y>int(640*K))&(Y<int(745*K)))[...,None]; o[:]=np.where(vung,o*(1-d_)+tay*d_,o)
cv2.circle(o,(int(661*K),int(822*K)),int(97.5*K),(18,16,16),4,cv2.LINE_AA)
dat(H,699,612,5); dat(chuanh('SAVVY',60,W),691,622,17)
# C: Bounou
dat(PM,1120,470,32,0,'den'); dat(H,1262,468,30,0,'den'); dat(chuanh('SAVVY',90,W),1190,545,175,0,'den'); cv2.rectangle(o,(int(1186*K),int(463*K)),(int(1204*K),int(469*K)),(40,40,205),-1)
dat(H,1088,985,22,4,'den'); dat(chuanh('37',90,W),1088,962,20,4,'den')
# gang: co tay den vien do
pg=np.zeros(o.shape[:2],np.uint8)
for p in ([(1122,614),(1156,586),(1196,632),(1160,664)],[(1284,618),(1338,600),(1346,640),(1300,658)]): cv2.fillPoly(pg,[np.int32(np.float32(p)*K)],1)
h=cv2.cvtColor(G.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); m=((h[...,1]<100)&(h[...,2]>90)&(h[...,0]<42)&(pg>0)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1)[...,None]; o[:]=o*(1-m)+(G*np.float32([.17,.16,.17])+8)*m
# D: Ronaldo cuoi guong
dat(NK,1545,868,50,-6,V); dat(HH,1722,880,56,2,V); dat(AR,1630,888,66,0,V,.85); dat(KF,1632,968,210,0,V)
o=o.clip(0,255).astype(np.uint8)
cut=[(0,464),(490,938),(962,1411),(1437,1900)]; top=[105,112,118,150]; R=[]
for (a,b),t,n in zip(cut,top,'ABCD'):
    w=b-a; h=w*16/9; c=o[int(t*K):int((t+h)*K),int(a*K):int(b*K)]; c=cv2.resize(c,(1080,1920),interpolation=cv2.INTER_LANCZOS4); c=np.clip(c+.35*(c.astype(np.float32)-cv2.GaussianBlur(c,(0,0),2)),0,255).astype(np.uint8); cv2.imwrite(f'goc/M1-{n}.png',c); R.append(cv2.resize(c,(500,889),interpolation=3))
cv2.imwrite('z.jpg',np.hstack(R))
