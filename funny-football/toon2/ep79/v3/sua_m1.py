import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
I=np.asarray(Image.open('m1/M1-B.png').convert('RGB')).copy(); H,W=I.shape[:2]
h=cv2.cvtColor(I,cv2.COLOR_RGB2HSV)
# 1. xoá chấm thừa, vạch ngang, vạch cong phía trước (chỉ trên cỏ)
m=np.zeros((H,W),np.uint8); cv2.ellipse(m,(548,520),(40,14),0,0,360,255,-1); cv2.line(m,(0,615),(1080,614),255,24)
cv2.polylines(m,[np.int32([(0,650),(40,660),(80,668)])],0,255,34); cv2.polylines(m,[np.int32([(700,692),(800,690),(900,680),(1000,664),(1080,648)])],0,255,34)
import onnxruntime as rt
S_=rt.InferenceSession('isnet-anime.onnx'); x=cv2.resize(I[380:],(1024,1024)).astype(np.float32)/255-np.array([.485,.456,.406],np.float32); p=S_.run(None,{S_.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]; p=(p-p.min())/(p.max()-p.min()); nguoi=np.zeros((H,W),np.float32); nguoi[380:]=cv2.resize(p,(W,H-380)); print(nguoi[700,200]); NG=nguoi.copy(); nguoi=cv2.dilate((nguoi>.25).astype(np.uint8),np.ones((7,7)))
xoa=(m>0).astype(np.uint8)*(1-nguoi)
src=np.roll(I,-46,0); src2=np.roll(I,46,0)            # vá bằng cỏ ngay dưới, cùng nét cọ
soft=cv2.GaussianBlur(xoa.astype(np.float32),(0,0),2.2)[...,None]; soft=np.maximum(soft,xoa[...,None].astype(np.float32))*(1-nguoi[...,None])
dlow=cv2.GaussianBlur(I.astype(np.float32),(0,0),40); s=src.astype(np.float32); s=s-cv2.GaussianBlur(s,(0,0),40)+dlow*0+cv2.GaussianBlur(src.astype(np.float32),(0,0),40)
nen=cv2.inpaint(cv2.resize(I,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(cv2.resize(cv2.dilate(((m>0)|(nguoi>0)).astype(np.uint8),np.ones((9,9))),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)>0).astype(np.uint8),4,cv2.INPAINT_TELEA); nen=cv2.resize(nen,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
co=I[760:860,700:1070].astype(np.float32); co=co-cv2.GaussianBlur(co,(0,0),12); co=np.clip(co,-14,14); hat=np.tile(np.hstack([co,co[:,::-1]]),(20,2,1))[:H,:W]; I=(I*(1-soft)+np.clip(nen+hat,0,255)*soft).astype(np.uint8)
# 2. số 19 và tên: đỉnh số hướng về đầu
y0=480; q=I[y0:y0+260,180:540].copy(); hq=cv2.cvtColor(q,cv2.COLOR_RGB2HSV); xanh=((hq[...,0]>85)&(hq[...,0]<130)&(hq[...,1]>40)).astype(np.uint8); chu=np.zeros_like(xanh); chu[108:192,240:350]=((q[108:192,240:350].max(2)<175)).astype(np.uint8)
vai=np.zeros_like(xanh); cv2.fillPoly(vai,[np.int32([(15,130),(60,103),(110,95),(200,95),(258,106),(300,128),(352,176),(352,205),(250,215),(15,200)])],1)
mk=cv2.dilate((xanh|chu)&vai,np.ones((11,11)))&vai; 
I[y0:y0+260,180:540]=q; T_=np.array([np.argmax(NG[400:,x]>.5)+400 for x in range(W)]); X=np.arange(200,528); ty=np.polyval(np.polyfit(np.array([185,200,230,270,330,390,440,490,528])-360,[599,592,581,572,568,575,589,613,638],5),X-360)
mm=np.zeros((H,W),np.uint8); mm[y0:y0+260,180:540]=mk
for x_,y_ in zip(X,ty): mm[int(y_)+1:int(y_)+34,x_]=1
mm[:, :200]=0; cot=np.zeros((H,W,3),np.float32); vg=np.array([250,217,52],np.float32); sam=np.array([238,196,40],np.float32)
yy=np.arange(H)[:,None]; tt=np.interp(np.arange(W),X,ty)[None]; f=np.clip((yy-tt)/150,0,1)[...,None]; cot=vg*(1-f)+sam*f
w=cv2.GaussianBlur(cv2.dilate(mm,np.ones((3,3))).astype(np.float32),(0,0),2.5)[...,None]; w=np.maximum(w,mm[...,None]*.97)*(yy>=tt)[...,None]; w[:, 528:]=0; I=(I*(1-w)+cot*w).astype(np.uint8)
pts=np.stack([X,ty+3],1); cv2.polylines(I,[np.int32(pts*16)],False,(14,12,10),6,cv2.LINE_AA,4)
F='/tmp/bangers.ttf'; import glob; F=(glob.glob('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')+[F])[0]
def chuviet(t,quad,sz=200):
    f=ImageFont.truetype(F,sz); b=f.getbbox(t); w,hh=b[2]-b[0],b[3]-b[1]; L=Image.new('L',(w,hh),0); ImageDraw.Draw(L).text((-b[0],-b[1]),t,font=f,fill=255); M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,hh],[0,hh]]),np.float32(quad)); return cv2.GaussianBlur(cv2.warpPerspective(np.asarray(L).astype(np.float32)/255,M,(W,H),flags=cv2.INTER_AREA),(0,0),.8)
