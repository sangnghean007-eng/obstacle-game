"""khung xương người thật (trái) cạnh hình vẽ (phải), cùng nhịp"""
from mk3 import *
B=[('Hips','Spine1'),('Spine1','Neck'),('Neck','HeadTop_End')]+[(s+a,s+b) for s in('Left','Right') for a,b in(('Arm','ForeArm'),('ForeArm','Hand'),('UpLeg','Leg'),('Leg','Foot'),('Foot','ToeBase'))]+[('LeftArm','RightArm'),('LeftUpLeg','RightUpLeg')]
def kx(c,ten,f,lap,cx,gy,s):
    X,Z,I=D[ten].J; n=D[ten].n; f=int(f%(n-1) if lap else min(max(f,0),n-1)); x0=X[f,0]
    for a,b in B: cv2.line(c,(int(cx+(X[f,I[a]]-x0)*s),int(gy-Z[f,I[a]]*s)),(int(cx+(X[f,I[b]]-x0)*s),int(gy-Z[f,I[b]]*s)),(230,120,40) if 'Left' in a else ((60,60,230) if 'Right' in a else (30,30,30)),6,cv2.LINE_AA)
def k(i):
    t=i/30; c=np.full((960,640,3),245,'u1'); T=lambda x,y,z,q=.52,m=(20,20,20): cv2.putText(c,x,(y,z),0,q,m,1,cv2.LINE_AA)
    T('MEASURED: Mixamo mocap, motion actors (not Ronaldo himself)',14,30); T(f'{t:.2f}s',560,60,.7)
    # trên: Ronaldo
    if t<T_R: kx(c,'chay',3+t*30,True,200,520,200); a='Ronaldo: Running_4'
    elif t<T_C: kx(c,'moc',fm(t),False,200,520,200); a='Ronaldo: ESTIMATED blend run>crouch 1.34-1.56'
    else: kx(c,'moc',fm(t),False,200,520,200); a='Ronaldo: Scissor_Kick'
    T(a,14,70,.55,(0,0,170))
    if t<T_L: kx(c,'lui',fl(t),True,480,900,150); b='Koulibaly: Run_Backward_3'
    elif t<T_X: kx(c,'xo',fk(t),False,480,900,150); b='Koulibaly: ESTIMATED blend 1.32-1.58'
    else: kx(c,'xo',fk(t),False,480,900,150); b='Koulibaly: Reaction (far arm, head = estimate)'
    T(b,250,600,.5,(170,60,0)); T('Team-mate: Walking > Agony',14,860,.45); T('(hand placement = estimate)',14,880,.45)
    T('ESTIMATED: ball path, distances between men,',14,920,.45); T('left-arm offset 1.9-2.3, sitting pose',14,940,.45); return np.hstack([c,cv2.resize(anh(i),(540,960),interpolation=cv2.INTER_AREA)])
if __name__=='__main__':
    with Pool(4) as p:
        P=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1180x960 -r 30 -i - -c:v libx264 -crf 18 -pix_fmt yuv420p sosanh.mp4'.split(),stdin=-1)
        for r in p.imap(k,range(0,120),chunksize=2): P.stdin.write(r.tobytes())
        P.stdin.close(); P.wait()
