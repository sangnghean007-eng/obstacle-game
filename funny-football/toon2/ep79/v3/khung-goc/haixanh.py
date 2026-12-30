import cv2,numpy as np
D='/home/user/obstacle-game/funny-football/toon2/ep79/v3/khung-goc/'
a=cv2.imread(D+'P-ba.png').astype(np.float32); m=lambda f:255*(np.abs(f-np.float32([214,40,232])).max(2)>60)
p=np.zeros((1920,1080,3),np.float32); p[:]=(214,40,232)
def ghep(c,cx,yb,h):
    ma=m(c).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(ma); i=1+np.argmax(s[1:,4]); x,y,w,hh=s[i,:4]; al=(l==i).astype(np.float32)[y-3:y+hh+3,x-3:x+w+3]; q=c[y-3:y+hh+3,x-3:x+w+3]; k=h/hh; q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); al=cv2.resize(cv2.dilate(al,np.ones((3,3))),(q.shape[1],q.shape[0]),interpolation=cv2.INTER_LINEAR)[...,None]; x0=max(2,int(cx-q.shape[1]/2)); y0=yb-q.shape[0]; p[y0:yb,x0:x0+q.shape[1]]=p[y0:yb,x0:x0+q.shape[1]]*(1-al)+q*al
c=a[1050:1720,180:760]
h=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_BGR2HSV); g=((h[...,0]>24)&(h[...,0]<48)&(h[...,1]>90)).astype(np.uint8); g=cv2.GaussianBlur(cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((5,5))).astype(np.float32),(0,0),.7)[...,None]; c=c*(1-g)+np.float32([225,225,225])*(c.max(2,keepdims=True)/215).clip(0,1.05)*g
ghep(c,275,1400,640); ghep(cv2.imread(D+'P-s962.png').astype(np.float32),815,1400,760)
p=p.clip(0,255).astype(np.uint8); cv2.imwrite(D+'P-haixanh.png',p); cv2.imwrite('z.jpg',cv2.resize(p,(540,960)))
