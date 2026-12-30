from dau import *
R=[]
col=np.array([[60,60,200],[0,200,255],[0,255,255],[120,120,0],[200,200,0],[0,160,0],[0,220,0],[120,255,120],[200,0,120],[255,0,200],[255,120,255]])
for t,i,d in (('VI',5,.6),('VB',8,2.38)):
    m=Runner(t); k=m.K[i]; im=k['im'].copy(); dom=k['w'].argmax(1).reshape(-1,CW//6); D_=cv2.resize(dom.astype('u1'),(CW,CH),interpolation=0); c=col[D_].astype('f4'); A=im[...,3:]/255; im[...,:3]=im[...,:3]*.4+c*.6*A; m.K[i]['im']=im; o=m.at(d); R+=[flat(im),flat(m.bend(i,o))]
cv2.imwrite('z.jpg',cv2.resize(np.hstack(R),None,fx=.33,fy=.33,interpolation=3))
