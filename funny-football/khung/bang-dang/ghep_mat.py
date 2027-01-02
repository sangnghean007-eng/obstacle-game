# Dan mat goc da duyet len hinh may ve:  ghep_mat.py vao ra dinh_x dinh_y cam_y
import cv2,numpy as np,sys
G='/mnt/project-files/kho/ronaldo-mat-goc/'
vao,ra=sys.argv[1:3]; X,top,chin=map(float,sys.argv[3:6])
S=4; im=cv2.resize(cv2.imread(vao),None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); X*=S; top*=S; chin*=S
h=cv2.imread(G+'nhin-thang-chuan.png'); k=3720/600
b=cv2.copyMakeBorder(h,1,1,1,1,cv2.BORDER_CONSTANT,value=(255,255,255)); m=np.zeros((b.shape[0]+2,b.shape[1]+2),np.uint8)
cv2.floodFill(b,m,(0,0),0,(12,)*3,(12,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8)|4); a=255-m[2:-2,2:-2]
Q=[(x-533,y) for x,y in [(660,0),(910,0),(910,212),(868,222),(852,268),(818,298),(785,308),(752,298),(730,262),(708,225),(660,212)]]
q=np.zeros(a.shape,np.uint8); cv2.fillPoly(q,[np.int32(np.array(Q)*k)],255); a=np.minimum(a,q)
def da(x,mk):
    v=cv2.cvtColor(x,cv2.COLOR_BGR2HSV); return (v[:,:,0]>=3)&(v[:,:,0]<=19)&(v[:,:,1]>55)&(v[:,:,1]<215)&(v[:,:,2]>110)&mk
# nhuom da than theo mat
L=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float); md=da(im,np.ones(im.shape[:2],bool))
d=np.median(cv2.cvtColor(h,cv2.COLOR_BGR2LAB)[da(h,a>128)],0)-np.median(L[md],0)
im=cv2.cvtColor(np.uint8(np.clip(L+d*cv2.GaussianBlur(md.astype(np.float32),(0,0),2)[:,:,None],0,255)),cv2.COLOR_LAB2BGR)
# xoa dau may ve, giu co
H=chin-top; e=np.zeros(im.shape[:2],np.uint8); cv2.ellipse(e,(int(X),int(top+H*.42)),(int(H*.47),int(H*.53)),0,0,360,255,-1)
e[int(chin-H*.14):]=0; r=int(chin-H*.14)+4
im[e>0]=255
x0,x1=int(X-H*.36),int(X+H*.36)
for y in range(int(chin-H*.34),r): im[y,x0:x1]=im[r,x0:x1]   # keo co len sau cam
ht,hc=np.array((252,32))*k,np.array((252,305))*k
s=H*1.04/np.linalg.norm(hc-ht); hm=(ht+hc)/2
M=np.float32([[s,0,X-s*hm[0]],[0,s,(top+chin)/2-s*hm[1]]])
h_=cv2.warpAffine(cv2.GaussianBlur(h,(0,0),.4/s),M,(im.shape[1],im.shape[0])); a_=cv2.warpAffine(a,M,(im.shape[1],im.shape[0]))[:,:,None]/255.
cv2.imwrite(ra,np.uint8(h_*a_+im*(1-a_)))
