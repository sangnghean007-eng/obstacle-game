# Yahya danh dau 88': tach nguoi khoi khung M3-Bk, bat len, gat dau, bong bay ve ong kinh
import cv2,numpy as np
I=cv2.imread('m3b.png'); H,W=1920,1080
def cat(poly,chac=()):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(poly)],1); g=np.where(m>0,3,0).astype(np.uint8)
    for c in chac: cv2.polylines(g,[np.int32(c)],False,1,26)
    k=np.ones((5,5),np.uint8); cv2.grabCut(I,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
    f=((g==1)|(g==3)).astype(np.uint8); f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((9,9))); 
    c,_=cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f[:]=0; cv2.drawContours(f,[max(c,key=cv2.contourArea)],-1,1,-1); return f&cv2.dilate(m,k)
Yp=[(530,-5),(700,-5),(690,150),(630,240),(700,300),(740,410),(735,455),(800,470),(800,430),(890,430),(890,520),(760,560),(690,520),(660,470),(668,640),(728,870),(725,900),(732,1030),(705,1090),(588,1280),(590,1430),(500,1430),(480,1230),(520,1210),(560,1090),(625,1010),(590,945),(520,830),(480,920),(420,980),(360,1060),(250,1280),(210,1415),(140,1415),(140,1350),(180,1250),(260,1020),(320,960),(330,860),(385,690),(395,600),(430,500),(395,330),(340,365),(170,430),(165,500),(120,540),(70,510),(70,450),(300,260),(420,180),(510,170)]
m=cat(Yp,[[(600,40),(600,200),(540,260),(520,500),(530,750),(640,860),(670,1000),(570,1220),(545,1390)],[(400,250),(220,360),(110,480)],[(690,380),(720,480),(840,480)],[(440,700),(400,870),(340,1010),(220,1220),(180,1360)]])
lay=np.zeros((H,W),np.uint8); lay[1200:]=1
Kp=[(20,1920),(60,1650),(180,1420),(215,1380),(250,1240),(330,1210),(385,1220),(420,1260),(420,1420),(300,1480),(230,1560),(180,1700),(240,1920)]
Kp2=[(230,1920),(230,1600),(330,1530),(420,1540),(480,1600),(470,1760),(400,1920)]
Kp3=[(620,1920),(690,1700),(640,1560),(660,1420),(730,1405),(800,1440),(815,1560),(780,1700),(780,1920)]
kp=np.zeros((H,W),np.uint8); cv2.fillPoly(kp,[np.int32(p) for p in (Kp,Kp2,Kp3)],1)

h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV); bo=(((h[...,0]>30)&(h[...,0]<75)&(h[...,1]>70)&(h[...,2]>70))|((h[...,0]>95)&(h[...,0]<125)&(h[...,1]>110)))
kp=((kp>0)&~bo).astype(np.uint8); kp[1590:1760,150:215]=np.where(np.arange(150,215)[None]>185-(np.arange(1590,1760)[:,None]-1590)*0+0,0,kp[1590:1760,150:215])
kp=cv2.morphologyEx(kp,cv2.MORPH_OPEN,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(kp); 
for i in range(1,n):
    if st[i,4]<9000: kp[l==i]=0
kp=cv2.morphologyEx(kp,cv2.MORPH_CLOSE,np.ones((7,7)))
def nen_(mk):
    q=cv2.resize(I,(270,480),interpolation=3); a=np.maximum(cv2.dilate(mk,np.ones((15,15))),cv2.dilate(kp,np.ones((41,41)))); b=cv2.resize(cv2.inpaint(q,cv2.resize(a,(270,480),interpolation=3),4,cv2.INPAINT_TELEA),(W,H),interpolation=2)
    b=cv2.GaussianBlur(b,(0,0),2); f=cv2.GaussianBlur(a.astype(np.float32),(0,0),4)[...,None]; return (I*(1-f)+b*f)
NEN=nen_((m|kp)); al=lambda x:cv2.GaussianBlur(cv2.erode(x,np.ones((3,3))).astype(np.float32),(0,0),1.0)
ma,ka=al(m),al(kp); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); bg=cv2.imread('bong_cot.png',-1)
XA=np.exp(-((xx-190)/260)**2-((yy-1000)/650)**2),np.exp(-((xx-900)/260)**2-((yy-1000)/650)**2)
rng=np.random.RandomState(4); hat=[(rng.uniform(-1,1)*2.6,rng.uniform(.5,1.6),rng.uniform(5,13)) for _ in range(34)]
def dan(o,rgb,a,M):
    p=cv2.warpAffine((rgb*a[...,None]).astype(np.float32),M,(W,H),flags=2); b=cv2.warpAffine(a,M,(W,H),flags=1)[...,None]; return o*(1-b)+p
CH=11                                    # khung cham bong
from luoi79 import _ve,_luoi
def luoi(o,k,x,y,r,bl):
    def f(p,u,v):
        p[:,0]+=3*np.sin(v*7+k*.08+u*3); p[:,1]+=2.5*np.sin(u*8+k*.07); dx,dy=p[:,0]-x,p[:,1]-y; d=np.hypot(dx,dy)+1e-3; g=bl*np.exp(-(d/(r*2.1))**2)*.62; p[:,0]+=dx*g; p[:,1]+=dy*g; s=abs(bl)*16*np.sin(d/90-k*1.1)*np.exp(-d/700); p[:,0]+=dx/d*s; p[:,1]+=dy/d*s; return p
    return _ve(o,_luoi([(-120,-160),(1190,-60),(1200,2010),(-110,2060)],12,18,f,.16),4.2,.80,.6)
