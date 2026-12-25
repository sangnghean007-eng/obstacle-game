import cv2,numpy as np,json,sys,onnxruntime as o
from lay import lama,dil,solid,K
HP={'v1':[(380,380),(600,380),(600,640),(545,614),(520,604),(470,577),(430,557),(392,546)],'v2':[(270,440),(470,440),(470,655),(412,670),(385,648),(340,614),(286,600)],'v3':[(130,780),(330,780),(330,938),(250,946),(178,955),(130,930)],'v4':[(300,440),(580,440),(580,722),(492,742),(470,752),(400,715),(348,690),(300,650)]}
HULL={'v3':[[(380,1040),(470,1135),(600,1150),(690,1165),(700,1230),(560,1240),(430,1200)]],'v4':[[(300,830),(470,830),(470,1070),(320,1060),(318,1030),(330,960)]]}
ARM={'v1':['arm'],'v2':['arm','foot'],'v3':['arm'],'v4':['armL','armR']}
lg=lambda f:np.load(f).astype(np.float32); sg=lambda m:1/(1+np.exp(-(m*1.6+.9)))
D=o.InferenceSession('/tmp/w2/m/depth.onnx')
def normals(im):
    r=cv2.resize(im,(518,924),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255;r=(r-[.485,.456,.406])/[.229,.224,.225]
    d=D.run(None,{D.get_inputs()[0].name:r.astype(np.float32).transpose(2,0,1)[None]})[0][0];d=(d-d.min())/np.ptp(d)
    d=cv2.resize(d,(1080,1920),interpolation=cv2.INTER_CUBIC);d=cv2.GaussianBlur(d,(0,0),3);g=cv2.GaussianBlur(cv2.cvtColor(im,6).astype(np.float32)/255,(0,0),1.6)
    h=d*430+g*5;gx=cv2.Sobel(h,5,1,0,ksize=3)/8;gy=cv2.Sobel(h,5,0,1,ksize=3)/8;n=np.dstack([-gx,-gy,np.ones_like(gx)*.8]);n/=np.linalg.norm(n,axis=2,keepdims=True);return ((n*.5+.5)*255).astype(np.uint8)
J={}
def save(n,k,im,a,N):
    c,l,t,_=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8));big=t[1:,4].max();a=a*cv2.GaussianBlur(dil(np.isin(l,[i for i in range(1,c) if t[i,4]>big*(.04 if k!='df' else .02)]),3).astype(np.float32),(0,0),.7)
    ys,xs=np.where(a>.02);p=6;x0,x1,y0,y1=max(0,xs.min()-p),min(1080,xs.max()+p),max(0,ys.min()-p),min(1920,ys.max()+p)
    cv2.imwrite(f'L/{n}_{k}.png',np.dstack([im,(a*255).astype(np.uint8)])[y0:y1,x0:x1]);cv2.imwrite(f'L/{n}_{k}_n.jpg',N[y0:y1,x0:x1,::-1],[1,92]);J[f'{n}_{k}']=[int(x0),int(y0),int(x1-x0),int(y1-y0)]
for n in (sys.argv[1:] if __name__=="__main__" else []):
    im=cv2.imread(K+n+'.jpg');N=normals(im)
    for k in ['df','ball','gk']:
        try:m=lg(f'{n}_{k}.npy')
        except FileNotFoundError:continue
        save(n,k,im,sg(m)*solid(m) if k!='gk' else sg(m),N)
    mm=lg(f'{n}_mb.npy');A=sg(mm)*cv2.GaussianBlur(dil(solid(mm),2).astype(np.float32),(0,0),1);h=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(h,[np.array(HP[n])],1);head=np.minimum(A,cv2.GaussianBlur(h.astype(np.float32),(0,0),.8))
    arms={k:np.minimum(np.maximum(A,sg(lg(f'{n}_p_{k}.npy'))),sg(lg(f'{n}_p_{k}.npy')+1.2)*dil(solid(lg(f'{n}_p_{k}.npy')),4)) for k in ARM[n]}
    if n=='v1': arms['arm'][:,:480]=0;arms['arm'][:632]=0
    if n=='v3':
        g=sg(lg('v3_gk.npy'));A=np.minimum(A,1-g*(np.arange(1920)[:,None]<1030))
    f=im.copy();rest=A.copy()
    for k,a in arms.items(): rest=np.minimum(rest,1-(a>.5))
    rest=np.minimum(rest,1-(head>.5));core=(rest>.5)
    core=cv2.morphologyEx(core.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    hid=np.zeros_like(core)
    for a in list(arms.values())+[head]: hid|=(a>.4).astype(np.uint8)
    ext=(dil(core,26)&hid)
    if n in HULL:
        hl=np.zeros_like(core);cv2.fillPoly(hl,[np.array(HULL[n][0])],1);ext|=hl&hid
    if n=='v2': ext[:905,425:]=0
    if n=='v3': ext[:1132,452:596]=0
    # hidden cloth is painted in from the body only: everything that is not body is masked, so no crowd leaks in
    for a in arms.values(): f=lama(f,dil((a>.3),18 if n=='v4' else 7))
    f=np.where(dil(core,1)[...,None]>0,f,cv2.inpaint(f,(hid|0)&(1-core),5,cv2.INPAINT_TELEA) if n in('v1','v2') else f)
    if n=='v3':
        kn=np.zeros_like(core);cv2.fillPoly(kn,[np.array([(598,1122),(650,1112),(700,1138),(706,1215),(650,1218),(600,1226)])],1);kn&=(1-(rest>.5)).astype(np.uint8);ext|=kn&hid;sk=np.median(im[1050:1100,470:560].reshape(-1,3),0)*(1-.35*np.linspace(0,1,1920*1)[:,None,None]*0);w=cv2.GaussianBlur(kn.astype(np.float32),(0,0),2)[...,None];f=(f*(1-w)+sk*.86*w).astype(np.uint8)
    body=np.maximum(rest*(core>0),cv2.GaussianBlur(ext.astype(np.float32),(0,0),1)*(1 if n in HULL else 1));body=np.maximum(body,np.minimum(rest,dil(core,3)))
    save(n,'body',f,body,N);save(n,'head',im,head,N)
    for k,a in arms.items(): save(n,k,im,a,N)
    print(n)
if __name__=="__main__":
  try:o_=json.load(open('L/l.json'))
  except Exception:o_={}
  o_.update(J);json.dump(o_,open('L/l.json','w'))
