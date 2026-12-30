"""In áo Hull (corendon, HCAFC, OXEN, MENDY 32) và áo MU ngà lên bốn khung Hull vẽ lại (cổ bẻ trắng, không bóng, không lưới), TRƯỚC khi cho cử động."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from dan import art_crest
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; TR=(250,250,248); DE=(34,28,30)
def dat(o,art,x,y,w,goc):                                                    # dán hình RGBA, giữ bóng vải nhẹ
    h,W_=art.shape[:2]; S=w/W_; M=cv2.getRotationMatrix2D((W_/2,h/2),-goc,1.); M[:,2]+=0; pre=cv2.resize(art,(max(1,int(W_*S*4)),max(1,int(h*S*4))),interpolation=cv2.INTER_AREA); H_,Wp=pre.shape[:2]
    M=cv2.getRotationMatrix2D((Wp/2,H_/2),-goc,.25); M[:,2]+=(x-Wp/2,y-H_/2); r=cv2.warpAffine(pre,M,(720,1280),flags=cv2.INTER_AREA); a=r[...,3:]/255.; o[:]=o*(1-a)+r[...,:3]*a
def chu(s,col,f=F,z=160):
    t=ImageFont.truetype(f,z); b=t.getbbox(s); im=Image.new('RGBA',(b[2]-b[0]+16,b[3]-b[1]+16),(*col,0)); ImageDraw.Draw(im).text((8-b[0],8-b[1]),s,font=t,fill=(*col,255)); return np.asarray(im).astype(np.float32)
def adi(col):
    im=Image.new('RGBA',(300,220),(*col,0)); d=ImageDraw.Draw(im)
    for x,h in ((20,70),(100,130),(180,200)): d.polygon([(x,210-h+22),(x+52,210-h-8),(x+52+h*.42,210),(x+h*.42-6,210)],fill=(*col,255))
    return np.asarray(im).astype(np.float32)[:, :300]
def coren():
    a=chu('★corendon',TR); b=chu('AIRLINES',TR,z=52); H_=a.shape[0]+b.shape[0]-4; o=np.zeros((H_,a.shape[1],4),np.float32); o[...,:3]=TR; o[:a.shape[0]]=a; y=H_-b.shape[0]; x=a.shape[1]-b.shape[1]; o[y:,x:]=np.maximum(o[y:,x:],b); return o
CO,HC,OX,SN,CR,AD=coren(),chu('HCAFC',TR),chu('OXEN',TR),chu('Snapdragon',DE),art_crest(),adi(DE)
def hull(o,x,y,w,g,k=1.):                                                    # x,y giữa ngực; w bề rộng chữ corendon
    e=np.deg2rad(g); u=np.array([np.cos(e),np.sin(e)]); v=np.array([-np.sin(e),np.cos(e)]); dat(o,CO,x,y,w,g); p=np.array([x,y])+u*w*.31-v*w*.33; dat(o,HC,*p,w*.24,g); p=np.array([x,y])-u*w*.28-v*w*.33; dat(o,OX,*p,w*.17,g)
def mu(o,s,c,a,g): dat(o,SN,*s,g); dat(o,np.asarray(CR).astype(np.float32),*c,g); dat(o,AD,*a,g)
def doc(n): return cv2.cvtColor(cv2.imread(f'mau/h2-{n}-goc.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32)
def day(o,P,w,col,vien=True):                                                 # dải vải: viền đen mảnh rồi màu
    z=np.zeros((5120,2880),np.uint8); y=z.copy(); Q=[np.int32(np.array(P)*4)]
    cv2.polylines(z,Q,False,255,int((w+2.4)*4),cv2.LINE_AA); cv2.polylines(y,Q,False,255,int(w*4),cv2.LINE_AA); f=lambda q:cv2.resize(q,(720,1280),interpolation=cv2.INTER_AREA)[...,None]/255.
    if vien: o[:]=o*(1-f(z))+np.array((28,24,24.))*f(z)
    o[:]=o*(1-f(y))+np.array(col,float)*f(y)
def lammens(o):                                                             # ảnh SI 22/8: bạc hà sáng, ba sọc xanh rêu trên vai; số 1 mùa 2026-27 (The Peoples Person 22/8)
    XR=(22,72,62); h=cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV); z=o[1250:1280,282:306]; t=z.max(2)<95; z[t]=(88,176,146); o[1246:1280,280:308]=cv2.GaussianBlur(o[1246:1280,280:308],(0,0),1.) if t.any() else o[1246:1280,280:308]
    h=cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2HSV); m=((h[...,0]>70)&(h[...,0]<92)&(h[...,1]>60)&(h[...,2]>60)).astype(np.uint8); m[:700]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]
    q=o*np.array((1.10,1.16,1.04))+np.array((2,6,0)); o[:]=o*(1-a)+q.clip(0,255)*a; g=o.copy()
    for P,s in (([(240,808),(290,838),(318,872),(330,905)],1),([(128,793),(70,815),(30,836),(0,862)],1)):
        P=np.array(P,float); N=np.gradient(P,axis=0); N=np.c_[-N[:,1],N[:,0]]; N/=np.hypot(*N.T)[:,None]; N*=np.sign((np.array((180,1000))-P)@N.mean(0)).mean()
        for d in (9,17,25): day(g,P+N*d,4.6,XR,False)
    dat(g,chu('LAMMENS',XR),168,868,150,3); dat(g,chu('1',XR),163,975,66,3); o[:]=o*(1-a)+g*a
def main():
    R=[]
    o=doc(1); lammens(o); hull(o,411,574,54,2); mu(o,(536,577,66),(563,545,13),(516,546,12),1); R.append(o)
    o=doc(2); hull(o,312,514,158,16); dat(o,chu('32',DE),166,782,34,8); mu(o,(482,860,150),(556,806,30),(436,782,26),13); R.append(o)
    o=doc(3); day(o,[(472,469),(476,494)],6,(240,240,238)); day(o,[(594,484),(578,504)],6,(240,240,238)); dat(o,chu('MENDY',TR),529,474,58,13); dat(o,chu('32',TR),519,517,50,13); mu(o,(212,820,132),(270,752,30),(163,752,26),2); R.append(o)
    o=doc(4); z=o[1000:1065,75:200].clip(0,255).astype(np.uint8); h=cv2.cvtColor(z,cv2.COLOR_RGB2HSV); t=(h[...,0]>111)&(h[...,1]>60); h[...,0][t]=108; h[...,1][t]=np.maximum(h[...,1][t],190); o[1000:1065,75:200]=cv2.cvtColor(h,cv2.COLOR_HSV2RGB)
    hull(o,350,690,186,6); dat(o,chu('32',DE),318,930,40,-4); R.append(o)
    for i,o in enumerate(R): cv2.imwrite(f'mau/h2-{i+1}.jpg',cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR),[1,95])
    f=lambda q:cv2.resize(q,(700,int(q.shape[0]*700/q.shape[1]))); A=f(R[0][700:1280,0:420]); B=np.vstack([f(R[2][420:560,430:640]),f(R[3][900:1100,60:460]),f(R[1][640:860,80:380])]); H=max(len(A),len(B)); p=lambda q:np.vstack([q,np.zeros((H-len(q),700,3))])
    cv2.imwrite('/tmp/x.jpg',cv2.cvtColor(np.hstack([p(A),p(B)]).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
if __name__=='__main__': main()
