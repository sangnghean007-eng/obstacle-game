from mk2 import *
def g(n,box):
    im,a,o=L[n]; x0,y0,x1,y1=box; im=im*a[...,None]+np.array([210,170,210])*(1-a[...,None]); A=np.float32([[1,0,o[0]-x0],[0,1,o[1]-y0]]); c=cv2.warpAffine(im.astype('u1'),A,(x1-x0,y1-y0),borderValue=(210,170,210)); 
    for x in range((x0//100+1)*100,x1,100): cv2.line(c,(x-x0,0),(x-x0,y1-y0),(120,60,120),1); cv2.putText(c,str(x),(x-x0+2,22),0,.75,(0,0,160),2)
    for y in range((y0//100+1)*100,y1,100): cv2.line(c,(0,y-y0),(x1-x0,y-y0),(120,60,120),1); cv2.putText(c,str(y),(2,y-y0-3),0,.75,(0,0,160),2)
    cv2.putText(c,n,(80,60),0,1.6,(255,255,255),4); h=940; s=h/c.shape[0]; return cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
def bb(n): im,a,o=L[n]; y,x=np.where(a>.3); return (int(x.min()+o[0]-20),int(y.min()+o[1]-20),int(x.max()+o[0]+20),int(y.max()+o[1]+20))
for f_,ns in (('g1.jpg',('K1','K2')),('g2.jpg',('K6','K5')),('g3.jpg',('K7','KK','P','B'))): cv2.imwrite(f_,np.hstack([g(n,bb(n)) for n in ns])); print(f_,[bb(n) for n in ns])
