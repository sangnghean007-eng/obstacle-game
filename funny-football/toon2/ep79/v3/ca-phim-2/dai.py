import cv2,numpy as np
c=cv2.VideoCapture('/tmp/v8/moc5-loi.mp4');F=[]
while 1:
    o,f=c.read()
    if not o:break
    F.append(f)
def g(I,t,w=300):
    q=[]
    for i in I: x=cv2.resize(F[i],(w,w*16//9),interpolation=3); cv2.putText(x,f'{i} {i/30:.2f}s',(6,24),0,.7,(0,0,0),4);cv2.putText(x,f'{i} {i/30:.2f}s',(6,24),0,.7,(255,255,255),2); q.append(x)
    n=(len(q)+1)//2
    while len(q)<2*n:q.append(q[0]*0)
    cv2.imwrite(t,np.vstack([np.hstack(q[:n]),np.hstack(q[n:])]),[1,90])
g(range(20,34),'l2.jpg');g(range(32,58),'l3.jpg',300)
