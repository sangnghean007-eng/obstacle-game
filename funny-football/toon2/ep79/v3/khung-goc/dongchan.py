# clip K6-4: giay toi, bong bep dinh 2 khung, bong roi co vet, chan di tiep (30 fps, 9 khung)
import cv2,numpy as np,subprocess
import chan3 as C
W,H=C.W,C.H; TR=(500,1990)
pad=260; ch=cv2.copyMakeBorder(C.chan.astype(np.float32),0,pad,0,0,cv2.BORDER_REPLICATE); ca=cv2.copyMakeBorder(C.ca.astype(np.float32),0,pad,0,0,cv2.BORDER_REPLICATE)
# phan duoi khung: noi thang theo huong cang chan
for y in range(H,H+pad):
    d=int((y-H+1)*.18); ch[y]=np.roll(ch[H-1],d,0); ca[y]=np.roll(ca[H-1],d)
def lun(px):
    if px==0: return ch,ca
    Y,X=np.mgrid[0:H+pad,0:W].astype(np.float32); g=np.exp(-(((X-455)/70)**2+((Y-720)/110)**2)); return tuple(cv2.remap(q,X+px*g,Y,cv2.INTER_LINEAR) for q in (ch,ca))
def chan(goc,l=0):
    M=cv2.getRotationMatrix2D(TR,-goc,1); a,b=lun(l); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR),cv2.warpAffine(b,M,(W,H))
#      goc chan tu,den  bong(x,y,co,bep) dau va cuoi khung   lun  rung(x,y)
K=[(-19,-13,(700,722,1,1),(696,727,1,1),0,(0,0)),(-10,-4,(692,732,1,1),(686,738,1,1),0,(0,0)),(-1,0,(678,742,1,.93),(678,742,1,.93),12,(10,-7)),(1.5,2.5,(716,738,1.01,.9),(720,737,1.01,.9),16,(-8,6)),
(4.5,7,(800,690,1.05,1.05),(870,650,1.08,1.07),4,(5,-3)),(8.5,11,(960,600,1.14,1.08),(1080,535,1.2,1.08),0,(0,0)),(12.5,14,(1170,490,1.26,1.06),(1290,420,1.32,1.06),0,(0,0)),(15,16,None,None,0,(0,0)),(16.5,17,None,None,0,(0,0))]
def khung(k,N=16):
    g0,g1,b0,b1,l,(rx,ry)=K[k]; t=np.zeros((H,W,3),np.float32)
    n=C.n.astype(np.float32); z=1+.012*k+.03; n=cv2.warpAffine(n,np.float32([[z,0,W/2*(1-z)+rx],[0,z,H/2*(1-z)+ry]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    N=32 if k not in (2,3) else 1
    for i in range(N):
        u=i/(N-1) if N>1 else .5; a,c=chan(g0+(g1-g0)*u,l); c=c[...,None]; o=n*(1-c)+a*c
        if b0:
            x,y,s,b=[p+(q-p)*u for p,q in zip(b0,b1)]
            if x<1500:
                im,e=C.bong((x,y),b,170 if b<1 else -28,-20+4*k,s); sh=np.roll(cv2.GaussianBlur(e[...,0],(0,0),16),(14,-20),(0,1))*(.6 if l>5 else .25); o=o*(1-(sh*c[...,0])[...,None]); o=o*(1-e)+im*e
        t+=o
    t/=N
    if rx or ry: t=cv2.warpAffine(t,np.float32([[1,0,rx*.5],[0,1,ry*.5]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return t.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    F=[khung(k) for k in range(7)]
    for k,f in enumerate(F): cv2.imwrite(f'/tmp/v8/dc{k}.png',f)
    subprocess.run('ffmpeg -y -loglevel error -framerate 30 -i /tmp/v8/dc%d.png -c:v libx264 -crf 14 -pix_fmt yuv420p /tmp/v8/K6-4-dong.mp4',shell=True,check=True)
    cv2.imwrite('/tmp/v8/z.jpg',np.hstack([cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA) for f in F[:8]]))
