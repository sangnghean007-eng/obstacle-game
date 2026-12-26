exec(open('room.py').read().split("cv2.imwrite('t/room_a")[0])
rng=np.random.default_rng(4)
# clean tiles between the mop and the door, mirrored along the wall
xj=int(wx(757));T=side[:, 2960:3390];T2=np.hstack([T,T[:,::-1]]);T2=np.hstack([T2]*3)[:, :W-xj+60]
al=np.clip((np.arange(W-xj+60)/60.),0,1)[None,:,None];y0,y1=int(top)+6,YF
out[y0:y1]=warp(A)[y0:y1]; z=out[y0:y1,xj-60:];z[:]=(z*(1-al)+T2[y0:y1]*al).astype(np.uint8)
# shade: a wall lit from the lamp, darker to the right
g=np.clip(1-(np.arange(W)-1900)/9000,.8,1)[None,:,None];out[:YF]=np.where(np.arange(W)[None,:,None]>1900,(out[:YF]*g),out[:YF]).astype(np.uint8)
out[:y0,xs:]=cv2.resize(out[:y0,xs-300:xs][:,::-1],(W-xs,y0)); cv2.line(out,(xs,y0),(W,y0),(70,84,98),4,cv2.LINE_AA)
# skirting where floor meets wall
cv2.rectangle(out,(int(wx(690)),YF-30),(W,YF),(92,104,112),-1);cv2.line(out,(int(wx(690)),YF-30),(W,YF-30),(40,46,52),3,cv2.LINE_AA);cv2.line(out,(int(wx(690)),YF),(W,YF),(24,24,28),5,cv2.LINE_AA)
s=np.zeros((H,W),np.float32);s[YF:YF+120,int(wx(690)):]=1;s=cv2.GaussianBlur(s,(0,0),45)[...,None]*.28;s[:YF]=0;out=(out*(1-s)).astype(np.uint8)
# bucket and mop back on top, whole
B0=warp(A);hsv=cv2.cvtColor(B0,cv2.COLOR_BGR2HSV);m=((hsv[...,0]>18)&(hsv[...,0]<34)&(hsv[...,1]>150)&(hsv[...,2]>90)).astype(np.uint8);box=np.zeros_like(m);bx=lambda x0,y0,x1,y1:(int(wx(x0)),int(Y0+y0*K),int(wx(x1)),int(Y0+y1*K))
a=bx(704,340,756,396);box[a[1]:a[3],a[0]:a[2]]=1;m&=box
c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);h=cv2.convexHull(np.vstack([q for q in c if cv2.contourArea(q)>300]));m[:]=0;cv2.fillPoly(m,[h],1);m=cv2.dilate(m,np.ones((9,9)));mf=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]
sh=np.zeros((H,W),np.float32);x,y,w,hh=cv2.boundingRect(h);cv2.ellipse(sh,(x+w//2+20,y+hh-14),(w//2+30,26),0,0,360,1,-1);sh=cv2.GaussianBlur(sh,(0,0),14)[...,None]*.5;out=(out*(1-sh)).astype(np.uint8);out=(out*(1-mf)+B0*mf).astype(np.uint8)
# door leaf
D0=side[606:1426,3470:3700] if False else None
P2=cv2.getPerspectiveTransform(np.float32([[811,168],[869,153],[869,427],[811,403]])*k,np.float32([[0,0],[884,0],[884,2124],[0,2124]]));L=cv2.warpPerspective(I,P2,(884,2124),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);cv2.rectangle(L,(0,0),(883,2123),(16,20,14),14);cv2.imwrite('leaf.png',cv2.resize(L,(663,1593),interpolation=cv2.INTER_AREA))
d=[2740,372,442,1058];f=lambda e,col:cv2.rectangle(out,(d[0]-e,d[1]-e),(d[0]+d[2]+e,YF),col,-1)
sh=np.zeros((H,W),np.float32);cv2.rectangle(sh,(d[0]-30,d[1]-20),(d[0]+d[2]+50,YF),1,-1);sh=cv2.GaussianBlur(sh,(0,0),16)[...,None]*.35;sh[YF:]=0;out=(out*(1-sh)).astype(np.uint8);f(34,(18,20,22));f(29,(128,142,150));f(12,(84,96,104));f(6,(14,16,18));out[d[1]:YF,d[0]:d[0]+d[2]]=cv2.resize(L,(d[2],YF-d[1]),interpolation=cv2.INTER_AREA)
cv2.imwrite('room.png',out)
