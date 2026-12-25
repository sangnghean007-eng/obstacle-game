import cv2,numpy as np,onnxruntime as o,sys
D=o.InferenceSession('/tmp/w2/m/sam_dec.onnx');K='/home/user/obstacle-game/funny-football/toon2/cast/r72/k/'
def sam(n,pos,neg=[],pick=None):
    z=np.load(f'/tmp/w2/{n}_e.npz');k=1024/1920;P=np.array(list(pos)+list(neg),np.float32)*k;L=np.array([1]*len(pos)+[0]*len(neg),np.int64)
    iou,m=D.run(None,{'input_points':P[None,None],'input_labels':L[None,None],'image_embeddings':z['e'],'image_positional_embeddings':z['p']});iou=iou[0,0];m=m[0,0]
    j=int(np.argmax(iou)) if pick is None else pick
    b=cv2.resize(m[j],(1024,1024),interpolation=cv2.INTER_LINEAR)[:1024,:576];return cv2.resize(b,(1080,1920),interpolation=cv2.INTER_CUBIC),iou
if __name__=='__main__':
    J={'v1':{'mb':[(330,760),(480,500),(160,540),(600,700),(450,950),(520,1150),(560,1300),(690,960)],'df':[(150,720),(60,860),(240,1000),(70,1100)],'ball':[(940,770)],'gk':[(910,1190),(900,1100),(800,1330),(1000,1330),(1030,1240),(785,1240)]},
       'v2':{'mb':[(250,760),(370,520),(100,600),(440,730),(350,950),(700,840),(570,1000),(890,850)],'df':[(120,800),(60,940),(230,1070),(100,1170)],'ball':[(1000,780)],'gk':[(890,1250),(885,1170),(770,1380),(980,1390)]},
       'v3':{'mb':[(230,850),(240,1080),(480,1010),(800,1240),(500,1240),(380,1000),(40,1250)],'ball':[(1010,1050)],'gk':[(760,900),(780,830),(560,950),(920,840)],'df':[(120,660),(40,680)]},
       'v4':{'mb':[(430,850),(440,560),(200,900),(700,950),(300,1380),(700,1380),(400,1250),(100,1310)],'df':[(80,700),(60,900),(50,1090)],'gk':[(840,1150),(960,1160)]}}
    for n,q in J.items():
        i=cv2.imread(K+n+'.jpg');v=i.copy()
        for (k,x),c in zip(q.items(),[(0,0,255),(0,255,255),(255,0,255),(255,255,0)]):
            m,iou=sam(n,x);np.save(f'/tmp/w2/{n}_{k}.npy',m.astype(np.float16));b=m>0;v[b]=(v[b]*.6+np.array(c)*.4);print(n,k,iou.round(2),b.sum())
        cv2.imwrite(f'/tmp/w2/seg_{n}.jpg',v)
    cv2.imwrite('/tmp/w2/seg.jpg',np.hstack([cv2.resize(cv2.imread(f'/tmp/w2/seg_{n}.jpg'),(500,889)) for n in J]))
