"""Lammens from behind: number 31 -> 1, green kit -> this season's orange"""
import cv2,numpy as np
M='/home/user/obstacle-game/funny-football/khung/ep81/m/'
P={1:[(262,318),(322,322),(208,484),(173,468),(238,372),(222,352)],2:[(325,362),(388,366),(280,588),(230,560),(318,418),(300,395)]}; R=[]
for i in (1,2):
    z=cv2.imread(f'{M}LD_{i}.png',-1); f=z[...,:3].copy(); h,w=f.shape[:2]; H=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    reg=np.zeros((h,w),'u1'); bx=(990,230,1240,500) if i==1 else (1030,290,1300,600); cv2.rectangle(reg,bx[:2],bx[2:],1,-1)
    if i==1: cv2.fillPoly(reg,[np.array([(1090,170),(1290,170),(1290,345),(1250,345)])],0)
    else: cv2.fillPoly(reg,[np.array([(1110,200),(1350,200),(1350,385),(1300,372),(1180,320)])],0)
    white=((H[...,1]<90)&(H[...,2]>105)).astype('u1')*reg; white=cv2.morphologyEx(white,cv2.MORPH_CLOSE,np.ones((15,15)))*reg
    n,l,s,_=cv2.connectedComponentsWithStats(white); white=np.isin(l,[j for j in range(1,n) if s[j,4]>1500]).astype('u1')
    pol=np.zeros((h,w),'u1'); cv2.fillPoly(pol,[np.array(P[i])+[900,0]],1); one=cv2.dilate(white,np.ones((5,5)))*pol
    g=cv2.inpaint(f,cv2.dilate(white,np.ones((15,15))),7,cv2.INPAINT_TELEA)
    H2=cv2.cvtColor(g,cv2.COLOR_BGR2HSV); gr=((H2[...,0]>38)&(H2[...,0]<95)&(H2[...,1]>50)).astype('f4'); gr=cv2.GaussianBlur(gr,(0,0),1.2)[...,None]
    V=np.clip(g[...,1].astype("f4")*1.45+70,0,252); dark=np.clip(g[...,1]/22.,0,1); V=V*dark+18*(1-dark); hi=np.clip((g[...,1].astype('f4')-150)/100,0,1); o=np.dstack([V*(.06+.30*hi),V*(.415+.16*hi),V])
    g=g*(1-gr)+o*gr
    T=np.float32([[1,0,-34],[0,1,-25]]); m=cv2.GaussianBlur(cv2.warpAffine(one.astype('f4'),T,(w,h)),(0,0),1.2)[...,None]; q=cv2.warpAffine(f,T,(w,h)); ql=np.repeat(q.max(-1,keepdims=True),3,2)*.12; g=g*(1-m)+np.where(True,ql,0)*m      # black number, as on the shorts
    z=np.dstack([g.clip(0,255).astype('u1'),z[...,3]]); cv2.imwrite(f'{M}LO_{i}.png',z); a=z[...,3:]/255; R.append(cv2.resize((z[...,:3]*a+np.array([70,120,60])*(1-a)).astype('u1'),None,fx=.55,fy=.55,interpolation=3)[:480,:880])
W=max(r.shape[1] for r in R); cv2.imwrite('/tmp/lo.jpg',np.vstack([cv2.copyMakeBorder(r,0,0,0,W-r.shape[1],0) for r in R]))
