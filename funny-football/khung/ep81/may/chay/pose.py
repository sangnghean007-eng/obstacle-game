import onnxruntime as ort,cv2,numpy as np,json,sys
from keys import *
s=ort.InferenceSession('pose.onnx',providers=['CPUExecutionProvider']); print([(i.name,i.shape) for i in s.get_inputs()])
def pose(img):                                             # img: whole man filling the picture
    H,W=384,288; h,w=img.shape[:2]; k=min(W/w,H/h)*.92; M=np.float32([[k,0,(W-w*k)/2],[0,k,(H-h*k)/2]]); q=cv2.warpAffine(img,M,(W,H),borderValue=(139,146,2))[...,::-1].astype('f4'); q=(q-[123.675,116.28,103.53])/[58.395,57.12,57.375]
    X,Y=s.run(None,{s.get_inputs()[0].name:q.transpose(2,0,1)[None].astype('f4')}); x=X[0].argmax(1)/2; y=Y[0].argmax(1)/2; c=np.minimum(X[0].max(1),Y[0].max(1)); return np.c_[(x-M[0,2])/k,(y-M[1,2])/k,c]
NM=['nose','leye','reye','lear','rear','lsh','rsh','lel','rel','lwr','rwr','lhip','rhip','lkn','rkn','lan','ran','ltoe','lsmall','lheel','rtoe','rsmall','rheel']
if __name__=='__main__':
    D={}
    for t in ('VB','VI'):
        R=[]
        for i in range(1,9):
            a=key(t,i)[:,200:1336]; p=pose(a[60:])[:23]; p[:,1]+=60; D[f'{t}{i}']=(p+[200,0,0]).tolist(); b=a.copy()
            for u,v,c in [(5,7,(255,255,0)),(7,9,(255,255,0)),(6,8,(0,255,255)),(8,10,(0,255,255)),(11,13,(255,255,0)),(13,15,(255,255,0)),(15,17,(255,255,0)),(12,14,(0,255,255)),(14,16,(0,255,255)),(16,20,(0,255,255)),(5,6,(255,255,255)),(11,12,(255,255,255))]:
                cv2.line(b,tuple(int(z) for z in p[u,:2]),tuple(int(z) for z in p[v,:2]),(0,0,0),12); cv2.line(b,tuple(int(z) for z in p[u,:2]),tuple(int(z) for z in p[v,:2]),c,6)
            cv2.putText(b,f'{t}{i}',(20,60),0,2,(255,255,255),4); R.append(b)
        cv2.imwrite(f'p_{t}.jpg',cv2.resize(np.vstack([np.hstack(R[:4]),np.hstack(R[4:])]),None,fx=.42,fy=.42,interpolation=3))
    json.dump(D,open('pose.json','w'))
