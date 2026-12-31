# tranh nguoi tren phong hong phang de Canva cho chay, roi tach nen dan len san
import cv2,numpy as np
from canhcao import mau
N=mau(dict(np.load('nguoi.npz',allow_pickle=True))); D='/home/user/obstacle-game/funny-football/toon2/ep79/v3/khung-goc/'
def ve(ten,ds):
    o=np.zeros((1920,1080,3),np.float32); o[:]=(214,40,232)
    for k,cx,y,h in ds:
        c=N[k]; w=int(c.shape[1]*h/c.shape[0]); a=c.copy(); a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if h<c.shape[0] else cv2.INTER_CUBIC).clip(0,255); x0=int(cx-w/2); al=a[...,3:]/255; q=o[y-h:y,x0:x0+w]; assert q.shape[:2]==(h,w),(k,x0,w); q[:]=q*(1-al)+a[...,:3]
    cv2.imwrite(D+f'P-{ten}.png',o.clip(0,255).astype(np.uint8)); return cv2.resize(o,(450,800),interpolation=3)
L=[ve('ota',[('ota',560,1500,1050)]),ve('ba',[('chan',250,900,480),('xoa',800,960,640),('rau',480,1660,560)]),ve('hai',[('mane',330,900,600),('s96',720,1640,680)]),ve('bon',[('ron',270,900,720),('kou',800,900,740),('tam',290,1720,600),('bou',800,1720,600)]) ]
L.append(cv2.resize(cv2.imread('goc/K6-8b.png'),(450,800),interpolation=3).astype(np.float32)); cv2.imwrite(D+'K6-8.png',cv2.imread('goc/K6-8b.png')); cv2.imwrite('z.jpg',np.hstack(L).clip(0,255))
