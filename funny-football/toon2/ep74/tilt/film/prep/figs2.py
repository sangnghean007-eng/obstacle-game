# sheets 12 to 22 (scorers: run, wind-up, follow-through, joy; David Luiz; Cesar; referee; fans) -> m/*.png with normal maps
# run in the work folder: python3 figs2.py <tilt folder> [sheet ...]
import cv2,numpy as np,sys,cutall
T=sys.argv[1]+'/'; M=T+'film/m/'
def hair(q,H):   # cyan caught between hairs -> dark hair
    c=q[:H]; b,g,r=[c[...,i].astype(int) for i in range(3)]; mx=c[...,:3].max(2).astype(int); sat=mx-c[...,:3].min(2); seed=(sat*255<130*mx)&(b-r>14)&(b>=g-6)&(g>60)&(c[...,3]>0)
    m=(cv2.dilate(seed.astype(np.uint8),np.ones((3,3)))>0)&(sat*255<150*mx)&(b-r>-8)&(b>=g-14); L=c[...,:3].mean(2)[m]; c[m,:3]=np.stack([L*k+o for k,o in zip((.12,.17,.25),(12,15,22))],1).clip(0,255); c[m,3]=(c[m,3]*np.clip(1.15-L/235,.12,1)).astype(np.uint8)
def nrm(n,a):
    cv2.imwrite(f'{M}{n}.png',a); m=(a[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); R=60.; z=np.sqrt(np.minimum(d,R)*(2*R-np.minimum(d,R))); z=cv2.GaussianBlur(z.astype(np.float32),(0,0),6)+cv2.GaussianBlur(cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),3)*.10
    gx=cv2.Sobel(z,5,1,0)/8; gy=cv2.Sobel(z,5,0,1)/8; N=np.dstack([-gx,-gy,np.ones_like(z)]); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite(f'{M}{n}_n.jpg',((N[...,::-1]*.5+.5)*255).astype(np.uint8),[1,92]); print(n,a.shape[1],a.shape[0])
