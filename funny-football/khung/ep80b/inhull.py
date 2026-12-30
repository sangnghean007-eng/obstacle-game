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
def main():
    R=[]
    o=doc(1); hull(o,411,574,54,2); mu(o,(536,577,66),(563,545,13),(516,546,12),1); R.append(o)
    o=doc(2); hull(o,312,514,158,16); mu(o,(482,860,150),(556,806,30),(436,782,26),13); R.append(o)
    o=doc(3); dat(o,chu('MENDY',TR),529,474,58,13); dat(o,chu('32',TR),519,517,50,13); mu(o,(212,820,132),(270,752,30),(163,752,26),2); R.append(o)
    o=doc(4); hull(o,350,690,186,6); dat(o,chu('32',DE),318,930,40,-4); R.append(o)
    for i,o in enumerate(R): cv2.imwrite(f'mau/h2-{i+1}.jpg',cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR),[1,95])
    b=[R[0][420:770,280:630],R[1][200:920],R[2][350:1070],R[3][320:1040]]; cv2.imwrite('/tmp/x.jpg',cv2.cvtColor(np.vstack([np.hstack([cv2.resize(b[0],(720,720)),b[1]]),np.hstack(b[2:])]).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
if __name__=='__main__': main()
