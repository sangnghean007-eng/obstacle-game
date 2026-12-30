"""In áo lên hai khung Hull góc máy thật: hc-cao (truyền hình trên cao) và hc-luoi (máy trong khung thành)."""
import cv2,numpy as np,sys
from inhull import dat,chu,adi,hull,CO,HC,OX,SN,CR,AD,TR,DE,day
from inmu import doc
XR=(22,72,62); CRF=np.asarray(CR).astype(np.float32)
def luu(n,o): cv2.imwrite(f'mau/{n}.jpg',cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR),[1,95])
def bacha(o):
    h=cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV); m=((h[...,0]>70)&(h[...,0]<92)&(h[...,1]>60)&(h[...,2]>60)).astype(np.uint8); a=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8)[...,None]
    o[:]=o*(1-a)+(o*np.array((1.10,1.16,1.04))+np.array((2,6,0))).clip(0,255)*a; return a
def cao(mu1,mu2,hu):
    o=doc('mau/hc-cao-goc.jpg'); bacha(o)
    hull(o,334,685,58,-4); dat(o,SN,440,687,40,2); dat(o,CRF,451,668,9,0); dat(o,adi(DE),420,668,8,0); dat(o,SN,233,568,32,4); dat(o,SN,136,752,40,-6)
    dat(o,chu(str(mu1),DE),163,985,14*len(str(mu1))+6,3); dat(o,chu(str(mu2),DE),597,905,13*len(str(mu2))+6,-3); dat(o,chu(str(hu),TR),415,995,17*len(str(hu))+6,2); luu('hc-cao',o)
def luoi():
    o=doc('mau/hc-luoi-goc.jpg'); a=bacha(o); g=o.copy()
    dat(g,chu('Snapdragon',XR),540,555,96,33); dat(g,adi(XR),478,498,20,30); dat(g,CRF,548,496,20,28); o[:]=o*(1-a)+g*a
    hull(o,317,772,60,-10); dat(o,SN,447,780,42,2); dat(o,CRF,460,757,10,0); dat(o,adi(DE),428,757,9,0); luu('hc-luoi',o)
def dat_mat():
    o=doc('mau/hc-dat-goc.jpg'); dat(o,CO,362,520,112,6); dat(o,HC,404,489,24,8); dat(o,OX,333,480,19,6); dat(o,SN,590,870,112,14); dat(o,CRF,632,818,20,14); dat(o,adi(DE),574,800,18,14); dat(o,chu('32',(38,34,36)),272,632,30,-12); luu('hc-dat',o)
    o=doc('mau/hc-mat-goc.jpg'); Y,X=np.mgrid[:1280,:720].astype(np.float32)          # liếc mắt lên khán đài, không nhìn ống kính
    for x,y in((331,424),(442,370)): k=np.exp(-(((X-x)/11)**2+((Y-y)/9)**2)); X=X-7*k; Y=Y+3*k
    o=cv2.remap(o,X,Y,cv2.INTER_CUBIC); hull(o,590,905,300,14); dat(o,SN,120,712,34,2); dat(o,CRF,132,697,7,0); luu('hc-mat',o)
if __name__=='__main__': cao(*sys.argv[1:4]); luoi(); dat_mat()
