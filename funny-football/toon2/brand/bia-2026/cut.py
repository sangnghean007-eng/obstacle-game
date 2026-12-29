# Gemini sheets on flat magenta -> clean cut-outs. R1 Sporting R2 United R3 Real R5 Juventus R6 Al-Nassr R7 Portugal siuuu; M1 Newell's M2 Barca 2005 M3 Barca 2017 M5 PSG M6 Miami M7 World Cup
import cv2,numpy as np,sys
D,K=sys.argv[1:3]
e=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
for f,n in(('ronaldo-4-tuoi',['','R2','R3','']),('messi-4-tuoi',['','M3','M2','']),('ronaldo-cau-be',['R1']),('hai-cau-be',['','M1']),('ronaldo-nassr-juve-euro2016',['R6','','']),('messi-worldcup-psg-miami',['M7','M5','M6']),('ronaldo-juventus-nghiem',['R5']),('ronaldo-siuuu-bo-dao-nha',['R7'])):   # left to right
    b=cv2.imread(f'{D}/{f}.jpg')
    if 'siuuu' in f:                                                             # captain's armband green -> blue
        r=b[950:1125,1520:1700]; h=cv2.cvtColor(r,cv2.COLOR_BGR2HSV); g=(h[...,0]>38)&(h[...,0]<85)&(h[...,1]>60); h[...,0][g]=112; r[:]=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    b=b.astype(np.float32); H,W=b.shape[:2]
    B,G,R=b[...,0],b[...,1],b[...,2]; mg=np.minimum(B,R)-G                       # how magenta
    a=1-np.clip((mg-70)/110,0,1); m=(a>.5).astype(np.uint8)
    # background = any strong magenta (also holes between arm and body)
    k,l,st,ce=cv2.connectedComponentsWithStats(m,connectivity=8)
    big=sorted([i for i in range(1,k) if st[i,4]>60000],key=lambda i:ce[i][0]); print(f,W,H,[tuple(st[i]) for i in big])
    assert len(big)==len(n)
    # despill: pull magenta out of edge pixels
    s=np.clip(mg,0,None)*((cv2.erode(m,e(6))==0)|((cv2.erode(m,e(24))==0)&(b.max(2)<120)&(mg>14))); c=b.copy(); c[...,0]-=s; c[...,2]-=s
    for j,i in enumerate(big):
        if not n[j]: continue
        o=(l==i).astype(np.uint8); x,y,w,h=st[i][:4]; p=30
        q=cv2.copyMakeBorder((a*cv2.dilate(o,e(3))).astype(np.float32),p,p,p,p,cv2.BORDER_CONSTANT)
        cc=cv2.copyMakeBorder(c,p,p,p,p,cv2.BORDER_REPLICATE)
        o2=cv2.copyMakeBorder(o,p,p,p,p,cv2.BORDER_CONSTANT); yb=H+p; o2[yb:]=o2[yb-1]; q[yb:]=q[yb-1]
        # no outline: soft alpha pulled 1 px inside the ink, edge pixels take the colour of the ink just inside
        q=np.clip((cv2.GaussianBlur(q,(0,0),1.1)-.55)/.4,0,1)
        core=(cv2.erode((q>.98).astype(np.uint8),e(1))).astype(np.float32); w0=cv2.GaussianBlur(core,(0,0),1.5)
        ink=cv2.GaussianBlur(cc*core[...,None],(0,0),1.5)/np.maximum(w0,1e-4)[...,None]
        t=np.where(w0>.004,1-core,0)[...,None]; out=cc*(1-t)+ink*t
        X0,X1=x,x+w+2*p; r=np.dstack([out,q*255])[y:H+p,X0:X1]
        # raised fists that would peep out behind the next man: (width, from, to) as fractions of the file
        for k_,(fx,y0,y1) in {'M5':(.23,.40,.68),'M3':(.26,.43,.62)}.items():
            if n[j]==k_: r[int(y0*len(r)):int(y1*len(r)),:int(fx*r.shape[1]),3]=0
        if n[j]=='R7':                                                          # longer shorts, so they reach the board while the hands stay in the phone strip
            y0,y1,x0,x1=1225,len(r),340,900; pad=np.zeros((240,r.shape[1],4),r.dtype); r=np.vstack([r,pad])
            r[y0:,x0:x1]=cv2.resize(r[y0:y1-2,x0:x1],(x1-x0,len(r)-y0),interpolation=cv2.INTER_CUBIC)
            # shorter body under the chin: leaves room for the three shouts over his head
            r=np.vstack([r[:625],cv2.resize(r[625:],(r.shape[1],int(.8*(len(r)-625))),interpolation=cv2.INTER_AREA)])
        cv2.imwrite(f'{n[j]}.png',np.clip(r,0,255).astype(np.uint8))
bg=cv2.resize(cv2.imread(f'{K}/san/berlin-2006.jpg'),(2880,1440),interpolation=cv2.INTER_AREA)[:,160:2720]; cv2.imwrite('san.jpg',bg,[1,92])
