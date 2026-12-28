import sys,subprocess,glob,os
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
import numpy as np
SRC,OUT=sys.argv[1:3];W,H=1080,1920;N=213;COVER=198
ff=lambda s:ImageFont.truetype('/root/w/r3/bangers.ttf',s)
def word(t,yl,s):
    f=ff(s);l=f.getlength(t);p=30;im=Image.new('RGBA',(int(l)+2*p,int(s*1.2)+2*p));d=ImageDraw.Draw(im)
    d.text((p+4,p+9),t,font=f,fill=(0,0,0,255),stroke_width=14,stroke_fill=(0,0,0,255));d.text((p,p),t,font=f,fill=(255,214,0,255) if yl else (255,255,255,255),stroke_width=9,stroke_fill=(10,10,14,255));return im,l
def layout(lines,y,size,W0=960):
    out=[]
    for L in lines:
        s=size
        while True:
            f=ff(s);ws=[f.getlength(w[0]) for w in L];T=sum(ws)+s*.24*(len(L)-1)
            if T<=W0:break
            s-=4
        x=(W-T)/2
        for (w,yl,t0),l in zip(L,ws):im,_=word(w,yl,s);out.append((im,x+l/2,y+s*.6,t0));x+=l+s*.24
        y+=int(s*1.04)
    return out
CAP=[(.2,1.27,215,200,[[('SAME',0,.26),('CLUB.',1,.60)]]),(1.32,2.70,200,175,[[('SAME',0,1.39)],[('DRESSING',1,1.71),('ROOM.',1,2.19)]]),(2.78,4.15,200,170,[[('SO',0,2.83),('WHAT',0,3.11)],[('HAPPENS...',0,3.39)]]),
(4.17,5.74,200,165,[[('WHEN',0,4.21),('ROONEY',0,4.43),('GETS',0,4.87)],[('HOLD',1,5.11),('OF',1,5.27),('HIM?',1,5.43)]]),(6.30,9,200,165,[[('WHAT',0,6.34),('WOULD',0,6.42)],[('YOU',1,6.50),('DO?!',1,6.58)]])]
CAP=[(a,b,layout(l,y,s)) for a,b,y,s,l in CAP];COV=layout([[('HE',0,-1),('WINKED?!',1,-1)]],190,230,1000)
def put(F,im,x,y,k):
    if k!=1:im=im.resize((int(im.width*k),int(im.height*k)),Image.BICUBIC)
    F.alpha_composite(im,(max(0,int(x-im.width/2)),max(0,int(y-im.height/2))))
def grade(im):return ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.06)).enhance(1.06)
def star(F,t):
    a=t-6.14
    if 0<a<.42:
        k=np.sin(np.pi*a/.42);S=Image.new('RGBA',(300,300));d=ImageDraw.Draw(S);r=130*k;p=[]
        for i in range(8):q=r if i%2==0 else r*.18;an=i*np.pi/4+a*2;p.append((150+q*np.sin(an),150-q*np.cos(an)))
        d.polygon(p,fill=(255,250,215,255));F.alpha_composite(S,(EYE[0]-150,EYE[1]-150))
EYE=[int(v) for v in os.environ.get('EYE','985,830').split(',')]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','/tmp/snd.wav','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
fr=range(N) if len(sys.argv)<4 else [int(x) for x in sys.argv[3].split(',')]
for f in fr:
    cov=f<3;t=f/30;n=f'{SRC}/f{COVER if cov else f:04d}.png'
    F=grade(Image.open(n).convert('RGB').resize((W,H))).convert('RGBA')
    if cov:
        for im,x,y,_ in COV:put(F,im,x,y,1)
        if f==0:F.convert('RGB').save(OUT[:-4]+'-cover.jpg',quality=94)
    else:
        for a,b,L in CAP:
            if a<=t<b:
                for im,x,y,t0 in L:
                    if t>=t0:u=min(1,(t-t0)/.13);put(F,im,x,y,1+.35*(1-u)**2)
        star(F,t)
    p.stdin.write(F.convert('RGB').tobytes())
p.stdin.close();p.wait()
