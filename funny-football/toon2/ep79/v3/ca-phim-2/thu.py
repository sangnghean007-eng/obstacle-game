import numpy as np,cv2,onnxruntime as rt
S=np.load('clip/S.npy',mmap_mode='r'); R=[]
for mo in('isnet-general-use','isnet-anime'):
    s=rt.InferenceSession(mo+'.onnx'); n=s.get_inputs()[0].name; L=[]
    for k in (100,112,122,130,137,142):
        I=S[k][300:1900]; x=cv2.resize(I,(1024,1024)).astype(np.float32)/255
        x=(x-(.5 if 'gen' in mo else np.array([.485,.456,.406],np.float32))); p=s.run(None,{n:x.astype(np.float32).transpose(2,0,1)[None]})[0][0,0]; p=(p-p.min())/(p.max()-p.min()); p=cv2.resize(p,(1080,1600))[...,None]
        L.append(cv2.resize((I*p+np.array([255,0,255])*(1-p)).astype(np.uint8),(310,459)))
    R.append(np.hstack(L))
cv2.imwrite('z.jpg',cv2.cvtColor(np.vstack(R),4))
