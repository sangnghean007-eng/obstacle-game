# bongclip.py vào.mp4 ra.mp4 mùađông(0/1) từ đến : dò bóng trắng trong clip rồi in mẫu bóng thật
import sys; from phim import *; from bongmau import *
fi,fo,w,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); S_=src(fi); tr={}
for n in range(a,b):
    im=S_[n]; hsv=cv2.cvtColor(im,cv2.COLOR_RGB2HSV); g=cv2.cvtColor(im,cv2.COLOR_RGB2GRAY); c=cv2.HoughCircles(cv2.GaussianBlur(g,(7,7),0)[:1500],cv2.HOUGH_GRADIENT,1.5,60,param1=110,param2=32,minRadius=28,maxRadius=85); best=None
    if c is not None:
        for x,y,r in c[0]:
            Y,X=np.ogrid[:1920,:1080]; m=(X-x)**2+(Y-y)**2<(r*.85)**2; q=((hsv[...,1]<45)&(hsv[...,2]>165))[m].mean()
            if x>560 and (best is None or q>best[0]): best=(q,x,y,r)
    if best and best[0]>.6: tr[n]=[float(v) for v in best[1:]]
print({k:[round(x) for x in v] for k,v in tr.items()}); json.dump(tr,open('/tmp/track.json','w'))
if fo!='x':                                                                 # argv[6]: khung sửa tay {"n":[x,y,r]}, null = bỏ
    for k,v in json.loads(sys.argv[6] if len(sys.argv)>6 else '{}').items(): tr.pop(int(k),0); v and tr.__setitem__(int(k),v)
    K=sorted(n for n in tr if a<=n<b)
    P={}
    for n in range(a,b):
        x,y,r=[float(np.interp(n,K,[tr[k][i] for k in K])) for i in range(3)]; g=cv2.cvtColor(S_[n],cv2.COLOR_RGB2GRAY).astype(np.float32)
        y0=max(0,int(y-150)); p=tinh(g[y0:int(y+150),max(0,int(x-150)):int(x+150)],x-max(0,int(x-150)),y-y0,r,9); P[n]=[p[0]+max(0,int(x-150)),p[1]+y0,p[2]]
    A=np.array([P[n] for n in range(a,b)]); print(A.round().astype(int).tolist()); q=0.
    G=lambda v:cv2.GaussianBlur(v[:,None].astype(np.float64),(1,5),1.0)[:,0]; 
    B=np.stack([G(A[:,0]),G(A[:,1]),G(A[:,2])],1)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',CL+fo],stdin=subprocess.PIPE)
    for n in range(len(S_)):
        im=S_[n].astype(np.float32)
        if a<=n<b: q+=.05; im=ve(im,*B[n-a],w,q)
        p.stdin.write(np.clip(im,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
