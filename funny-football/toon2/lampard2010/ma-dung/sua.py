"""sua.py : làm sạch hình cắt: bỏ nền xanh sót trong khe, đồng bộ cổ tất"""
import cv2,numpy as np,pickle,glob,os
KH=pickle.load(open('kh0.pkl','rb'))
SL={}
BD={'K1_1G':57,'K1_1X':39,'K1_2G':56,'K1_2X':48,'K1_3G':57,'K1_3X':49,'K1_4G':54,'K1_4X':49}
def vung(sh,a,b,k0,k1,r):
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.hypot(*d); y,x=np.mgrid[0:sh[0],0:sh[1]]; u=((x-a[0])*d[0]+(y-a[1])*d[1])/L/L; v=np.abs((x-a[0])*d[1]-(y-a[1])*d[0])/L; return (u>k0)&(u<k1)&(v<r)
import sys
for f in sorted(glob.glob(f'roi/{sys.argv[1] if len(sys.argv)>1 else ""}*_?.png')):
    n=os.path.basename(f)[:-4]; a=cv2.imread(f,-1).astype(np.float32); K=KH[n]; c=a[...,:3]
    e=((c[...,0]-c[...,2]>26)&(c.min(-1)>120)&(a[...,3]>0)).astype(np.uint8); e=cv2.dilate(e,np.ones((3,3),np.uint8))*((c[...,0]-c[...,2]>8)&(c.min(-1)>70)); print(n,int(e.sum()),end='; '); a[e>0,3]=0
    if n[:2]=='L2':
        for s in 'GX':
            m=vung(c.shape,K['k'+s],K['a'+s],-.12,.34,62 if n+s!='L2_2X' else 85); mx,mn=c.max(-1),c.min(-1); w=m&(mx-mn<70)&(mx>60)&((mx-mn<40)|(mx>200)&(mx-mn<70)); w=cv2.morphologyEx(w.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); w=(cv2.dilate(w,np.ones((9,9),np.uint8))>0)&m
            # vùng dải trắng: đổi theo độ sáng sang đỏ của tất; viền đen giữ, da (R>>B, G ở giữa) giữ
            da=(c[...,2]-c[...,0]>45)&(c[...,1]-c[...,0]>18); do_=(c[...,2]-c[...,1]>90)&~da; w&=~da&~do_; g=(mx/242)[...,None]; c[w]=(np.array((44,32,222.))*g)[w]
    if n[:2]=='K1':
        for s in 'GX':
            A,B=np.array(K['k'+s],float),np.array(K['a'+s],float); L=np.hypot(*(B-A)); d=(B-A)/L; no=np.array((-d[1],d[0])); y,x=np.mgrid[0:c.shape[0],0:c.shape[1]]; U=(x-A[0])*d[0]+(y-A[1])*d[1]; Vv=(x-A[0])*no[0]+(y-A[1])*no[1]
            tr=(c.min(-1)>150)&(c.max(-1)-c.min(-1)<34); pf=np.array([(((c.max(-1)<120)&(np.abs(U-u)<1.2)&(np.abs(Vv)<14)).sum()/max(1,((np.abs(U-u)<1.2)&(np.abs(Vv)<14)).sum())) for u in range(15,90)]);
            u0=BD[n+s]; lin=((c.max(-1)<125)&(U>u0-8)&(U<u0+8)&(np.abs(Vv)<48)&(a[...,3]>200)&(cv2.dilate(cv2.morphologyEx((c.max(-1)<125).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)),np.ones((5,5),np.uint8))==0)); lin&=np.abs(U-u0-SL.get(n+s,0)*Vv)<6; lin=lin.astype(np.float32); ba=lin.copy()
            for k in range(1,14): ba=np.maximum(ba,cv2.warpAffine(lin,np.float32([[1,0,d[0]*k],[0,1,d[1]*k]]),(lin.shape[1],lin.shape[0])))
            ba=cv2.GaussianBlur(ba,(0,0),.8); da=cv2.dilate(((c[...,2]-c[...,0]>35)&(c[...,2]>120)).astype(np.uint8),np.ones((3,3),np.uint8))>0; ba=np.clip(ba*1.6-.3,0,1)*(~da)*(a[...,3]>200); c[:]=c*(1-ba[...,None])+np.minimum(c,30.)*ba[...,None]
    if n[0]=='K': w=(c[...,0]-c[...,2]>18); c[w]=c[w].mean(-1,keepdims=True)*.45
    a[...,:3]=c; cv2.imwrite(f's/{n}.png',a.clip(0,255).astype(np.uint8))
def bay(ns,ra,cao=900,y0=0):
    V=[]
    for n in ns:
        a=cv2.imread(f's/{n}.png',-1).astype(np.float32); al=a[...,3:]/255; v=a[...,:3]*al+np.array((70,150,110))*(1-al); f=cao/v.shape[0]; V.append(cv2.resize(v,None,fx=f,fy=f,interpolation=cv2.INTER_AREA)[y0:])
    cv2.imwrite(ra,np.hstack(V))
bay(['L2_1','L2_2','L2_3','L2_4','L3_2','L3_3'],'y1.jpg',900,400); bay(['K2_1','K2_4','K1_1','K1_2','K1_3','K1_4'],'y2.jpg',900,440)
