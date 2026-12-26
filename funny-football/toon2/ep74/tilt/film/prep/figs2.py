# sheets 12 to 17 (Muller run, wind-up, follow-through, joy; David Luiz; Cesar) -> m/*.png with normal maps
# run in the work folder: python3 figs2.py <tilt folder> [sheet ...]
import cv2,numpy as np,sys,cutall
T=sys.argv[1]+'/'; M=T+'film/m/'
def hair(q,H):   # cyan caught between hairs -> dark hair
    c=q[:H]; b,g,r=[c[...,i].astype(int) for i in range(3)]; mx=c[...,:3].max(2).astype(int); sat=mx-c[...,:3].min(2); seed=(sat*255<130*mx)&(b-r>14)&(b>=g-6)&(g>60)&(c[...,3]>0)
    m=(cv2.dilate(seed.astype(np.uint8),np.ones((3,3)))>0)&(sat*255<150*mx)&(b-r>-8)&(b>=g-14); L=c[...,:3].mean(2)[m]; c[m,:3]=np.stack([L*k+o for k,o in zip((.12,.17,.25),(12,15,22))],1).clip(0,255); c[m,3]=(c[m,3]*np.clip(1.15-L/235,.12,1)).astype(np.uint8)
def nrm(n,a):
    cv2.imwrite(f'{M}{n}.png',a); m=(a[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); R=60.; z=np.sqrt(np.minimum(d,R)*(2*R-np.minimum(d,R))); z=cv2.GaussianBlur(z.astype(np.float32),(0,0),6)+cv2.GaussianBlur(cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),3)*.10
    gx=cv2.Sobel(z,5,1,0)/8; gy=cv2.Sobel(z,5,0,1)/8; N=np.dstack([-gx,-gy,np.ones_like(z)]); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite(f'{M}{n}_n.jpg',((N[...,::-1]*.5+.5)*255).astype(np.uint8),[1,92]); print(n,a.shape[1],a.shape[0])
out=[]
for s,names in {'12':('m_sprint','m_wind','m_follow','m_joy'),'13':('l_horror','l_knees','k_wrong','k_knees'),'15':('kl_run','kl_wind','kl_follow','kl_joy'),'16':('kr_run','kr_wind','kr_follow','kr_joy'),'17':('k_up','k_save','k_proud','k_vain'),'14':('k_hope','k_flat','l_hope','l_flat')}.items():
    if len(sys.argv)>2 and s not in sys.argv[2:]: continue
    i=cv2.imread(f'{T}sheet{s}.png',-1); Q=i if i.shape[2]==4 and i[5,5,3]<10 else cutall.alpha(f'{T}sheet{s}.png'); n,l,st,ce=cv2.connectedComponentsWithStats((Q[...,3]>40).astype(np.uint8)); big=[k for k in range(1,n) if st[k,4]>60000]; assert len(big)==4,[st[k] for k in big]
    big.sort(key=lambda k:(ce[k][1]>1000,ce[k][0]))
    for k,nm in zip(big,names):
        x,y,w,h=st[k][:4]; m=cv2.dilate((l==k).astype(np.uint8),np.ones((3,3)))>0; q=Q.copy(); q[~m,3]=0; q=q[max(0,y-8):y+h+8,max(0,x-8):x+w+8].copy(); hair(q,int(h*(.36 if nm!='k_wrong' else .4)))
        if nm=='l_hope': hair(q[:,430:],560); hair(q[:,:140],430)          # curls that hang lower than the head
        if nm=='l_flat': hair(q[:,:475],h)
        if nm=='k_hope': z=(slice(470,570),slice(160,245)); o=cv2.imread(f'{T}sheet{s}.png')[max(0,y-8):,max(0,x-8):]; q[z][...,:3]=o[z]; q[z][...,3]=255   # the white sleeve badge had been taken for background
        nrm(nm,q)
        v=(q[...,:3]*(q[...,3:]/255.)+np.array([170,40,170])*(1-q[...,3:]/255.)).astype(np.uint8); p=np.zeros((1000,1000,3),np.uint8); v=v[:1000,:1000]; p[:v.shape[0],:v.shape[1]]=v
        for g in range(0,1000,100): cv2.line(p,(g,0),(g,999),(255,255,255),1); cv2.line(p,(0,g),(999,g),(255,255,255),1); cv2.putText(p,str(g),(g,12),0,.45,(255,255,255),1)
        out.append(p)
if out: cv2.imwrite('g12.jpg',np.vstack([np.hstack(out[i:i+2]) for i in range(0,len(out),2)]))