BLOT={'s_run':[(205,312,240,345),(268,358,295,380)],'s_wind':[(378,292,458,324),(450,345,498,380),(328,455,356,474)],'s_vwind':[(355,248,415,280),(413,268,482,324)],'s_joy':[(432,300,475,334),(372,350,402,388),(492,340,518,375)]}
out=[]
for s,names in {'12':('m_sprint','m_wind','m_follow','m_joy'),'13':('l_horror','l_knees','k_wrong','k_knees'),'15':('kl_run','kl_wind','kl_follow','kl_joy'),'16':('kr_run','kr_wind','kr_follow','kr_joy'),'17':('k_up','k_save','k_proud','k_vain'),'18':('kh_run','kh_wind','kh_follow','kh_joy'),'19':('s_run','s_wind','s_vwind','s_joy'),'20':('o_run','o_wind','ref_watch','ref_blow'),'21':('f_trophy','f_paint','f_scarf','f_dog'),'22':('c_old','c_big','c_woman','c_hat'),'23':('s_towel','s_no','l_pray','k_rest'),'14':('k_hope','k_flat','l_hope','l_flat')}.items():
    if len(sys.argv)>2 and s not in sys.argv[2:]: continue
    i=cv2.imread(f'{T}sheet{s}.png',-1); Q=i if i.shape[2]==4 and i[5,5,3]<10 else cutall.alpha(f'{T}sheet{s}.png',40 if s in ('21','22') else 220); n,l,st,ce=cv2.connectedComponentsWithStats((Q[...,3]>40).astype(np.uint8)); big=[k for k in range(1,n) if st[k,4]>60000]; assert len(big)==4,[st[k] for k in big]
    big.sort(key=lambda k:(ce[k][1]>1000,ce[k][0]))
    for k,nm in zip(big,names):
        x,y,w,h=st[k][:4]; m=cv2.dilate((l==k).astype(np.uint8),np.ones((3,3)))>0; q=Q.copy(); q[~m,3]=0; q=q[max(0,y-8):y+h+8,max(0,x-8):x+w+8].copy(); s in ('19','21','22') or nm in ('s_towel','s_no') or hair(q,int(h*{'18':.235,'20':.18}.get(s,.4 if nm=='k_wrong' else .36)))          # blond hair and hats have no dark curls to repair
        if nm=='c_woman': hair(q,h)
        if nm=='f_scarf': e=q[230:350,195:440].copy(); hair(q,h); q[230:350,195:440]=e          # not the whites of her eyes
        if nm=='f_paint': hair(q,130); hair(q[:,:195],h)
        if nm=='f_dog': hair(q[370:640,:300],300)
        if nm=='c_hat': hair(q[480:620,290:],140)
        if s in ('18','20'): z=q[int(h*.945):]; c=z[...,:3].astype(int); z[(c[...,0]-c[...,2]>(30 if s=='20' else 8))&(c[...,:3].max(2)>70),3]=0          # painted shadow under the boots
        for x0,y0,x1,y1 in BLOT.get(nm,()): z=q[y0:y1,x0:x1,:3]; c=z.astype(int); m=((c.min(2)>70)|(c.sum(2)>330)).astype(np.uint8); m=cv2.dilate(m,np.ones((7,7))); w=q[y0-20:y1+20,x0-20:x1+20,:3].copy(); M2=np.zeros(w.shape[:2],np.uint8); M2[20:-20,20:-20]=m; q[y0-20:y1+20,x0-20:x1+20,:3]=cv2.inpaint(w,M2,5,cv2.INPAINT_TELEA)          # stray white blots on the shirt
        if nm=='l_hope': hair(q[:,430:],560); hair(q[:,:140],430)          # curls that hang lower than the head
        if nm=='l_flat': hair(q[:,:475],h)
        if nm=='k_hope': z=(slice(470,570),slice(160,245)); o=cv2.imread(f'{T}sheet{s}.png')[max(0,y-8):,max(0,x-8):]; q[z][...,:3]=o[z]; q[z][...,3]=255   # the white sleeve badge had been taken for background
        if nm=='l_pray':          # curls at the side, tears read as background
            hair(q[:520,410:],520); hair(q[:360,:160],360); n2,l2,s2,_=cv2.connectedComponentsWithStats((q[...,3]<200).astype(np.uint8),connectivity=4); a0=(l2==l2[0,0]); f=(~a0)&(q[...,3]<255); f[:,410:]=False; f[:60]=False; o=cv2.imread(f'{T}sheet{s}.png')[max(0,y-8):,max(0,x-8):][:q.shape[0],:q.shape[1]]; q[f,:3]=o[f,:3]; q[f,3]=255
        if s=='23': H=q.shape[0]; z=q[0 if nm=='k_rest' else int(H*(.80 if nm=='l_pray' else .93)):]; c=z[...,:3].astype(int); z[(c[...,0]-c[...,2]>(24 if nm in ('k_rest','l_pray') else 14))&(c.min(2)>(95 if nm in ('k_rest','l_pray') else 60)),3]=0          # painted shadow
        if nm=='l_pray': z=q[355:470,455:560]; c=z[...,:3].astype(int); pm=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(pm,[np.array([(12,8),(78,4),(92,88),(40,100)])],1); m=(pm>0)&(c.max(2)<95)&(c.max(2)-c.min(2)<28)&(z[...,3]>0); z[m,:3]=(c[m]*np.array([1.1,.55,.3])+np.array([95,40,8])).clip(0,255)          # captain's armband blue, as on his other pictures
        nrm(nm,q)
        v=(q[...,:3]*(q[...,3:]/255.)+np.array([170,40,170])*(1-q[...,3:]/255.)).astype(np.uint8); p=np.zeros((1000,1000,3),np.uint8); v=v[:1000,:1000]; p[:v.shape[0],:v.shape[1]]=v
        for g in range(0,1000,100): cv2.line(p,(g,0),(g,999),(255,255,255),1); cv2.line(p,(0,g),(999,g),(255,255,255),1); cv2.putText(p,str(g),(g,12),0,.45,(255,255,255),1)
        out.append(p)
if out: cv2.imwrite('g12.jpg',np.vstack([np.hstack(out[i:i+2]) for i in range(0,len(out),2)]))
