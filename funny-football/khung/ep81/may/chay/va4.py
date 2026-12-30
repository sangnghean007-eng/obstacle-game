"""va4.py: diving Lammens: a real forearm from the elbow up to his left glove (it used to float beside his head) -> m/LO_1.png"""
import cv2,numpy as np,os,shutil
M='/home/user/obstacle-game/funny-football/khung/ep81/m/'; B='/tmp/og2_LO_1.png'
if not os.path.exists(B): shutil.copy(M+'LO_1.png',B)
x=cv2.imread(B,-1); H,W=x.shape[:2]; yy,xx=np.mgrid[:H,:W]; h=cv2.cvtColor(x[...,:3],cv2.COLOR_BGR2HSV); a=x[...,3]>0
og=(h[...,1]>150)&(h[...,2]>110)
g=a&(xx>995)&(xx<1178)&(yy<235)&~og; g=cv2.morphologyEx(g.astype('u1'),cv2.MORPH_OPEN,np.ones((3,3))); n,L,S,_=cv2.connectedComponentsWithStats(g); g=(L==1+S[1:,4].argmax()); g&=~((yy>205)&(xx>1130))
top=np.interp(xx[0],[960,1000,1060,1130,1200,1290],[262,232,214,214,232,238])  # his shoulder line: what lies above it and is not head goes
kill=a&(xx>995)&(yy<top[None]+0)&(xx<1300)&~((xx>1183)&(yy<226)); kill&=(~og)|(yy<top[None]-6); kill&=~((np.hypot((xx-1285)/108.,(yy-165)/112.)<1.0))
b=x.astype('f4').copy(); kill|=a&(xx>940)&(xx<1184)&(yy<262)&(yy<top[None]+22)&~((xx>1080)&(yy>225))&~cv2.morphologyEx(og.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5))).astype(bool); b[...,3][kill]=0; al=(b[...,3]>60).astype('u1'); n,L,S,_=cv2.connectedComponentsWithStats(al); b[...,3][L!=1+S[1:,4].argmax()]=0; b[...,:3]*=b[...,3:]/255
# the forearm and glove are his own other arm, turned over: elbow at P0, wrist at P1
P0=np.array([1432.,408.]); P1=np.array([1628.,322.]); E0=np.array([868.,345.]); W0=np.array([915.,185.]); m=x.astype('f4').copy(); m[...,3][:,:1386]=0; u=(P1-P0)/np.hypot(*(P1-P0)); t=(xx-P0[0])*u[0]+(yy-P0[1])*u[1]; m[...,3]*=np.where(t<0,(np.hypot(xx-P0[0],yy-P0[1])<44),1); m[...,3]=cv2.GaussianBlur(m[...,3],(0,0),.7)*(m[...,3]>0); m[...,:3]*=m[...,3:]/255
k=np.hypot(*(W0-E0))/np.hypot(*(P1-P0))*1.0; k=.90; d0=np.arctan2(*( (P1-P0)*[-1,1])[::-1]); d1=np.arctan2(*(W0-E0)[::-1]); c,s_=np.cos(d1-d0)*k,np.sin(d1-d0)*k; R=np.array([[-c,-s_],[-s_,c]]); T=np.c_[R,E0-R@P0].astype('f4'); f=cv2.warpAffine(m,T,(W,H),flags=cv2.INTER_AREA)
def put(d,o): return o+d*(1-o[...,3:]/255)
z=put(b,f); z[...,:3]/=np.maximum(z[...,3:]/255,1e-3); z=z.clip(0,255).astype('u1'); cv2.imwrite(M+'LO_1.png',z)
A=z[...,3:]/255.; y=(z[...,:3]*A+np.array([60,120,60])*(1-A)).astype('u1'); cv2.imwrite('/tmp/u.jpg',cv2.resize(y[0:500,650:1650],None,fx=1.3,fy=1.3))
