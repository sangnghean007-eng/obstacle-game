import cv2,numpy as np,onnxruntime as o,sys
s=o.InferenceSession('/tmp/w2/m/sam_enc.onnx');print([ (i.name,i.shape) for i in s.get_inputs()],[i.name for i in s.get_outputs()])
d=o.InferenceSession('/tmp/w2/m/sam_dec.onnx');print([ (i.name,i.shape,i.type) for i in d.get_inputs()],[i.name for i in d.get_outputs()])
for n in sys.argv[1:]:
    i=cv2.imread(f'/home/user/obstacle-game/funny-football/toon2/cast/r72/k/{n}.jpg')[...,::-1];h,w=i.shape[:2];k=1024/max(h,w)
    r=cv2.resize(i,(round(w*k),round(h*k)),interpolation=cv2.INTER_AREA).astype(np.float32);r=(r-[123.675,116.28,103.53])/[58.395,57.12,57.375]
    p=np.zeros((1024,1024,3),np.float32);p[:r.shape[0],:r.shape[1]]=r
    e=s.run(None,{'pixel_values':p.transpose(2,0,1)[None]});np.savez(f'/tmp/w2/{n}_e.npz',e=e[0],p=e[1]);print(n)
