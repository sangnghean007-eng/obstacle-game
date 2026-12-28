"""Two more expressions of the ONE Ronaldo face of this film (RH_1): V = joy, K = tears. Painted at 3x, 0 credits. python3 mat.py"""
import cv2,numpy as np,json
Z=3; P=lambda p:np.int32(np.array(p,float)*Z*16)
def bez(*p,n=24):
    p=np.array(p,float); t=np.linspace(0,1,n)[:,None]; return (1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]
def fill(a,p,c): cv2.fillPoly(a,[P(p)],tuple(c)+(255,),cv2.LINE_AA,4)
def line(a,p,w,c=(16,17,22)):                                                   # thick in the middle, thin at both ends
    n=len(p); 
    for i in range(n-1): u=(i+.5)/(n-1); cv2.line(a,tuple(P(p[i])),tuple(P(p[i+1])),tuple(c)+(255,),max(1,int(w*Z*(.35+.65*np.sin(np.pi*u)))),cv2.LINE_AA,4)
def skin(a,cx,cy,rx,ry,src):
    """the painting's own skin, laid over the old eye or mouth with a soft edge"""
    h,w=a.shape[:2]; y,x=np.mgrid[:h,:w]; d=((x/Z-cx)/rx)**2+((y/Z-cy)/ry)**2; m=cv2.GaussianBlur((d<1).astype('f4'),(0,0),3*Z)[...,None]; b=a[...,:3].astype('f4')
    top,bot=[np.median(a[int((cy+s*ry*1.15)*Z)-6:int((cy+s*ry*1.15)*Z)+6,int((cx-rx*.4)*Z):int((cx+rx*.4)*Z),:3].reshape(-1,3),0) if src is None else np.array(src[i],'f4') for i,s in((0,-1),(1,1))]; u=np.clip((y/Z-cy+ry)/(2*ry),0,1)[...,None]; a[...,:3]=(b*(1-m)+(top*(1-u)+bot*u)*m).clip(0,255).astype('u1')
def make():
    a=cv2.imread('cut/RH_1.png',-1); B=cv2.resize(a,None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); off=json.load(open('cut/off.json')); S=((118,164,232),(112,156,222)); out={}
    v=B.copy(); skin(v,344,622,92,48,S)                                          # joy: a wide open laugh
    up=bez((258,586),(346,622),(430,578)); lo=bez((430,578),(352,768),(258,586)); fill(v,np.vstack([up,lo]),(30,18,74)); fill(v,np.vstack([bez((300,668),(350,622),(398,662)),bez((398,662),(352,684),(300,668))]),(92,92,214)); fill(v,np.vstack([bez((266,590),(346,622),(424,582)),bez((412,612),(348,652),(278,618))]),(244,248,250)); line(v,np.vstack([up,lo]),1); [line(v,q,8) for q in (up,lo)]; line(v,bez((246,572),(250,590),(268,592)),6); line(v,bez((420,582),(438,582),(440,564)),6); out['V']=v
    k=B.copy(); skin(k,344,622,92,44,S); skin(k,243,410,58,31,S); skin(k,430,408,56,31,S)   # tears: eyes shut tight, clenched teeth, corners down
    for x0,x1,s in((196,292,1),(384,470,-1)):
        m=(x0+x1)/2; line(k,bez((x0,418),(m,392),(x1,418)),8); line(k,bez((x0+10,434),(m,424),(x1-12,434)),3.5,(70,104,170)); line(k,bez((x0+14,398),(m,380),(x1-10,402)),3.5,(70,104,170)); e=x0 if s>0 else x1; [line(k,np.linspace((e,417),(e-s*17,417+j*10),6),4) for j in(-1,.4,1.6)]
    up=bez((268,640),(346,570),(424,630)); lo=bez((424,630),(348,632),(268,640)); lo=bez((424,634),(348,664),(268,644)); fill(k,np.vstack([up,lo]),(240,244,246)); line(k,bez((276,636),(346,616),(416,630)),3.5,(120,120,130)); [line(k,np.linspace((x,612-0*abs(x-346)),(x+1,646),5),2.5,(150,150,160)) for x in(312,336,360,384)]; line(k,up,8); line(k,lo,7); line(k,bez((262,632),(256,648),(262,660)),5); line(k,bez((430,622),(438,636),(434,650)),5)
    out['J']=k.copy()
    for x,sg in((236,-1),(434,1)):
        q=k.copy(); c=bez((x,426),(x+sg*10,500),(x+sg*4,640)); w=lambda i:7+5*np.sin(i*.9)+(i/len(c))*6; Lf=[(p[0]-w(i),p[1]) for i,p in enumerate(c)]; Rt=[(p[0]+w(i+2),p[1]) for i,p in enumerate(c)]; fill(q,Lf+[(c[-1][0]-6,c[-1][1]+12),(c[-1][0]+6,c[-1][1]+12)]+Rt[::-1],(250,222,176)); m=cv2.GaussianBlur((np.abs(q.astype(int)-k).max(2)>0).astype('f4'),(0,0),2.4)[...,None]; q=k.copy(); q[...,:3]=(q[...,:3]*(1-.62*m)+np.array([252,226,186.])*.62*m).astype('u1'); line(q,[(p[0]-3,p[1]) for p in c[3:-3]],4.5,(255,252,248)); k=q
        cv2.ellipse(k,tuple(int(v*Z) for v in (c[-1][0],c[-1][1]+6)),(int(11*Z),int(14*Z)),0,0,360,(250,224,180,255),-1,cv2.LINE_AA); cv2.circle(k,tuple(int(v*Z) for v in (c[-1][0]-4,c[-1][1]+2)),int(4*Z),(255,255,255,255),-1,cv2.LINE_AA)
    out['K']=k
    for n,i in out.items(): i[...,3]=B[...,3]; cv2.imwrite(f'cut/RH_{n}.png',cv2.resize(i,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)); off[n]=off['1']
    json.dump(off,open('cut/off.json','w'))
if __name__=='__main__': make(); cv2.imwrite('/tmp/d.jpg',np.hstack([(lambda a:(a[...,:3]*(a[...,3:]/255)+np.array([90,180,120])*(1-a[...,3:]/255)).astype('u1'))(cv2.imread(f'cut/RH_{n}.png',-1)) for n in '1VKJ']))
