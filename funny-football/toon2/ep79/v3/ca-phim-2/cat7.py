# cat Ronaldo (canh 1, khung 64-84), 96 va Mane (canh 2) lam lop cho goc sau khung thanh
import sys; sys.path.insert(0,'/tmp/v4')
import cv2,numpy as np,onnxruntime as rt
from sam import Sam
from inclip import dan
S=rt.InferenceSession('/tmp/v8/isnet-anime.onnx')
rd=lambda k:cv2.imread(f'/tmp/v8/k6f/{k+1:03d}.png')
def nguoi(I):
    x=cv2.resize(I,(1024,1024)).astype(np.float32)/255-np.array([.485,.456,.406],np.float32); p=S.run(None,{S.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]; p=(p-p.min())/(p.max()-p.min()); m=np.clip((cv2.resize(p,(1080,1920))-.12)/.7,0,1)
    n,l,st,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); j=1+st[1:,4].argmax(); return m*cv2.dilate((l==j).astype(np.uint8),np.ones((7,7)))
if __name__=='__main__':
    ks=list(range(62,86)); F=[];M=[]
    for k in ks:
        I=rd(k); m=nguoi(I); F.append(dan(I.copy(),k)); M.append((m*255).astype(np.uint8))
    np.savez_compressed('/tmp/v8/ron7.npz',f=np.array(F),m=np.array(M))
    I=rd(175); a,_=Sam(I,(0,380,420,1240)).cat([(230,680),(250,520),(200,1000),(230,1150)],[(380,430),(380,1130),(60,1180),(330,900)])
    J=rd(143); b,_=Sam(J,(640,0,1080,900)).cat([(930,260),(940,90),(980,500),(985,700)],[(840,450),(720,300),(870,620)])
    np.savez_compressed('/tmp/v8/phu7.npz',a=I,am=a,b=J,bm=b)
    v=lambda I,m:(I*(m[...,None]/255.)+np.array([200,60,200])*(1-m[...,None]/255.)).astype(np.uint8)
    cv2.imwrite('/tmp/v8/z.jpg',np.hstack([cv2.resize(x,(480,853),interpolation=3) for x in (v(F[2],M[2]),v(F[18],M[18]),v(I,a),v(J,b))]))
