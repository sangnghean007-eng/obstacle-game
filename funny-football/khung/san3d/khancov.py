# python3 khancov.py vui|lo|hut ra.png : khối khán giả kiểu Ep78, mảng cọ mờ, không có mặt (dải 8192x990)
import sys,cv2,numpy as np
m,out=sys.argv[1:3]; q=np.random.default_rng(11); W,H=8192,990; K=2; im=np.zeros((H*K,W*K,3),'u1'); im[:]=(27,22,26)
def cl(c,s=10): return tuple(int(v) for v in np.clip(np.array(c)+q.normal(0,s,1)+q.normal(0,s*.4,3),0,255))
AO=[(44,42,128),(38,36,112),(52,50,142),(58,52,50),(46,42,44),(74,64,58),(88,74,62),(66,66,74),(40,40,92),(96,92,96)]; DA=[(120,150,186),(104,134,172),(136,164,196),(66,86,122),(90,116,154)]; TO=[(30,32,40),(38,48,66),(60,78,100),(36,36,110),(110,110,116)]
def cuc(x,y,a,b,c,g=0,n=9):          # mảng méo như một nhát cọ
    t=np.linspace(0,2*np.pi,n,endpoint=False)+q.uniform(0,.5); r=1+q.normal(0,.15,n); g=np.radians(g); px,py=a*r*np.cos(t),b*r*np.sin(t)
    cv2.fillPoly(im,[np.int32(np.c_[x+px*np.cos(g)-py*np.sin(g),y+px*np.sin(g)+py*np.cos(g)]*K*8)],c,cv2.LINE_AA,3)
def net(x0,y0,x1,y1,w,c): cv2.line(im,(int(x0*K),int(y0*K)),(int(x1*K),int(y1*K)),c,max(1,int(w*K)),cv2.LINE_AA)
R=44; Z=.56
for r in range(R):
    y=18+r*(H-20)/R; to=(.80+.35*r/R)*Z
    x=q.uniform(-40,0)
    while x<W+40:
        yy=y+q.normal(0,5); s=to*q.uniform(.82,1.15); c=AO[int(q.integers(len(AO)))]; h=-1 if q.random()<.06 else 1
        if h>0:
            cuc(x,yy+34*s,23*s,27*s,(20,16,20)); cuc(x+q.normal(0,2),yy+36*s,20*s,25*s,cl(c)); cuc(x-7*s,yy+34*s,7*s,16*s,cl(np.array(c)*1.22+6),q.normal(0,14),7)
            d=cl(DA[int(q.integers(5))]); hx=x+q.normal(0,4)
            cuc(hx,yy,11.5*s,13.5*s,(20,16,20)); cuc(hx,yy+1*s,9.5*s,11.5*s,d,q.normal(0,14)); cuc(hx+q.normal(0,2),yy-6*s,10.5*s,7.5*s,cl(TO[int(q.integers(5))]),q.normal(0,16))
            if q.random()<.5: cuc(hx+3*s,yy+5*s,4*s,3*s,cl(np.array(d)*.66))
            u=q.random()
            if m=='vui' and u<.42:
                for k in((-1,1) if u<.24 else(1,)): X,Y=hx+k*q.uniform(14,24)*s,yy-q.uniform(16,34)*s; net(x+k*17*s,yy+20*s,X,Y,10*s,(20,16,20)); net(x+k*17*s,yy+20*s,X,Y,7*s,cl(c)); cuc(X,Y,5*s,6*s,d)
            if m=='hut' and u<.36:
                for k in(-1,1): X,Y=x+k*21*s,yy+4*s; net(x+k*18*s,yy+22*s,X,Y,8*s,cl(c)); net(X,Y,hx+k*8*s,yy-8*s,7*s,cl(c)); cuc(hx+k*8*s,yy-7*s,5*s,5*s,d)
            if q.random()<.13: g=[(150,152,162),(48,50,150),(60,120,64)][int(q.integers(3))]; net(hx-9*s,yy+14*s,hx+9*s,yy+15*s,5*s,cl(g)); net(hx+4*s,yy+15*s,hx+6*s,yy+34*s,5*s,cl(g))
        x+=q.uniform(33,45)*s
    im=im
im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA); im=cv2.medianBlur(im,5); e=cv2.GaussianBlur(im,(0,0),.9).astype('f4'); g=e.mean(2,keepdims=True); e=g+(e-g)*.72; e=e*.62+np.array([34,31,36.]); e*=np.linspace(.72,1,H)[:,None,None]; cv2.imwrite(out,e)
