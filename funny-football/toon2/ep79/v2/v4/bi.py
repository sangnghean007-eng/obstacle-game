import onnxruntime as o,numpy as np,cv2
so=o.SessionOptions(); so.intra_op_num_threads=4; S=o.InferenceSession('/tmp/mod/bi.onnx',so); N=S.get_inputs()[0].name
def tach(img,box=None):
    x0,y0,x1,y1=box or (0,0,img.shape[1],img.shape[0]); c=img[y0:y1,x0:x1]; r=cv2.resize(c,(1024,1024),interpolation=cv2.INTER_AREA)[...,::-1]/255.; r=((r-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f4')
    p=S.run(None,{N:r})[-1][0,0]; p=1/(1+np.exp(-p)) if p.min()<0 or p.max()>1 else p; out=np.zeros(img.shape[:2],'f4'); out[y0:y1,x0:x1]=cv2.resize(p.astype('f4'),(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC); return np.clip(out,0,1)