a=chuviet('19',[(398,602),(424,704),(262,714),(242,592)]); b=chuviet('AL-HASSAN',[(449,622),(488,726),(465,731),(426,612)])
for x in(a,b):
    v=(cv2.cvtColor(I,cv2.COLOR_RGB2HSV)[...,2]/255.)[...,None]; x=x[...,None]*(I.max(2)>110)[...,None]; I=(I*(1-x)+np.array([38,84,160],np.float32)*(.35+.65*v)*x).astype(np.uint8)
Image.fromarray(I).save('m1/M1-B2.png'); Image.fromarray(np.hstack([I[430:1030],])).save('z2.jpg')
# 3. thủ môn đứng đúng trên vạch khung thành (nhấc 34 điểm ảnh)
x0,x1,y0,y1=400,700,60,520; c=I[y0:y1,x0:x1].copy(); x=cv2.resize(c,(1024,1024)).astype(np.float32)/255-np.array([.485,.456,.406],np.float32); p=S_.run(None,{S_.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]; p=(p-p.min())/(p.max()-p.min()); p=np.clip((cv2.resize(p,(x1-x0,y1-y0))-.15)/.6,0,1)
n,l,st,_=cv2.connectedComponentsWithStats((p>.3).astype(np.uint8)); p*=cv2.dilate((l==1+st[1:,4].argmax()).astype(np.uint8),np.ones((5,5))); p[:, :70]=0; p[:, 235:]=0
lo=cv2.dilate((p>.1).astype(np.uint8),np.ones((9,9))); lo[y1-y0-110:y1-y0-75,60:240]|=1; B=cv2.inpaint(c,lo,5,cv2.INPAINT_TELEA)
# vạch khung thành và chân lưới sau người: kẻ lại
for yy in range(y1-y0):
    if lo[yy].any(): 
        k=np.nonzero(lo[yy])[0]; L=c[yy,max(0,k[0]-14):k[0]-2].mean(0); R=c[yy,k[-1]+3:k[-1]+15].mean(0); t=np.linspace(0,1,k[-1]-k[0]+1)[:,None]; seg=L*(1-t)+R*t; r=slice(k[0],k[-1]+1)
        if abs(yy+y0-390)<9 or abs(yy+y0-358)<8 or abs(yy+y0-455)<8: B[yy,r]=seg
up=34; M=np.float32([[1,0,0],[0,1,-up]]); a=cv2.warpAffine(p.astype(np.float32),M,(x1-x0,y1-y0))[...,None]; sh=np.zeros((y1-y0,x1-x0),np.float32); cv2.ellipse(sh,(150,489-up-y0+0-60+60-2),(66,9),0,0,360,.4,-1); sh=cv2.GaussianBlur(sh,(0,0),3)[...,None]*0
o=B*(1-a)+cv2.warpAffine(c,M,(x1-x0,y1-y0)).astype(np.float32)*a; I[y0:y1,x0:x1]=np.clip(o,0,255).astype(np.uint8)
Image.fromarray(I).save('m1/M1-B2.png'); Image.fromarray(I[0:560,200:900]).save('z2.jpg')
