"""Real man above, our puppet with his movement below.   python3 so.py do.npz out.mp4|out.jpg man=puppet [man=puppet]"""
import sys,os,subprocess,numpy as np,cv2; K=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[K,K+'/../ma']
from lai import so,bang; from xem import ve; from nguoi import Nguoi
D=np.load(sys.argv[1]); O=sys.argv[2]; fps=float(D['fps']); c=cv2.VideoCapture(str(D['clip'])); c.set(0,float(D['t0'])*1000); FR=[c.read()[1][...,::-1].copy() for _ in range(len(D['H']))]; C=[]
for a in sys.argv[3:]:
    i,w=a.split('='); i=int(i); M,q=bang(D,i); np.savez(f'/tmp/_{i}.npz',M=M); print(w,q); m=Nguoi(w,[('phim',f'/tmp/_{i}.npz')]); k,Z,px,W,V=so(D,i); print('ban chan truot mm/khung: %.0f'%(m.slip*m.S/1904.4/1.8*1000)); C.append((m,k,Z,q))
def khung(n):
    R=[]
    for m,k,Z,q in C:
        j=int(np.clip(n-k[0],0,len(k)-1)); F=FR[k[0]+j]; s=q['px']*.75; x,y=Z[j,19,:2]; P=300; G=cv2.copyMakeBorder(F,P,P,P,P,cv2.BORDER_REPLICATE)[int(y-s)+P:int(y+s)+P,int(x-s)+P:int(x+s)+P]; G=cv2.resize(G,(540,540),interpolation=cv2.INTER_CUBIC); z=270/s
        if q['huong']=='trai': G=G[:,::-1].copy()
        E=G.copy(); J=Z[j].copy(); J[:,:2]=(J[:,:2]-[x-s,y-s])*z
        if q['huong']=='trai': J[:,0]=540-J[:,0]
        ve(E,J,1.); B=np.full((540,540,3),(108,160,46),'u1'); t=j/fps-0; X=float(m._i(m.x,t)); p=235
        for g in range(int(X)-3,int(X)+4): cv2.line(B,(int(270+(g-X)*p),470),(int(270+(g-X)*p)-30,540),(230,240,220),3,cv2.LINE_AA)
        m.draw(B,lambda a,h:(270+(a-X)*p,478-h*p),t,p); R.append(np.vstack([G,E,B]))
    return np.hstack(R)
n0=max(k[0] for _,k,_,_ in C); n1=min(k[-1] for _,k,_,_ in C)
if O.endswith('.jpg'): cv2.imwrite(O,np.hstack([cv2.resize(khung(int(n)),None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA) for n in np.linspace(n0+4,n1-4,8)])[...,::-1])
else:
    F=khung(n0); h,w=F.shape[:2]; q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps/2),'-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p',O],stdin=-1)
    for n in range(n0,n1+1): q.stdin.write(np.ascontiguousarray(khung(n)).tobytes())
    q.stdin.close(); q.wait()
