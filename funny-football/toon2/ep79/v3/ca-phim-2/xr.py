import cv2,numpy as np,sys
R=[]
for t in sys.argv[1:]:
    t,*c=t.split(':'); v=cv2.VideoCapture('/tmp/w/fw/ra/%s.mp4'%t); a=[]
    while 1:
        o,f=v.read()
        if not o: break
        a.append(f)
    I=np.linspace(0,len(a)-1,9).astype(int); R.append(np.hstack([cv2.resize(a[i],(220,391)) for i in I]))
cv2.imwrite('/tmp/anh/z.png',np.vstack(R))
