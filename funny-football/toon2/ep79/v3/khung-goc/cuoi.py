# mat Ronaldo canh cuoi: thay bang mat ve lai giong hon, bam theo dau trong clip
import cv2,numpy as np,os
o=cv2.imread('cuoi_vao.png'); n=cv2.imread('cuoi_1.png')      # 704 = 640 px that tu (250,690)
def cat(im,poly,it=6):
    m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8); p=np.int32([poly]); cv2.fillPoly(m,p,cv2.GC_PR_FGD); e=cv2.erode((m==3).astype(np.uint8),np.ones((61,61))); m[e>0]=cv2.GC_FGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); r=((m==1)|(m==3)).astype(np.uint8); k,l,s,_=cv2.connectedComponentsWithStats(r); return (l==1+np.argmax(s[1:,4])).astype(np.uint8)
P=lambda L:[(x+120,y+60) for x,y in L]
new=cat(n,P([(85,130),(100,60),(160,32),(240,32),(320,70),(345,130),(350,200),(335,290),(310,320),(322,400),(240,440),(195,470),(165,400),(130,370),(100,320),(88,230)]))
h=cv2.cvtColor(n,40); vang=((h[...,0]>20)&(h[...,0]<90)&(h[...,1]>110)).astype(np.uint8); new[(vang>0)&(np.arange(704)[:,None]>370)]=0; new=cv2.morphologyEx(new,cv2.MORPH_OPEN,np.ones((5,5))); new=cv2.morphologyEx(new,cv2.MORPH_CLOSE,np.ones((9,9)))
old=np.zeros((704,704),np.uint8); cv2.fillPoly(old,np.int32([P([(78,110),(100,60),(170,38),(250,45),(310,90),(318,210),(338,230),(325,300),(305,310),(302,330),(250,440),(185,445),(130,390),(105,310),(98,210)])]),1)
def phong(im,k,cx,cy,it): return cv2.warpAffine(im,np.float32([[k,0,cx*(1-k)],[0,k,cy*(1-k)]]),(704,704),flags=it)
n=phong(n,1.09,330,470,cv2.INTER_CUBIC); new=phong(new,1.09,330,470,0)
_h=cv2.cvtColor(n,40); _k=cv2.GaussianBlur(((_h[...,0]<20)&(_h[...,1]>50)&(_h[...,2]>95)).astype(np.float32),(0,0),2)[...,None]; n=(n*(1-_k)+np.clip(n*np.float32([1.3,1.17,1.07])+np.float32([8,8,4]),0,250)*_k).astype(np.uint8)
hh=cv2.imread('in-ao/huy-hieu.png',-1).astype(np.float32); hh[...,:3]*=hh[...,3:]/255
if __name__=='__main__':
    os.makedirs('ct',exist_ok=True); s=640/704.; B=np.float32([[s,0,250],[0,s,690],[0,0,1]])
    ref=cv2.imread('t5/141.jpg'); g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i,6)[700:1200,330:640],(0,0),2)
    # khung ve tinh -> khung 0 cua clip
    st=cv2.resize(cv2.imread('du/M7-D.png'),(1080,1920)); W=np.eye(2,3,dtype=np.float32); F=[]
    prev=st
    for k in range(76):
        f=cv2.imread(f't5/{141+k:03d}.jpg'); _,W=cv2.findTransformECC(g(st),g(f),W,cv2.MOTION_AFFINE,(3,120,1e-5),None,5); F.append(W.copy())
    F=np.array(F); K=np.hanning(9)[1:-1]; K/=K.sum(); Q=np.stack([np.stack([np.convolve(np.pad(F[:,i,j],3,'edge'),K,'valid') for j in range(3)],1) for i in range(2)],1)
    print(Q[0],Q[40],Q[75])
    for k in range(76):
        f=cv2.imread(f't5/{141+k:03d}.jpg'); w=Q[k].astype(np.float64)
        # w: toa do trong o cat (330,700) -> doi ra toan khung
        T=np.float64([[1,0,330],[0,1,700],[0,0,1]]); A=T@np.vstack([w,[0,0,1]])@np.linalg.inv(T)@B; A=A[:2]
        q=lambda m,it=1:cv2.warpAffine(m,A,(1080,1920),flags=it)
        mo=q(cv2.dilate(old,np.ones((9,9)))|cv2.dilate(old*(np.arange(704)[:,None]<385),np.ones((23,23))),0); E_=np.vstack([cv2.getRotationMatrix2D((330,470),1.6*np.sin(k*.42)+.5*np.sin(k*1.1),1),[0,0,1]]); E_[1,2]+=5*np.sin(k*.42)**2; Am=(np.vstack([A,[0,0,1]])@E_)[:2]; mn=cv2.warpAffine(new.astype(np.float32),Am,(1080,1920)); hv=cv2.cvtColor(f,40); ao=((hv[...,0]>18)&(hv[...,0]<32)&(hv[...,1]>120)).astype(np.uint8)
        yy=np.arange(1920)[:,None]*np.ones((1,1080)); c=A@np.array([60+120,370+60,1]); c2=A@np.array([330+120,370+60,1])
        sub=(slice(650,1350),slice(200,950)); z=f.copy(); can=((mo>0)&(mn<.5)).astype(np.uint8); can=cv2.dilate(can,np.ones((5,5))); z[sub]=cv2.inpaint(f[sub],can[sub],7,cv2.INPAINT_TELEA)
        va=((can>0)&(yy>c[1]-15)&(np.arange(1080)[None]<c[0]+75)).astype(np.float32); va=cv2.GaussianBlur(va,(0,0),2)[...,None]; mv=np.median(f[(ao>0)&(yy>c[1])&(yy<c[1]+160)],0); z=(z*(1-va)+mv*va).astype(np.uint8)
        vien=cv2.dilate((mn>.5).astype(np.uint8),np.ones((7,7)))*(yy>c[1]-15)*(np.arange(1080)[None]<c[0]+100); vien=cv2.GaussianBlur(vien.astype(np.float32),(0,0),1)[...,None]; z=(z*(1-vien*.85)).astype(np.uint8)
        d=cv2.warpAffine(n,Am,(1080,1920),flags=3).astype(np.float32); a=cv2.GaussianBlur(cv2.erode(mn,np.ones((3,3))),(0,0),1.1)
        giu=cv2.dilate(cv2.morphologyEx(((ao>0)&(yy>c[1])&(mo==0)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))),np.ones((5,5))); a=a*(1-cv2.GaussianBlur(giu.astype(np.float32),(0,0),1))
        r=z*(1-a[...,None])+d*a[...,None]; 
        if k==0: iv=np.linalg.inv(np.vstack([A,[0,0,1]]))@np.array([683.,1203.,1])
        cx,cy=A@iv; m=np.zeros((1920,1080),np.uint8); zx=abs(A[0,0])/.8500; cv2.ellipse(m,(int(cx-3),int(cy)),(int(37*zx),int(60*zx)),0,0,360,1,-1); hr=cv2.cvtColor(r.clip(0,255).astype(np.uint8),40); m&=cv2.dilate((((hr[...,0]>60)&(hr[...,0]<130)|(hr[...,2]<120))).astype(np.uint8),np.ones((5,5))); m[:, int(cx+30*zx):]=0; rr=r.clip(0,255).astype(np.uint8); rr[sub]=cv2.inpaint(rr[sub],m[sub],5,cv2.INPAINT_TELEA); r=rr.astype(np.float32)
        w_=50*zx/hh.shape[1]; M=cv2.getRotationMatrix2D((hh.shape[1]/2,hh.shape[0]/2),4,w_); M[:,2]+=[cx-2-hh.shape[1]/2,cy-hh.shape[0]/2]; j=cv2.warpAffine(cv2.GaussianBlur(hh,(0,0),max(.1,.4/w_)),M,(1080,1920)); r=r*(1-j[...,3:]/255)+j[...,:3]
        cv2.imwrite(f'ct/{k:03d}.jpg',r.clip(0,255).astype(np.uint8),[1,97])
    cv2.imwrite('b.png',np.hstack([cv2.imread(f'ct/{k:03d}.jpg')[650:1350,230:880] for k in (0,40,75)]))
