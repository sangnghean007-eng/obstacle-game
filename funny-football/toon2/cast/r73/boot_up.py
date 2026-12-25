import cv2,sys
sys.argv=['x'];src=open('../../paint2d/run/up.py').read().split("C='")[0];exec(src)
a=cv2.imread('messi_sheet.png',-1)[1920+1420:1920+1620,1080+760:1080+1080]
al=a[...,3:]/255.;C=up((a[...,:3]*al).astype(np.uint8));A=up(np.repeat(a[...,3:],3,2))[...,0]
cv2.imwrite('/tmp/w2/s1/boot.png',np.dstack([C,A]));c=(C*(A[...,None]/255.)+np.array([190,190,190])*(1-A[...,None]/255.)).clip(0,255).astype(np.uint8).copy()
for k in range(0,1280,100):cv2.line(c,(k,0),(k,800),(255,200,0),1);cv2.putText(c,str(k),(k+2,18),0,.6,(0,0,200),2)
for k in range(0,800,100):cv2.line(c,(0,k),(1280,k),(255,200,0),1);cv2.putText(c,str(k),(2,k+18),0,.6,(0,0,200),2)
cv2.imwrite('/tmp/w2/s1/bootg.png',c)
