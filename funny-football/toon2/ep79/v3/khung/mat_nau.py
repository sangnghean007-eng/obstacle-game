import numpy as np,cv2
from PIL import Image
o=[]
for n,z in(('D',[(640,835,760,880)]),):
    a=np.asarray(Image.open(f'khung/K-{n}.png').convert('RGB')).astype(np.float32)
    for x0,y0,x1,y1 in z:
        q=a[y0:y1,x0:x1]; L=q.mean(2); m=((q[...,0]-q[...,2]<28)&(q[...,0]-q[...,1]<8)&(L>45)&(L<165)).astype(np.float32); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2))); print(n,int(m.sum())); m=cv2.GaussianBlur(m,(0,0),.8)[...,None]
        t=np.clip(L/110,.3,1.3)[...,None]*np.array([92,56,34],np.float32); a[y0:y1,x0:x1]=q*(1-m)+t*m
        o.append(Image.fromarray(np.hstack([q,a[y0:y1,x0:x1]]).astype(np.uint8)).resize((1000,int(500*(y1-y0)/(x1-x0)))))
    Image.fromarray(a.astype(np.uint8)).save(f'khung/K-{n}.png')
c=Image.new('RGB',(1000,sum(i.height for i in o))); y=0
for i in o: c.paste(i,(0,y)); y+=i.height
c.save('z.jpg')
