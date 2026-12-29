"""khung xương người thật (trái) cạnh hình vẽ (phải), cùng nhịp"""
from mk3 import *
B=[('Hips','Spine1'),('Spine1','Neck'),('Neck','HeadTop_End')]+[(s+a,s+b) for s in('Left','Right') for a,b in(('Arm','ForeArm'),('ForeArm','Hand'),('UpLeg','Leg'),('Leg','Foot'),('Foot','ToeBase'))]+[('LeftArm','RightArm'),('LeftUpLeg','RightUpLeg')]
def kx(c,ten,f,lap,cx,gy,s):
    X,Z,I=D[ten].J; n=D[ten].n; f=int(f%(n-1) if lap else min(max(f,0),n-1)); x0=X[f,0]
    for a,b in B: cv2.line(c,(int(cx+(X[f,I[a]]-x0)*s),int(gy-Z[f,I[a]]*s)),(int(cx+(X[f,I[b]]-x0)*s),int(gy-Z[f,I[b]]*s)),(230,120,40) if 'Left' in a else ((60,60,230) if 'Right' in a else (30,30,30)),6,cv2.LINE_AA)
def k(i):
    t=i/30; c=np.full((960,540,3),245,'u1'); s=235
    if t<T_C-.1: kx(c,'chay',3+t*30,True,270,760,s)
    else: kx(c,'moc',fm(t),False,270,760,s)
    cv2.putText(c,'REAL PERSON (measured joints)',(20,60),0,.8,(20,20,20),2); cv2.putText(c,f'{t:.2f}s',(20,95),0,.8,(20,20,20),2); return np.hstack([c,cv2.resize(anh(i),(540,960),interpolation=cv2.INTER_AREA)])
if __name__=='__main__':
    with Pool(4) as p:
        P=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x960 -r 30 -i - -c:v libx264 -crf 18 -pix_fmt yuv420p sosanh.mp4'.split(),stdin=-1)
        for r in p.imap(k,range(0,81),chunksize=2): P.stdin.write(r.tobytes())
        P.stdin.close(); P.wait()
