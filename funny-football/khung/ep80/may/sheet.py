import cv2,numpy as np,re,json,sys
S={m[1]:json.loads(m[2]) for m in re.finditer(r'(\w+): (\{"N".*?\})(?:,|\s)\n',open('skel.js').read())}
R=[]
for g in sys.argv[2:]:
    W=[]
    for n in g.split():
        q=cv2.imread(f'm/{n}.png',-1).astype(float); a=q[...,3:]/255; o=(q[...,:3]*a+np.array([90,60,90])*(1-a)).astype('uint8').copy()
        for k,v in S.get(n,{}).items():
            if k!='size': cv2.circle(o,tuple(v),9,(0,255,255) if k[-1]=='L' else (255,255,0),-1)
        o=cv2.resize(o,None,fx=.5,fy=.5); p=np.zeros((575,o.shape[1]+6,3),'uint8'); p[:o.shape[0],:o.shape[1]]=o[:575]; W.append(p)
    R.append(np.hstack(W))
w=max(r.shape[1] for r in R); cv2.imwrite(sys.argv[1],np.vstack([cv2.copyMakeBorder(r,0,0,0,w-r.shape[1],0) for r in R]))
