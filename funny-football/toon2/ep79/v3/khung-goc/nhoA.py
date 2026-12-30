# lam sach to nho A: bo vien xanh la, dau hieu bia; in ao that. he toa do 1024 -> x2
import cv2,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
IN='/tmp/v8/in-ao/'; F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def chuanh(t,co,mau):
    f=ImageFont.truetype(F,co); b=f.getbbox(t); i=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8)); ImageDraw.Draw(i).text((4-b[0],4-b[1]),t,font=f,fill=mau+(255,)); a=np.array(i).astype(np.float32); return a[...,[2,1,0,3]]
def dat(o,a,cx,cy,w,g=0):
    """dan anh BGRA rong w (he x2) tam cx,cy (he 1024)"""
    s=w/a.shape[1]; M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),g,s); M[:,2]+=[2*cx-a.shape[1]/2,2*cy-a.shape[0]/2]
    k=max(1,int(1/s/1.5)); a=cv2.GaussianBlur(a,(0,0),.42/s) if s<.8 else a
    pre=a.copy(); pre[...,:3]*=a[...,3:]/255; w_=cv2.warpAffine(pre,M,(o.shape[1],o.shape[0]),flags=cv2.INTER_LINEAR); al=w_[...,3:]/255*.95; o[:]=o*(1-al)+w_[...,:3]*.95
Q={k:cv2.imread(IN+k+'.png',-1).astype(np.float32) for k in ('huy-hieu','kafd','nike','aroya','kings-cup','so-7')}
def xoa(o,boxes,r=3):
    m=np.zeros(o.shape[:2],np.uint8)
    for x0,y0,x1,y1 in boxes: cv2.rectangle(m,(2*x0,2*y0),(2*x1,2*y1),255,-1)
    return cv2.inpaint(o,m,r,cv2.INPAINT_TELEA)
def bogreen(o,mk):
    h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); g=(h[...,0]>33)&(h[...,0]<95)&(h[...,1]>70)&(h[...,2]>85)&mk; g=cv2.dilate(g.astype(np.uint8),np.ones((3,3)))>0; g&=mk
    v=h[...,2].astype(np.float32); vv=np.clip(150+v*.55,0,238); y=np.stack([vv*.12,vv*.80,vv],-1)
    m=cv2.GaussianBlur(g.astype(np.float32),(0,0),.8)[...,None]; return (o*(1-m)+y*m).clip(0,255).astype(np.uint8)
def giay(o,box,mau):
    """giay toi -> mau mau, giu net"""
    x0,y0,x1,y1=[2*v for v in box]; c=o[y0:y1,x0:x1]; h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); g=c.max(2).astype(np.float32)
    lab=((h[...,1]<120)|(g<70))&(g<200); lab=cv2.morphologyEx(lab.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))); return lab