def ve(k):
    e=lambda a,b:float(np.clip((k-a)/(b-a),0,1)); oo=lambda u:1-(1-u)**2
    # nen: hai hau ve bat theo, cham hon
    d1=-60*oo(e(3,15))+60+45*e(18,46)**2; d2=-75*oo(e(1,13))+110+30*e(9,14)+55*e(16,46)**2
    o=cv2.remap(NEN.astype(np.float32),xx,yy-XA[0]*d1-XA[1]*d2,1,borderMode=cv2.BORDER_REPLICATE)
    # Yahya
    dy=330*(1-oo(e(0,10)))+170*e(17,48)**1.7+22; go=-13*(1-e(5,10))+8*oo(e(CH-1,CH+3))-6*e(18,40); dx=-26*(1-oo(e(4,CH)))+14*oo(e(CH-1,CH+4))
    M=cv2.getRotationMatrix2D((540,760),-go,1); M[:,2]+=[dx,dy+95]; o=dan(o,I.astype(np.float32),ma,M); tr=M@np.array([684,92,1])
    # bong: sau khi cham bay qua tay thu mon, dam vao luoi sat ong kinh
    TL=CH+10; bl=0.
    if k<CH: u=k/CH; x=1240+(tr[0]+62-1240)*u; y=tr[1]-40+40*u-170*np.sin(np.pi*u*.9)*(1-u)**.3; r=62
    elif k<CH+1.6: x,y,r=tr[0]+58,tr[1]+4,64
    elif k<TL: u=(k-CH-1.6)/(TL-CH-1.6); x0,y0=tr[0]+60,tr[1]+4; x=x0+(700-x0)*u; y=y0+(980-y0)*u**1.5+0; r=64+126*u**1.5
    else: u=(k-TL)/30; x=700-60*u; y=980+30*np.sin(min(1,u*5)*np.pi/2)+900*max(0,u-.2)**1.7; r=190-18*u; bl=np.exp(-u*2.2)*np.cos(u*9)*.55+.45*np.exp(-u*1.5)
    sc=r/215; R=cv2.getRotationMatrix2D((240,240),-min(k,TL)*23-(max(k,TL)-TL)*4,sc)
    if CH<=k<CH+1.6: R[0]*=.82
    R[:,2]+=[x-R[0]@[240,240,1],y-R[1]@[240,240,1]]; q=cv2.warpAffine(bg,R,(W,H),flags=3).astype(np.float32); qa=q[...,3:]/255
    if k<CH+3: o=o*(1-qa)+q[...,:3]*qa
    if CH<=k<CH+4:
        u=k-CH; 
        for j in range(11):
            t=-1.9+j*.38+.1*(j%2); p,q_=70+u*42,125+u*62+(j%3)*26; w=.09
            P=np.int32([[x0 for x0 in (tr[0]+40+np.cos(t)*q_,tr[1]+np.sin(t)*q_)],[tr[0]+40+np.cos(t-w)*p,tr[1]+np.sin(t-w)*p],[tr[0]+40+np.cos(t+w)*p,tr[1]+np.sin(t+w)*p]]); o=o.copy(); cv2.fillPoly(o,[P],(255,255,255),cv2.LINE_AA); cv2.polylines(o,[P],True,(15,10,10),4,cv2.LINE_AA)
    if CH<=k<CH+20:
        u=(k-CH)/20; o=o.copy()
        for a_,v,s_ in hat:
            px=int(M[0]@[610,60,1]+np.sin(a_)*v*430*u**.6); py=int(M[1]@[610,60,1]-np.cos(a_)*v*330*u**.6+620*u*u); cv2.circle(o,(px,py),int(s_*(1-u*.6)),(250,240,225),-1,cv2.LINE_AA); cv2.circle(o,(px,py),int(s_*(1-u*.6)),(30,20,20),2,cv2.LINE_AA)
    # thu mon voi tay
    kx,ky=70*oo(e(9,20)),150*(1-oo(e(2,13)))-10+70*e(22,46); g=9*oo(e(9,20)); K=cv2.getRotationMatrix2D((330,1920),-g,1.06); K[:,2]+=[kx-10,ky]; o=dan(o,I.astype(np.float32),ka,K)
    if k>=CH+3: o=o*(1-qa)+q[...,:3]*qa
    o=luoi(o,k,x,y,r,bl)
    if TL<=k<TL+4:
        o=o.copy()
        for j in range(14):
            t=j*.449; w=.07; p,q_=r+40+(k-TL)*30,r+130+(k-TL)*45+(j%3)*50; P=np.int32([[x+np.cos(t)*q_,y+np.sin(t)*q_],[x+np.cos(t-w)*p,y+np.sin(t-w)*p],[x+np.cos(t+w)*p,y+np.sin(t+w)*p]]); cv2.fillPoly(o,[P],(255,255,255),cv2.LINE_AA); cv2.polylines(o,[P],True,(15,10,10),5,cv2.LINE_AA)
    return np.clip(o,0,255).astype(np.uint8)
KA=np.interp(range(13),[0,9,12],[1.5,11,12.4]); KB=np.interp(range(36),[0,8,11,18,35],[7,12.4,15,21,40])
if __name__=='__main__':
    from multiprocessing import Pool; import os,shutil
    cv2.setNumThreads(1); shutil.rmtree('ya',ignore_errors=True); os.makedirs('ya')
    with Pool(4) as p: a=p.map(ve,list(KA)+list(KB))
    [cv2.imwrite(f'ya/{i:03d}.jpg',f,[1,97]) for i,f in enumerate(a)]
