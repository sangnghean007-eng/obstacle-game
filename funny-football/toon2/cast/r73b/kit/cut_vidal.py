import cv2,numpy as np
D='/home/user/obstacle-game/funny-football/toon2/cast/r73b/'
g=cv2.imread(D+'vidal.png',-1);al=g[...,3];m=(al>150).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(m);ids=[i for i in range(1,n) if st[i,4]>40000];ids.sort(key=lambda i:(st[i,1]>1800,st[i,0]))
print([tuple(st[i]) for i in ids],np.percentile(al[m>0],[1,5,50]))
for k,i in enumerate(ids,1):
    x,y,w,h,_=st[i];q=(lab==i).astype(np.uint8);c=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0];q[:]=0;cv2.drawContours(q,c,-1,1,-1)
    a=cv2.GaussianBlur(q.astype(np.float32),(0,0),1.1)*255;o=np.dstack([g[...,:3],np.clip((a-60)*1.6,0,255).astype(np.uint8)]);P=60;o=cv2.copyMakeBorder(o,P,P,P,P,cv2.BORDER_CONSTANT)[y:y+h+2*P,x:x+w+2*P];cv2.imwrite(D+f'fig/V{k}.png',o);print(k,o.shape)
