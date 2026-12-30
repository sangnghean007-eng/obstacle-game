"""ca phim. python3 phimca.py soi ra.jpg fps [t0 t1] | render ra.mp4 [wav]  (canh chua co clip thi dung khung tinh)"""
import sys,os,cv2,numpy as np,subprocess,json
from dan import caption,name,ease
from muc import muc
W,H=1080,1920; Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
CLIP=json.load(open('clip.json')) if os.path.exists('clip.json') else {}   # ten: [thu muc, khung that dau, so khung that]
def lerp(K,t):
    if t<=K[0][0]: return K[0][1:]
    for p,q in zip(K,K[1:]):
        if t<=q[0]: u=ease((t-p[0])/max(1e-6,q[0]-p[0])); return tuple(a+(b-a)*u for a,b in zip(p[1:],q[1:]))
    return K[-1][1:]
_g={}
def hinh(ten,n):
    c=CLIP.get(ten)            # [thu muc, khung that dau, so khung]; n le: noi bang luong quang hoc tu khung GAN hon
    if not c: return doc(f'goc/{ten}.png')
    n=min(c[2]-1,max(0,n)); a=int(np.floor(n+1e-6)); u=float(n-a); F=lambda k:doc(f'{c[0]}/{c[1]+k:03d}.jpg')
    if u<.08 or a+1>=c[2]: return F(a)
    if u>.92: return F(a+1)
    key=(c[0],c[1]+a)
    if key not in _f:
        if len(_f)>3: _f.clear()
        g=lambda i:cv2.GaussianBlur(cv2.resize(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(W//2,H//2)),(0,0),1.); D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _f[key]=[cv2.resize(D.calc(g(p),g(q),None),(W,H))*2 for p,q in ((F(a),F(a+1)),(F(a+1),F(a)))]
    fw,bw=_f[key]; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    if u<=.5: return cv2.remap(F(a),X-fw[...,0]*u,Y-fw[...,1]*u,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.remap(F(a+1),X-bw[...,0]*(1-u),Y-bw[...,1]*(1-u),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
_f={}
def doc(f):
    if f not in _g:
        if len(_g)>8: _g.clear()
        _g[f]=cv2.imread(f)
    return _g[f]
def may(im,z,x,y): 
    z=max(z,1.); hx,hy=W/2/z,H/2/z; x=min(max(x,hx),W-hx); y=min(max(y,hy),H-hy); o=cv2.warpAffine(im,np.float32([[z,0,540-z*x],[0,z,960-z*y]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if z>1.6: o=np.clip(o+.5*(o-cv2.GaussianBlur(o,(0,0),2.5)),0,255)
    return o
def S(ten,giay,cam=((0,1.02,540,960),(1,1.08,540,940)),tg=None,rung=(),sua=None,khoa=None,net=0):
    """tg: [(khung ra, khung that)]; mac dinh chay thang tu khung 3"""
    N=round(giay*30)
    def f(k):
        n=np.interp(k,*zip(*tg)) if tg else 3+k; o=hinh(ten,n)
        if sua: o=sua(o.copy(),k,n)
        if net: o=muc(o,net)
        z,x,y=lerp([(a*(N-1),*b) for a,*b in cam],k)
        for h,m in rung:
            d=(k-h)/30
            if d>=0: x+=m*np.exp(-d*14)*np.sin(d*47+.6); y+=m*np.exp(-d*14)*np.cos(d*80)
        return may(o,z,x,y)
    f.N=N; f.ten=ten; return f
def A(tep,chon=None,net=0):
    a=np.load(tep,mmap_mode='r'); L=list(range(len(a))) if chon is None else list(chon)
    f=(lambda k:muc(np.array(a[L[k]]),net).astype(np.float32)) if net else (lambda k:np.array(a[L[k]],np.float32)); f.N=len(L); f.ten=tep; return f
def vang(o,k,n):          # the do thanh the vang (canh the thu nhat, thu hai)
    h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); m=((h[...,0]<15)|(h[...,0]>172))&(h[...,1]>165)&(h[...,2]>120); m[H*30//100:]=0; n_,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); 
    if n_>1: m=l==1+np.argmax(s[1:,4])
    m=cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8),np.ones((5,5))).astype(np.float32),(0,0),1.2)[...,None]; g=o.max(2,keepdims=True)/215.; return (o*(1-m)+np.float32([40,214,250])*g.clip(.3,1.03)*m).clip(0,255).astype(np.uint8)
if __name__=='__main__': sys.modules['phimca']=sys.modules['__main__']
from lich import PHIM,CAP,TEN          # lich phim o tep rieng
BD=np.cumsum([0]+[f.N for f in PHIM]); TONG=int(BD[-1])
def khung(i):
    s=int(np.searchsorted(BD,i,side='right')-1); o=PHIM[s](i-BD[s])[...,::-1].copy(); t=i/30
    for a,b,ten,x,y in TEN: name(o,t,a,ten,x,y,b=b,z=84)
    caption(o,t,CAP); return np.clip(o,0,255).astype(np.uint8)[...,::-1]
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='lich':
        for f,b in zip(PHIM,BD): print('%6.2f %5.2f %s'%(b/30,f.N/30,f.ten))
        print(TONG/30); sys.exit()
    if sys.argv[1]=='soi':
        fps=float(sys.argv[3]); a,b=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (0,TONG/30); L=[min(TONG-1,int(round(t*30))) for t in np.arange(a,b-1e-6,1/fps)]; w=int(sys.argv[6]) if len(sys.argv)>6 else 170
        from multiprocessing import Pool
        def o_(i): q=cv2.resize(khung(i),(w,w*16//9),interpolation=3); cv2.putText(q,'%.2f'%(i/30),(4,16),0,.45,(255,255,255),1); return q
        with Pool(4) as p: r=p.map(o_,L)
        n=1920//w
        while len(r)%n: r.append(r[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
    if sys.argv[1]=='render':
        K=4; mep=[TONG*i//K for i in range(K+1)]; pid=[]
        for w_ in range(K):
            p_=os.fork()
            if p_==0:
                p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 15 -preset veryfast -threads 1 -pix_fmt yuv420p p{w_}.mp4'.split(),stdin=subprocess.PIPE)
                for i in range(mep[w_],mep[w_+1]): p.stdin.write(khung(i).tobytes())
                p.stdin.close(); p.wait(); os._exit(0)
            pid.append(p_)
        for p_ in pid: os.waitpid(p_,0)
        open('p.txt','w').write(''.join(f"file 'p{i}.mp4'\n" for i in range(K))); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i','p.txt']+(['-i',sys.argv[3]] if len(sys.argv)>3 else [])+['-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],check=True); print(TONG)
