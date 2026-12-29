from mk3 import *
def luoi(n,x0,x1,y0,y1,s,b=50):
    im,a,o=L[n]; C=np.full((y1-y0,x1-x0,3),(150,60,120),'f4'); H_,W_=a.shape; X0,Y0=int(o[0]),int(o[1])
    for y in range(max(y0,Y0),min(y1,Y0+H_)):
        xs=max(x0,X0); xe=min(x1,X0+W_); A=a[y-Y0,xs-X0:xe-X0][:,None]; C[y-y0,xs-x0:xe-x0]=C[y-y0,xs-x0:xe-x0]*(1-A)+im[y-Y0,xs-X0:xe-X0]*A
    C=cv2.resize(C.astype('u1'),None,fx=s,fy=s)
    for x in range((x0//b+1)*b,x1,b): X=int((x-x0)*s); cv2.line(C,(X,0),(X,8),(255,)*3,1); cv2.putText(C,str(x),(X-14,20),0,.38,(255,)*3,1)
    for y in range((y0//b+1)*b,y1,b): Y=int((y-y0)*s); cv2.line(C,(0,Y),(8,Y),(255,)*3,1); cv2.putText(C,str(y),(9,Y+4),0,.38,(255,)*3,1)
    return C
if __name__=='__main__':
    for n in('K1','K2','K6'): print(n,L[n][2],L[n][1].shape)
    a=luoi('K1',-40,940,320,900,.9); b=luoi('K2',1030,1680,380,1520,.7); c=luoi('K6',260,1060,500,1300,1.)
    h=max(a.shape[0]+0,b.shape[0],c.shape[0]); cv2.imwrite('z1.jpg',np.hstack([cv2.copyMakeBorder(i,0,h-i.shape[0],0,6,0) for i in(a,b,c)]))
