# va hai vet cuoi cua K6-5: vien cang tay Koulibaly, luoi canh toc Bounou
import cv2,numpy as np
f=cv2.imread('goc/K6-5e.png'); o=f.copy()
TAI=np.array([[416,532],[424,529],[440,530],[440,557],[428,554],[420,547],[416,540]],np.int32)
# luoi: chep mat luoi cach dung mot chu ky (30 px) sang phan trong
for y in range(495,558):
  for x in range(409 if y<514 else 406,430):
    if cv2.pointPolygonTest(TAI,(float(x),float(y)),False)>=0: continue
    ys=y+(-2 if y>=516 else (-3 if y<507 else 0))
    p=o[y,x].astype(int); q=o[ys,x-30].astype(int)
    nen=lambda c,y:(c.min()>125 if y>=511 else (c[0]-c[2]>25 or c.min()>125))
    if nen(p,y) and nen(q,y): f[y,x]=o[ys,x-30]
# cang tay
S=8; x0,y0=960,755; g=cv2.resize(f[y0:830,x0:1030],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
P=lambda l:np.array([[(a-x0+.5)*S,(b-y0+.5)*S] for a,b in l],np.int32)
co=P([(995,801),(990,806),(984,809),(980,811),(976,818),(1000,822),(1004,800)])
cv2.fillPoly(g,[co],(74,161,136),cv2.LINE_AA)
da=P([(990,798),(991,802),(985,805.5),(979,808),(975,806),(980,800)])
cv2.fillPoly(g,[da],(24,32,54),cv2.LINE_AA)
cv2.polylines(g,[P([(996,795),(993,800),(989,804),(984,806.5),(979,809),(975,813)])],False,(20,14,12),int(2.2*S),cv2.LINE_AA)
h=cv2.resize(g,(70,75),interpolation=cv2.INTER_AREA)
m=np.zeros((75,70),np.float32); cv2.fillPoly(m,[np.array([(a-x0,b-y0) for a,b in [(975,800),(992,794),(1003,793),(1004,822),(975,822)]],np.int32)],1.); m=cv2.GaussianBlur(m,(0,0),1)[...,None]
f[y0:830,x0:1030]=(f[y0:830,x0:1030]*(1-m)+h*m).astype(np.uint8)
cv2.imwrite('goc/K6-5f.png',f)
d=np.argwhere((f!=o).any(2)); print(d.min(0),d.max(0))
r=lambda i:cv2.resize(i,None,fx=800/i.shape[0],fy=800/i.shape[0],interpolation=3)
cv2.imwrite('z.jpg',np.hstack([r(f[750:850,930:1040]),r(f[485:575,360:460])]))
