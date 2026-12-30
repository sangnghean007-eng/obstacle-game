# cat tam 4 cot Gemini -> du/<ten>.png 1080x1920. python3 catdu.py so ten1 ten2 ten3 ten4
import cv2,numpy as np,sys
i=cv2.imread(f'/mnt/user-data/uploads/Downloads/Gemini_Generated_Image ({sys.argv[1]}).jpeg'); H,W=i.shape[:2]
col=(i.min(2)>225).mean(0); cut=[]
for k in (1,2,3):
    c=int(W*k/4); r=col[c-60:c+60]; z=np.where(r>.8)[0]; cut.append((c-60+z.min(),c-60+z.max()) if len(z) else (c,c))
X=[0]+[b+4 for _,b in cut],[a-4 for a,_ in cut]+[W]
# phan cat tren (0 = giu mep tren, 1 = giu mep duoi)
DY={'M2-A':.0,'M9-B':.35,'M3-A':.1,'M3-D':.15,'M2-D':.0,'M10-A':.35,'M7-C':.35,'K62':.12,'K125':.6,'M3-C':.2,'M5-Ak':.8,'M7-A':.5,'M1-A':.25,'M1-C':.2,'M3-Bk':.45,'M2-B':.62,'M8-C':.3,'K145':.35,'K102':.35,'K88':.5}
r=[]
for n,a,b in zip(sys.argv[2:],*X):
    q=i[:,a:b]; w,h=q.shape[1],q.shape[0]; s=max(1080/w,1920/h); q=cv2.resize(q,(round(w*s),round(h*s)),interpolation=cv2.INTER_CUBIC); y=int((q.shape[0]-1920)*DY.get(n,.5)); x=(q.shape[1]-1080)//2; q=q[y:y+1920,x:x+1080]; cv2.imwrite(f'du/{n}.png',q); print(n,a,b,w/h); r.append(cv2.resize(q,(480,853),interpolation=3))
cv2.imwrite('a.jpg',np.hstack(r),[1,92])
