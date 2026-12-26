# figures of every new sheet -> rgba crops f/<name>.png  (flood the cyan, un-mix the soft edge)
import cv2,numpy as np,os
os.makedirs('f2',exist_ok=True)
def alpha(p,hole=220):
    S=cv2.imread(p); H,W=S.shape[:2]; lab=cv2.cvtColor(S,cv2.COLOR_BGR2LAB).astype(np.float32); bgc=np.median(lab[2:30,2:200].reshape(-1,3),0); B=np.median(S[2:30,2:200].reshape(-1,3),0).astype(np.float32)
    d=np.linalg.norm((lab-bgc)*np.float32([.7,1.3,1.3]),axis=2); n,l,st,_=cv2.connectedComponentsWithStats((d<17).astype(np.uint8),connectivity=4); bg=np.isin(l,[i for i in range(1,n) if st[i,4]>hole])
    a=np.clip((d-10)/26,0,1); band=cv2.dilate(bg.astype(np.uint8),np.ones((5,5)))>0; A=np.where(bg,0,np.where(band,a,1)).astype(np.float32); C=S.astype(np.float32); e=(A>0)&(A<1); C[e]=((C[e]-B*(1-A[e][:,None]))/np.maximum(A[e][:,None],.12)).clip(0,255); return np.dstack([C,A*255]).astype(np.uint8)
def curls(q):  # pale cyan caught between curls -> dark hair
    b,g,r=[q[...,i].astype(int) for i in range(3)]; m=(b-r>18)&(g>70)&(q[...,3]>0); m=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0; m&=(b-r>-6); L=q[...,:3].mean(2)[m]; q[m,:3]=np.stack([L*.12+12,L*.16+16,L*.22+24],1).clip(0,255); q[m,3]=(q[m,3]*np.clip(1.2-L/240,.25,1)).astype(np.uint8)
if __name__=='__main__':
    names={'3':['m3','k3','kh3','s3'],'4':['c_calm','c_dive','c_sit','c_run'],'5':['s_wag','s_vol5','s_run','s_shrug'],'6':['m_kick','s_kick','s_vol','oscar'],'7':['a1','a2','a3','a4','b1','b2','b3','b4'],'8':['l_sing','dante','ferna','marc'],'2':['m2','k2','kr2','kh2']}
    for s,N in names.items():
        R=alpha(f'sheet{s}.png'); g=np.full(R.shape[:2]+(3,),(60,170,40),np.uint8); cv2.imwrite(f'r{s}.png',R)
        n,l,st,c=cv2.connectedComponentsWithStats((R[...,3]>40).astype(np.uint8)); big=[(st[i],i) for i in range(1,n) if st[i,4]>9000]
        for b,i in big: print(s,i,b)
