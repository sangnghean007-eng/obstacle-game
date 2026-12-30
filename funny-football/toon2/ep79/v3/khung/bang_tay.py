import numpy as np,cv2
from PIL import Image
a=np.asarray(Image.open('khung/K-D.png').convert('RGB')).astype(np.float32)
P=np.array([(1203,268),(1216,318),(1163,368),(1141,322)],float); P=np.stack([350+(P[:,0]-545)*.7684,600+P[:,1]*.7684],1)
m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(P*16)],255,cv2.LINE_AA,4); hsv=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2HSV)
L=a.mean(2); da=((a[...,0]>a[...,2]+25)&(a[...,0]>110)&~((hsv[...,0]>33)&(hsv[...,0]<80))).astype(np.uint8); da=cv2.morphologyEx(da,cv2.MORPH_CLOSE,np.ones((9,9)))
k=(m/255.*cv2.GaussianBlur(da.astype(np.float32),(0,0),.7))[...,None]; med=np.median(L[(m>0)&(da>0)]); sh=np.clip(L/med,.75,1.04)[...,None]; a=a*(1-k)+np.array([236,238,240])*sh*k
e=np.zeros(a.shape[:2],np.uint8)
for i,j in((0,3),(1,2)): cv2.line(e,tuple(np.int32(P[i]*16)),tuple(np.int32(P[j]*16)),255,3,cv2.LINE_AA,4)
e=(e/255.*cv2.dilate(da,np.ones((3,3))))[...,None]; a=a*(1-e)+20*e
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('khung/K-D.png'); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).crop((550,650,1080,1100)).save('z.jpg',quality=90)
o=Image.open('khung/K-tam.jpg'); o.paste(Image.open('khung/K-D.png').resize((480,853)),(1440,0)); o.save('khung/K-tam.jpg',quality=90)
