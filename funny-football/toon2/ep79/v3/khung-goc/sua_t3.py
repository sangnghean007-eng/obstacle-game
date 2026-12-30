# clip t3: Neves sut trung cot. Bo bong, vet sang cua Canva; ve bong cua minh: bay, dap cot 2 khung, vang ra. ghi t3n/ (khung ra, 30/giay)
import cv2,numpy as np,os
os.makedirs('t3n',exist_ok=True); W,H=1080,1920; rd=lambda j:cv2.imread(f't3/{j:03d}.jpg').astype(np.float32)
SP=cv2.imread('bong_sach.png',-1).astype(np.float32); a0=SP[...,3:]/255; SP=np.dstack([SP[...,:3]*a0,a0])
nen=np.median([rd(j) for j in (318,319,320,321,322)],0)
MK=np.zeros((H,W),np.float32); MK[690:1440,735:]=1; MK[690:1090,688:740]=1; MK[1440:1850,955:]=1; MK[700:1060,560:740]=1; MK[540:700,735:]=1; MK=cv2.GaussianBlur(MK,(0,0),4)[...,None]
def bong(o,x,y,r,g,sx=1.,sy=1.,mo=None):
    k=2*r/SP.shape[1]; s=SP; b=max(.01,.42/k); s=cv2.GaussianBlur(SP,(0,0),b); c,q=np.cos(np.radians(g))*k,np.sin(np.radians(g))*k
    M=np.float32([[c*sx,-q*sx,0],[q*sy,c*sy,0]]); h,w=SP.shape[:2]; M[:,2]=[x-M[0,0]*w/2-M[0,1]*h/2,y-M[1,0]*w/2-M[1,1]*h/2]; L=cv2.warpAffine(s,M,(W,H))
    if mo:
        n=9; L=sum(cv2.warpAffine(L,np.float32([[1,0,mo[0]*(i/(n-1)-.5)],[0,1,mo[1]*(i/(n-1)-.5)]]),(W,H)) for i in range(n))/n
    return o*(1-L[...,3:])+L[...,:3]
#     khung ra: (khung that, x,y,r)
BAY=[(895,1310,100),(862,1200,92),(828,1105,84),(794,1018,77),(762,950,71)]
VA=[(742,905,67),(743,906,67)]
VE=[(775,900,69),(812,912,72),(850,938,76),(888,978,81),(926,1032,87),(962,1100,94),(994,1180,102),(1022,1272,111),(1046,1378,121),(1066,1500,132),(1084,1634,144),(1098,1775,157)]
_v=np.float32(VE); VE=[tuple(float(np.interp(q,range(12),_v[:,k])) for k in range(3)) for q in np.linspace(0,11,19)]
R=[328,329]; ds=[None,None]+BAY+VA+VE; body=np.interp(np.arange(len(ds)),[0,1,len(ds)-1],[328,329,350])
for i,p in enumerate(ds):
    o=rd(int(round(body[i])))
    if p:
        o=o*(1-MK)+nen*MK; x,y,r=p; kc=p in VA; n=ds[i+1] if i+1<len(ds) else p; mo=None if kc else ((n[0]-x)*.16,(n[1]-y)*.16)
        ph=np.zeros((H,W),np.float32); 
        o=bong(o,x+(6 if kc else 0),y,r,i*23,.86 if kc else 1,1.06 if kc else 1,mo)
        if kc: o[:, :]=o
    cv2.imwrite(f't3n/{i:03d}.jpg',o.clip(0,255).astype(np.uint8),[1,97])
print(len(ds))
