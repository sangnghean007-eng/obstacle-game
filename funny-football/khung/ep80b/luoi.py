# luoi.py: xoá lưới thưa trong tranh, vẽ lưới thật: mắt nhỏ, dây trắng rõ, chùng tự nhiên, phồng khi bóng vào. Toạ độ khung 1080x1920
import numpy as np,cv2
from scipy.interpolate import RectBivariateSpline
XC=np.array([[125,322,545,775,1015],[118,327,546,774,1014],[107,319,543,769,1011],[98,312,536,768,1006],[93,308,540,768,1005],[86,302,535,767,1004],[82,295,524,766,1004],[79,294,525,766,1003],[76,293,524,768,1006],[78,302,535,771,1012]],float)
YC=np.array([[-110,-120,-150,-185,-215],[98,85,57,22,-10],[304,290,269,246,215],[509,500,490,470,448],[721,717,708,700,690],[942,942,940,935,930],[1158,1166,1172,1175,1180],[1373,1387,1404,1414,1421],[1585,1611,1633,1645,1657],[1795,1820,1852,1867,1893]],float)
def noi(A): A=np.hstack([2*A[:,:1]-A[:,1:2],A,2*A[:,-1:]-A[:,-2:-1]]); return np.vstack([A,2*A[-1:]-A[-2:-1]])
XG,YG=noi(XC),noi(YC); R_,C_=XG.shape
fx=RectBivariateSpline(range(R_),range(C_),XG,kx=3,ky=3); fy=RectBivariateSpline(range(R_),range(C_),YG,kx=3,ky=3)
def duong(k=1,n=6):                                                         # các dây: danh sách đường gấp khúc
    L=[]; u=np.linspace(0,R_-1,(R_-1)*k*n+1); v=np.linspace(0,C_-1,(C_-1)*k*n+1)
    for j in range((C_-1)*k+1): L.append(('d',np.stack([fx(u,[j/k])[:,0],fy(u,[j/k])[:,0]],1)))
    for i in range((R_-1)*k+1): s=9/k*np.sin(np.pi*((v*k)%1)); L.append(('n',np.stack([fx([i/k],v)[0],fy([i/k],v)[0]+s],1)))
    return L
def mask(w=22):
    m=np.zeros((1920,1080),np.uint8)
    for _,p in duong(1): cv2.polylines(m,[np.int32(p*16)],False,255,w,cv2.LINE_AA,4)
    for i in range(R_):
        for j in range(C_): cv2.circle(m,(int(XG[i,j]),int(YG[i,j])),19,255,-1)
    return m
def luoi(o,bx=0,by=0,phong=0.,r=430,k=3,t=0.,day=6):
    """vẽ lưới đè lên khung o (1080x1920). phong 0..1: lưới phồng về phía máy quanh (bx,by)"""
    S=2; m=np.zeros((1920*S,1080*S),np.uint8); e=m.copy(); N=[]
    def bien(p):
        q=p.copy(); q[:,0]+=2.2*np.sin(p[:,1]*.006+t*2.1); q[:,1]+=1.8*np.sin(p[:,0]*.007+t*1.7)
        if phong:                                                           # về phía máy: mắt lưới giãn ra khỏi tâm bóng
            d=q-[bx,by]; l=np.hypot(d[:,0],d[:,1]); g=np.exp(-(l/r)**2); q=q+d*(phong*.95*g)[:,None]
        return q
    for _,p in duong(k):
        q=np.int32(bien(p)*S*16); cv2.polylines(e,[q],False,255,(day+4)*S,cv2.LINE_AA,4); cv2.polylines(m,[q],False,255,day*S,cv2.LINE_AA,4)
    ii,jj=np.linspace(0,R_-1,(R_-1)*k+1),np.linspace(0,C_-1,(C_-1)*k+1)
    P=np.stack([fx(ii,jj).ravel(),fy(ii,jj).ravel()],1)
    for x,y in bien(P):
        if -50<x<1130 and -50<y<1970: cv2.circle(e,(int(x*S),int(y*S)),int((day*.95+2)*S),255,-1,cv2.LINE_AA); cv2.circle(m,(int(x*S),int(y*S)),int(day*.95*S),255,-1,cv2.LINE_AA)
    m=cv2.resize(m,(1080,1920),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; e=cv2.resize(e,(1080,1920),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
    o=o*(1-.72*e)+np.array([38,42,48],np.float32)*.72*e; return o*(1-m)+np.array([246,248,250],np.float32)*m
if __name__=='__main__':
    from PIL import Image
    a=np.asarray(Image.open('mau/may-hull-1.jpg').resize((1080,1920),3)); c=cv2.inpaint(a,mask(),7,cv2.INPAINT_TELEA)
    o=c.astype(np.float32).copy(); Image.fromarray(c).save('/tmp/sach.png'); n=luoi(o); p=luoi(o,560,760,.9)
    Image.fromarray(np.hstack([c,n.astype(np.uint8),p.astype(np.uint8)])).resize((1950,1155)).save('/tmp/x.jpg')
