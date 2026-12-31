"""Nối dài vai áo cho tranh đầu Maguire: kéo mặt cắt vai (viền, sọc, đỏ) theo một đường cong ra ngoài. -> meu2.png, he2.png (lề trái PL, phải PR, dưới PD)"""
import cv2,numpy as np
PX,PD=700,900
def noi(f,xl,xr):
    a=cv2.imread(f+'.png',-1); h,w=a.shape[:2]; A=a[...,3]>200; O=np.zeros((h+PD,w+2*PX,4),np.float32); ys,xs=np.mgrid[0:h+PD,0:w+2*PX].astype('f4'); xs-=PX
    # thân đỏ
    do=np.median(a[1250:1330,560:640,:3].reshape(-1,3),0); print(f,w,h,do)
    for xb,sg in ((xl,-1),(xr,1)):
        top=lambda x: np.argmax(A[900:,x])+900
        y0,y1=top(xb),top(xb-sg*60); u=np.array((sg*60.,y0-y1)); u/=np.hypot(*u); n=np.array((-u[1]*sg,u[0]*sg)); B=np.array((xb,y0),float)-n*4+0*u
        # đường cong: đi theo u rồi uốn xuống dần
        L=760; P=[B-u*3]; g=np.arctan2(u[1],u[0]); da=sg*np.deg2rad(62)/L
        G=[g]
        for i in range(L): g+=da*(.5+1.0*i/L); P.append(P[-1]+np.array((np.cos(g),np.sin(g)))); G.append(g)
        P=np.array(P); G=np.array(G); D=330; prof=np.array([a[int(np.clip(B[1]+n[1]*d-u[1]*6,0,h-1)),int(np.clip(B[0]+n[0]*d-u[0]*6,0,w-1))] for d in range(D)],np.float32)
        ok=prof[:,3]>200; last=np.where(ok)[0].max(); 
        for d in range(D):
            if not ok[d] or d>last-8: prof[d]=np.r_[do,255] if d>20 else prof[d]
        poly=np.r_[P[::8]+np.c_[-np.sin(G),np.cos(G)][::8]*sg*6,[[B[0]+sg*500,h+PD],[w/2,h+PD],[w/2,1300]]]; m=np.zeros(O.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(poly+(PX,0))],1); O[m>0]=np.r_[do,255]
        for d in np.arange(D-1,-.1,-.5):
            q=P+np.c_[-np.sin(G),np.cos(G)]*sg*d; c=prof[int(d)]
            if c[3]<60: continue
            pts=np.int32((q+(PX,0))*16); cv2.polylines(O,[pts],False,tuple(float(v) for v in (c if c[3]>200 else c)),2,cv2.LINE_8,4)
    k=a[...,3:].astype('f4')/255
    # bỏ viền cắt của tranh gốc: ăn mòn 3 px chỉ ở vùng áo
    e=cv2.erode(a[...,3],np.ones((7,7))).astype('f4'); e=cv2.GaussianBlur(e,(0,0),1); al=a[...,3].astype('f4'); yy,xx=np.mgrid[0:h,0:w]; r=yy>1245; al[r]=e[r]; al*=np.clip((xx-xl)/3,0,1)*np.clip((xr-xx)/3,0,1); al=al[...,None]/255
    R=O[:h,PX:PX+w]; R[...,:3]=R[...,:3]*(1-al)+a[...,:3]*al; R[...,3:]=np.maximum(R[...,3:],al*255); b=cv2.GaussianBlur(O,(0,0),.7); cv2.imwrite(f+'2.png',b.clip(0,255).astype('u1'))
    return b
r=[]
for f in('meu','he'):
    b=noi(f,75,1010); k=b[...,3:]/255; r.append(cv2.resize((b[...,:3]*k+np.array((120,180,120))*(1-k)).astype('u1'),None,fx=.4,fy=.4,interpolation=3))
cv2.imwrite('w1.png',np.hstack(r))
