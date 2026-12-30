"""tách Ronaldo khỏi nền cảnh B bằng isnet-anime (rembg, chạy trên máy mây, miễn phí) để nhấc người lên khỏi cỏ"""
import numpy as np,cv2,os
S=np.load('/tmp/v8/clip/S.npy',mmap_mode='r'); _s=None
def mot(k):
    global _s
    f='/tmp/v8/tach/%d.npz'%k
    if os.path.exists(f): z=np.load(f); return z['m'],z['b']
    import onnxruntime as rt
    os.makedirs('/tmp/v8/tach',exist_ok=True); _s=_s or rt.InferenceSession('/tmp/v8/isnet-anime.onnx'); I=S[k].copy(); x=cv2.resize(I[300:1900],(1024,1024)).astype(np.float32)/255-np.array([.485,.456,.406],np.float32)
    p=_s.run(None,{_s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]; p=(p-p.min())/(p.max()-p.min()); m=np.zeros((1920,1080),np.float32); m[300:1900]=cv2.resize(p,(1080,1600)); m=np.clip((m-.12)/.7,0,1)
    n,l,st,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); j=1+st[1:,4].argmax(); m*=cv2.dilate((l==j).astype(np.uint8),np.ones((7,7)))
    lo=cv2.dilate((m>.05).astype(np.uint8),np.ones((17,17))); q=cv2.resize(I,(270,480),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.inpaint(q,(cv2.resize(lo,(270,480),interpolation=cv2.INTER_AREA)>0).astype(np.uint8),3,cv2.INPAINT_TELEA),(1080,1920),interpolation=cv2.INTER_CUBIC)
    lo=cv2.GaussianBlur(lo.astype(np.float32),(0,0),3)[...,None]; B=(I*(1-lo)+b*lo).astype(np.uint8); m=(m*255).astype(np.uint8); np.savez_compressed(f,m=m,b=B); return m,B
