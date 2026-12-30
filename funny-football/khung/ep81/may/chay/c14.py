"""c14.py: 2014 men really run: their own drawn trunk (Canva sheet) above the hem, the measured run legs below, recoloured navy and yellow -> m/uon/lar,wic,ma3"""
import dau; from dau import *
import uon; from uon import Doll,save,show
from dien import A as ACTS,K,wob
import json,sys
MM='/home/user/obstacle-game/funny-football/khung/ep81/m/'
from PIL import Image,ImageDraw,ImageFont
import glob
FT=[x for x in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'LiberationSans-Bold.ttf' in x][0]
def deca(no):
    p=Image.new('RGBA',(300,420),(0,0,0,0)); d=ImageDraw.Draw(p); d.text((60 if len(no)==1 else 2,196),no,font=ImageFont.truetype(FT,138),fill=(250,250,250,255))
    for x in (222,247,272): d.line([(x,0),(x,419)],fill=(238,240,60,255),width=13)
    a=np.array(p).astype('f4'); a=a[...,[2,1,0,3]]; a[...,:3]*=a[...,3:]/255; return a
def recol(f,skin):
    A=f[...,3:]/255; g=(f[...,:3]/np.maximum(A,1e-3)).clip(0,255).astype('u1'); h=cv2.cvtColor(g,cv2.COLOR_BGR2HSV); H_,S_,V_=h[...,0],h[...,1],h[...,2]
    pk=((H_>148)&(S_>50)&(V_>50)); pk=cv2.GaussianBlur(pk.astype('f4'),(0,0),.8)[...,None]; v=(V_/255.)[...,None]; ye=np.array([48,232,250.])*np.clip(v*1.02,0,1)**1.15
    dk=((V_<62)).astype('f4')[...,None]; nv=g+np.array([44,16,14.]); sk=((H_>4)&(H_<24)&(S_>70)&(V_>70)); sk=cv2.GaussianBlur(sk.astype('f4'),(0,0),1.2)[...,None]
    o=g*(1-dk)+nv*dk; o=o*(1-sk)+(g*np.array(skin)).clip(0,250)*sk; o=o*(1-pk)+ye*pk; return np.dstack([o*A,f[...,3]]).astype('f4')
L=dict(lar=('L4_1','7',0.0,(1.62,1.42,1.20),[(200,795),(340,795),(365,803),(430,813),(590,788),(662,796),(1100,796)],470,(0,0)),
       wic=('L4_2','10',1.35,(1.62,1.42,1.20),[(0,870),(570,870),(596,871),(604,862),(660,846),(760,825),(830,822),(915,830),(1226,830)],740,(0,0)),
       ma3=('L4_3','14',2.5,(.80,.82,.84),[(0,905),(370,905),(400,920),(430,925),(560,900),(670,908),(1035,908)],520,(0,0)))
m=Runner('VI'); V=1.55; S=[]
J=json.load(open(MM+'uon/uon.json'))
for n in sys.argv[1:] or L:
    png,no,p0,skin,hem,hx,of=L[n]; dau._DE=deca(no); q=Doll(png); fn=ACTS[n][2]; k=q.k; px,py=int(.22*1100),int(.14*1100); hm=np.array(hem,float)*k+[px,py]; yy,xx=np.mgrid[:q.h,:q.w]; hy=np.interp(xx[0],hm[:,0],hm[:,1]); keep=np.clip(hy[None]-yy+1.5,0,1)
    full=q.im.copy(); q.im=(q.im*keep[...,None]).astype('f4'); hipx=hx*k+px; hipy=np.interp(hipx,hm[:,0],hm[:,1])
    j3=joints('VI',1); l1=lambda J_,a,b:np.hypot(*(J_[a]-J_[b])); sc=(l1(q.J,'Lh','Lk')+l1(q.J,'Lk','La')+l1(q.J,'Rh','Rk')+l1(q.J,'Rk','Ra'))/2/((l1(j3,'Nhip','Nkn')+l1(j3,'Nkn','Nan'))); sc=float(np.clip(sc,.8,1.3)); W,H=int(q.w*1.5),int(q.h*1.25); X0=int(q.w*.25); G=H-60; F=[]; print(n,'sc',round(sc,3))
    N=84; import time; t_=time.time()
    for i in range(N):
        t=i/30; d=(p0+V*t)%(2*D); lo=[n_ for x,n_ in SW['VI'] if d>=x][-1]; f=m.bend(lo,m.at(d),0); f=stamp(f,m.at(d)); f=m.close(f); o=fk(m.at(d)); hh=(o['Nhip']+o['Fhip'])/2; f=f.copy(); cy=int(hh[1]-60); f[:cy]=0; f=recol(f,skin)
        # legs: hip to (X0+hipx), ground at G; GY of the run canvas is the grass
        T=np.float32([[sc,0,X0+hipx-sc*hh[0]],[0,sc,G-sc*GY]]); legs=cv2.warpAffine(cv2.GaussianBlur(f,(0,0),.6) if sc<1 else f,T,(W,H),flags=cv2.INTER_AREA)
        ph=2*np.pi*(p0+V*t)/1.7; a=dict(fn(t)); [a.pop(z,None) for z in('Lk','Rk','dy')]; a['trunk']=a.get('trunk',0)*.5+1.8*np.sin(ph/2); a['La']=9*np.sin(ph/2); a['Ra']=-9*np.sin(ph/2+.6); a['Lf']=7*np.sin(ph/2+1); a['Rf']=-7*np.sin(ph/2+1.4); a['head']=3*np.sin(ph/2+.5)
        if n=='wic': a['La']=-6+3*np.sin(ph/2); a['Ra']=6-3*np.sin(ph/2+.6)
        u=q.frame(a); hipT=G-sc*GY+sc*hh[1]; oy=hipT-hipy-(26 if n!='wic' else 20)*sc
        up=cv2.warpAffine(u,np.float32([[1,0,X0],[0,1,oy]]),(W,H)); F.append(up+legs*(1-up[...,3:]/255))
    print(time.time()-t_); j=save(n,F); j.update(ax=round(float(X0+hipx-j['x0']),1),ay=round(float(G-j['y0']),1),k=q.k); J[n]=j; print(n,j)
    S.append(np.hstack([cv2.resize(show(F[z]),None,fx=.36,fy=.36,interpolation=3) for z in (0,9,18,27,36,45,54,63)]))
[json.dump(J[n],open(f'/tmp/j_{n}.json','w')) for n in (sys.argv[1:] or L)]; cv2.imwrite(f'/tmp/d_{n}.jpg',S[-1])
