"""NC/NB/NA drawings -> m/WI_1..7.png: one scale, one skin colour, no dot at the hem; joints into pose.json (WI1..)"""
from pose import pose
from co import da
import cv2,numpy as np,json
M='/home/user/obstacle-game/funny-football/khung/ep81/m/'; BGC=np.array([139,146,2.])
L=['NC_2','NC_1','NC_3','NB_2','NA_3','NA_4','NC_4']; K=dict(NC=.94,NA=.945,NB=.868)
P=json.load(open('pose.json')); W={}; R=[]
for i,n in enumerate(L,1):
    k=K[n[:2]]; a=cv2.imread(M+n+'.png',-1).astype('f4'); h,w=a.shape[:2]; f=da(a[...,:3]); A=a[...,3]
    # the dot near the hem: a small dark blob inside pink
    pk=((f[...,2]>170)&(f[...,1]<150)&(f[...,0]>110)).astype('u1'); full=cv2.morphologyEx(pk,cv2.MORPH_CLOSE,np.ones((31,31))); hol=((full>0)&(pk==0)).astype('u1'); hol[:int(h*.33)]=0; hol[int(h*.50):]=0; n_,l,st,c=cv2.connectedComponentsWithStats(hol); m=np.zeros((h,w),'u1')
    for j in range(1,n_):
        if 20<st[j,4]<420 and max(st[j,2:4])<30 and A[int(c[j][1]),int(c[j][0])]>250: m[l==j]=1; print(n,'dot',c[j].round(),st[j,4])
    if m.any(): f=cv2.inpaint(f.clip(0,255).astype('u1'),cv2.dilate(m,np.ones((9,9))),7,cv2.INPAINT_TELEA).astype('f4')
    a=np.dstack([f*(A[...,None]/255),A]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); q=a[...,3:]/255; o=np.dstack([a[...,:3]/np.maximum(q,1e-3),a[...,3:]]).clip(0,255).astype('u1'); cv2.imwrite(f'{M}WI_{i}.png',o)
    if i==4: pass
    b=(a[...,:3]+BGC*(1-q)).astype('u1'); b=cv2.copyMakeBorder(b,60,60,160,160,cv2.BORDER_CONSTANT,value=(139,146,2)); p=pose(b)[:23,:2]-[160,60]; W[str(i)]=p.tolist()
json.dump(W,open('wi.json','w'))
