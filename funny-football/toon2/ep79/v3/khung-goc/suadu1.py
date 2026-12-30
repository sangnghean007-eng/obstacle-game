import sys; sys.path.insert(0,'/tmp/v8')
from chuadu import *
from PIL import Image,ImageDraw,ImageFont
import glob
def chu(o,t,x0,x1,y0,y1,col=(238,238,238)):
    S=8; w,h=(x1-x0)*S,(y1-y0)*S; m=Image.new('L',(w,h)); d=ImageDraw.Draw(m); n=len(t); g=w/(n-.0); lw=int(h*.17)
    P={'S':[(.85,.12),(.25,.12),(.12,.3),(.25,.48),(.72,.52),(.86,.7),(.72,.88),(.12,.88)],'A':[(.05,.9),(.5,.1),(.95,.9)],'V':[(.05,.1),(.5,.9),(.95,.1)]}
    for i,c in enumerate(t):
        if c=='Y': 
            d.line([((i+.12)*g,h*.1),((i+.46)*g,h*.5),((i+.8)*g,h*.1)],255,lw,joint='curve'); d.line([((i+.46)*g,h*.5),((i+.46)*g,h*.92)],255,lw)
        else: d.line([((i+.08+a*.8)*g,b*h) for a,b in P[c]],255,lw,joint='curve')
    a=np.array(m.resize((x1-x0,y1-y0),Image.LANCZOS))[...,None]/255.; q=o[y0:y1,x0:x1]; o[y0:y1,x0:x1]=q*(1-a)+np.array(col)*a
def phu(o,x,y,rx,ry,col=None):
    if col is None: col=np.median(o[y+ry:y+ry+6,x-rx:x+rx].reshape(-1,3),0)
    m=np.zeros(o.shape[:2],np.float32); cv2.ellipse(m,(x,y),(rx,ry),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]; o[:]=o*(1-m)+np.array(col)*m
# M6-D: mat nhin len trai (ve phia khung thanh), huy hieu
o=cv2.imread('du/M6-D.png')
for x in (493,597):
    y=488; phu(o,x,y,11,11,(232,236,238)); cv2.ellipse(o,(x-9,y-3),(8,8),0,0,360,(30,50,80),-1,cv2.LINE_AA); cv2.circle(o,(x-9,y-3),5,(12,12,14),-1,cv2.LINE_AA); cv2.circle(o,(x-11,y-6),2,(250,250,250),-1,cv2.LINE_AA)
o=hieu(o,308,376,38); cv2.imwrite('du/M6-Dk.png',o)
b=cv2.imread('du/M10-B.png'); phu(b,567,344,30,11,np.median(b[356:362,545:590].reshape(-1,3),0)); chu(b,'SAVVY',541,593,336,352)
sk=np.array((110,150,205))
for P in ([(870,348),(890,350),(846,425),(822,425)],[(1160,348),(1178,345),(1212,422),(1192,425)]):
    p=np.int32([[440+(x-667)*.36,230+y*.36] for x,y in P]); m=np.zeros(b.shape[:2],np.float32); cv2.fillPoly(m,[p],1); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]; b=(b*(1-m)+sk*m).astype(np.uint8)
cv2.imwrite('du/M10-Bk.png',b)
c=cv2.imread('du/M5-D.png'); co=np.median(c[335:342,540:575].reshape(-1,3),0); phu(c,582,318,11,17,co); phu(c,534,313,10,6,co)
cv2.imwrite('du/M5-Dk.png',c); import shutil; shutil.copy('du/M6-A.png','du/M6-Ak.png')
f=lambda q,w:cv2.resize(q,(w,int(q.shape[0]*w/q.shape[1])),interpolation=3)
A=f(o[380:900,380:760],600); B=f(b[230:480,440:680],600); C=f(c[160:460,420:700],600); D=f(cv2.imread('du/M6-A.png')[700:1400,300:1080],600)
h=max(x.shape[0] for x in(A,B,C,D)); cv2.imwrite('a.jpg',np.hstack([cv2.copyMakeBorder(x,0,h-x.shape[0],0,0,0) for x in (A,B,C,D)]))
