import numpy as np,re,glob,sys
from scipy.spatial.transform import Rotation as Ro
class B:
    def __init__(s,p):
        L=open(p).read().split(); s.n=[];s.off={};s.par={};s.ch={};st=[];i=0;c=0
        while L[i]!='MOTION':
            w=L[i]
            if w in('ROOT','JOINT'): nm=L[i+1]; s.n.append(nm); s.par[nm]=st[-1] if st else None; cur=nm; i+=2; continue
            if w=='End': cur='End_'+st[-1]; s.par[cur]=st[-1]; i+=2; continue
            if w=='{': st.append(cur)
            elif w=='}': st.pop()
            elif w=='OFFSET': s.off[cur]=np.array(L[i+1:i+4],float); i+=3
            elif w=='CHANNELS': k=int(L[i+1]); s.ch[cur]=(c,[x[0].upper() for x in L[i+2:i+2+k] if 'rot' in x],k); c+=k; i+=1+k
            i+=1
        N=int(L[i+2]); s.dt=float(L[i+5]); D=np.array(L[i+6:],float).reshape(N,c)[3:]; N-=3; R={};s.P={}
        for j in s.n:
            a,o,k=s.ch[j]; r=Ro.from_euler(''.join(o),D[:,a+k-3:a+k],degrees=True); q=s.par[j]
            if q is None: R[j]=r; s.P[j]=D[:,:3]+0
            else: R[j]=R[q]*r; s.P[j]=s.P[q]+R[q].apply(s.off[j])
        for j in list(s.off):
            if j.startswith('End_'): q=s.par[j]; s.P[j]=s.P[q]+R[q].apply(s.off[j])
        s.R=R; s.N=N; s.P={k:v*.056444 for k,v in s.P.items()}            # metres
if __name__=='__main__':
    for p in sorted(glob.glob('/tmp/d/cmu/data/*/*.bvh')):
        b=B(p); r=b.P['Hips']; k=max(1,int(.1/b.dt)); v=np.hypot(*(r[2*k:]-r[:-2*k])[:,[0,2]].T)/(2*k*b.dt); leg=np.linalg.norm(b.P['LeftLeg']-b.P['LeftUpLeg'],axis=1)[0]+np.linalg.norm(b.P['LeftFoot']-b.P['LeftLeg'],axis=1)[0]
        print(p[-10:-4],round(1/b.dt),b.N,'v max %.1f med %.1f leg %.2f'%(v.max(),np.median(v),leg),' '.join('%.1f'%x for x in v[::max(1,len(v)//12)]))
