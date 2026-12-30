# dan huy hieu, AROYA, King's Cup (bo in ao chung) len clip K6 canh 1, 2, bam chuyen dong ao
import cv2,numpy as np,functools
raw=functools.lru_cache(80)(lambda k:cv2.imread(f'/tmp/v8/k6f/{int(k)+1:03d}.png'))
T={n:cv2.imread('/tmp/v8/in-ao/%s.png'%n,-1).astype(np.float32)/255 for n in ('huy-hieu','aroya','kings-cup')}
for t in T.values(): t[...,:3]*=t[...,3:]
# canh: (khung goc, [ (ten, tam neo trong png (0-1), x, y, rong, goc theo chieu kim dong ho) ], vung bam nguc, vung bam tay ao)
C={1:(92,range(88,138),[('huy-hieu',(.5,.63),852,1100,47,35,'n'),('aroya',(.5,.5),815,1047,52,43,'n'),('kings-cup',(.5,.5),950,1186,33,-8,'t')],(780,1060,95),(935,1190,75)),
   2:(138,range(138,168),[('huy-hieu',(.5,.63),851,645,45,23,'n'),('aroya',(.5,.5),806,606,50,33,'n'),('kings-cup',(.5,.5),968,679,33,-20,'t')],(810,640,95),(960,690,75))}
@functools.lru_cache(4)
def bam(c):
    k0,ks,_,n,t=C[c]; g=lambda k:cv2.cvtColor(raw(k),cv2.COLOR_BGR2GRAY); R={'n':{k0:np.eye(2,3)},'t':{k0:np.eye(2,3)}}
    for v,(x,y,r) in (('n',n),('t',t)):
        m=np.zeros((1920,1080),np.uint8); cv2.circle(m,(x,y),r,255,-1); hs=cv2.cvtColor(raw(k0),cv2.COLOR_BGR2HSV); ao=((hs[...,0]>12)&(hs[...,0]<35)&(hs[...,1]>100)).astype(np.uint8)*255; m&=cv2.dilate(cv2.morphologyEx(ao,cv2.MORPH_CLOSE,np.ones((25,25))),np.ones((5,5)))
        p0=cv2.goodFeaturesToTrack(g(k0),200,.01,4,mask=m)
        for d in (1,-1):
            p=p0.copy(); q0=p0.copy(); k=k0
            while k+d in ks:
                p1,s,_=cv2.calcOpticalFlowPyrLK(g(k),g(k+d),p,None,winSize=(21,21),maxLevel=3); s=s[:,0]==1; p,q0=p1[s],q0[s]; k+=d
                M,inl=cv2.estimateAffinePartial2D(q0,p,ransacReprojThreshold=2.5); R[v][k]=M
        ks_=sorted(R[v]); A=np.array([R[v][k] for k in ks_]); 
        for i,k in enumerate(ks_): R[v][k]=A[max(0,i-2):i+3].mean(0) if 1<i<len(ks_)-2 else A[i]
    return R
def dan(o,k):
    c=1 if k<138 else 2
    if k not in C[c][1]: return o
    R=bam(c); o=o.astype(np.float32); hs=cv2.cvtColor(o.astype(np.uint8),cv2.COLOR_BGR2HSV); sh=(cv2.GaussianBlur(o,(0,0),6).max(2,keepdims=True)/232).clip(.6,1.04)
    ao=((hs[...,0]>12)&(hs[...,0]<125)&(hs[...,1]>60)).astype(np.uint8)
    for ten,(ax,ay),x,y,w,goc,v in C[c][2]:
        t=T[ten]; h_,w_=t.shape[:2]; s=w/w_; a=np.radians(goc); A=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])*s; b=np.array([x,y])-A@np.array([ax*w_,ay*h_]); Rk=R[v][k].copy(); Rk[:,2]+=(np.array([8.,-31.])*np.clip((k-108)/20,0,1) if (c==1 and v=='t') else 0); M=Rk@np.vstack([np.hstack([A,b[:,None]]),[0,0,1]])
        q=cv2.warpAffine(cv2.GaussianBlur(t,(0,0),.42/s),M,(1080,1920),flags=cv2.INTER_LINEAR).clip(0,1); al=q[...,3:]
        if ten=='kings-cup':       # chi trong tay ao: khong de qua vien den ra ngoai
            z=raw(k); m=np.zeros((1920,1080),np.uint8); cx,cy=(Rk@np.array([x,y,1])).astype(int); lo=((z.max(2)>95)&((hs[...,0]<40)|(hs[...,1]<70))&(hs[...,2]>120)).astype(np.uint8); x0,y0=cx-60,cy-60; lo_=lo[y0:y0+120,x0:min(1080,x0+120)]; lo_=cv2.morphologyEx(lo_,cv2.MORPH_OPEN,np.ones((3,3))); n,l,st,_=cv2.connectedComponentsWithStats(lo_,connectivity=4); j=l[60-6,60-6] or l[60,60]; 
            if j: m[y0:y0+120,x0:min(1080,x0+120)]=cv2.morphologyEx((l==j).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15)))
            f=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None]; al=al*f; q=q*f
        o=o*(1-al)+q[...,:3]*255*sh
    return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    I=[(92,740,960),(110,700,1080),(128,640,1230),(138,740,540),(152,680,560),(164,640,580)]; z=[]
    for k,x,y in I: z.append(cv2.resize(dan(raw(k),k)[y:y+300,x:x+340],(660,582),interpolation=cv2.INTER_CUBIC))
    cv2.imwrite('/tmp/v8/z.jpg',np.vstack([np.hstack(z[:3]),np.hstack(z[3:])]))
