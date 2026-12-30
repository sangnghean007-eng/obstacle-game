# khung can giay cham bong: cat giay+bong+cang chan tu K6-3, dat truoc nen san van dong ban dem
import cv2,numpy as np
f=cv2.imread('goc/K6-3q.png')
x0,y0,x1,y1=262,50,602,600
c=f[y0:y1,x0:x1].copy(); H,W=c.shape[:2]
# co = vung loang tu mep, mau xanh co
hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); 
co=((hsv[...,0]>32)&(hsv[...,0]<62)&(hsv[...,2]<158)&(hsv[...,2]>70)).astype(np.uint8)
co=cv2.morphologyEx(co,cv2.MORPH_OPEN,np.ones((2,2)))
n,l,st,_=cv2.connectedComponentsWithStats(1-co,connectivity=4)
big=np.argsort(-st[1:,4])[:4]+1; print([(i,st[i].tolist()) for i in big])
m=np.zeros((H,W),np.uint8)
for i in big:
    if st[i][4]>1500 and not st[i][0]==0: m[l==i]=1
# lap lo ben trong
inv=cv2.copyMakeBorder(1-m,1,1,1,1,cv2.BORDER_CONSTANT,value=1); cv2.floodFill(inv,None,(0,0),2); m=(inv[1:-1,1:-1]!=2).astype(np.uint8)
np.save('mchan.npy',m)
v=c.copy(); v[m==0]=(200,0,200)
cv2.imwrite('z.jpg',cv2.resize(np.hstack([c,v]),None,fx=1.6,fy=1.6))
# nen: khan dai dem nhin tu duoi len, mo
W2,H2=1080,1920
# lam sach mep mat na: giu phan bong + giay + chan, bo vet co
e=cv2.erode(m,np.ones((3,3))); k=(hsv[...,0]>30)&(hsv[...,0]<48)&(hsv[...,1]>95)&(hsv[...,2]>95)&(hsv[...,2]<175)
bien=cv2.dilate(1-m,np.ones((9,9))); m2=m.copy(); m2[(bien>0)&k&(np.arange(H)[:,None]>250)]=0; m2[(bien>0)&k&(np.arange(W)[None]>150)&(np.arange(H)[:,None]<250)]=0
m2=cv2.morphologyEx(m2,cv2.MORPH_OPEN,np.ones((4,4)))
n,l,st,_=cv2.connectedComponentsWithStats(m2); keep=[i for i in range(1,n) if st[i][4]>3000]; m2=np.isin(l,keep).astype(np.uint8)
b=np.zeros((H2,W2,3),np.float32); yy=np.linspace(0,1,H2)[:,None]
b[:]=np.array([34,20,10])+yy[...,None]*np.array([34,22,8])
rng=np.random.default_rng(4)
def bez(y,a): return int(y+a*0)
for x in range(W2):                       # khan dai cong
    t=(x-W2/2)/(W2/2); mai=int(760-330*t*t); duoi=int(1500-90*t*t)
    b[mai:mai+46,x]=(92,74,60); b[mai+46:duoi,x]=(66,46,32); b[duoi:duoi+70,x]=(120,84,150); b[duoi+70:,x]=(48,104,66)
n1=rng.integers(0,3,(H2//14+1,W2//14+1)); cc=np.array([[150,96,40],[190,190,195],[44,36,30]],np.float32)[n1]; cc=cv2.resize(cc,(W2,H2),interpolation=cv2.INTER_NEAREST)
for x in range(W2):
    t=(x-W2/2)/(W2/2); mai=int(760-330*t*t); duoi=int(1500-90*t*t); b[mai+90:duoi-20,x]=b[mai+90:duoi-20,x]*.55+cc[mai+90:duoi-20,x]*.3
b=cv2.GaussianBlur(b,(0,0),13)
g=np.zeros_like(b)
for i in range(-4,5):                      # den
    t=i/4.4; x=int(W2/2+t*W2/2); y=int(735-330*t*t); cv2.circle(g,(x,y),26,(255,250,240),-1)
b=np.clip(b+cv2.GaussianBlur(g,(0,0),9)*1.1+cv2.GaussianBlur(g,(0,0),60)*1.9,0,255)
S=3.25; M=cv2.getRotationMatrix2D((W/2,H/2),-6,S); M[0,2]+=W2/2-W/2-25; M[1,2]+=H2/2-H/2+90
fg=cv2.warpAffine(c,M,(W2,H2),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
a=cv2.warpAffine(cv2.GaussianBlur(m2.astype(np.float32),(0,0),1.1),M,(W2,H2),flags=cv2.INTER_CUBIC); a=np.clip((a-.8)*5,0,1); a=cv2.GaussianBlur(a,(0,0),1.2)[...,None]
o=(b*(1-a)+fg*a).astype(np.uint8); cv2.imwrite('goc/K6-4nhap.png',o); cv2.imwrite('z.jpg',cv2.resize(o,(540,960)))
