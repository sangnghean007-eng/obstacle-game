# K6-6: doi nen khung mat om dau sang san cua K6-2, lau tan nhang
import cv2,numpy as np
f=cv2.imread('goc/K6-6.png'); H,W=f.shape[:2]; a=np.load('mat_a.npy')
P=lambda l:np.array([[x*2,y*2] for x,y in l],np.int32)
a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5)))
cv2.fillPoly(a,[P([(186,262),(196,205),(243,186),(262,186),(288,186),(330,200),(352,262),(345,300),(200,280)])],1)
cv2.fillPoly(a,[P([(376,288),(412,266),(442,308),(404,336)])],1)
cv2.fillPoly(a,[P([(34,545),(120,470),(130,600),(92,640)])],1); cv2.fillPoly(a,[P([(380,800),(125,815),(180,960),(380,960),(384,832)])],1)
inv=cv2.copyMakeBorder(1-a,2,0,2,2,cv2.BORDER_CONSTANT,value=1); cv2.floodFill(inv,None,(0,0),2); lo=(inv[2:,2:-2]==1).astype(np.uint8)
k,l,st,_=cv2.connectedComponentsWithStats(lo); 
for i in range(1,k):
    if st[i][4]<16000: a[l==i]=1
g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
vien=(g<62).astype(np.uint8); mo=cv2.dilate(a,cv2.getStructuringElement(2,(23,23))); a=np.maximum(a,mo&cv2.morphologyEx(vien,cv2.MORPH_OPEN,np.ones((3,3))))
a=cv2.dilate(a,cv2.getStructuringElement(2,(5,5)))
c=np.clip((cv2.GaussianBlur(a.astype(np.float32),(0,0),4)-.5)*4+.5,0,1)
v=np.clip(c-cv2.erode(c,cv2.getStructuringElement(2,(9,9))),0,1); v=cv2.GaussianBlur(v,(0,0),.8)[...,None]
n=np.load('chanlop.npz')['n']
M=np.float32([[1.0,0,0],[0,1.0,-60]]); n=cv2.warpAffine(n,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
# lau tan nhang tren ma
t=np.zeros((H,W),np.uint8); cv2.fillPoly(t,[P([(192,345),(250,360),(250,420),(195,420)]),P([(300,345),(344,340),(346,400),(312,410)])],1)
bh=(cv2.morphologyEx(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.MORPH_BLACKHAT,np.ones((13,13)))>14).astype(np.uint8)&t
f=cv2.inpaint(f,cv2.dilate(bh,np.ones((5,5))),5,cv2.INPAINT_TELEA)
fg=f*(1-v)+np.array([14,12,16])*v
o=n*(1-c[...,None])+fg*c[...,None]
cv2.imwrite('goc/K6-6b.png',o.clip(0,255).astype(np.uint8)); cv2.imwrite('z.jpg',cv2.resize(o.clip(0,255).astype(np.uint8),(720,1280),interpolation=cv2.INTER_AREA))
