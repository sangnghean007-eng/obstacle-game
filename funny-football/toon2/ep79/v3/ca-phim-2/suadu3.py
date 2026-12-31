from suadu2 import *
from suadu1 import phu
from PIL import Image,ImageDraw,ImageFont
import subprocess
FT=subprocess.run("fc-list : file | grep -iE 'Poppins-Bold.ttf|Nunito.*Bold|DejaVuSans-Bold.ttf|LiberationSans-Bold.ttf' | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip()
def chuf(o,t,x,y,h,g=0,col=(250,250,250),k=2.25,ft=None,rong=1.):
    f=ImageFont.truetype(ft or FT,200); b=f.getbbox(t); im=Image.new('L',(b[2]-b[0]+40,b[3]-b[1]+40)); ImageDraw.Draw(im).text((20-b[0],20-b[1]),t,255,font=f); a=np.array(im).astype(np.float32)/255; s=h*k/(b[3]-b[1]); a=cv2.GaussianBlur(a,(0,0),.45/s)
    c,q=np.cos(np.radians(g))*s,np.sin(np.radians(g))*s; W,H_=a.shape[1],a.shape[0]; M=np.float32([[c*rong,-q,x*k-(c*rong*W-q*H_)/2],[q*rong,c,y*k-(q*rong*W+c*H_)/2]]); a=cv2.warpAffine(a,M,(o.shape[1],o.shape[0]))[...,None]; o[:]=(o*(1-a)+np.float32(col)*a).astype(np.uint8)
def quet(o,box,nen,sai=30,k=2.25,g=1):       # trong hop: diem khac mau nen -> mau nen
    x0,y0,x1,y1=[int(v*k) for v in box]; q=o[y0:y1,x0:x1].astype(np.float32); m=(np.abs(q-np.float32(nen)).max(2)>sai).astype(np.float32); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3)),iterations=g),(0,0),.7)[...,None]; o[y0:y1,x0:x1]=(q*(1-m)+np.float32(nen)*m).astype(np.uint8)
med=lambda o,x0,y0,x1,y1:np.median(o[int(y0*2.25):int(y1*2.25),int(x0*2.25):int(x1*2.25)].reshape(-1,3),0)
if __name__=='__main__':
    print(FT); O={}
    o=R('M2-A'); a=cv2.getRotationMatrix2D((0,0),0,1); p=cv2.boxPoints(((240.1*2.25,268.9*2.25),(28*2.25,11.2*2.25),15)); cv2.fillPoly(o,[p.astype(np.int32)],(38,28,205),cv2.LINE_AA); chuf(o,'jahez',240.1,268.9,8.2,15); O['M2-A']=o
    o=R('M2-B'); cv2.rectangle(o,(int(112.6*2.25),int(283*2.25)),(int(125.4*2.25),int(288.4*2.25)),(40,30,190),-1); chuf(o,'jahez',119,285.8,4.2); quet(o,(93.5,274,103.5,284),med(o,100,286,108,292)); O['M2-B']=o
    o=R('M2-D')
    for x in (225.9,251.):
        c=(int(x*2.25),int(309.4*2.25)); m=np.zeros(o.shape[:2],np.float32); cv2.ellipse(m,c,(12,6),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]; e=o.copy(); e[:]=(225,232,236); cv2.circle(e,(c[0]+7,c[1]+2),6,(35,45,60),-1,cv2.LINE_AA); cv2.circle(e,(c[0]+7,c[1]+2),3,(8,8,8),-1,cv2.LINE_AA); o=(o*(1-m)+e*m).astype(np.uint8)
    O['M2-D']=o
    o=R('M3-Bk'); quet(o,(78.5,731,89.5,759),med(o,75,745,80,765),sai=38); O['M3-Bk']=o
    o=R('M10-A'); d=50.4; quet(o,(227,297-d,266,307.5-d),med(o,227,307-d,266,312-d),g=2); chuf(o,'AROYA',246,302-d,6.2,0,(95,60,40),rong=1.25); o=giay(o,[(125,765,200,853),(290,765,420,853)]); O['M10-A']=o
    o=R('K145'); n=med(o,318,670,328,690); quet(o,(300,671,317,722),n,sai=26,g=2); chuf(o,'25',308.5,679.4,10,0,(25,20,20)); o=hieu(o,307.5,704,13.5); O['K145']=o
    for n in O: ve(n,O[n])
    C=[('M2-A',190,215,300,320),('M2-B',90,230,170,340),('M2-D',185,240,285,360),('M3-Bk',50,690,120,790),('M10-A',160,200,320,270),('K145',280,650,340,720),('M10-A',0,20,480,853),('M10-A',120,740,370,853)]; r=[]
    for n,x0,y0,x1,y1 in C:
        q=O[n][int(y0*2.25):int(y1*2.25),int(x0*2.25):int(x1*2.25)]; s=min(470/q.shape[1],560/q.shape[0]); q=cv2.resize(q,None,fx=s,fy=s,interpolation=3); q=cv2.copyMakeBorder(q,0,560-q.shape[0],0,470-q.shape[1],0); r.append(q)
    cv2.imwrite('a.jpg',np.vstack([np.hstack(r[:4]),np.hstack(r[4:])]))