def lam():
    o=cv2.resize(cv2.imread('/tmp/w/nhoA.png'),None,fx=2,fy=2,interpolation=4); H,W=o.shape[:2]; mk=np.zeros((H,W),bool)
    mk[190:1075,60:690]=1; mk[190:1075,690:1090]=1
    o=bogreen(o,mk)
    # Otavio + Ronaldo
    o=xoa(o,[(222,193,240,216),(172,207,189,219),(104,375,117,396),(224,320,235,334),(196,484,208,494), (379,208,401,244),(375,190,397,203),(436,183,458,214),(460,316,467,331),(350,376,362,400),(338,199,346,220)])
    o=o.astype(np.float32)
    # bang tay khuyu, co tay phai Ronaldo -> da
    def da(poly,mau):
        m=np.zeros(o.shape[:2],np.float32); cv2.fillPoly(m,[np.int32(np.array(poly)*2)],1.); 
        g=o.max(2); m*=(g>110); m=cv2.GaussianBlur(m,(0,0),1.)[...,None]; l=(o.mean(2,keepdims=True)/150).clip(.75,1.1); o[:]=o*(1-m)+np.float32(mau)*l*m
    D=(92,132,198)
    def tron(poly,mau):
        m=np.zeros(o.shape[:2],np.float32); cv2.fillPoly(m,[np.int32(np.array(poly)*2)],1.); m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]; o[:]=o*(1-m)+np.float32(mau)*m
    bg=(225,226,226)
    # cang tay lien: xoa bang tron nen roi ve lai canh tay thang giua hai mep
    for P_,Q_ in (([(326,238),(348,250),(339,280),(313,268)],((327,234),(311,276),(351,246),(334,284))),([(482,250),(506,238),(520,270),(492,280)],((482,246),(497,284),(504,234),(521,276)))):
        tron(P_,bg); a1,b1,a2,b2=[np.array(v,float)*2 for v in Q_]; cv2.fillPoly(o,[np.int32([a1,a2,b2,b1])],(96,140,206),cv2.LINE_AA); t=.3; cv2.fillPoly(o,[np.int32([a1*(1-t)+a2*t,a1,b1,b1*(1-t)+b2*t])],(74,110,172),cv2.LINE_AA)
        for u,v in ((a1,b1),(a2,b2)): cv2.line(o,tuple(np.int32(u)),tuple(np.int32(v)),(24,22,24),4,cv2.LINE_AA)
    da([(292,312),(296,300),(312,308),(307,320)],D)
    # giay Otavio: vang chanh nhu K6-8
    for x0,y0,x1,y1 in ((50,350,106,402),(154,528,222,578)):
        c=o[2*y0:2*y1,2*x0:2*x1]; g=c.max(2); s=c.max(2)-c.min(2); h=cv2.cvtColor(c.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV)
        nen=(np.abs(c-np.float32([225,226,226])).max(2)<26); yl=(h[...,0]>20)&(h[...,0]<34)&(h[...,1]>150)&(g>170); fg=(~nen).astype(np.uint8); fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((5,5))); inn=cv2.erode(fg,np.ones((5,5)))>0
        a=(inn&~yl&(g<175)).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),1.)[...,None]; k=np.clip(.45+g/110.,0.45,1.05)[...,None]; c[:]=c*(1-a)+np.float32([60,226,176])*k*a
    # in ao
    dat(o,Q['nike'],181,213,24,-14); dat(o,Q['huy-hieu'],231,203,34,-10); dat(o,Q['kafd'],196,250,104,-12); dat(o,Q['huy-hieu'],112,384,20,-8); dat(o,chuanh('25',40,(44,74,140)),116,367,24,-8)
    dat(o,Q['nike'],386,197,28,0); dat(o,Q['huy-hieu'],446,197,40,0); dat(o,Q['kafd'],416,240,134,0); dat(o,Q['aroya'],416,214,54,0); dat(o,Q['huy-hieu'],365,389,26,4); dat(o,Q['so-7'],368,367,21,4)
    # Bounou: xoa vach vai, logo; chu SAVVY, huy hieu trang
    B=o[:,1080:1520]; g=B.min(2); m=np.zeros(o.shape[:2],np.float32)
    for poly in ([(588,212),(628,208),(622,236),(560,300),(560,262)],[(664,206),(690,214),(726,262),(724,292),(688,240)]): cv2.fillPoly(m,[np.int32(np.array(poly)*2)],1.)
    for b in ((607,265,626,281),(665,259,687,283),(643,242,648,256),(562,262,576,290),(576,366,594,388),(708,376,722,390),(552,504,572,518),(728,504,744,516)): cv2.rectangle(m,(2*b[0],2*b[1]),(2*b[2],2*b[3]),1.,-1)
    m*=(o.max(2)>58)&(np.abs(o-np.float32([225,226,226])).max(2)>12); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),.8)[...,None]; o[:]=o*(1-m)+np.float32([34,30,30])*m
    dat(o,chuanh('SAVVY',50,(236,236,236)),650,300,92,0); dat(o,chuanh('37',40,(236,236,236)),590,372,24,0)
    cv2.circle(o,(1352,540),13,(236,236,236),3,cv2.LINE_AA); cv2.circle(o,(1352,540),5,(236,236,236),-1,cv2.LINE_AA)
    return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    o=lam(); cv2.imwrite('nhoA-1.png',o); cv2.imwrite('z.jpg',np.hstack([o[180:1180,40:1560]]))
