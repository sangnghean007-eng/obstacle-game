"""python3 rap.py ra.mp4 [tieng.wav] | --to ra.jpg t0 t1 fps cot : ráp phim từ clip máy tự vẽ (CLIP/*.mp4, 24 hình/giây), canh.json"""
import sys,os,json,subprocess,numpy as np,cv2,functools
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; HERE=os.path.dirname(os.path.abspath(__file__)); CLIP=os.environ.get('CLIP','/tmp/w/fw/ra/'); T=json.load(open(HERE+'/story2.json')); SAY=json.load(open(HERE+'/say2.json')); FT='/tmp/bangers.ttf'
clip=lambda x,a=0.,b=1.:max(a,min(b,x)); g=lambda k,i=0:T[k][i]; END=T['end'][0]
import inlai,suaclip; INLAI=json.load(open(HERE+'/inlai.json')); THIEU=set()
BD=dict(np.load(HERE+'/bd.npz')) if 0 else {}
@functools.lru_cache(4)
def tai(n):
    """đọc clip, kéo màu về đúng tranh gốc, giữ khung gốc cỡ nhỏ; trả mảng khung BGR"""
    if not os.path.exists(f'{CLIP}{n}.mp4'): THIEU.add(n); f=cv2.resize(cv2.imread(f"{HERE}/mau/{n.split('_')[0]}-goc.jpg"),(576,1024)); return [f]*49
    c=cv2.VideoCapture(f'{CLIP}{n}.mp4'); F=[]
    while 1:
        ok,f=c.read()
        if not ok: break
        F.append(f)
    inlai.ap(F,INLAI.get(n,[])); suaclip.S.get(n,lambda F:0)(F); n0=n.split('_')[0].replace('d5e','d5d'); o=cv2.imread(f'{HERE}/mau/{n0}-goc.jpg'); h,w=F[0].shape[:2]; o=cv2.cvtColor(cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2LAB).astype(np.float32); q=np.linspace(1,99,33)
    O=[np.percentile(o[...,k],q) for k in range(3)]; out=[]; L=[cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32) for f in F]; P=np.array([[np.percentile(l[::3,::3,k],q) for k in range(3)] for l in L])
    for i,l in enumerate(L):
        a,b=max(0,i-2),i+3; m=P[a:b].mean(0)
        for k in range(3): l[...,k]+=(.75,.3,.3)[k]*(np.interp(l[...,k],np.maximum.accumulate(m[k]+np.arange(33)*1e-3),O[k])-l[...,k])
        out.append(cv2.cvtColor(np.clip(l,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR))
    return out
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
@functools.lru_cache(8)
def dong(n,a,b):
    F=tai(n); s=.5; p,q=[cv2.cvtColor(cv2.resize(F[k],None,fx=s,fy=s),cv2.COLOR_BGR2GRAY) for k in(a,b)]; f=DIS.calc(p,q,None); return cv2.resize(f,(F[0].shape[1],F[0].shape[0]))/s
def lay(n,v):
    """khung thứ v (số lẻ): đẩy khung thật gần nhất theo dòng chảy, không trộn hai khung"""
    F=tai(n); v=clip(v,0,len(F)-1); a=int(v); u=v-a
    if u<.12 or a+1>=len(F): return F[a]
    if u>.88: return F[a+1]
    i,j,k=(a,a+1,u) if u<.5 else (a+1,a,1-u); fl=dong(n,j,i)      # dòng từ khung đích-ish về khung nguồn
    h,w=F[0].shape[:2]; Y,X=np.mgrid[:h,:w].astype(np.float32); return cv2.remap(F[i],X+fl[...,0]*k,Y+fl[...,1]*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def net_(im):
    b=cv2.GaussianBlur(im,(0,0),2.0); return cv2.addWeighted(im,1.5,b,-.5,0)
def lerp(K,t):
    if t<=K[0][0]: return K[0][1:]
    for p,q in zip(K,K[1:]):
        if t<=q[0]: u=(t-p[0])/max(1e-6,q[0]-p[0]); return tuple(a+(b-a)*u for a,b in zip(p[1:],q[1:]))
    return K[-1][1:]
@functools.lru_cache(64)
def chu(t,s,col,vien=.10):
    f=ImageFont.truetype(FT,int(s)); v=int(s*vien); b=f.getbbox(t,stroke_width=v); L=Image.new('RGBA',(b[2]-b[0]+20,b[3]-b[1]+24),(0,0,0,0)); d=ImageDraw.Draw(L); p=(4-b[0],4-b[1])
    d.text((p[0]+5,p[1]+9),t,font=f,fill=(11,10,13,255),stroke_width=v,stroke_fill=(11,10,13,255)); d.text(p,t,font=f,fill=col+(255,),stroke_width=v,stroke_fill=(11,10,13,255)); return np.asarray(L).astype(np.float32)
def dan(o,L,cx,cy,k=1.,goc=0.,al=1.):
    h,w=L.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),goc,k); M[0,2]+=cx-w/2; M[1,2]+=cy-h/2; r=int(max(w,h)*k*.75)+4; x0,x1,y0,y1=max(0,int(cx-r)),min(W,int(cx+r)),max(0,int(cy-r)),min(H,int(cy+r))
    if x1<=x0 or y1<=y0: return
    M[0,2]-=x0; M[1,2]-=y0; P=L.copy(); P[...,:3]*=P[...,3:]/255; P=cv2.warpAffine(P,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); a=P[...,3:]/255*al; R=o[y0:y1,x0:x1]; R*=1-a; R+=P[...,2::-1]*al
