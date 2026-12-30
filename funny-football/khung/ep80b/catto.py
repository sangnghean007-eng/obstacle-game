"""python3 catto.py to.jpg ten1 ten2 ...: cắt tờ Gemini (vạch trắng ngăn) thành khung 720x1280 mau/<ten>-goc.jpg"""
import cv2,numpy as np,sys
i=cv2.imread(sys.argv[1]); W=i.shape[1]; c=np.where(i.min(axis=(0,2))>200)[0]; g=[(q[0],q[-1]) for q in np.split(c,np.where(np.diff(c)>20)[0]+1) if len(q)>4]; e=[0]+[int(v) for a in g for v in a]+[W]; print(i.shape,e)
for n,t in enumerate(sys.argv[2:]):
    c=i[4:-4,e[2*n]+4:e[2*n+1]-3]; w=min(c.shape[1],round(c.shape[0]*9/16)); h=min(c.shape[0],round(c.shape[1]*16/9)); x=(c.shape[1]-w)//2; y=(c.shape[0]-h)//2; cv2.imwrite(f'mau/{t}-goc.jpg',cv2.resize(c[y:y+h,x:x+w],(720,1280),interpolation=cv2.INTER_CUBIC),[1,95])
