"""sửa hình vẽ gốc một lần cho mọi cảnh (danh sách kiểm duyệt 29/12): chữ KAFD, sọc tất, tóc, băng đội trưởng, màu da, tất thủ môn"""
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
XD=(74,34,14)                                                             # xanh đậm của áo (BGR)
def _hsv(c): return cv2.cvtColor(np.clip(c,0,255).astype('u1'),cv2.COLOR_BGR2HSV)
def da_(c): h=_hsv(c); return ((h[...,0]<17)&(h[...,1]>70)&(h[...,2]>60)).astype('f4')
def lab(c): return cv2.cvtColor(np.clip(c,0,255).astype('f4')/255,cv2.COLOR_BGR2LAB)
def poly(im,o,P,s=1.): m=np.zeros(im.shape[:2],'f4'); cv2.fillPoly(m,[np.int32([((x-o[0])*8,(y-o[1])*8) for x,y in P])],1.,cv2.LINE_AA,3); return cv2.GaussianBlur(m,(0,0),s) if s else m
def tron_(im,m,c): im+=(np.array(c,'f4')-im)*m[...,None]
def chu(im,al,o,txt,c,cao,font,goc=0.,mau=XD,ao=True,keo=1.):
    """in chữ lên vải; tay và vật che trước vẫn che chữ"""
    k=4; f=ImageFont.truetype(font,int(cao*k*1.3)); b=f.getbbox(txt); w,h=b[2]-b[0],b[3]-b[1]; I=Image.new('L',(w+8*k,h+8*k)); ImageDraw.Draw(I).text((4*k-b[0],4*k-b[1]),txt,font=f,fill=255); T=np.array(I).astype('f4')/255; s=cao/h
    r=np.deg2rad(goc); M=np.float32([[np.cos(r)*s*keo,-np.sin(r)*s,0],[np.sin(r)*s*keo,np.cos(r)*s,0]]); q=M[:,:2]@np.array([T.shape[1]/2,T.shape[0]/2]); M[:,2]=np.array(c)-np.array(o)-q; m=cv2.warpAffine(cv2.GaussianBlur(T,(0,0),1.2),M,(im.shape[1],im.shape[0]),flags=cv2.INTER_AREA)
    if ao: H=_hsv(im); v=((H[...,0]>17)&(H[...,0]<36)&(H[...,1]>110)).astype('u1'); v=cv2.morphologyEx(v,cv2.MORPH_CLOSE,np.ones((9,9),'u1')); m=m*cv2.GaussianBlur(v.astype('f4'),(0,0),.7)
    tron_(im,m*.94,mau)
def bang(im,al,o,A,B):
    """băng đội trưởng: A mép trên (2 điểm ngang tay), B mép dưới"""
    A,B=np.array(A,float),np.array(B,float); u=(B-A).mean(0); l=np.hypot(*u); u/=l; n=(A[1]-A[0]); w=np.hypot(*n); n/=w; Y,X=np.mgrid[0:im.shape[0],0:im.shape[1]].astype('f4'); X+=o[0]-A[0][0]; Y+=o[1]-A[0][1]; a=(X*u[0]+Y*u[1])/l; b=(X*n[0]+Y*n[1])/w; a=a-.10*np.sin(np.clip(b,0,1)*np.pi)
    m=np.clip((a+.02)*l,0,1)*np.clip((1.02-a)*l,0,1)*((b>-.12)&(b<1.12)); g=1.18-.75*np.abs(b-.42); C=np.array([168,84,16],'f4')*g[...,None]
    for p,ww,mau in ((.0,3.5,(20,12,6)),(1.,3.5,(20,12,6)),(.17,2.,(235,215,190)),(.83,2.,(235,215,190))): z=np.clip(ww-np.abs(a-p)*l,0,1)[...,None]; C=C*(1-z)+np.array(mau,'f4')*z
    im+=(C-im)*m[...,None]