VANG,TRANG=(255,210,30),(255,255,255)
def bo(q):
    s=q['size']
    while 1:
        f=ImageFont.truetype(FT,s); L=[[]]
        for w,t in q['words']:
            if '\n' in w: L.append([])
            L[-1].append((w.replace('*','').replace('\n',''),VANG if '*' in w else TRANG,t))
        ws=[sum(f.getlength(w[0]) for w in l)+(len(l)-1)*s*.26 for l in L]
        if max(ws)<=950: break
        s-=4
    out=[]
    for i,(l,w) in enumerate(zip(L,ws)):
        x=540-w/2
        for a,c,t in l: u=f.getlength(a); out.append((a,c,q['at']+t,x+u/2,q['y']+i*s*1.02,s)); x+=u+s*.26
    return out
CAP=sorted(SAY,key=lambda q:q['at']); BO=[bo(q) for q in CAP]; TOI=[min(q['at']+q['b']+q.get('hold',.1),CAP[i+1]['at'] if i+1<len(CAP) else END) for i,q in enumerate(CAP)]
def loi(o,t):
    for q,B,e in zip(CAP,BO,TOI):
        if q['at']-.001<=t<e:
            for a,c,t0,x,y,s in B:
                n=t-t0+.04
                if n>=0: k=1+.35*(1-min(1,n/.14))**3; dan(o,chu(a,s,c),x,y-.35*s+60,k,2.,min(1,n/.05)*min(1,(e-t)/.06))
def bien(o,t,a,b,s1,s2,y=1540):
    """bảng tỉ số nhỏ kiểu truyền hình, đặt thấp vừa, không ở đáy"""
    if not a<=t<b: return
    u=1-(1-clip((t-a)/.22))**3; k=clip((t-a-.25)/.12); x=540; w=int(640*u)
    cv2.rectangle(o,(x-w//2,y),(x+w//2,y+96),(24,18,150),-1); cv2.rectangle(o,(x-w//2,y),(x+w//2,y+96),(255,255,255),4)
    if u>.8: dan(o,chu('MAN UTD',62,TRANG,.06),x-190,y+48); dan(o,chu('SUN',62,TRANG,.06),x+205,y+48); dan(o,chu(s1 if k<.5 else s2,92,VANG,.08),x+40,y+48,1+.5*np.sin(np.pi*k))
C=json.load(open(HERE+'/canh.json'))
def moc(s): 
    if isinstance(s,(int,float)): return s
    k,*d=s.split('+'); k,*i=k.split('.'); return T[k][int(i[0]) if i else 0]+(float(d[0]) if d else 0)
for c in C: c['a']=moc(c['tu'])
BIA=cv2.resize(cv2.imread('/tmp/s/bia.jpg'),(W,H)) if os.path.exists('/tmp/s/bia.jpg') else None
def khung(t):
    if t<.1: return BIA.astype(np.float32)
    i=max(k for k,c in enumerate(C) if c['a']<=t+1e-4); c=C[i]; v=t-c['a']; s,=lerp(c['nhip'],v); im=net_(cv2.resize(lay(c['clip'],s),(W,H),interpolation=cv2.INTER_LANCZOS4))
    z,x,y=lerp(c.get('may',[[0,1.03,540,960],[9,1.10,540,960]]),v); z=max(1.,z)
    for h,k in c.get('rung',[]):
        d=v-h
        if d>=0: x+=k*np.exp(-d*13)*np.sin(d*95); y+=k*np.exp(-d*13)*np.cos(d*80); z=max(z,1.03)
    x=clip(x,W/2/z,W-W/2/z); y=clip(y,H/2/z,H-H/2/z); M=np.float32([[z,0,540-z*x],[0,z,960-z*y]]); o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    import them; them.ve(o,t,c,v,M,s); 
    if c.get('chop') is not None and 0<=v-c['chop']<.1: o+=(255-o)*(.55*(1-(v-c['chop'])/.1))
    loi(o,t); them.tren(o,t); return o
if __name__=='__main__':
    if sys.argv[1]=='--to':
        r,t0,t1,f,cot=sys.argv[2],*map(float,sys.argv[3:7]); w=int(1500/cot); A=[]
        for k in range(int((t1-t0)*f)): t=t0+k/f; q=cv2.resize(np.clip(khung(t),0,255).astype(np.uint8),(w,int(w*16/9)),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{t:.2f}',(4,16),0,.5,(0,255,255),1); A.append(q)
        while len(A)%int(cot): A.append(A[-1]*0)
        cv2.imwrite(r,np.vstack([np.hstack(A[i:i+int(cot)]) for i in range(0,len(A),int(cot))]))
    elif sys.argv[1]=='--doan':
        r,a,b=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','fast','-threads','1','-pix_fmt','yuv420p',r],stdin=subprocess.PIPE)
        for n in range(a,min(b,round(END*30))): p.stdin.write(np.clip(khung(n/30),0,255).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait()
    else:
        wav=sys.argv[2:3]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-']+(['-i',wav[0]] if wav else [])+['-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
        for n in range(round(END*30)): p.stdin.write(np.clip(khung(n/30),0,255).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait()
