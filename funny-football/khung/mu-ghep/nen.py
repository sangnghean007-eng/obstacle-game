import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
Z=2; W,H=1080*Z,1920*Z                                  # làm ở 2 lần cỡ
HOR,CAM=631,1.43                                        # đường chân trời, máy cao 1,43 m
gy=lambda s:HOR+CAM*s                                   # y mặt đất tại tỉ lệ s điểm/mét
SG,SB,SBI=385,348,300                                   # vạch khung thành, lưới sau, biển
XP=985; xs=lambda x,s:540+(x-540)*s/SG
def lop(): return np.zeros((H,W),np.float32)
def net(m,p,q,w): # nét có khử răng cưa
    cv2.line(m,tuple(int(round(v*Z*16)) for v in p),tuple(int(round(v*Z*16)) for v in q),1.,max(1,int(round(w*Z))),cv2.LINE_AA,4)
def to(o,a,c): a=np.clip(a,0,1)[...,None]; o[:]=o*(1-a)+np.array(c,np.float32)*a
def dagiac(P):
    z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[np.int32(np.array(P)*Z*16)],255,cv2.LINE_AA,4); return z.astype(np.float32)/255
def nen(x0=520,seed=0):
    o=np.zeros((H,W,3),np.float32); BT,BB=int(gy(SBI)-.92*SBI),int(gy(SBI))
    c=cv2.imread('/tmp/nen/ot4.png'); k=2.05*Z/4; h=int(BT*Z/k); yb=(744-330)*4; c=c[yb-h:yb,x0*4:x0*4+int(W/k)+2] if yb-h>=0 else c[:yb,x0*4:x0*4+int(W/k)+2]
    c=cv2.resize(c,(W,int(round(c.shape[0]*k))),interpolation=cv2.INTER_AREA); n=min(c.shape[0],BT*Z); o[BT*Z-n:BT*Z]=c[-n:]*.93
    g=cv2.imread('/tmp/nen/g4.png'); y0=(948-640)*4; g=g[y0:]; kk=(1920-BB)*Z/g.shape[0]; g=cv2.resize(g,None,fx=kk,fy=kk,interpolation=cv2.INTER_AREA); x=(g.shape[1]-W)//2; g=cv2.resize(g,(W,g.shape[0])) if x<0 else g[:,x:x+W]; o[BB*Z:]=g[:H-BB*Z]
    # biển
    to(o,dagiac([(0,BT),(1080,BT),(1080,BB),(0,BB)]),(38,30,186)); to(o,dagiac([(0,BB-26),(1080,BB-26),(1080,BB),(0,BB)]),(26,20,140)); m=lop(); net(m,(0,BT),(1080,BT),5); net(m,(0,BB),(1080,BB),5); to(o,m,(20,14,24)); to(o,dagiac([(0,BT+4),(1080,BT+4),(1080,BT+9),(0,BT+9)]),(80,72,224))
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); F='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
    for s,y,z in (("Season's Greetings",BT+36,44),("from everyone at",BT+98,29),("Manchester United",BT+142,42)):
        f=ImageFont.truetype(F,z*Z); w=d.textlength(s,font=f)
        for cx in (330,): d.text((cx*Z-w/2,y*Z),s,font=f,fill=255)
    chu=np.asarray(im).astype(np.float32)/255
    t=lop()
    for cx,cy,r in ((55,BT+120,38),(1010,BT+120,40)):
        for i in range(6):
            a=i*np.pi/3+.1; u=np.array((np.cos(a),np.sin(a))); net(t,(cx,cy),tuple(np.array((cx,cy))+u*r),4.5)
            for f in (.5,.78):
                for s in (-1,1): p=np.array((cx,cy))+u*r*f; net(t,tuple(p),tuple(p+.27*r*np.array((np.cos(a+s*.9),np.sin(a+s*.9)))),3.6)
    chu=np.maximum(chu,t); to(o,chu,(244,244,246))
    # vạch: vạch khung thành qua chân cột; vạch 5,5 m
    for s,w in ((SG,9),(543,13)):
        y=gy(s); m=lop(); X=np.arange(0,1081,6); r=np.random.RandomState(int(s)); T=y-w/2+r.uniform(-1.2,.6,len(X)); B=y+w/2+r.uniform(-.6,1.4,len(X)); to(o,dagiac(np.r_[np.c_[X,T],np.c_[X,B][::-1]])*.93,(232,246,240))
    # lưới
    sau=lop(); tb=HOR-(2.44-CAM)*SB; bb=gy(SB); xb=xs(XP,SB); q=.125*SB; tp=HOR-(2.44-CAM)*SG; ft=gy(SG)
    x=xb
    while x>-20: net(sau,(x,tb),(x,bb),1.7); X=540+(x-540)*SG/SB; net(sau,(X,tp),(x,tb),1.5); x-=q
    y=tb
    while y<bb+1: P=np.linspace(-10,xb,40); pts=np.c_[P,y+2.2*np.sin(P/xb*7+y)]; cv2.polylines(sau,[np.int32(pts*Z*16)],False,1.,int(round(1.7*Z)),cv2.LINE_AA,4); y+=q
    for f in np.linspace(0,1,9)[1:-1]: s=SG+(SB-SG)*f; net(sau,(-10,HOR-(2.44-CAM)*s),(xs(XP,s),HOR-(2.44-CAM)*s),1.4)
    for i in range(int(2.44/.125)+1): z=2.44-i*.125; net(sau,(XP,HOR-(z-CAM)*SG),(xb,HOR-(z-CAM)*SB),1.4)
    for f in np.linspace(0,1,7)[1:-1]: s=SG+(SB-SG)*f; net(sau,(xs(XP,s),HOR-(2.44-CAM)*s),(xs(XP,s),gy(s)),1.4)
    kc=cv2.GaussianBlur(cv2.dilate((chu>.3).astype(np.uint8),np.ones((4*Z+1,4*Z+1),np.uint8)).astype(np.float32),(0,0),1.5*Z)
    luoi=np.clip(sau,0,1)*.72*(1-.93*kc)
    to(o,luoi,(240,242,240))
    # khung
    for P,Q,w in (((xb,tb),(xb,bb),6),((xb,bb),(XP,ft),6),((-10,bb),(xb,bb),6),((XP,tp),(xb,tb),5)):
        m=lop(); net(m,P,Q,w+4); to(o,m,(26,20,22)); m=lop(); net(m,P,Q,w); to(o,m,(205,200,196))
    m=lop(); net(m,(-20,tp),(XP,tp),32); net(m,(XP,tp),(XP,ft),32); to(o,m,(24,18,20)); m=lop(); net(m,(-20,tp),(XP,tp),24); net(m,(XP,tp),(XP,ft-3),24); to(o,m,(250,248,246)); m=lop(); net(m,(XP+7,tp),(XP+7,ft-3),8); net(m,(-20,tp+8),(XP,tp+8),7); to(o,m,(206,200,196))
    return o
def lay(f,P,x0,y0,s): pass
if __name__=='__main__':
    o=nen(); cv2.imwrite('/tmp/nen/nen4e.png',o.clip(0,255).astype(np.uint8)); cv2.imwrite('/tmp/nen/z.jpg',cv2.resize(o.clip(0,255).astype(np.uint8),(1080,1920),interpolation=cv2.INTER_AREA))
