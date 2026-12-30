import cv2,numpy as np,shutil
M='/home/user/obstacle-game/funny-football/khung/ep81/m/'
def over(b,o,x,y,k=1.,rot=0):
    b=b.astype('f4'); o=o.astype('f4'); o=o.copy(); o[...,:3]*=o[...,3:]/255; h,w=o.shape[:2]; T=cv2.getRotationMatrix2D((0,0),rot,k); T[:,2]+=[x,y]; q=cv2.warpAffine(o,T,(b.shape[1],b.shape[0]),flags=cv2.INTER_AREA); p=b.copy(); p[...,:3]*=p[...,3:]/255; r=q+p*(1-q[...,3:]/255); r[...,:3]/=np.maximum(r[...,3:]/255,1e-3); return r.clip(0,255).astype('u1')
S1=cv2.imread('/tmp/SU_1.png',-1); S3=cv2.imread('/tmp/SU_3.png',-1)
# Yoro: the long locks at the back (own free drawing) over his short hair, ink on both forearms
y=cv2.imread('/tmp/og_LD_4.png',-1) if __import__('os').path.exists('/tmp/og_LD_4.png') else cv2.imread(M+'LD_4.png',-1)
o=S1[0:300,:].copy(); H,W=o.shape[:2]; yy,xx=np.mgrid[:H,:W]; f=o[...,:3].astype(int); hair=((f[...,2]<232)&(f[...,2]-f[...,0]<150)); hsv=cv2.cvtColor(o[...,:3],cv2.COLOR_BGR2HSV); red=(hsv[...,0]<4)|(hsv[...,0]>172); red&=hsv[...,1]>170; wh=f.min(2)>190
m=((xx>604)&~red&~wh); m&=~((xx<628)&(yy>205)); m=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_OPEN,np.ones((3,3))); m=cv2.GaussianBlur(m.astype('f4'),(0,0),.7); m*=np.clip((xx-604)/10,0,1)*np.clip((yy-26)/18,0,1); o[...,3]=o[...,3]*m; c=o[...,:3].astype('f4'); c=(c*.93-6).clip(0,255); o[...,:3]=c
y2=over(y,o,634-630*.98,34-22,.98)
rng=np.random.RandomState(4); H,W=y2.shape[:2]; ink=np.zeros((H,W),'u1')
for (cx,cy,rx,ry) in ((285,520,75,45),(800,560,90,60)):
    for i in range(26):
        a=rng.rand()*6.28; x,z=cx+rx*rng.uniform(-1,1),cy+ry*rng.uniform(-1,1); cv2.ellipse(ink,(int(x),int(z)),(rng.randint(5,16),rng.randint(4,11)),int(a*57),0,rng.randint(140,330),255,rng.randint(2,5),cv2.LINE_AA)
f=y2[...,:3].astype('f4'); h=cv2.cvtColor(y2[...,:3],cv2.COLOR_BGR2HSV); sk=((h[...,0]>3)&(h[...,0]<22)&(h[...,1]>70)&(h[...,2]>80)&(y2[...,3]>200)); sk=cv2.erode(sk.astype('u1'),np.ones((5,5))); a=(cv2.GaussianBlur(ink,(0,0),1.0)/255.*sk*.62)[...,None]; y2[...,:3]=(f*(1-a)+np.array([52,46,48.])*a); cv2.imwrite(M+'LD_4.png',y2)
# Lammens holds his one sheet: sheet, gloves and legs of the free drawing, his own head and collar
r=cv2.imread(M+'RW_4.png',-1); H,W=S3.shape[:2]; cv=np.zeros((H+110,W+80,4),'u1'); k=.80
top=r[:470].copy().astype('f4'); yy,xx=np.mgrid[:470,:top.shape[1]]; top[...,3]*=np.clip((462-yy)/8,0,1); top=top.astype('u1'); low=S3.copy().astype('f4'); yy,xx=np.mgrid[:H,:W]
f=low[...,:3]; hs=cv2.cvtColor(S3[...,:3],cv2.COLOR_BGR2HSV); headcut=(yy<372)&(xx>110)&(xx<560)&(np.hypot(xx-345,(yy-180))<250); orange=(hs[...,1]>150)&(hs[...,0]<20); n=headcut&(yy<345); low[...,3][n]=0; body=low.clip(0,255).astype('u1')
cv=over(cv,body,40,110); 
# his shoulders and head behind sheet and gloves
sheet=body.copy(); gl=((hs[...,1]<70)&(hs[...,2]>60))|((yy>430)); gl=cv2.morphologyEx(gl.astype('u1'),cv2.MORPH_CLOSE,np.ones((9,9))); sheet[...,3]=(sheet[...,3]*cv2.GaussianBlur(gl.astype('f4'),(0,0),.8)).astype('u1')
nx=(337*1); k=.97; bx=40+345-nx*k; cv=over(cv,top,bx,110+372-400*k+34,k); cv=over(cv,sheet,40,110); cv2.imwrite(M+'LK_1.png',cv)
R=[]
for q,s in ((y2[0:760],560/760),(cv[0:900],560/900),(cv,560/cv.shape[0]),(r[0:700],560/700)):
    A=q[...,3:]/255.; R.append(cv2.resize((q[...,:3]*A+np.array([90,80,60])*(1-A)).astype('u1'),None,fx=s,fy=s,interpolation=3)[:558])
h=min(len(x) for x in R); cv2.imwrite('/tmp/u.jpg',np.hstack([x[:h] for x in R]))
