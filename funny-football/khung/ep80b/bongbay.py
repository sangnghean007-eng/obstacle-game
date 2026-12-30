# bongbay.py: thay quả bóng trong cú máy sau lưới (hull-2.mp4, khung 80-134) bằng bóng của mình: đường bay liền, to dần đều, viền mỏng
import numpy as np,cv2
K=[(3,93,200,12),(4,95,190,16),(5,96,183,18),(6,95,173,19),(7,94,165,20),(8,93,159,21),(9,92,153,22),(10,92,147,25),(11,91,139,27),(12,91,133,29),(13,91,132,31),(14,87,131,35),(15,88,126,38),(16,87,120,44),(17,87,118,50),(18,86,115,54),(19,84,113,66),(20,83,113,75),(21,84,117,98)]
A=np.array(K,float); A[:,0]=72+3*A[:,0]; A[:,1:]*=1080/170
def vt(n): return [np.interp(n,A[:,0],A[:,i]) for i in (1,2,3)]
SP=None
def anh(S_):                                                                # quả bóng mẫu lấy từ khung lớn nhất còn trọn, bỏ viền đen dày
    global SP
    if SP is None:
        n=128; g=cv2.cvtColor(S_[n],cv2.COLOR_RGB2GRAY); x,y,r=vt(n); c=cv2.HoughCircles(cv2.GaussianBlur(g,(0,0),2),cv2.HOUGH_GRADIENT,1.5,400,param1=120,param2=30,minRadius=int(r*.8),maxRadius=int(r*1.2)); 
        if c is not None: x,y,r=min(c[0],key=lambda q:abs(q[0]-x)+abs(q[1]-y))
        print('bóng mẫu',round(float(x)),round(float(y)),round(float(r))); r*=.945; M=np.float32([[380/r,0,400-x*380/r],[0,380/r,400-y*380/r]]); SP=cv2.warpAffine(S_[n],M,(800,800),flags=cv2.INTER_CUBIC).astype(np.float32)
    return SP
T1=np.array([(44,716,540,52),(45,716,568,54),(50,705,722,62),(55,693,921,64),(60,688,1148,64),(65,682,1478,64),(70,671,1586,60),(75,665,1640,50)],float)   # bóng của clip lúc vừa rời đầu
def lap(S_,n,x,y,r,tu=None):                                                 # vá chỗ quả bóng cũ: lấy từ khung khác, hoặc tô nền; không đụng áo thủ môn xanh
    m=np.zeros((1920,1080),np.uint8); cv2.circle(m,(int(x),int(y)),int(r),255,-1); o=S_[n]; g=o.astype(int); xanh=((g[...,1]-g[...,0]>35)&(g[...,2]-g[...,0]>20)).astype(np.uint8)
    if tu is not None and y>1000: m[cv2.dilate(xanh,np.ones((9,9),np.uint8))>0]=0
    if tu is None: return cv2.inpaint(o,m,5,cv2.INPAINT_TELEA).astype(np.float32)
    w=cv2.GaussianBlur(m,(0,0),3)[...,None].astype(np.float32)/255; return o.astype(np.float32)*(1-w)+S_[tu].astype(np.float32)*w
CC=np.array([(178,808,350,112),(184,862,378,118),(190,924,428,122),(196,976,492,126)],float)
def can(S_,n): x,y,r=[np.interp(n,CC[:,0],CC[:,i]) for i in (1,2,3)]; return lap(S_,n,x,y,r+14)   # cận cảnh, trời trống
def sach(S_,n,nen=75):
    if n<=76: x,y,r=[np.interp(n,T1[:,0],T1[:,i]) for i in (1,2,3)]; return lap(S_,n,x,y,r+12,63 if y<1010 else 57 if y>1230 else None)
    o=S_[n].astype(np.float32); x,y,r=vt(n); m=np.zeros((1920,1080),np.float32); cv2.circle(m,(int(x),int(y)),int(r*1.13+14),1,-1); m=cv2.GaussianBlur(m,(0,0),5)[...,None]; w=np.clip((np.arange(1920)-1010)/40,0,1)[:,None,None].astype(np.float32); p=S_[nen]*(1-w)+S_[108]*w; return o*(1-m)+p.astype(np.float32)*m   # trên: khung 75 (bóng khuất); dưới: khung 108 (thấy chân)
def ve(o,x,y,r,q,S_,mo=0.):
    s=anh(S_); L=3.2+r*.012; M=cv2.getRotationMatrix2D((400,400),q,r/380); M[:,2]+=[x-400,y-400]; b=cv2.warpAffine(s,M,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    Y,X=np.mgrid[0:1920,0:1080]; d=np.hypot(X-x,Y-y); f=lambda R:np.clip(R-d+.5,0,1)[...,None].astype(np.float32)
    o=o*(1-f(r+L))+np.array([18,18,24],np.float32)*f(r+L); return o*(1-f(r))+b*f(r)