def sua(n,im,a,o,font):
    im=im.astype('f4').copy(); a=a.copy(); X=lambda x:int(x-o[0]); Y=lambda y:int(y-o[1])
    if n=='R': chu(im,a,o,'KAFD',(736,1134),27,font,-2)
    if n=='M': chu(im,a,o,'KAFD',(1062,1190),46,font,-2)
    if n=='P':
        for l_ in ([(1284,1709),(1300,1711),(1318,1708),(1335,1700),(1353,1687)],[(1382,1713),(1398,1715),(1418,1711),(1438,1702),(1460,1690)]):
            for d in (0,13):
                m=np.zeros(im.shape[:2],'f4'); cv2.polylines(m,[np.int32([((x-o[0])*8,(y+d-o[1])*8) for x,y in l_])],False,1.,7,cv2.LINE_AA,3); tron_(im,m*(a>.5),(92,44,16))
        chu(im,a,o,'KAFD',(1352,1186),42,font,-2)
    if n=='B':
        for s in (0,1):
            P=[(66,1772),(30,1784),(14,1797),(4,1822),(-14,1862),(-66,1975),(34,1975),(82,1842),(94,1800),(86,1776)]; P=[(312-x,y) for x,y in P] if s else P; m=poly(im,o,P,1.2); im=im+(np.minimum(im,np.array([44,40,37])+.10*im)*.3+np.array([22,19,18])-im)*m[...,None]; h=da_(im)*m; im+=(np.array([30,27,25],'f4')-im)*h[...,None]
            Y_,X_=np.mgrid[0:im.shape[0],0:im.shape[1]]; X_=X_+o[0]; Y_=Y_+o[1]; X_=312-X_ if s else X_; g=((X_<20)&(Y_>1728)&(Y_<1840)).astype('f4')*(1-m); v=im.max(2); z=g*np.clip((150-v)/40,0,1)*(a>.6)*(1-da_(im)); tron_(im,z*.85,(176,172,170))
    if n=='O':
        x0,x1,y0,y1=X(722),X(775),Y(880),Y(1138); c=im[y0:y1,x0:x1]; h=_hsv(c); m=((h[...,1]<95)&(h[...,2]>105)).astype('u1')*255; im[y0:y1,x0:x1]=cv2.inpaint(np.clip(c,0,255).astype('u1'),cv2.dilate(m,np.ones((5,5),'u1')),4,cv2.INPAINT_TELEA)
    if n=='K1':
        bang(im,a,o,[(256,436),(303,500)],[(212,470),(268,552)])
        import ch                                                          # tóc: lấy đúng mái tóc đã vẽ ở hình móc bóng (K6), uốn theo đầu này
        im=np.clip(im,0,255).astype('u1'); b,ab,ob=ch.lop('K6'); p0,p1=np.array([486,545.])-ob,np.array([278,672.])-ob; q0,q1=np.array([516,146.])-o,np.array([342,246.])-o; pe=lambda a,b:a+np.array([-(b-a)[1],(b-a)[0]]); M=cv2.getAffineTransform(np.float32([p0,p1,pe(p0,p1)]),np.float32([q0,q1,pe(q0,q1)])); q=np.zeros(ab.shape,'f4'); cv2.fillPoly(q,[np.int32([((x-ob[0])*8,(y-ob[1])*8) for x,y in((262,700),(255,630),(300,580),(400,510),(460,490),(500,500),(500,560),(478,566),(440,572),(424,584),(405,602),(370,612),(340,622),(318,650),(306,690),(300,735))])],1.,cv2.LINE_AA,3)
        q=cv2.GaussianBlur(q,(0,0),2.5)*ab; hw=(im.shape[1],im.shape[0]); B_=cv2.warpAffine(np.dstack([b.astype('f4')*q[...,None],q]),M,hw,flags=cv2.INTER_AREA); Y_,X_=np.mgrid[0:hw[1],0:hw[0]]; X_=X_+o[0]; Y_=Y_+o[1]; cu=((im.max(2)<120)&(Y_<205)&(X_<520)).astype('f4')*0
        im=(im*(1-B_[...,3:])+B_[...,:3]); a=np.maximum(a,B_[...,3])
    if n=='K5': bang(im,a,o,[(1030,1176),(1106,1226)],[(994,1230),(1070,1282)])
    if n in('K5','K7'):
        w=cv2.GaussianBlur(da_(im)*(a>.5),(0,0),1.5); l=lab(im); k=(da_(im)*(a>.9))>0; T=DA; mu=np.median(l[k],0); l[...,1]+=T[1]-mu[1]; l[...,2]+=T[2]-mu[2]; l[...,0]+=(T[0]-mu[0])*.6; q=cv2.cvtColor(l,cv2.COLOR_LAB2BGR)*255; im+=(q-im)*w[...,None]
    return np.clip(im+.5,0,255).astype('u1'),a.astype('f4'),o
def tay_K7(L_):
        # tay áo gần: bỏ mảnh chép đôi, đốm xám, mép khuyết
        im,a,o=L_; im=im.astype('f4').copy(); a=a.copy(); Y_,X_=np.mgrid[0:im.shape[0],0:im.shape[1]].astype('f4'); X_+=o[0]; Y_+=o[1]; tr=np.interp(X_,[2300,2325,2350,2380,2420,2450],[797,793,793,797,802,806]); du=np.interp(X_,[2320,2335,2355,2400,2458],[930,913,906,901,888]); w=np.clip((X_-2342)/22,0,1)*(X_<2453); d=np.minimum(Y_-tr,du-Y_); A=np.clip(d+.5,0,1); v=(Y_-tr)/(du-tr); C=np.empty_like(im); C[:]=(4,194,250)
        for t0,t1,mau in((.70,.86,(2,150,212)),(.86,.97,(4,104,150)),(.10,.0,(120,232,255))): z=np.clip((v-t0)/(t1-t0),0,1)[...,None]; C+=(np.array(mau,'f4')-C)*z
        for p0,p1,l_,mau in(((2340,867),(2450,866),2.6,(40,96,120)),((2340,832),(2450,836),2.6,(40,120,150)),((2352,892),(2392,846),5,(4,128,186)),((2372,896),(2404,862),4,(4,120,176)),((2404,893),(2436,850),5,(4,134,192)),((2424,889),(2444,866),3.5,(4,120,176))): m=np.zeros(im.shape[:2],'f4'); cv2.line(m,(int((p0[0]-o[0])*8),int((p0[1]-o[1])*8)),(int((p1[0]-o[0])*8),int((p1[1]-o[1])*8)),1.,int(np.ceil(l_)),cv2.LINE_AA,3); C+=(np.array(mau,'f4')-C)*(cv2.GaussianBlur(m,(0,0),2.2)*.75)[...,None]
        C+=(np.array([10,30,40],'f4')-C)*(np.clip(1-(du-Y_)/3.2,0,1)*.9)[...,None]; vung=(X_>2342)&(X_<2444+(Y_-800)*.15)&(Y_>785)&(Y_<du+16); W_=(w*A*vung)[...,None]; im=im*(1-W_)+C*W_; xoa=vung&(Y_>du)&(X_>2355); a=np.where(xoa,a*(1-w)*0,np.maximum(a,A*w*vung)); a=np.where((X_>2355)&(X_<2400)&(Y_<tr)&(Y_>786),a*0,a).astype('f4'); return np.clip(im+.5,0,255).astype('u1'),a,o
z=np.load('/tmp/v4/L_K2.npz'); _c=z['im'].astype('f4'); _k=(da_(_c)*(z['a']>230))>0; DA=np.median(lab(_c)[_k],0)
