"""One long flat wall out of the painted room: lockers as painted, then the side wall with the door turned to face us. room.py <room png>"""
import cv2,numpy as np,sys
I=cv2.imread(sys.argv[1]);k=I.shape[1]/896;K=4.4;W,H=3700,2176;X0=400-250*K;FL=374;YF=1430;Y0=YF-FL*K
def warp(M,flag=cv2.INTER_AREA):return cv2.warpPerspective(I,M@np.diag([1/k,1/k,1.]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
A=np.array([[K,0,X0],[0,K,Y0],[0,0,1.]]);out=warp(A)
wx=lambda x:x*K+X0
# floor: stretched to reach the bottom of the frame, mirrored to the right of the lockers
fs=(H-YF+30)/(512-FL);F=np.array([[K,0,X0],[0,fs,YF-FL*fs],[0,0,1.]]);fl=warp(F);xm=int(wx(686));R=fl[:,:xm][:,::-1];fl2=fl.copy();n=min(W-xm,R.shape[1]);fl2[:,xm:xm+n]=R[:,:n];out[YF:]=fl2[YF:]
# side wall, turned to the front
xs=int(wx(728));ww=1500;top=Y0+95*K;bot=YF+4
P=cv2.getPerspectiveTransform(np.float32([[728,95],[880,0],[880,438],[728,369]]),np.float32([[xs,top],[xs+ww,top],[xs+ww,bot],[xs,bot]]));side=warp(P)
np.save('P.npy',P);cv2.imwrite('t/side.jpg',side[:,xs-100:])
out[int(top):YF,xs:]=side[int(top):YF,xs:]
out[:int(top),xs:]=out[:int(top),xs-1:xs]*1
cv2.imwrite('t/room_a.jpg',cv2.resize(out,None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA));cv2.imwrite('room_a.png',out)
for q in((808,165),(870,150),(870,430),(808,405)):print(cv2.perspectiveTransform(np.float32([[q]]),P)[0,0])
