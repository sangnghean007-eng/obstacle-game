# Gemini sheets on flat magenta -> eight clean cut-outs (R1..R4 young to old, M1..M4 young to old); the two boys come from the later sheets
import cv2,numpy as np,sys
D,K=sys.argv[1:3]
e=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
for f,n in(('ronaldo-4-tuoi',['','R2','R3','R4']),('messi-4-tuoi',['M4','M3','M2','']),('ronaldo-cau-be',['R1']),('hai-cau-be',['','M1'])):   # left to right
    b=cv2.imread(f'{D}/{f}.jpg').astype(np.float32); H,W=b.shape[:2]
    B,G,R=b[...,0],b[...,1],b[...,2]; mg=np.minimum(B,R)-G                       # how magenta
    a=1-np.clip((mg-70)/110,0,1); m=(a>.5).astype(np.uint8)
    # background = any strong magenta (also holes between arm and body)
    k,l,st,ce=cv2.connectedComponentsWithStats(m,connectivity=8)
    big=sorted([i for i in range(1,k) if st[i,4]>60000],key=lambda i:ce[i][0]); print(f,W,H,[tuple(st[i]) for i in big])
    assert len(big)==len(n)
    # despill: pull magenta out of edge pixels
    s=np.clip(mg,0,None)*(cv2.erode(m,e(6))==0); c=b.copy(); c[...,0]-=s; c[...,2]-=s
    for j,i in enumerate(big):
        if not n[j]: continue
        o=(l==i).astype(np.uint8); x,y,w,h=st[i][:4]; p=30
        q=cv2.copyMakeBorder((a*cv2.dilate(o,e(3))).astype(np.float32),p,p,p,p,cv2.BORDER_CONSTANT)
        cc=cv2.copyMakeBorder(c,p,p,p,p,cv2.BORDER_REPLICATE)
        o2=cv2.copyMakeBorder(o,p,p,p,p,cv2.BORDER_CONSTANT); yb=H+p; o2[yb:]=o2[yb-1]; q[yb:]=q[yb-1]
        ring=cv2.GaussianBlur(cv2.dilate(o2,e(9)).astype(np.float32),(0,0),2.5); ring=np.clip((ring-.3)/.4,0,1)
        q=np.clip((cv2.GaussianBlur(q,(0,0),1)-.45)/.5,0,1)
        out=np.full_like(cc,0)+np.array([240,250,255]); out=out*(1-q[...,None])+cc*q[...,None]
        X0,X1=x,x+w+2*p; r=np.dstack([out,ring*255])[y:H+p,X0:X1]
        cv2.imwrite(f'{n[j]}.png',np.clip(r,0,255).astype(np.uint8))
bg=cv2.resize(cv2.imread(f'{K}/san/berlin-2006.jpg'),(2880,1440),interpolation=cv2.INTER_AREA)[:,160:2720]; cv2.imwrite('san.jpg',bg,[1,92])
