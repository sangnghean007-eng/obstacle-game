"""làm sẫm da Mané, Koulibaly cho cùng mức giữa hai khung; tóc Mané sát hơn; khán giả mờ như ảnh xa"""
import cv2,numpy as np
def da(g,B,k=.72):
    r,gg,b=g[...,0],g[...,1],g[...,2]; q=gg/np.maximum(r,1); p=b/np.maximum(r,1)
    m=((r>38)&(r<205)&(q>.5)&(q<.83)&(p>.3)&(p<.75)&(r-b>12)).astype(np.uint8); z=np.zeros_like(m)
    for x0,y0,x1,y1 in B: z[y0:y1,x0:x1]=1
    m=cv2.morphologyEx(m*z,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.8)[...,None]
    return g*(1-m)+g*np.array([k,k*.97,k*.96])*m
def k63(g): return da(g,[(866,0,992,150),(715,235,850,480),(1040,240,1080,480),(780,520,910,640),(960,560,1080,700),(620,1255,810,1470),(460,1730,680,1920),(960,1700,1080,1920)])
def k65(g):
    g=da(g,[(150,1040,290,1200),(40,1290,130,1520),(250,1290,380,1540),(60,1580,320,1730),(960,510,1066,650),(930,740,1030,880),(950,890,1080,1010)])
    H,W=g.shape[:2]; Y,X=np.mgrid[:H,:W].astype(np.float32); w=np.exp(-((X-172)/16)**2-((Y-1105)/34)**2); u=np.exp(-((X-215)/42)**2-((Y-1058)/12)**2); g=cv2.remap(g.astype(np.float32),X-7*w,Y-4*u,cv2.INTER_CUBIC)
    m=np.zeros((H,W),np.float32);
    h=(g.max(2)<62)&(X>176)&(X<222)&(Y>1122)&(Y<1157); m[h]=1; m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),1.)*np.clip((Y-1118)/34,0,1)*.7; g=g*(1-m[...,None])+np.array([62,42,32])*m[...,None]
    c=g[:145]; k=np.ones((145,W),np.float32); k[141:]=0; s=cv2.resize(cv2.resize(cv2.GaussianBlur(c[:141],(0,0),5),(W//3,47)),(W,141),interpolation=cv2.INTER_CUBIC); t=np.random.RandomState(1).normal(0,2.2,(141,W,1)).astype(np.float32); s=s*.92+cv2.GaussianBlur(t,(0,0),1.2)[...,None]
    n=5; q=np.zeros_like(c[:141]); d=cv2.resize(g[:141,215:],(519,85),interpolation=cv2.INTER_AREA); hang=np.concatenate([d,np.roll(d,97,1),d],1)[:,:W]; q[56:141]=hang; q[:56]=np.roll(hang,-211,1)[29:85]; bt=(c[:141].max(2)<0)[...,None]; ma=np.clip((X[:141]-np.interp(Y[:141],[0,60,74,141],[203,203,164,143]))/4,0,1)[...,None]; q=cv2.GaussianBlur(q,(0,0),2.6)*.93+cv2.GaussianBlur(t,(0,0),1.)[...,None]*1.5; g[:141]=g[:141]*(1-ma)+q*ma
    g[141:144,146:]=g[138:141,146:]
    g[:141]=g[:141]*ma+cv2.GaussianBlur(g[:141],(0,0),1.3)*(1-ma)
    return g
