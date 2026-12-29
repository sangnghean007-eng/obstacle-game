"""tách hình khỏi nền #FF00FF phẳng của Gemini: độ trong suốt theo lượng hồng, trả màu thật ở mép"""
import cv2,numpy as np
def tach(f):
    I=cv2.imread(f).astype('f4'); b,g,r=I[...,0],I[...,1],I[...,2]; bg=np.median(I[:40].reshape(-1,3),0); h=np.minimum(r,b)-g; H=min(bg[2],bg[0])-bg[1]; a=np.clip(1-h/H,0,1); a=np.clip((a-.10)/.82,0,1); C=np.clip((I-bg*(1-a[...,None]))/np.maximum(a,.15)[...,None],0,255)
    # khử hồng còn sót: R và B không được cùng vượt G
    du=np.clip(np.minimum(C[...,2],C[...,0])-C[...,1]-6,0,None); C[...,2]-=du; C[...,0]-=du
    n,l,s,c=cv2.connectedComponentsWithStats((a>.5).astype('u1')); o=[i for i in range(1,n) if s[i,4]>20000]; L=[]
    for i in o:
        m=cv2.dilate((l==i).astype('u1'),np.ones((7,7),'u1')); x,y,w,hh=cv2.boundingRect(m); q=(slice(y,y+hh),slice(x,x+w)); L.append((y,x,C[q].astype('u1'),(a[q]*m[q]*255).astype('u1')))
    return L
if __name__=='__main__':
    for f,k in(('r1',6),('r2',6),('k',4),('h',6)):
        L=tach(f+'.jpg'); L.sort(key=lambda z:(z[0]+z[2].shape[0]/2>756 if k==6 and f!='h' else 0,z[1])); print(f,[(z[2].shape[1],z[2].shape[0]) for z in L])
        for j,(y,x,C,a) in enumerate(L): np.savez_compressed(f'G_{f}{j+1}.npz',im=C,a=a,o=np.array([0,0]))
        F=[]
        H=900 if f in 'kh' else 760
        for y,x,C,a in L:
            v=C*(a[...,None]/255.)+np.array([95,60,30])*(1-a[...,None]/255.); s=min(H/v.shape[0],660/v.shape[1]); v=cv2.resize(v,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); p=np.full((H,680 if f[0]=='r' else v.shape[1]+10,3),(95,60,30),'f4'); p[H-v.shape[0]:,:v.shape[1]]=v; p=np.clip(p,0,255).astype('u1').copy()
            for g in range(0,int(660/s),100): cv2.putText(p,str(g),(int(g*s),10),0,.35,(255,255,255),1)
            for g in range(0,int(H/s),100): cv2.putText(p,str(g),(0,H-v.shape[0]+int(g*s)+10),0,.35,(255,255,255),1)
            F.append(p)
        cv2.imwrite(f'to_{f}.jpg',np.vstack([np.hstack(F[:3]),np.hstack(F[3:])]) if f[0]=='r' else np.hstack(F))
