# dan huy hieu, AROYA, King's Cup (bo in ao chung) len clip K6 canh 1, 2, bam chuyen dong ao
import cv2,numpy as np,functools
raw=functools.lru_cache(80)(lambda k:cv2.imread(f'/tmp/v8/k6f/{int(k)+1:03d}.png'))
T={n:cv2.imread('/tmp/v8/in-ao/%s.png'%n,-1).astype(np.float32)/255 for n in ('huy-hieu','aroya','kings-cup','so-7')}
for t in T.values(): t[...,:3]*=t[...,3:]
# canh: (khung goc, [ (ten, tam neo trong png (0-1), x, y, rong, goc theo chieu kim dong ho) ], vung bam nguc, vung bam tay ao)
C={1:(92,range(61,138),[('so-7',(.5,.5),578,1020,27,142,'s'),('huy-hieu',(.5,.63),852,1100,47,35,'n'),('aroya',(.5,.5),815,1047,52,43,'n'),('kings-cup',(.5,.5),950,1186,33,-8,'t')],(780,1060,95),(935,1190,75),(560,1020,95)),
   2:(138,range(138,168),[('so-7',(.5,.5),500,716,30,84,'s'),('huy-hieu',(.5,.63),851,645,45,23,'n'),('aroya',(.5,.5),806,606,50,33,'n'),('kings-cup',(.5,.5),968,679,33,-20,'t')],(810,640,95),(960,690,75),(500,730,85))}
@functools.lru_cache(4)
def bam(c):
    k0,ks,_,n,t,sh=C[c]; g=lambda k:cv2.cvtColor(raw(k),cv2.COLOR_BGR2GRAY); R={'n':{k0:np.eye(2,3)},'t':{k0:np.eye(2,3)},'s':{k0:np.eye(2,3)}}
    for v,(x,y,r) in (('n',n),('t',t),('s',sh)):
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
    # quan: xoa mau so cut (net xanh khong phai huy hieu tron)
    cx,cy=(R['s'][k]@np.array([575,1010,1] if c==1 else [498,722,1])).astype(int); hx,hy=(R['s'][k]@np.array([564,981,1] if c==1 else [465,757,1])).astype(int); x0,x1,y0,y1=cx-85,cx+85,cy-85,cy+85
    z=o[y0:y1,x0:x1].clip(0,255).astype(np.uint8); h3=cv2.cvtColor(z,cv2.COLOR_BGR2HSV); mx=((h3[...,0]>90)&(h3[...,0]<128)&(h3[...,1]>60)).astype(np.uint8); yy,xx=np.mgrid[0:y1-y0,0:x1-x0]; mx[np.hypot(xx+x0-hx,yy+y0-hy)<17]=0
    den=h3[...,2]<62; vang=((h3[...,0]>14)&(h3[...,0]<34)&(h3[...,1]>90)).astype(np.uint8)
    if c==1: vg=cv2.erode(cv2.morphologyEx(vang,cv2.MORPH_CLOSE,np.ones((29,29))),np.ones((9,9))); mx*=vg; mx=cv2.dilate(mx,np.ones((11,11)))*cv2.dilate(vg,np.ones((5,5)))
    else:
        mx=((h3[...,0]>75)&(h3[...,0]<132)&(h3[...,1]>28)&~den).astype(np.uint8); mx[np.hypot(xx+x0-hx,yy+y0-hy)<17]=0; mx[:,:max(0,hx-x0-26)]=0; mx=cv2.dilate(mx,np.ones((9,9)))
        vg=cv2.morphologyEx(np.maximum(vang,mx),cv2.MORPH_CLOSE,np.ones((5,5))); ngoai=((h3[...,0]>34)&(h3[...,0]<60)&(h3[...,2]<150)).astype(np.uint8); ngoai=cv2.dilate(cv2.morphologyEx(ngoai,cv2.MORPH_OPEN,np.ones((13,13))),np.ones((3,3))); mx=cv2.morphologyEx(mx,cv2.MORPH_CLOSE,np.ones((9,9))); mx[(ngoai>0)|(den&(h3[...,1]<120))]=0
    mx[np.hypot(xx+x0-hx,yy+y0-hy)<15]=0
    if c==2 and mx.any(): # to bang vang lan can roi bong nhe
        v_=vang.copy(); v_[mx>0]=0; w_=cv2.GaussianBlur(v_.astype(np.float32),(0,0),9)[...,None]+1e-4; nenv=cv2.GaussianBlur(z.astype(np.float32)*v_[...,None],(0,0),9)/w_; f_=cv2.GaussianBlur(mx.astype(np.float32),(0,0),.8)[...,None]; z=(z*(1-f_)+nenv*f_).clip(0,255).astype(np.uint8); mx[:]=0
    o[y0:y1,x0:x1]=cv2.inpaint(z,mx,5,cv2.INPAINT_TELEA).astype(np.float32)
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
    I=[(64,430,740),(64,740,780),(76,460,820),(92,450,880),(128,380,1160),(138,380,600),(146,380,580),(160,360,560)]; z=[]
    for k,x,y in I: z.append(cv2.resize(dan(raw(k),k)[y:y+240,x:x+240],(480,480),interpolation=cv2.INTER_CUBIC))
    cv2.imwrite('/tmp/v8/z.jpg',np.vstack([np.hstack(z[:4]),np.hstack(z[4:])]))
