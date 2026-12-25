import cv2,numpy as np,onnxruntime as ort
s=ort.InferenceSession('/tmp/w2/up/m.onnx');i=s.get_inputs()[0];print(i.shape,i.type)
def up(x):
    H,W=x.shape[:2];x=np.pad(x,((0,512-H),(0,512-W),(0,0)))
    t=np.float16 if '16' in i.type else np.float32
    y=s.run(None,{i.name:(x[...,::-1].transpose(2,0,1)[None]/255).astype(t)})[0][0]
    return (np.clip(y.transpose(1,2,0)[...,::-1],0,1)*255).astype(np.uint8)[:H*4,:W*4]
C='/home/user/obstacle-game/funny-football/toon2/cast/extra64/el_run/'
for n in range(1,9):
    a=cv2.imread(C+f'g{n}.png',-1);a=cv2.copyMakeBorder(a,8,8,8,8,cv2.BORDER_CONSTANT,value=(0,0,0,0))
    h,w=a.shape[:2]
    al=a[...,3:]/255.;c=(a[...,:3]*al).astype(np.uint8)          # on black: outline stays black
    m=np.repeat(a[...,3:],3,2);C4=up(c);A=up(m)[...,0]
    A=np.clip((A.astype(float)-90)*1.6,0,255).astype(np.uint8)
    # green fringe from the old cut-out
    b,g,r=[C4[...,k].astype(int) for k in range(3)];k=(g>r+12)&(g>b+12);C4[k]=(C4[k].min(1,keepdims=True)*.5).astype(np.uint8)
    cv2.imwrite(f'/tmp/w2/up/u{n}.png',np.dstack([C4,A]));print(C4.shape)
