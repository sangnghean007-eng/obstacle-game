from suam5 import *
b=D('S-B'); f=.8
P=[(480+x*f,560+y*f) for x,y in [(35,235),(40,90),(90,30),(200,8),(300,30),(358,105),(345,205),(305,225),(280,205),(262,165),(235,140),(195,142),(165,150),(140,180),(118,235),(100,205),(85,185),(66,215)]]
m=da_giac(P,1.)[...,0]; g=cv2.GaussianBlur(b.mean(2),(0,0),.6); d=((g<58)*(m>.5)).astype(np.uint8); d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9))); q,l,s,_=cv2.connectedComponentsWithStats(d); d=(l==1+np.argmax(s[1:,4])).astype(np.uint8); d=cv2.GaussianBlur(d.astype(np.float32),(0,0),.8)
toc=np.dstack([b*d[...,None],d*255])
def doi(o,ax,ay,bx,by,s,go,sy=1.):
    R=np.float32([[np.cos(np.radians(go)),-np.sin(np.radians(go))],[np.sin(np.radians(go)),np.cos(np.radians(go))]])@np.diag([s,s*sy]); M=np.float32(np.c_[R,np.array([bx,by])-R@[ax,ay]]); t=cv2.GaussianBlur(toc,(0,0),max(.01,.42/s-.3)); q=cv2.warpAffine(t,M,(1080,1920)); a=q[...,3:]/255; return o*(1-a)+q[...,:3]
def tocden(o,P):   # anh nau trong toc -> xam den
    h=hs(o); m=da_giac(P,1.)[...,0]*((h[...,0]<25)&(h[...,1]<150)&(h[...,2]<150)&(o.mean(2)<115)); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None]; return o*(1-m)+o.mean(2,keepdims=True)*np.float32([.78,.72,.68])*m
o=D('H-3'); o=tocden(o,[(415,365),(560,365),(560,430),(520,420),(470,430),(462,480),(420,490)]); o=doi(o,536,716,441,464,.74,-3); 
o=xoachu(o,[(955,942),(1000,952),(1022,1010),(1000,1030),(955,1030)],lambda o:(o.min(2)>120)|(o.max(2)<60),3) if 0 else o
z=da_giac([(950,948),(958,944),(985,958),(1004,985),(1016,997),(1016,1012),(1000,1016),(990,1034),(968,1034),(948,1030),(946,990)],.8); o=o*(1-z)+np.float32([165,86,28])*z; ghi('H-3',o)
o=D('H-4'); o=tocden(o,[(75,1110),(95,1040),(180,1020),(270,1030),(285,1120),(250,1090),(170,1130),(150,1210),(90,1180)]); 
o=phang(o,[(660,1400),(708,1400),(708,1442),(660,1442)],(32,30,30)); o[1246:1316,402:444]=o[1246:1316,402:444][::-1].copy(); ghi('H-4',o)
o=D('H-2'); o=xoachu(o,[(478,925),(615,925),(615,960),(478,960)],lambda o:(o[...,2]<170),7); o=chu(o,AR,546,943,122); ghi('H-2',o)
