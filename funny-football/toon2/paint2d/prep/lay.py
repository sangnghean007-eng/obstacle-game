import cv2,numpy as np,onnxruntime as o,sys,os
K='/home/user/obstacle-game/funny-football/toon2/cast/r72/k/';L=None
def lama(im,m,pad=1.35):
    global L
    if L is None:L=o.InferenceSession('/tmp/w2/m/lama.onnx')
    H,W=im.shape[:2];ys,xs=np.where(m>0);cy,cx=(ys.min()+ys.max())/2,(xs.min()+xs.max())/2
    s=int(min(max(np.ptp(ys),np.ptp(xs))*pad+40,H));s=max(s,512)
    y0=int(np.clip(cy-s/2,0,max(0,H-s)));x0=int(cx-s/2) if s<=W else int(W/2-s/2);x0=int(np.clip(x0,0,W-s)) if s<=W else x0
    pl,pr=max(0,-x0),max(0,x0+s-W);I=cv2.copyMakeBorder(im,0,0,pl,pr,cv2.BORDER_REFLECT_101);M=cv2.copyMakeBorder(m,0,0,pl,pr,cv2.BORDER_REFLECT_101);x0+=pl
    c=cv2.resize(I[y0:y0+s,x0:x0+s],(512,512),interpolation=cv2.INTER_AREA);k=(cv2.resize(M[y0:y0+s,x0:x0+s],(512,512),interpolation=cv2.INTER_AREA)>0).astype(np.float32)
    n=[i.name for i in L.get_inputs()];r=L.run(None,{n[0]:(c[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None],n[1]:k[None,None]})[0][0].transpose(1,2,0)[...,::-1]
    if r.max()<2:r=r*255
    r=cv2.resize(np.clip(r,0,255).astype(np.uint8),(s,s),interpolation=cv2.INTER_CUBIC);f=cv2.GaussianBlur((M[y0:y0+s,x0:x0+s]>0).astype(np.float32),(0,0),2)[...,None]
    f=np.maximum(f,(M[y0:y0+s,x0:x0+s]>0)[...,None]);J=I.copy();J[y0:y0+s,x0:x0+s]=r*f+J[y0:y0+s,x0:x0+s]*(1-f);return J[:,pl:pl+W]
dil=lambda b,r:cv2.dilate(b.astype(np.uint8),cv2.getStructuringElement(2,(2*r+1,)*2))
def solid(m):
    b=(m>0).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(b);b=np.isin(l,[i for i in range(1,n) if s[i,4]>600]).astype(np.uint8)
    inv,l,s,_=cv2.connectedComponentsWithStats(1-b);return 1-np.isin(l,[i for i in range(1,inv) if s[i,4]>900]).astype(np.uint8)
if __name__=='__main__':
    for n in sys.argv[1:]:
        im=cv2.imread(K+n+'.jpg')
        ks=[f[len(n)+1:-4] for f in os.listdir('.') if f.startswith(n+'_') and f.endswith('.npy')];bg=im.copy()
        M={k:solid(np.load(f'{n}_{k}.npy').astype(np.float32)) for k in ks}
        ex=np.zeros(im.shape[:2],np.uint8)
        if n=='v2': cv2.ellipse(ex,(930,780),(210,190),0,0,360,1,-1); cv2.rectangle(ex,(0,1330),(400,1510),1,-1)
        if n=='v3': cv2.fillPoly(ex,[np.array([[720,950],[760,940],[1060,1000],[1060,1100],[980,1095],[740,975]])],1)
        if n=='v4': cv2.circle(ex,(975,1060),50,1,-1)
        # small ones first so the big hole does not borrow their colours
        for k in sorted(ks,key=lambda k:M[k].sum()): bg=lama(bg,dil(M[k],11))
        if ex.any(): bg=lama(bg,ex)
        # white paper line at the right edge of the paintings
        bg[:,1072:]=bg[:,1071:1072];cv2.imwrite(f'bg_{n}.png',bg);print(n,ks)
