import cv2,numpy as np
for n,off,poly in (('v03',2800,[(1598,268),(1640,250),(1655,290),(1612,312)]),('g02',1400,[(803,155),(825,150),(830,180),(808,188)])):
    im=cv2.imread(f'{n}.png',-1)
    if not __import__('os').path.exists(f'{n}.goc.png'): cv2.imwrite(f'{n}.goc.png',im)
    im=cv2.imread(f'{n}.goc.png',-1)
    P=np.array([(x*2.1-off,y*2.1) for x,y in poly],np.int32)
    m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[P],1)
    b=im[...,0].astype(int); r=im[...,2].astype(int)
    q=(m>0)&(b>r+40)&(im[...,3]>200)
    q=cv2.morphologyEx(q.astype("u1"),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))>0; q&=im[...,3]>200
    im[...,:3][q]=(95,230,215)
    k=np.ones((3,3),np.uint8); e=q&~(cv2.erode(q.astype('u1'),k,iterations=3)>0); im[...,:3][e]=(30,40,40)
    cv2.imwrite(f'{n}.png',im); print(n,q.sum())
    c=(im[...,:3]*(im[...,3:]/255)+np.array((70,130,70))*(1-im[...,3:]/255)).astype('u1')
    cv2.imwrite(f'{n}-bang.png',c[:c.shape[0]//2])
