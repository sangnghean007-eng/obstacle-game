# phim.py: dựng cảnh từ clip thật thành các cú máy. python3 phim.py canh_hull ra.mp4 | --to sheet.jpg cột rộng
# cú: (giây bắt đầu trên phim, nguồn, [(giây phim trong cú, giây nguồn)...], [(giây, zoom, tâm x, tâm y)...])
import sys,os,subprocess,json,numpy as np,cv2
from dan import *
CL='/mnt/project-files/mu-sunderland/sau-tran/dong-that/'; F={}
def src(f):
    if f not in F:
        if f.endswith('.jpg'): F[f]=[cv2.resize(cv2.cvtColor(cv2.imread(HERE+'/mau/'+f),cv2.COLOR_BGR2RGB),(W,H),interpolation=cv2.INTER_CUBIC)]
        else:
            r=subprocess.run(['ffmpeg','-v','error','-i',CL+f,'-vf',f'scale={W}:{H}:flags=lanczos,fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout; F[f]=np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
    return F[f]
def lerp(K,t):
    K=[k for k in K]
    if t<=K[0][0]: return K[0][1:]
    for p,q in zip(K,K[1:]):
        if t<=q[0]: u=ease((t-p[0])/max(1e-6,q[0]-p[0])) if len(p)>2 else (t-p[0])/max(1e-6,q[0]-p[0]); return tuple(a+(b-a)*u for a,b in zip(p[1:],q[1:]))
    return K[-1][1:]
def khung(C,t):
    i=max(k for k,c in enumerate(C) if c[0]<=t+1e-6); a,f,tm,cam=C[i][:4]; v=t-a; s=lerp(tm,v)[0]; S_=src(f); im=S_[min(len(S_)-1,max(0,int(round(s*30))))]
    z,x,y=lerp(cam,v); sh=C[i][4] if len(C[i])>4 else (); 
    for h,k in sh:                                                              # rung máy lúc va chạm
        d=v-h
        if d>=0: x+=k*np.exp(-d*14)*np.sin(d*95); y+=k*np.exp(-d*14)*np.cos(d*80)
    z=max(z,1.); hx,hy=W/2/z,H/2/z; x=clip(x,hx,W-hx); y=clip(y,hy,H-hy)
    M=np.float32([[z,0,540-z*x],[0,z,960-z*y]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32),i,v
def render(C,end,over,out_,wav=None):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-']+(['-i',wav] if wav else [])+['-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',out_],stdin=subprocess.PIPE)
    for n in range(round(end*30)): t=n/30; o,i,v=khung(C,t); over(o,t,i,v); p.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
