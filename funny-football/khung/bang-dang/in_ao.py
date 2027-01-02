# In huy hieu, nha tai tro, so, bang doi truong len 4 dang (chay sau ghep_mat.py). Toa do theo to rong 2000.
import cv2,numpy as np
S=2688/2000; I='/mnt/project-files/kho/ronaldo-mat-goc/toan-than/in-ao/'
BOX=[(60,215),(525,305),(975,180),(1535,80)]
# moi dang: tam nguc, be ngang KAFD, goc nghieng, ngang bop (3/4), gau tay ao trai, cho so 7
F=[((250,458),84,0,1.0,((337,487),(387,472)),(188,728)),
   ((694,532),80,18,.85,((851,455),(831,507)),(668,738)),
   ((1374,405),76,9,.85,((1403,298),(1405,342)),(1372,610)),
   ((1747,398),84,0,1.0,((1862,267),(1888,326)),(1680,640))]
def dan(o,f,tam,rong,goc,bop,ao):
    p=cv2.imread(I+f,-1); w=max(2,int(rong*S*bop)); h=int(p.shape[0]*rong*S/p.shape[1])
    p=cv2.resize(p,(w,h),interpolation=cv2.INTER_AREA)
    R=int(np.hypot(w,h))+4; q=np.zeros((R,R,4),np.uint8); q[(R-h)//2:(R-h)//2+h,(R-w)//2:(R-w)//2+w]=p
    q=cv2.warpAffine(q,cv2.getRotationMatrix2D((R/2,R/2),goc,1),(R,R))
    x,y=int(tam[0]-R/2),int(tam[1]-R/2); r=o[y:y+R,x:x+R]; q=q[:r.shape[0],:r.shape[1]]; m=ao[y:y+R,x:x+R]
    a=(q[:,:,3:]/255.)*m[:,:,None]
    # nhan theo bong ao de chu nam tren vai
    sh=np.clip(cv2.cvtColor(r[:,:,:3],cv2.COLOR_BGR2GRAY)/195.,0.35,1.05)[:,:,None]
    r[:,:,:3]=np.uint8(np.clip(r[:,:,:3]*(1-a)+q[:,:,:3]*sh*a,0,255))
for i,((x0,y0),(tam,k,goc,bop,gau,so)) in enumerate(zip(BOX,F),1):
    o=cv2.imread(f'dang-{i}.png',-1)
    loc=lambda p:((p[0]-x0)*S,(p[1]-y0)*S)
    hsv=cv2.cvtColor(o[:,:,:3],cv2.COLOR_BGR2HSV); vang=((hsv[:,:,0]>=19)&(hsv[:,:,0]<=36)&(hsv[:,:,1]>110)&(o[:,:,3]>200)).astype(np.float32)
    vang=cv2.morphologyEx(vang,cv2.MORPH_CLOSE,np.ones((3,3)))
    c=np.array(loc(tam)); a=np.radians(goc); ex=np.array((np.cos(a),-np.sin(a)))*S*bop; ey=np.array((np.sin(a),np.cos(a)))*S
    for f,dx,dy,w in (('kafd.png',0,4,1.0),('aroya.png',0,-24,.40),('huy-hieu.png',.36,-34,.23),('nike.png',-.36,-30,.2)):
        dan(o,f,c+ex*dx*k+ey*dy*k/84,k*w,goc,bop,vang)
    dan(o,'so-7.png',np.array(loc(so)),k*.17,goc*.5,bop,vang)
    # bang doi truong: dai xanh sat gau tay ao trai, chi to len vai vang
    p1,p2=np.array(loc(gau[0])),np.array(loc(gau[1])); d=(p2-p1)/np.linalg.norm(p2-p1); n=np.array((-d[1],d[0]))
    if np.dot(n,(np.array(loc((1460,315))) if i==3 else c)-(p1+p2)/2)<0: n=-n
    P=np.int32([p1-d*8+n*5*S,p2+d*8+n*5*S,p2+d*8+n*21*S,p1-d*8+n*21*S])
    m=np.zeros(vang.shape,np.uint8); cv2.fillPoly(m,[P],255); m=(m>0)&(vang>.5)
    v=o[:,:,2].astype(float)/245
    o[m,:3]=np.clip(np.array((170,70,25))*v[m][:,None],0,255)

    cv2.imwrite(f'dang-{i}.png',o)
