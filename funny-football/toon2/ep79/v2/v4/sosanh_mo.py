"""khung xương đo (trái) cạnh hình vẽ (phải), cảnh mở đầu 0-4,72"""
from mo3 import *
B=[('Hips','Spine1'),('Spine1','Neck'),('Neck','HeadTop_End')]+[(s+a,s+b) for s in('Left','Right') for a,b in(('Arm','ForeArm'),('ForeArm','Hand'),('UpLeg','Leg'),('Leg','Foot'),('Foot','ToeBase'))]+[('LeftArm','RightArm'),('LeftUpLeg','RightUpLeg')]
def ve(c,P,N,cx,gy,s,sx=1):
    for a,b in B:
        p,q=P[N.index(a)],P[N.index(b)]; cv2.line(c,(int(cx+sx*p[0]*s),int(gy-p[2]*s)),(int(cx+sx*q[0]*s),int(gy-q[2]*s)),(230,120,40) if 'Left' in a else ((60,60,230) if 'Right' in a else (30,30,30)),4,cv2.LINE_AA)
nz_={n:{q:v for q,v in np.load(MX+n+'.npz').items()} for n in('Goalkeeper_Idle_2','Goalkeeper_Sidestep_2','Goalkeeper_Sidestep','Goalkeeper_Idle')}
def k(i):
    t=i/30; c=np.full((960,640,3),245,'u1'); T=lambda x,y,z,q=.5,m=(20,20,20): cv2.putText(c,x,(y,z),0,q,m,1,cv2.LINE_AA); T('MEASURED: Mixamo mocap, motion actors (not the players)',14,30); T(f'{t:.2f}s',560,60,.7)
    if t<C1:
        for C,x,n in((CR,230,'Ronaldo'),(CM,390,'Team-mate 2'),(CP,540,'Team-mate')):
            f=C.f0+t*30*C.nhip; P=OP[int(f)%318]; ve(c,P,ON,x,560,200); T(n,x-40,600)
        T('front three: hips and feet = Offensive_Idle, sideways reduced',14,90,.5,(0,0,170)); Q=buoc(4+t*30).copy(); Q[:,0]-=Q[0,0]; ve(c,Q,SN,90,560,120,-1); T('No.19',60,600); T('No.19: Standard_Walk',14,115,.5,(170,60,0)); T('ESTIMATED: faces, arms, trunk sway, size of weight shift, start position of No.19',14,920,.45)
    else:
        u=t-C1; L_=[('Goalkeeper_Idle_2',6+u*37.5,1),('Goalkeeper_Sidestep_2',(u-TA)*26,0),('Goalkeeper_Idle',20+u*30,1),('Goalkeeper_Sidestep',(u-TB)*26,0),('Goalkeeper_Idle',20+u*30,1)]; j=sum(u>=q for q in(TA,TA+.58,TB,TB+.62)); n,f,lap=L_[j]; D=nz_[n]; N_=[str(x).split(':')[1] for x in D['N']]; P=D['P'][int(f%(len(D['P'])-1)) if lap else int(np.clip(f,0,len(D['P'])-1))].copy(); P[:,0]-=P[0,0]; ve(c,P,N_,320,700,300); T('Bounou: '+n,14,90,.55,(0,0,170)); T('ESTIMATED: eyes, distance of side steps',14,920,.45)
    return np.hstack([c,cv2.resize(anh(i),(540,960),interpolation=cv2.INTER_AREA)])
if __name__=='__main__':
    with Pool(4) as p:
        P=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1180x960 -r 30 -i - -c:v libx264 -crf 18 -pix_fmt yuv420p sosanh_mo.mp4'.split(),stdin=-1)
        for r in p.imap(k,range(0,141),chunksize=2): P.stdin.write(r.tobytes())
        P.stdin.close(); P.wait()
