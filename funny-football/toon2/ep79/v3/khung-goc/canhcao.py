# xep nguoi len san (toa do 960x540 cua khung that 45:49) -> toan canh; cat 4 tranh
import cv2,numpy as np,os,sys
from sancao import nen,p,S,X0,Y0,WW,HH
def px(x,y): return ((x-X0)*S,(y-Y0)*S)
# ten, chan (960), cao (px 960), xep xa->gan
CHO=[('bou',541,268,49),('kou',338,276,55),('ron',322,291,60),('chan',648,345,47),('tam',421,322,55),('xoa',686,374,60),('trong',262,403,63),('rau',648,408,51),('ota',747,398,65)]
def bong(o,cx,cy,w):
    m=np.zeros(o.shape[:2],np.float32)
    for dx,dy,a in ((-.42,.02,.30),(.42,-.03,.30),(0,.0,.35)):
        t=np.zeros(o.shape[:2],np.float32); cv2.ellipse(t,(int(cx+dx*w),int(cy+dy*w)),(int(w*.62),int(w*.12)),0,0,360,1.,-1,cv2.LINE_AA); m=1-(1-m)*(1-a*cv2.GaussianBlur(t,(0,0),5))
    o*=1-m[...,None]*np.float32([.55,.62,.6])
def dan(o,c,cx,cy,cao):
    s=cao/c.shape[0]; w=int(c.shape[1]*s); a=c.copy(); a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,(w,int(cao)),interpolation=cv2.INTER_AREA); al=a[...,3:]/255
    y1=int(cy+cao*.03); y0=y1-int(cao); x0=int(cx-w/2); X=slice(max(0,x0),min(WW,x0+w)); Y=slice(max(0,y0),min(HH,y1)); q=(slice(Y.start-y0,Y.stop-y0),slice(X.start-x0,X.stop-x0)); o[Y,X]=o[Y,X]*(1-al[q])+a[...,:3][q]
def ve(kd=None,ai=None):
    N=dict(np.load('nguoi.npz',allow_pickle=True)); o=nen(kd)
    for k,x,y,h in CHO:
        if k not in N or (ai and k not in ai): continue
        cx,cy=px(x,y); H=h*S; bong(o,cx,cy,H*.42)
    for k,x,y,h in CHO:
        if k not in N or (ai and k not in ai): continue
        cx,cy=px(x,y); dan(o,N[k],cx,cy,h*S)
    return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    o=ve(); cv2.imwrite('toancanh.png',o); cv2.imwrite('z.jpg',cv2.resize(o,None,fx=.6,fy=.6,interpolation=3))
