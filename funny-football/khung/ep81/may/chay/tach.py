"""AS sheet: the lunge and the hands-on-head man touch: part them, give the lunge its own rear boot, clean shirts, one skin colour, a small polo collar"""
import cv2,numpy as np
from co import da
M='/home/user/obstacle-game/funny-football/khung/ep81/m/'
a=cv2.imread('/tmp/AS.png',-1); p=a[113+0:,:]                      # recut from the sheet
import subprocess
s=cv2.imread('/tmp/AS1_raw.png',-1); w=cv2.imread(M+'WI_2.png',-1); H,W=s.shape[:2]; yy,xx=np.mgrid[:H,:W]; cx=(xx-1000)*2; cy=(yy-1380)*2
def big(p):
    n,l,st,_=cv2.connectedComponentsWithStats((p[...,3]>60).astype('u1')); i=1+st[1:,4].argmax(); p=p.copy(); p[...,3]=(p[...,3]*cv2.dilate((l==i).astype('u1'),np.ones((3,3)))); x,y,b,h=st[i][:4]; return p,(x,y,b,h)
def poly(P): m=np.zeros((H,W),'u1'); cv2.fillPoly(m,[np.int32(np.array(P)/2+[1000,1380])],1); return cv2.GaussianBlur(m.astype('f4'),(3,3),0)
two=np.where(yy<1250,xx>np.where(yy<940,1050,1356),np.where(cy<250,cx>560,cx>np.interp(cy,[250,300,400,560,612,622,640,641],[619,621,632,639,634,600,530,-3000])))&~((cx>np.interp(cy,[250,300,350,400,560,612,660,700],[866,838,824,812,800,803,820,840]))&(cx<960)&(cy<700)&(cy>250))
m2=s.copy(); m2[...,3]=(m2[...,3]*two).astype('u1'); m2,b=big(m2); x,y,bw,h=b; m2=m2[max(0,y-4):y+h+4,x-4:x+bw+4]
one=np.where(yy<1250,xx<=1356,True)*1.; leg=poly([[-2000,-400],[590,-400],[590,300],[604,318],[618,345],[624,380],[612,430],[590,466],[556,492],[520,520],[-2000,900]]); m1=s.copy().astype('f4'); m1[...,3]*=np.where(yy<1250,xx<=1356,leg); m1=m1.astype('u1'); m1,b=big(m1)
B=np.float32([[447,200],[440,420]])/3.4+[330,680]; Aq=np.float32([[600,318],[555,492]])/2+[1000,1380]; an=np.radians(12.2); k=1.42; c,si=np.cos(an)*k,np.sin(an)*k; mb,ma=B.mean(0),Aq.mean(0)+[2,1]; T=np.float32([[c,-si,ma[0]-c*mb[0]+si*mb[1]],[si,c,ma[1]-si*mb[0]-c*mb[1]]])
wf=w.astype('f4'); wm=np.zeros(w.shape[:2],'u1'); cv2.fillPoly(wm,[np.int32(np.float32([[447,150],[462,215],[474,260],[474,330],[452,385],[428,425],[440,900],[900,900],[900,100]])/3.4+[330,680])],1); wf[...,3]*=wm; wf[...,:3]*=wf[...,3:]/255; W2=W+200
g=cv2.warpAffine(wf,T,(W2,H),flags=cv2.INTER_CUBIC).clip(0,255); q=cv2.copyMakeBorder(m1,0,0,0,200,cv2.BORDER_CONSTANT).astype('f4'); q[...,:3]*=q[...,3:]/255; al=g[...,3:]/255; o=g+q*(1-al); al=o[...,3:]/255; o=np.dstack([o[...,:3]/np.maximum(al,1e-3),o[...,3:]]).clip(0,255).astype('u1'); o,b=big(o); x,y,bw,h=b; m1=o[max(0,y-4):y+h+4,max(0,x-4):x+bw+4]
def clean(p,n,holes=()):
    f=da(p[...,:3].astype('f4')).clip(0,255).astype('u1')
    m=np.zeros(p.shape[:2],'u1')
    for (x0,y0,x1,y1) in holes: m[y0:y1,x0:x1]=1
    if m.any(): f=cv2.inpaint(f,m,6,cv2.INPAINT_TELEA)
    cv2.imwrite(f'{M}{n}.png',np.dstack([f,p[...,3]])); return np.dstack([f,p[...,3]])
def dots(p):                                                 # small dark dots and letters on the pink cloth near the hem
    f=p[...,:3].astype('f4'); h=p.shape[0]; pk=((f[...,2]>170)&(f[...,1]<150)&(f[...,0]>110)).astype('u1'); full=cv2.morphologyEx(pk,cv2.MORPH_CLOSE,np.ones((41,41))); hol=((full>0)&(pk==0)&(p[...,3]>250)).astype('u1'); n,l,st,c=cv2.connectedComponentsWithStats(hol); L=[]
    for j in range(1,n):
        x,y,w_,h_,A=st[j]
        if 90<A<900 and 10<w_<34 and 10<h_<34 and .33*h>y>.2*h or (90<A<900 and 10<w_<34 and 10<h_<34 and .5*h>y>.33*h): L.append((max(0,x-5),max(0,y-5),x+w_+5,y+h_+5))
    print(L); return L
R=[clean(m1,'AS_1',[(880,635,912,665)]),clean(m2,'AS_2',[(602,861,634,894),(343,864,368,888)])]; p=cv2.imread('/tmp/AS4_raw.png',-1)
f=p[...,:3]; m=np.zeros(f.shape[:2],'u1'); r=np.zeros_like(m); r[585:712,190:330]=1; m[(r>0)&(f[...,1]>118)&(p[...,3]>250)]=1; m=cv2.dilate(m,np.ones((9,9))); m[f.max(2)<70]=0; p[...,:3]=cv2.inpaint(f.copy(),m,6,cv2.INPAINT_TELEA); R.append(clean(p,'AS_4',[(421,802,454,837)]))
q=p[580:720,180:340,:3]; cv2.imwrite('/tmp/u3.jpg',cv2.resize(q,None,fx=3,fy=3))
if __name__=='__main__':
    L=[]
    for p in R: q=p[...,3:]/255.; L.append((p[...,:3]*q+np.array([139,146,2.])*(1-q)).astype('u1')); print(p.shape)
    h=max(len(q) for q in L); cv2.imwrite('/tmp/u.jpg',cv2.resize(np.hstack([cv2.copyMakeBorder(q,0,h-len(q),0,9,cv2.BORDER_CONSTANT) for q in L]),None,fx=.5,fy=.5,interpolation=3))
