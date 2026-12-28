"""Lays the found joints over the real picture.   python3 xem.py do.npz out.jpg frame frame ... [zoom=2.5] [man=3]"""
import sys,numpy as np,cv2
BO=[(5,7),(7,9),(6,8),(8,10),(11,13),(13,15),(12,14),(14,16),(18,5),(18,6),(18,19),(19,11),(19,12),(17,18),(15,20),(16,21),(15,24),(16,25)]
def ve(F,J,z=1.,o=(0,0),ten=None):
    for a,b in BO:
        if min(J[a,2],J[b,2])>.25: cv2.line(F,tuple(int((J[a,i]-o[i])*z) for i in(0,1)),tuple(int((J[b,i]-o[i])*z) for i in(0,1)),(255,80,40) if a%2 and a<17 else (40,220,255) if a<17 else (255,255,0),max(1,int(z)),cv2.LINE_AA)
    if ten is not None: cv2.putText(F,str(ten),(int((J[17,0]-o[0])*z),int((J[17,1]-o[1])*z)-6),0,.5,(255,255,255),1,cv2.LINE_AA)
if __name__=='__main__':
    D=np.load(sys.argv[1]); tr=D['tr']; op=dict(a.split('=') for a in sys.argv[3:] if '=' in a); fr=[int(a) for a in sys.argv[3:] if '=' not in a]; z=float(op.get('zoom',1)); c=cv2.VideoCapture(str(D['clip'])); fps=float(D['fps']); R=[]
    c.set(0,float(D['t0'])*1000); G={}
    for k in range(max(fr)+1):
        ok,F=c.read()
        if k in fr: G[k]=F[...,::-1].copy()
    for k in fr:
        F=G[k]; T=tr[tr[:,0]==k]; x=(0,0)
        if 'man' in op:
            q=T[T[:,1]==int(op['man'])]
            if not len(q): continue
            J=q[0,2:].reshape(-1,3); s=max(np.ptp(J[:,1]),20)*.8; x=(int(J[19,0]-s),int(J[19,1]-s)); F=cv2.copyMakeBorder(F,300,300,300,300,cv2.BORDER_REPLICATE)[x[1]+300:x[1]+300+int(2*s),x[0]+300:x[0]+300+int(2*s)]; z=300/F.shape[0]; F=cv2.resize(F,(300,300),interpolation=cv2.INTER_CUBIC); T=q; R.append(F.copy())
        else: F=cv2.resize(F,None,fx=z,fy=z)
        for t in T: ve(F,t[2:].reshape(-1,3),z,x,None if 'man' in op else int(t[1]))
        R.append(F)
    if 'man' in op: R=[np.vstack(R[i:i+2]) for i in range(0,len(R),2)]
    cv2.imwrite(sys.argv[2],np.hstack(R)[...,::-1])
