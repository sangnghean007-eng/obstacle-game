import numpy as np,cv2
from PIL import Image
new=[np.asarray(Image.open(f'khung/goc{i}.png')).copy() for i in (1,2,3,4)]
sh=np.asarray(Image.open('/mnt/user-data/uploads/Downloads/Gemini_Generated_Image_da2af71f9f2e4e33.jpeg').convert('RGB'))
nw=np.asarray(Image.open('/mnt/user-data/uploads/Downloads/Gemini_Generated_Image_ea9fc45ac8fe8daf.jpeg').convert('RGB'))
import re
def ref(k):
    g=cv2.cvtColor(nw,cv2.COLOR_RGB2GRAY); t=cv2.cvtColor(new[k],cv2.COLOR_RGB2GRAY)
    return int(cv2.minMaxLoc(cv2.matchTemplate(g,t,cv2.TM_CCOEFF_NORMED))[3][0])
def dan(k,box):
    """dán vùng box (toạ độ khung) từ tờ trước, tự căn khớp"""
    x0,y0,x1,y1=box; X=ref(k); a=new[k]; p=20
    t=a[y0-p:y1+p,x0-p:x1+p]; s=sh[y0-p-30:y1+p+30,X+x0-p-30:X+x1+p+30]
    e=lambda q:cv2.cvtColor(q,cv2.COLOR_RGB2GRAY)
    r=cv2.minMaxLoc(cv2.matchTemplate(e(s),e(t),cv2.TM_CCOEFF_NORMED)); dx,dy=r[3]; print(k,box,round(r[1],3),dx-30,dy-30)
    q=s[dy:dy+t.shape[0],dx:dx+t.shape[1]].astype(np.float32); m=np.zeros(t.shape[:2],np.float32); m[p:-p,p:-p]=1; m=cv2.GaussianBlur(m,(0,0),3)[...,None]
    a[y0-p:y1+p,x0-p:x1+p]=(t*(1-m)+q*m).astype(np.uint8)
dan(0,(455,765,555,885)); dan(0,(405,790,455,850)); dan(0,(318,680,375,715))
dan(1,(315,725,425,840)); dan(1,(610,770,648,800))
# thủ môn: tách, thu nhỏ .88, dời vào trong sân
Z=1.515; a=new[0]
P=np.array([(300,440),(420,450),(428,560),(405,640),(470,765),(610,930),(605,1010),(540,1010),(450,890),(390,900),(460,1000),(500,1090),(502,1280),(585,1330),(575,1365),(435,1365),(410,1100),(320,1080),(240,1000),(170,1090),(90,1260),(100,1290),(20,1322),(8,1300),(60,1160),(110,1050),(120,930),(95,975),(45,965),(60,860),(75,760),(190,630),(265,600),(250,520)],float)/Z+[0,560]
m=np.full(a.shape[:2],cv2.GC_BGD,np.uint8); poly=np.zeros_like(m); cv2.fillPoly(poly,[np.int32(P)],1); m[cv2.dilate(poly,np.ones((9,9)))>0]=cv2.GC_PR_BGD
hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); den=(hsv[...,2]<75)&(poly>0)&(hsv[...,1]<130); m[poly>0]=cv2.GC_PR_FGD; m[den]=cv2.GC_FGD
gr=(hsv[...,0]>33)&(hsv[...,0]<70)&(hsv[...,1]>90)&(hsv[...,2]>70); m[gr]=cv2.GC_BGD
bl=(hsv[...,0]>100)&(hsv[...,0]<125)&(hsv[...,1]>150)&(hsv[...,2]>90); m[bl]=cv2.GC_BGD
cv2.grabCut(cv2.cvtColor(a,cv2.COLOR_RGB2BGR),m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
M=((m==1)|(m==3)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(M); M=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((5,5)))
np.save('/tmp/v8/M.npy',M)
for i in range(4): Image.fromarray(new[i]).save(f'khung/sua{i+1}.png')
o=a.copy(); o[M==0]=(o[M==0]*.3+np.array([255,0,255])*.7).astype(np.uint8)
v=[a[560:],o[560:]]; b=np.hstack(v); Image.fromarray(b).save('z.jpg')
Image.fromarray(np.vstack([new[1][700:900,250:648]])).resize((1194,600)).save('z2.jpg')
