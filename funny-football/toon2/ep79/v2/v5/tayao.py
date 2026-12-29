"""vẽ lại cổ tay áo chỗ xóa băng thừa ở K2, K5, K7: vải vàng liền sắc với áo, một viền xanh ở mép; ghi thẳng vào L_*.npz (giữ bản gốc *_goc)"""
import numpy as np,cv2,os,shutil
P={'K2':[(1262,254),(1343,244),(1340,336),(1286,350)],'K5':[(1406,944),(1481,938),(1477,1044),(1412,1054)]}
for n,q in P.items():
    g=f'L_{n}_goc.npz'
    if not os.path.exists(g): shutil.copy(f'L_{n}.npz',g)
    d=np.load(g); o=d['o']; im=d['im'].astype('f4'); a=d['a']; k=4; q=(np.float32(q)-o).astype('f4'); x0,y0=(q.min(0)-14).astype(int); x1,y1=(q.max(0)+14).astype(int); X,Y=np.meshgrid(np.arange((x1-x0)*k)/k+x0,np.arange((y1-y0)*k)/k+y0)
    M=cv2.getPerspectiveTransform(q,np.float32([(0,0),(1,0),(1,1),(0,1)])); w=M[2,0]*X+M[2,1]*Y+M[2,2]; u=(M[0,0]*X+M[0,1]*Y+M[0,2])/w; v=(M[1,0]*X+M[1,1]*Y+M[1,2])/w; edge=1+.10*np.sin(np.pi*np.clip(v,0,1))-.05
    m=((u>0)&(u<edge)&(v>-.06)&(v<1.06)).astype('f4')*np.clip(u/.16,0,1)
    t=np.clip(v,0,1)[...,None]; ma=np.array([14.,200,250]); toi=np.array([6.,140,190]); sang=np.array([120.,232,255]); c=ma+(toi-ma)*np.clip((t-.45)/.45,0,1)**1.2+(sang-ma)*np.clip((.10-t)/.10,0,1)*.7; nep=np.abs(u-.45-.12*v)<.012; c=np.where(nep[...,None],c*.62,c); vien=(u>edge-.13); c=np.where(vien[...,None],np.array([84.,40,18])*(1.15-.35*t),c)
    r=lambda z:cv2.resize(z.astype('f4'),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA); m=r(m)[...,None]; c=r(c); s=(slice(y0,y1),slice(x0,x1)); im[s]=im[s]*(1-m)+c*m; np.savez_compressed(f'L_{n}.npz',im=np.clip(im,0,255).astype('u1'),a=a,o=o)
# gấu quần sẫm giống nhau ở mọi ống, mọi dáng
GAU={'K2':[[(1466,447),(1492,467),(1506,492),(1508,535),(1499,580),(1489,614)]],'K3':[[(2216,391),(2249,388),(2279,398),(2305,415),(2320,432)]],
'K4':[[(553,568),(589,564),(622,575),(652,595),(678,618),(691,645),(708,673)],[(708,673),(721,718),(721,751),(708,781),(688,804),(666,811)]],'K5':[[(1466,891),(1506,882),(1552,880),(1592,888),(1625,901),(1651,916),(1671,930),(1675,960)]]}
for n,ds in GAU.items():
    g=f'L_{n}_goc.npz'
    if not os.path.exists(g): shutil.copy(f'L_{n}.npz',g)
    d=np.load(f'L_{n}.npz' if n in P else g); im=d['im'].astype('f4'); o=d['o']; m=np.zeros(im.shape[:2],'u1')
    for q in ds:
        q=np.array(q,float)-o; s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; t=np.linspace(0,s[-1],90); c=np.polyfit(s,q[:,0],min(4,len(q)-1)),np.polyfit(s,q[:,1],min(4,len(q)-1)); cv2.polylines(m,[np.int32(np.c_[np.polyval(c[0],t),np.polyval(c[1],t)]*16)],False,255,6,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(m,(0,0),.7)[...,None]/255.; im=im*(1-m)+np.array([12.,28,34])*m; np.savez_compressed(f'L_{n}.npz',im=np.clip(im,0,255).astype('u1'),a=d['a'],o=o)
