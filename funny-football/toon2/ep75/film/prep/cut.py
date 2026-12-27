# sheets -> film/m/<name>.png + normal maps; python3 cut.py [sheet ...]; run from ep75/
import cv2,numpy as np,sys
sys.path.insert(0,'../ep74/tilt/film/prep'); from cutall import alpha
M='film/m/'
NAMES={'kepa_front':('k_jog','k_what','k_no','k_thumb'),'kepa_back':('kb_walk','kb_stop','kb_wave','kb_thumb'),'sarri':('s_come','s_jaw','s_rage','s_storm'),'cab_off':('c_jog','c_shrug','o_up','o_down'),'luiz_moss':('l_run','l_beg','r_run','r_ask'),'others':('rudi','azpi','aguero','sterling'),'stride':('c_jog2','kb_walk2','l_run2','r_run2')}
def nrm(n,a):
    cv2.imwrite(f'{M}{n}.png',a); m=(a[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5); R=60.; z=np.sqrt(np.minimum(d,R)*(2*R-np.minimum(d,R))); z=cv2.GaussianBlur(z.astype(np.float32),(0,0),6)+cv2.GaussianBlur(cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),3)*.10
    gx=cv2.Sobel(z,5,1,0)/8; gy=cv2.Sobel(z,5,0,1)/8; N=np.dstack([-gx,-gy,np.ones_like(z)]); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite(f'{M}{n}_n.jpg',((N[...,::-1]*.5+.5)*255).astype(np.uint8),[1,92])
def curls(c):
    b,g,r=[c[...,i].astype(int) for i in range(3)]; mx=c[...,:3].max(2).astype(int); sat=mx-c[...,:3].min(2); seed=(sat*255<130*mx)&(b-r>14)&(b>=g-6)&(g>60)&(c[...,3]>0)
    m=(cv2.dilate(seed.astype(np.uint8),np.ones((3,3)))>0)&(sat*255<150*mx)&(b-r>-8)&(b>=g-14); L=c[...,:3].mean(2)[m]; c[m,:3]=np.stack([L*k+o for k,o in zip((.14,.20,.32),(14,20,34))],1).clip(0,255); c[m,3]=(c[m,3]*np.clip(1.15-L/235,.12,1)).astype(np.uint8)
def put(q,out,nm):
    v=(q[...,:3]*(q[...,3:]/255.)+np.array([170,40,170])*(1-q[...,3:]/255.)).astype(np.uint8); p=np.zeros((1050,1000,3),np.uint8); v=v[:1050,:1000]; p[:v.shape[0],:v.shape[1]]=v
    for g in range(0,1050,100): cv2.line(p,(0,g),(999,g),(255,255,255),1); cv2.putText(p,str(g),(2,g+22),0,.7,(255,255,255),2); g<1000 and (cv2.line(p,(g,0),(g,1049),(255,255,255),1),cv2.putText(p,str(g),(g+2,1040),0,.7,(255,255,255),2))
    cv2.putText(p,f'{nm} {q.shape[1]}x{q.shape[0]}',(420,1010),0,1.1,(0,255,255),3); out.append(p)
for s in sys.argv[1:] or NAMES:
    out=[]; Q=alpha(f'sheets/{s}.png',60); n,l,st,ce=cv2.connectedComponentsWithStats((Q[...,3]>40).astype(np.uint8)); big=sorted([k for k in range(1,n) if st[k,4]>60000],key=lambda k:(ce[k][1]>1000,ce[k][0])); assert len(big)==4,[st[k] for k in big]
    if s=='sarri':
        k=[k for k in range(1,n) if 4000<st[k,4]<60000][0]; x,y,w,h=st[k][:4]; q=Q[y-6:y+h+6,x-6:x+w+6].copy(); q[l[y-6:y+h+6,x-6:x+w+6]!=k,3]=0; nrm('bottle',q); print('bottle',q.shape)
    for k,nm in zip(big,NAMES[s]):
        x,y,w,h=st[k][:4]; m=cv2.dilate((l==k).astype(np.uint8),np.ones((3,3)))>0; q=Q.copy(); q[~m,3]=0; q=q[max(0,y-8):y+h+8,max(0,x-8):x+w+8].copy()
        if nm in('l_run','l_beg','l_run2'): curls(q[:int(h*.47)])
        nrm(nm,q); put(q,out,nm)
    cv2.imwrite(f'/tmp/w/g_{s}.jpg',cv2.resize(np.hstack(out),None,fx=.5,fy=.5,interpolation=3))
