import numpy as np,cv2
from PIL import Image
S=np.load('clip/S.npy',mmap_mode='r')
P=np.median(S[42:70:3,:470],0)
for i in range(0,44,3):
    d=np.abs(S[i,:470].astype(float)-P).max(2); d=cv2.GaussianBlur(d,(0,0),2); d[:, 1000:]=0; y,x=np.unravel_index(d.argmax(),d.shape); m=(d>40)&(np.hypot(np.arange(1080)[None]-x,np.arange(470)[:,None]-y)<60); print(i,x,y,round(float(d.max())),round((m.sum()/3.14)**.5,1),end=' | ')
q=[]
for i in range(130,152,3): q.append(cv2.resize(S[i][0:900,0:700],(280,360)).copy()); cv2.putText(q[-1],str(i),(5,30),0,.8,(255,255,0),2)
r=[]
for i in range(150,206,8): r.append(cv2.resize(S[i],(240,427)).copy()); cv2.putText(r[-1],str(i),(5,30),0,.8,(255,255,0),2)
a=np.hstack(q); b=np.hstack(r); w=max(a.shape[1],b.shape[1]); p=lambda z:np.pad(z,((0,0),(0,w-z.shape[1]),(0,0)))
sh=Image.open('/mnt/user-data/uploads/Downloads/Gemini_Generated_Image_da2af71f9f2e4e33.jpeg'); sh.crop((682+130,370,682+280,520)).resize((427,427)).save('bong_goc.png')
Image.fromarray(np.vstack([p(a),p(b),p(np.asarray(Image.open('bong_goc.png').convert('RGB')))])).save('z.jpg')
