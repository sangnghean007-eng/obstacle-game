# ve bu mui giay bi mep khung xen: giay day du o khung moc -> bam ECC sang khung khac
import cv2,numpy as np,functools
Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
rd=lambda n:cv2.imread(f'/tmp/v8/k6f/{Rn(n)+1:03d}.png')
G=lambda a:cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(0,0),1.5).astype(np.float32)
# (moc, da giac giay+tat trang o khung moc, day khung)
B={'duoi':dict(moc=92,pg=[(10,1264),(22,1263),(50,1287),(85,1311),(118,1332),(110,1386),(62,1402),(28,1392),(8,1360),(2,1335),(1,1300)],r=range(92,71,-1)),
   'tren':dict(moc=100,pg=[(38,981),(50,976),(62,982),(97,1049),(125,1090),(150,1102),(140,1166),(98,1168),(60,1178),(36,1166),(36,1140),(23,1064),(22,1018)],r=range(100,109))}
def bam(b):
    d=B[b]; R=rd(d['moc']); g=G(R); m=np.zeros(g.shape,np.uint8); cv2.fillPoly(m,[np.int32(d['pg'])],1); m=cv2.erode(m,np.ones((5,5))); M=np.eye(2,3,dtype=np.float32); K={}
    ys=np.where(m)[0]; 
    for n in d['r']:
        if n!=d['moc']:
            A=np.vstack([M,[0,0,1]]); q=np.linalg.inv(A)@np.array([70,ys.mean(),1]); y0=max(0,int(q[1])-170); t=G(rd(n)); best=(-1,None)
            for dy in range(-24,25,8):
                I=M.copy(); I[:,2]+=I[:,:2]@np.float32([0,y0+dy]); 
                try: c,Q=cv2.findTransformECC(t[y0:y0+340,2:260],g,np.float32(I+np.float32([[0,0,2*I[0,0]],[0,0,2*I[1,0]]])),cv2.MOTION_AFFINE,(3,120,1e-5),m,3)
                except cv2.error: continue
                if c>best[0]: best=(c,Q)
            Q=best[1].copy(); Q[:,2]-=Q[:,:2]@np.float32([2,y0]); M=Q; print(b,n,round(best[0],3),end=' ')
        K[n]=M.copy()
    print(); return K
if __name__=='__main__':
    K={b:bam(b) for b in B}; np.save('chanD.npy',K,allow_pickle=True); L=[]
    for b,ns in (('duoi',(72,75,78,81,84,87)),('tren',(103,104,105,106,107,108))):
        R=rd(B[b]['moc']); r=[]
        for n in ns:
            M=K[b][n]; o=np.zeros((1920,1160,3),np.uint8); o[:,80:]=rd(n); T=np.float32([[1,0,-80],[0,1,0],[0,0,1]]); q=cv2.warpAffine(R,(np.vstack([M,[0,0,1]])@T)[:2].astype(np.float32),(1160,1920),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); y=1150 if b=='duoi' else 1130+(n-103)*24-130; o[:,:88]=q[:,:88]; r.append(o[y:y+330,0:330])
        L.append(np.hstack(r))
    cv2.imwrite('z1.jpg',np.vstack(L))
