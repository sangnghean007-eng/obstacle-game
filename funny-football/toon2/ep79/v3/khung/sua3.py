import numpy as np,cv2
from PIL import Image,ImageFilter
a=np.asarray(Image.open('k3/goc3.png').convert('RGB'))[:, ::-1].copy().astype(np.float32)
b=np.asarray(Image.open('khung/goc3.png').convert('RGB')).astype(np.float32)
c=b[745:800,522:568]; m=((c.min(2)>105)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(m); j=1+np.argmax(s[1:,4]); print(s[j])
x,y,w,h=s[j][:4]; p=c[y-2:y+h+2,x-2:x+w+2]; q=(l==j).astype(np.uint8)[y-2:y+h+2,x-2:x+w+2]; q=cv2.dilate(cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((5,5))),np.ones((3,3))); q=cv2.GaussianBlur(q.astype(np.float32),(0,0),.6)[...,None]
X,Y=186,748; a[Y:Y+p.shape[0],X:X+p.shape[1]]=a[Y:Y+p.shape[0],X:X+p.shape[1]]*(1-q)+p*q
w0=640; im=Image.fromarray(a.astype(np.uint8)).crop((5,262,645,262+1138)).resize((1080,1920),3).filter(ImageFilter.UnsharpMask(2,60,2)); im.save('khung/K-C.png')
o=Image.open('khung/K-tam.jpg'); o.paste(im.resize((480,853)),(960,0)); o.save('khung/K-tam.jpg',quality=90); im.resize((720,1280)).save('z.jpg')
