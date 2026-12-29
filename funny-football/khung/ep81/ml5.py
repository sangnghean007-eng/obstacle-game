# ML_5: standing Lammens (ML_4, mint) in the orange kit of ML_1. python3 ml5.py (writes m/ML_5.png)
import cv2,numpy as np
j=cv2.imread('m/ML_4.png',-1); h=cv2.cvtColor(j[...,:3],cv2.COLOR_BGR2HSV).astype(float); H,S,V=h[...,0],h[...,1],h[...,2]
e=cv2.dilate((j[...,3]<128).astype('uint8'),np.ones((13,13)))>0; w=np.where(e,np.clip((S-14)/18,0,1),np.clip((S-32)/36,0,1))*((H>50)&(H<102)&(V>40))
n=h.copy(); n[...,0]=11; n[...,1]=np.clip(S*2.0,60,238); n[...,2]=np.clip(255*(V/250)**1.7*.97,0,250); c=cv2.cvtColor(n.astype('uint8'),cv2.COLOR_HSV2BGR)
o=j.copy(); o[...,:3]=(j[...,:3]*(1-w[...,None])+c*w[...,None]).astype('uint8'); cv2.imwrite('m/ML_5.png',o)
# the shorts: one clean outline on each side, the number inside the leg
a=o[...,3].copy(); L=[(226,503),(203,542),(171,588)]; Rr=[(433,500),(456,540),(484,586)]; T='orange'
P=np.array([L[0],Rr[0],Rr[1],Rr[2],(330,560),L[2],L[1]],np.int32); inside=np.zeros(a.shape,'uint8'); cv2.fillPoly(inside,[P],1)
for y in range(503,588):
    lx=np.interp(y,[p[1] for p in L],[p[0] for p in L]); rx=np.interp(y,[p[1] for p in Rr],[p[0] for p in Rr]); xs=np.arange(a.shape[1]); out=((xs<lx)|(xs>rx))&(xs>150)&(xs<500); hand=(j[y,:,3]>0)&((xs<150)|(xs>500)); o[y,out&~hand,3]=0
g=cv2.cvtColor(o[...,:3],cv2.COLOR_BGR2GRAY); m=np.zeros(a.shape,'uint8'); m[566:610,200:242]=(g[566:610,200:242]<95)*255; 
# hem line stays: only the thick strokes of the number go
k=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),'uint8')); k=cv2.dilate(k,np.ones((5,5),'uint8')); o[...,:3]=cv2.inpaint(o[...,:3].copy(),k,4,cv2.INPAINT_TELEA)
OR=np.array([22,103,248]); 
for y in range(505,583):
    for x0,x1 in ((L,0),(Rr,1)):
        ex=np.interp(y,[p[1] for p in x0],[p[0] for p in x0]); r=np.arange(int(ex)-1,int(ex)+34) if x1==0 else np.arange(int(ex)-26,int(ex)+1)
        for x in r:
            if (y>574 and x<200 and o[y,x,2]>200 and o[y,x,0]>90): continue
            u=min(1,abs(x-ex)/22); o[y,x,:3]=OR*(.72+.26*u); o[y,x,3]=255
for Q in (L,Rr): cv2.polylines(o,[np.array(Q,np.int32)],False,(12,11,14,255),5,cv2.LINE_AA)
c=cv2.getRotationMatrix2D((0,0),0,1); cv2.fillPoly(o,[np.array([(214,540),(224,537),(212,574),(202,574),(210,548),(204,549)],np.int32)],(14,12,14,255),cv2.LINE_AA)
# pale fringe on the outline of the sleeves
e=cv2.dilate((o[...,3]<128).astype('uint8'),np.ones((7,7)))>0; h=cv2.cvtColor(o[...,:3],cv2.COLOR_BGR2HSV); w=e&(h[...,2]>90)&((h[...,1]<95)|(h[...,0]>14)&(h[...,0]<60)); yy,xx=np.mgrid[:o.shape[0],:o.shape[1]]; w&=((yy<460)&(yy>240)&(xx>125)&(xx<525)&~((xx<140)&(yy>440))); o[w,:3]=(16,13,14)
cv2.imwrite('m/ML_5.png',o)
