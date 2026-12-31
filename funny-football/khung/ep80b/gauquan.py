"""gấu quần trắng của người nhỏ: vẽ viền mực cho ống nào máy làm mất, để hai ống cùng một kiểu
   python3 gauquan.py clip vết.pickle số,số   -> mau/<clip>-gau.json {khung: [đường]} (suaclip vẽ lên)"""
import sys,json,pickle,cv2,numpy as np; sys.path.insert(0,'/mnt/project-files/bo-khung/kiem'); import manh
def tim(F,V,chon):
    R={}
    for a in chon:
        v=V[a]
        for z,t in zip(v['Z'],v['t']):
            i=round(float(t)*15); k=576/540; S=float(np.median(v['S']))*k
            if i>=len(F): continue
            f=F[i][...,::-1].copy()
            for h,g in((11,13),(12,14)):
                A,B=z[h,:2]*k,z[g,:2]*k; w=.3*S; s=manh.ong(f,A,B,w); L=manh.lab(s); m=manh.da(s); P=L[12:60,20:44].reshape(-1,3); P=P[~m[12:60,20:44].ravel()]
                if len(P)<200: continue
                va=np.median(P,0)
                if va[0]<150: continue
                cl=(np.hypot(L[...,1]-va[1],L[...,2]-va[2])+abs(L[...,0]-va[0])*.35<40)&~m; X=[]
                for x in range(4,60):
                    q=next((j for j in range(20,140) if m[j,x] and m[j:j+10,x].mean()>.75),None)
                    if q is None or cl[max(0,q-34):q,x].mean()<=.45: continue
                    X.append((x,q))
                if len(X)<8: continue
                X=np.array(X,float); med=np.median(X[:,1]); X=X[abs(X[:,1]-med)<16]
                if len(X)<8: continue
                p=np.polyfit(X[:,0],X[:,1],1); x=np.linspace(X[:,0].min()-2,X[:,0].max()+2,6); y=np.polyval(p,x)-3
                d=B-A; l=np.hypot(*d); e=np.array([-d[1],d[0]])/l; u=y/149*1.25; c=(x/63-.5)*w
                R.setdefault(i,[]).append(dict(p=[[round(float(A[0]+d[0]*U+e[0]*C),2),round(float(A[1]+d[1]*U+e[1]*C),2)] for U,C in zip(u,c)],w=round(float(l*.075),2)))
    return R
def ve(F,R):
    for i,L in R.items():
        i=int(i)
        if i>=len(F): continue
        o=F[i]; K=4; m=np.zeros((o.shape[0],o.shape[1]),np.float32)
        # chỉ vẽ ngay mép vải trắng, không tràn ra cỏ; hai nét cắt nhau thì bỏ một
        f=o.astype(np.int16); vai=((f.min(2)>135)&(f.max(2)-f.min(2)<60)).astype(np.uint8); vai=cv2.dilate(cv2.morphologyEx(vai,cv2.MORPH_OPEN,np.ones((3,3))),np.ones((5,5))); G2=[]
        for q in L:
            a,b=np.array(q['p'][0]),np.array(q['p'][-1])
            def cat(z):
                c,d=np.array(z['p'][0]),np.array(z['p'][-1]); x=lambda u,v,w:(v[0]-u[0])*(w[1]-u[1])-(v[1]-u[1])*(w[0]-u[0]); return x(a,b,c)*x(a,b,d)<0 and x(c,d,a)*x(c,d,b)<0
            if not any(cat(z) for z in G2): G2.append(q)
        for q in G2:
            p=np.array(q['p']); x0,y0=np.floor(p.min(0)-8).astype(int); x1,y1=np.ceil(p.max(0)+8).astype(int); G=np.zeros(((y1-y0)*K,(x1-x0)*K),np.uint8); cv2.polylines(G,[((p-[x0,y0])*K).round().astype(np.int32)],False,255,max(1,round(q['w']*K)),cv2.LINE_AA)
            if x0<0 or y0<0 or x1>o.shape[1] or y1>o.shape[0]: continue
            m[y0:y1,x0:x1]=np.maximum(m[y0:y1,x0:x1],cv2.resize(G,None,fx=1/K,fy=1/K,interpolation=cv2.INTER_AREA)/255)
        m=(m*cv2.GaussianBlur(vai.astype(np.float32),(0,0),.7))[...,None]*.92; o[:]=np.clip(o*(1-m)+np.array([26,20,24.])*m,0,255).astype(np.uint8)
if __name__=='__main__':
    c=cv2.VideoCapture(f'/tmp/w/fw/ra/{sys.argv[1]}.mp4'); F=[]
    while 1:
        k,f=c.read()
        if not k: break
        F.append(f)
    R=tim(F,pickle.load(open(sys.argv[2],'rb')),[int(x) for x in sys.argv[3].split(',')]); json.dump(R,open(f'mau/{sys.argv[1]}-gau.json','w')); ve(F,R); S=[int(x) for x in sys.argv[4].split(',')]; T=[]
    for i in range(2,32,3): T.append(cv2.resize(F[i][S[1]:S[3],S[0]:S[2]],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
    cv2.imwrite(f'/tmp/s/m/{sys.argv[1]}-gau.png',np.vstack([np.hstack(T[:5]),np.hstack(T[5:])]))
