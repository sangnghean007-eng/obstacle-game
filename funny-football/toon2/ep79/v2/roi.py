"""người khớp nối: cắt rời từng khúc của một dáng vẽ, xoay quanh khớp, chồng tròn ở khớp để không hở"""
import cv2,numpy as np
SS=2
class Roi:
    def __init__(s,img,mask,J,bones,order,man=None,pad=300):
        """J: khớp {tên:(x,y)}; bones: {tên:(gốc,ngọn,bán kính,cha)}; man: {tên khúc: đa giác} gán tay"""
        s.J={k:np.array(v,float)+pad for k,v in J.items()}; s.b=bones; s.o=order
        im=cv2.copyMakeBorder(img,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=(0,0,0)); m=cv2.copyMakeBorder(mask,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=0)
        H,W=m.shape; yy,xx=np.mgrid[0:H,0:W].astype('f4'); s.H,s.W=H,W
        D=[]
        for k in bones:
            a,b,r=s.J[bones[k][0]],s.J[bones[k][1]],bones[k][2]; d=b-a; t=np.clip(((xx-a[0])*d[0]+(yy-a[1])*d[1])/(d@d),0,1); D.append(np.hypot(xx-a[0]-t*d[0],yy-a[1]-t*d[1])/r)
        own=np.argmin(np.stack(D),0); ks=list(bones)
        for k,P in (man or {}).items():
            q=np.zeros((H,W),'u1'); [cv2.fillPoly(q,[np.int32(p)+pad],1) for p in (P if isinstance(P[0],list) else [P])]; own[q>0]=ks.index(k)
        # phủ màu ra ngoài nét để khúc nối không lộ viền trắng
        s.P={}
        for i,k in enumerate(ks):
            pm=((own==i)&(m>127)).astype('u1')
            n,l,st,_=cv2.connectedComponentsWithStats(pm)
            if n>2: pm=(l==1+np.argmax(st[1:,4])).astype('u1')
            a=s.J[bones[k][0]]; c=np.zeros_like(pm); cv2.circle(c,tuple(int(v) for v in a),int(bones[k][2]*(.42 if k=='dau' else 1.0)),1,-1)
            if bones[k][3]: pm=pm|(c&(m>127))
            y,x=np.nonzero(pm); x0,x1,y0,y1=x.min()-6,x.max()+7,y.min()-6,y.max()+7
            al=cv2.GaussianBlur(pm[y0:y1,x0:x1].astype('f4'),(0,0),.7)
            s.P[k]=(np.dstack([im[y0:y1,x0:x1].astype('f4')*al[...,None],al]),x0,y0)
    def ve(s,F,A,T0,rot,sx=None,mark=None):
        """rot: độ xoay từng khúc (cộng dồn từ cha); T0: ma trận 2x3 đặt cả người"""
        M={}
        def mat(k):
            if k in M: return M[k]
            g,n,r,p=s.b[k]; a=s.J[g]; th=np.deg2rad(rot.get(k,0)); q=(sx or {}).get(k,1.); d=s.J[n]-a; u=d/np.linalg.norm(d); S=np.eye(2)+(q-1)*np.outer(u,u); R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])@S
            L=np.eye(3); L[:2,:2]=R; L[:2,2]=a-R@a; M[k]=(mat(p) if p else np.eye(3))@L; return M[k]
        for k in s.o:
            m=np.vstack([T0,[0,0,1]])@mat(k); pt,x0,y0=s.P[k]; t=m@np.array([[1,0,x0],[0,1,y0],[0,0,1]]); q=cv2.warpAffine(pt,t[:2].astype('f4'),(F.shape[1],F.shape[0]),flags=cv2.INTER_LINEAR); a=q[...,3:]; F[:]=F*(1-a)+q[...,:3]; A[:]=np.maximum(A,a[...,0])
        s.M=M; return F
    def diem(s,T0,k,j):
        p=np.vstack([T0,[0,0,1]])@s.M[k]@np.append(s.J[j],1); return p[:2]
