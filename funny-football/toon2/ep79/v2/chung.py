import cv2,numpy as np,subprocess,sys
W,H,FPS=1080,1920,30
yy,xx=np.mgrid[0:H,0:W].astype('f4')
def ss(a,b,t): t=np.clip((t-a)/(b-a),0,1); return t*t*(3-2*t)
def pulse(t,c,w): return float(np.exp(-((t-c)/w)**2))
def bump(x,y,sx,sy=None): sy=sy or sx; return np.exp(-((xx-x)/sx)**2-((yy-y)/sy)**2)
def warp(img,mx,my,b=cv2.BORDER_REPLICATE): return cv2.remap(img,mx.astype('f4'),my.astype('f4'),cv2.INTER_LINEAR,borderMode=b)
def over(F,L,a): a=a[...,None]; return F*(1-a)+L.astype('f4')*a
