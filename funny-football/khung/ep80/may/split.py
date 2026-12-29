import cv2, numpy as np
S=cv2.imread('/tmp/trio.png')[...,:3]; H,W=S.shape[:2]; g=S[5,5].copy(); print(g,H,W)
# separate the touching boots with a thin green cut at the narrowest column
for x0,x1 in ((670,730),(1285,1345)):
    c=[(np.linalg.norm(S[1330:1480,x].astype(int)-g,axis=1)>90).sum() for x in range(x0,x1)]; x=x0+int(np.argmin(c)) if x0<1000 else 1312; print(x,min(c)); S[1300:1500,x-1:x+2]=g
cv2.imwrite('/tmp/trio2.png',S)
