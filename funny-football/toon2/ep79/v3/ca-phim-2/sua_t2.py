# sua clip t2: mat trong tai nhin xuong, gang Ospina xanh, bo la co thua; ghi t2s/
import cv2,numpy as np,os
from mat import P
from scipy.ndimage import gaussian_filter1d as gf
os.makedirs('t2s',exist_ok=True); W,H=1080,1920
rd=lambda j:cv2.imread(f't2/{j:03d}.jpg'); wr=lambda j,o:cv2.imwrite(f't2s/{j:03d}.jpg',o.clip(0,255).astype(np.uint8),[1,97])
K=sorted(P); px=gf(np.float32([P[j][0] for j in K]),1.2,mode='nearest'); py=gf(np.float32([P[j][1] for j in K]),.8,mode='nearest')
S=6
def bez(a,b,c,n=24): t=np.linspace(0,1,n)[:,None]; return (1-t)**2*np.float32(a)+2*t*(1-t)*np.float32(b)+t*t*np.float32(c)
# toa do trong o 6x (goc = P+20)
MAT=[dict(tren=bez((178,452),(262,425),(372,470)),mi=bez((186,478),(270,488),(366,484)),duoi=bez((186,478),(270,560),(366,490)),ir=(286,499)),
     dict(tren=bez((500,470),(600,428),(692,455)),mi=bez((506,486),(604,494),(688,484)),duoi=bez((506,486),(600,566),(688,488)),ir=(592,503))]
def mat1(o,x,y):
    w,h=160,130; M=np.float32([[S,0,-(x+20)*S],[0,S,-(y+20)*S]]); q=cv2.warpAffine(o,M,(w*S,h*S),flags=3).astype(np.float32); al=np.zeros((h*S,w*S),np.float32)
    da=np.median(q[330:352,430:445].reshape(-1,3),0)*.25+np.median(q[560:600,560:640].reshape(-1,3),0)*.75
    for e in MAT:
        pol=np.int32(np.vstack([e['tren'],e['duoi'][::-1]])); m=np.zeros(al.shape,np.uint8); cv2.fillPoly(m,[pol],1); m=cv2.dilate(m,np.ones((9,9))); q[m>0]=da*.94; al=np.maximum(al,m)
        sl=np.zeros_like(m); cv2.fillPoly(sl,[np.int32(np.vstack([e['mi'],e['duoi'][::-1]]))],1); q[sl>0]=(205,215,222); ir=np.zeros_like(m); cv2.circle(ir,e['ir'],23,1,-1); q[(ir&sl)>0]=(38,34,30)
        cv2.polylines(q,[np.int32(e['mi'])],False,(24,22,34),11,cv2.LINE_AA); cv2.polylines(q,[np.int32(e['duoi'])],False,(70,92,140),5,cv2.LINE_AA); cv2.polylines(q,[np.int32(e['mi']-[0,24])],False,(92,125,178),4,cv2.LINE_AA)
    al=cv2.GaussianBlur(al,(0,0),5); q=cv2.GaussianBlur(q,(0,0),3.2); N=cv2.invertAffineTransform(M); A=lambda a:cv2.warpAffine(cv2.GaussianBlur(a,(0,0),1.5),N,(W,H),flags=1)
    a=A(al)[...,None]; return o*(1-a)+A(q)*a
if __name__=='__main__':
    for i,j in enumerate(K): wr(j,mat1(rd(j),px[i],py[i]))
    GT={0:(886,1204,95,90),1:(890,1212,95,90),2:(895,1235,95,90),3:(905,1270,95,85),4:(925,1318,85,60),5:(925,1350,85,58),6:(905,1420,85,62)}
    for j in range(0,8):   # gang trai long trang -> xanh
        o=rd(j)
        if j in GT:
            h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); x,y,a,b=GT[j]; m=np.zeros((H,W),np.uint8); m[y-b:y+b,x-a:x+a]=(h[y-b:y+b,x-a:x+a,1]<75)&(h[y-b:y+b,x-a:x+a,2]>110); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))); n,l,s,c=cv2.connectedComponentsWithStats(m)
            k=cv2.morphologyEx((l==1+np.argmax(s[1:,4])).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))); a=cv2.GaussianBlur(k.astype(np.float32),(0,0),.9)[...,None]; v=(o.max(2,keepdims=True)/225.)**1.4; o=o*(1-a)+np.float32((176,84,62))*v*a
        wr(j,o)
