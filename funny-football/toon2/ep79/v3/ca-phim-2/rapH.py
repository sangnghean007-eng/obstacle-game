import sys; sys.argv=['x']
import numpy as np,cv2,subprocess
import canh_moc as cm
from phim import *
src_=sorted(__import__('glob').glob('h9/*.png')); Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
W,H=1080,1920
def zoom(o,z,x,y):
    hx,hy=W/2/z,H/2/z; x=min(max(x,hx),W-hx); y=min(max(y,hy),H-hy); return cv2.warpAffine(o,np.float32([[z,0,540-z*x],[0,z,960-z*y]]),(W,H),flags=cv2.INTER_CUBIC)
F=[f for f in np.load('nH.npy',mmap_mode='r')]
c=cv2.VideoCapture('moc7-nhap.mp4'); lo=[]
while 1:
    r,f=c.read()
    if not r: break
    lo.append(f)
F+=[f for k in 'AKBED' for f in np.load(f'n{k}.npy',mmap_mode='r')]; assert len(F)==155,len(F)
n0=next(n for n in range(400) if Rn(n)+1>=357)
for j in range(29):
    o=cv2.imread('h9/%03d.png'%(Rn(n0+(j if j<9 else 9+(j-9)*2))+1)); o=cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC) if o.shape[:2]!=(H,W) else o
    F.append(zoom(o,1.03+.10*(j/28)**.8,560+90*j/28,820-90*j/28))
cm.CAP=[]
for j in range(25): F.append(cm.anh(5.80+j/30*.80)[...,::-1])
CAP=[dict(at=2.47,a=0,b=.44,words=[('OVERHEAD',.0),('\n*KICK.',.16)],x=300,y=1500,size=140,hold=.0),dict(at=3.97,a=0,b=1.10,words=[('*THE',.0),('*POST!',.10)],x=430,w=640,y=150,size=200,hold=.03),dict(at=6.17,a=0,b=.8,words=[('*OFFSIDE.',0.)],x=305,w=560,y=1395,size=190,hold=0)]
G=[]
for i,f in enumerate(F):
    o=np.array(f,np.float32)[...,::-1].copy(); caption(o,i/30,CAP); G.append(np.clip(o,0,255).astype(np.uint8)[...,::-1].copy())
p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -i k7.wav -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart moc-ca-canh-1.mp4'.split(),stdin=subprocess.PIPE)
for f in G: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); r=[]
for i in range(len(G)):
    if int(i*12/30)!=int((i-1)*12/30) or i==0: q=cv2.resize(G[i],(216,384),interpolation=3); cv2.putText(q,'%.2f'%(i/30),(5,20),0,.55,(255,255,255),2); r.append(q)
while len(r)%12: r.append(r[0]*0)
cv2.imwrite('ca-canh-dai12.jpg',np.vstack([np.hstack(r[i:i+12]) for i in range(0,len(r),12)]),[1,90]); print(len(G))
