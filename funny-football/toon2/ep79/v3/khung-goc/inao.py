# in ao Al-Nassr (KAFD, huy hieu, soc chi) len khung mat om dau, 1080x1920
import cv2,numpy as np,sys
def inao(f,k=1.875,S=3):
    h,w=f.shape[:2]; g=np.zeros((h*S,w*S),np.float32); p=np.zeros_like(g); b=np.zeros_like(g)
    q=lambda l:np.array([[a*k*S,c*k*S] for a,c in l],np.int32)
    # soc chi dung, hoi cong theo nguc
    for x,cong,y0 in [(212,-5,590),(268,0,585),(337,6,635)]:
        l=[(x+cong*np.sin(np.pi*t),y0+(880-y0)*t) for t in np.linspace(0,1,40)]; cv2.polylines(p,[q(l)],False,1.,int(1.1*k*S),cv2.LINE_AA)
    z=lambda a:cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)[...,None]
    p=z(p)
    hs=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); v=((hs[...,0]>17)&(hs[...,0]<34)&(hs[...,1]>120)).astype(np.uint8); v=cv2.morphologyEx(v,cv2.MORPH_CLOSE,np.ones((9,9))).astype(np.float32)[...,None]
    sh=(cv2.GaussianBlur(f,(0,0),3).max(2,keepdims=True)/245.).clip(.55,1.05)
    o=f.astype(np.float32); o=o*(1-p*v*.5)+np.array([30,105,140])*sh*p*v*.5
    net=(cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(0,0),1)<60).astype(np.float32); net=cv2.GaussianBlur(net,(0,0),1)[...,None]
    def dan(o,ten,cx,cy,rong,goc=0,bat=0,v=v):
        t=cv2.imread('/tmp/v8/in-ao/'+ten,-1).astype(np.float32)/255; th,tw=t.shape[:2]; t[...,:3]*=t[...,3:]
        if bat:                              # uon theo nguc
            X,Y=np.meshgrid(np.arange(tw,dtype=np.float32),np.arange(-int(bat*tw),th+int(bat*tw),dtype=np.float32)); t=cv2.remap(t,X,Y-bat*tw*np.sin(np.pi*X/tw).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); th=t.shape[0]
        s=rong*k/tw; M=cv2.getRotationMatrix2D((tw/2,th/2),goc,s); M[0,2]+=cx*k-tw/2; M[1,2]+=cy*k-th/2
        t=cv2.GaussianBlur(t,(0,0),max(.01,.45/s)); q=cv2.warpAffine(t,M,(w,h),flags=cv2.INTER_LINEAR).clip(0,1); a=q[...,3:]
        m=v*(1-net); return o*(1-a*m)+q[...,:3]*255*sh*m
    # be ngang nguc khoang 235 (thang 576)
    o=dan(o,'dai-vach.png',DV[0],DV[1],DV[2]) if DV else o
    o=dan(o,'kafd.png',266,694,164,0,.03); o=dan(o,'huy-hieu.png',350,612,42); o=dan(o,'aroya.png',276,629,58)
    o=dan(o,'kings-cup.png',446,558,40,-24)
    return o.clip(0,255).astype(np.uint8)
DV=None
if __name__=='__main__':
    f=cv2.resize(cv2.imread(sys.argv[1]),(1080,1920),interpolation=cv2.INTER_LANCZOS4); o=inao(f); cv2.imwrite(sys.argv[2],o); cv2.imwrite('z.jpg',cv2.resize(o,(540,960),interpolation=cv2.INTER_AREA))
