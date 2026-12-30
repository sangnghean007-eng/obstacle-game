# cat tam 4 cot Gemini -> du/<ten>.png 1080x1920. python3 catdu.py so ten1 ten2 ten3 ten4
import cv2,numpy as np,sys
i=cv2.imread(f'/mnt/user-data/uploads/Downloads/Gemini_Generated_Image ({sys.argv[1]}).jpeg'); H,W=i.shape[:2]
col=(i.min(2)>225).mean(0); cut=[]
for k in (1,2,3):
    c=int(W*k/4); r=col[c-60:c+60]; z=np.where(r>.8)[0]; cut.append((c-60+z.min(),c-60+z.max()) if len(z) else (c,c))
X=[0]+[b+4 for _,b in cut],[a-4 for a,_ in cut]+[W]
r=[]
for n,a,b in zip(sys.argv[2:],*X):
    q=i[:,a:b]; w,h=q.shape[1],q.shape[0]; s=max(1080/w,1920/h); q=cv2.resize(q,(round(w*s),round(h*s)),interpolation=cv2.INTER_CUBIC); y=(q.shape[0]-1920)//2; x=(q.shape[1]-1080)//2; q=q[y:y+1920,x:x+1080]; cv2.imwrite(f'du/{n}.png',q); print(n,a,b,w/h); r.append(cv2.resize(q,(480,853),interpolation=3))
cv2.imwrite('a.jpg',np.hstack(r),[1,92])
