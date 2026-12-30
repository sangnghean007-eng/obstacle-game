"""Bốn khung bổ sung: THIRD (áo 2025-26 thật, ảnh The National 4/5/2026: cổ tròn đen viền trắng, ba sọc đen, tất đen ba vòng trắng), SIXTH (bảng LED số 6), Pochettino vào cửa, giằng bảng số 6."""
import cv2,numpy as np
from inmu import doc,ve,ao,do,SN,AD
from inhull import dat,chu
def ghi(n,o): cv2.imwrite(f'mau/{n}.jpg',cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR),[1,95])
def hsv(o): return cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV)
def mem(m,s=.7): return cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
def so(o,q,s,col,co=(.30,.92),nen=None):                                    # chữ số nằm phẳng trên bảng theo phối cảnh
    a=chu(s,col,z=300); H,W=600,int(600*1.0); k=np.zeros((H,W,4),np.float32); k[...,:3]=col; h=int(H*co[1]); b=cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=cv2.INTER_AREA); x=(W-b.shape[1])//2; y=(H-h)//2; k[y:y+h,x:x+b.shape[1]]=b
    if nen: g=np.zeros((H,W),np.float32); [cv2.circle(g,(i,j),7,1,-1,cv2.LINE_AA) for i in range(9,W,18) for j in range(9,H,18)]; k[...,3]*=g
    q=np.float32(q); u=lambda t,v:(q[0]*(1-t)+q[1]*t)*(1-v)+(q[3]*(1-t)+q[2]*t)*v; r=(.20,.80)
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(W,0),(W,H),(0,H)]),np.float32([u(r[0],.06),u(r[1],.06),u(r[1],.94),u(r[0],.94)])); S=np.diag([4.,4,1]); L=cv2.resize(cv2.warpPerspective(k,S@M,(2880,5120)),(720,1280),interpolation=cv2.INTER_AREA); a=L[...,3:]/255
    if nen: z=cv2.GaussianBlur(a,(0,0),9)[...,None]*.8; o[:]=np.minimum(255,o+z*np.array(col,float))
    o[:]=o*(1-a)+L[...,:3]*a
def vach(o,rs):                                                             # xóa vạch chuyển động nhỏ vẽ sẵn quanh giày
    u=o.clip(0,255).astype(np.uint8); v=u.max(2); d=(cv2.morphologyEx(v,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(int)-v>14).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(d,connectivity=8); m=np.zeros_like(d); nen=cv2.erode(((hsv(o)[...,0]>28)&(hsv(o)[...,0]<60)).astype(np.uint8),np.ones((3,3),np.uint8))
    for k in range(1,n):
        x,y,w,h,a=st[k]
        if a<70 and u.max(2)[l==k].min()>18 and any(x0<=x and y0<=y and x+w<=x1 and y+h<=y1 for x0,y0,x1,y1 in rs) and (y<868 or cv2.dilate((l[max(0,y-3):y+h+3,max(0,x-3):x+w+3]==k).astype(np.uint8),np.ones((5,5),np.uint8))[nen[max(0,y-3):y+h+3,max(0,x-3):x+w+3]>0].sum()>a*.8): m[l==k]=1
    z=cv2.GaussianBlur(cv2.erode(cv2.morphologyEx(u,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),np.ones((3,3),np.uint8)),(0,0),1).astype(np.float32); g=(cv2.dilate(m,np.ones((3,3),np.uint8))*((nen>0)|(np.arange(1280)[:,None]<868)|(m>0)))[...,None]; o[:]=np.where(g>0,z,o)
def third():
    o=doc('mau/third-goc.jpg'); h=hsv(o)
    P=np.int32([(214,436),(240,440),(266,458),(272,490),(300,512),(332,524),(342,533),(338,566),(318,566),(290,553),(255,535),(226,512),(212,478)]); z=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(z,[P],1)   # tay Bruno thành tay dài
    m=z*((h[...,0]>3)&(h[...,0]<22)&(h[...,1]>40)&(h[...,1]<190)&(h[...,2]>120)); a=mem(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))); v=o.max(2,keepdims=True)/235; o[:]=o*(1-a)+np.array((205,34,36.))*np.clip(v,.55,1.12)**1.3*a
    ve(o,[(334,527),(332,543),(326,561)],(32,24,26),8); ve(o,[(331,528),(329,543),(323,559)],(235,232,230),1.3)
    h=hsv(o); m=np.zeros(o.shape[:2],np.uint8)
    for x0,y0,x1,y1 in ((156,695,222,775),(385,728,450,768),(280,900,338,955),(196,888,262,935),(452,896,512,940),(534,878,584,935)): m[y0:y1,x0:x1]=(((h[...,0]<7)|(h[...,0]>170))&(h[...,1]>95)&(h[...,2]<232))[y0:y1,x0:x1]
    a=mem(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))); o[:]=o*(1-a)+np.array((44,43,46.))*np.clip(o.max(2,keepdims=True)/150,.5,1.2)*a
    h=hsv(o); m=np.zeros(o.shape[:2],np.uint8); q=((h[...,0]<7)|(h[...,0]>165))&(h[...,1]>60)&(h[...,2]>60); m[735:832,196:450]=q[735:832,196:450]; m[745:838,440:590]=q[745:838,440:590]; m[838:866,556:590]=q[838:866,556:590]; da=((h[...,1]>60)&(h[...,2]>90)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m)
    for k in range(1,n):
        if st[k][4]>260: m[l==k]=0
    a=mem(cv2.dilate(m,np.ones((2,2),np.uint8))); o[:]=o*(1-a)+np.array((44,40,42.))*a
    for P,d in (([(284,912),(305,923),(329,921)],(0,1)),([(162,703),(186,716),(211,722)],(-.15,1)),([(401,735),(423,742),(444,741)],(0,1)),([(462,906),(483,914),(505,909)],(0,1))):
        for k in (3,8,13): ve(o,np.array(P,float)+np.array(d)*k,(232,230,228),1.7)
    ao(o,(314,622,126),None,(272,588),2); ao(o,(511,644,100),None,(470,602),6)
    vach(o,((50,840,80,868),(0,868,720,1090))); ghi('third',o)
def main():
    third()
    o=doc('mau/sixth-goc.jpg'); so(o,[(386,174),(638,100),(651,283),(422,344)],'6',(255,62,40),nen=True); ghi('sixth',o)
    o=doc('mau/giang-goc.jpg'); ghi('giang',o)
    o=doc('mau/poch-goc.jpg'); y,x=np.mgrid[0:1280,0:720].astype(np.float32); X=x.copy()
    for cx,cy in ((411.5,393),(448,393)): X+=3.4*np.exp(-(((x-cx+1.5)/6)**4+((y-cy)/5)**4))
    ghi('poch',cv2.remap(o,X,y,cv2.INTER_CUBIC))
if __name__=='__main__': main()
