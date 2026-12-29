import os
from chung import *
from thu2 import R1,R2,R4,R6
from san import NEN,KI,KA,KX,KY,KOU,DD
from bong import dat,rot
GY=1600; TS=1.22; ZF=1.18
def L(t,*K):
    """nội suy mượt qua các mốc (t,giá trị)"""
    ts=[k[0] for k in K]; vs=[k[1] for k in K]
    if t<=ts[0]: return vs[0]
    for i in range(len(ts)-1):
        if t<=ts[i+1]: return vs[i]+(vs[i+1]-vs[i])*ss(ts[i],ts[i+1],t)
    return vs[-1]
def hip(t):
    x=L(t,(0,640),(.62,640),(1.9,560)); y0=GY-640*ZF*.47
    if t<.62: y=y0+L(t,(0,0),(.34,46),(.62,-20))
    else: u=(t-.62)/1.25; y=y0-20-4*330*u*(1-u)*1.0
    return x,y
def dang(t):
    x,y=hip(t)
    if t<.62:
        R=R1; om=L(t,(0,0),(.4,3),(.62,-10)); r=dict(than=L(t,(0,2),(.35,6),(.62,-14)),dau=L(t,(0,-6),(.3,-14),(.62,-16)),dT=L(t,(0,-3),(.36,8),(.62,4)),oT=L(t,(0,3),(.36,-14),(.62,6)),dP=L(t,(0,3),(.36,-8),(.62,-30)),oP=L(t,(0,-3),(.36,14),(.62,34)),
            tayTt=L(t,(0,6),(.34,-13),(.62,46)),tayTd=L(t,(0,0),(.34,-12),(.62,10)),tayPt=L(t,(0,-6),(.34,13),(.62,-52)),tayPd=L(t,(0,0),(.34,12),(.62,-16)))
    elif t<.86:
        R=R2; om=L(t,(.62,20),(.86,-26)); r=dict(than=L(t,(.62,8),(.86,-6)),dau=L(t,(.62,-6),(.86,6)),dP=L(t,(.62,34),(.76,0),(.86,-14)),oP=L(t,(.62,16),(.86,-6)),dT=L(t,(.62,-6),(.86,10)),oT=L(t,(.62,-18),(.86,26)),tayTt=L(t,(.62,40),(.86,2)),tayPt=L(t,(.62,40),(.86,0)))
    else:
        R=R4; om=L(t,(.86,28),(1.22,2),(1.6,-16),(1.95,-24)); k=TS
        r=dict(than=L(t,(.86,8),(k,0),(1.6,-3)),dau=L(t,(.86,10),(k,-4),(1.6,12)),dP=L(t,(.86,66),(1.02,52),(k,-4),(1.42,-34),(1.9,-30)),oP=L(t,(.86,40),(1.04,62),(k,-6),(1.4,8),(1.9,24)),bP=L(t,(1.0,0),(k,-6),(1.4,14)),
            dT=L(t,(.86,-46),(1.02,-38),(k,2),(1.5,16)),oT=L(t,(.86,-30),(k,0),(1.6,14)),tayTt=L(t,(.86,40),(k,2),(1.6,-16)),tayTd=L(t,(.86,-20),(k,0),(1.6,-10)),tayPt=0)
    a=np.deg2rad(om); c,s=np.cos(a)*ZF*R.k,np.sin(a)*ZF*R.k; h=R.J['hong']; T=np.array([[c,-s,0],[s,c,0]]); T[:,2]=np.array([x,y])-T[:,:2]@h
    return R,T,r
def nguoi(F,t):
    R,T,r=dang(t); G=np.zeros((H,W,3),'f4'); A=np.zeros((H,W),'f4'); R.ve(G,A,T,r)
    o=cv2.dilate(A,cv2.getStructuringElement(2,(7,7))); o=cv2.GaussianBlur(o,(0,0),.7)
    F=F*(1-o[...,None])+np.array([14,12,16],'f4')*(o-A).clip(0)[...,None]+np.where((A>0)[...,None],G,0); return F,R,T
def mui():
    R,T,r=dang(TS); G=np.zeros((4,4,3),'f4'); R.ve(G,np.zeros((4,4),'f4'),T,r); return R.diem(T,'bP','mP')

def vien(F,G,A,w=7):
    o=cv2.dilate(A,cv2.getStructuringElement(2,(w,w))); o=cv2.GaussianBlur(o,(0,0),.7); return F*(1-o[...,None])+np.array([14,12,16],'f4')*(o-A).clip(0)[...,None]+np.where((A>0)[...,None],G,0)
def ai(F,R,s,x,y,r,om=0,w=None):
    G=np.zeros((H,W,3),'f4'); A=np.zeros((H,W),'f4'); a=np.deg2rad(om); c,k=np.cos(a)*s,np.sin(a)*s; T=np.array([[c,-k,0],[k,c,0.]]); T[:,2]=np.array([x,y])-T[:,:2]@R.J['hong']; R.ve(G,A,T,r); return vien(F,G,A,w) if w else F*(1-A[...,None])+G
def bong_do(F,x,y,w,h,k=.42):
    m=np.zeros((H,W),'f4'); cv2.ellipse(m,(int(x),int(y)),(int(w),int(h)),0,0,360,1,-1); return F*(1-k*cv2.GaussianBlur(m,(0,0),7))[...,None]
def nen(t,px=0):
    m=np.where((yy>480)&(yy<900)&(xx+px>290),3.2*np.sin(xx/9.+t*9)*np.abs(np.sin(xx/37.+t*6+yy/29.)),0)*ss(290,330,xx+px); return cv2.remap(NEN,(xx+px).astype('f4'),(yy+m).astype('f4'),1,borderMode=1).astype('f4')
def bounou(F,t,px=0,look=0,dive=0):
    """nhún tại chỗ; look: người vươn thẳng lên dõi theo bóng"""
    y0,y1,x0,x1=640,1260,0,560; gx,gy=xx[y0:y1,x0:x1]+px-KX,yy[y0:y1,x0:x1]-KY; b=np.sin(2*np.pi*1.3*t); hh=KI.shape[0]*.93; S=1-.035*b*(1-look)+.10*look
    v=hh+(gy-hh)/S; u=gx-(6*b*(1-look)-26*look)*(1-np.clip(v/hh,0,1)); arm=ss(290,330,v)*(1-ss(470,500,v)); v=v+0*arm
    q=cv2.remap(KA,u.astype('f4'),v.astype('f4'),1,borderMode=0); d=cv2.remap(KI,u.astype('f4'),v.astype('f4'),1); F[y0:y1,x0:x1]=over(F[y0:y1,x0:x1],d,q); return F
def koul(F,t,x=958,y=1140):
    # đang kèm, thấy bóng tới thì co người né
    d=ss(.70,1.05,t); b=np.sin(t*7)*(1-d); u=ss(1.45,1.9,t)
    r=dict(than=-13*(1-d)+3*d-5*u+1.5*b,dau=10*(1-d)-9*d+16*u,dT=8*(1-d)-3*d+2*b,oT=-9*(1-d)+4*d,dP=-9*(1-d)+3*d-2*b,oP=9*(1-d)-3*d,tayPt=26*(1-d)-4*d+14*u,tayPd=22*(1-d),bT=2)
    F=bong_do(F,x,y+400,170,20); return ai(F,KOU,.60,x+18*(1-d),y+14*d-8*b,r)
P0=mui()+np.array([-14,-44])
def bongo(t):
    if t<TS: u=(t+.25)/(TS+.25); p=np.array([1850.,300.])*(1-u)+P0*u; p[1]-=4*190*u*(1-u); r=40+6*np.clip(u,0,1)
    else: d=t-TS; p=P0+np.array([-2500*d,900*d]); r=46-26*min(d/.33,1)
    return p,r
def gio(f):
    """thời gian phim -> thời gian động tác: chờ, bật, chậm lại lúc chạm bóng, buông"""
    return float(np.interp(f,[0,.5,1.35,2.25,2.6,3.0],[-.48,0,.82,1.27,1.60,2.0]))
def cu_da(f):
    t=gio(f); F=nen(f); F=bounou(F,f,look=ss(1.24,1.5,t)); F=koul(F,t); x,y=hip(max(t,0)); x+=190*np.clip(-t/.48,0,1); sh=1-.45*np.clip((GY-300-y)/350,0,1); F=bong_do(F,x,GY+6,250*sh+40,30*sh+6)
    if t<0: 
        global hip_; F,R,T=nguoi_cho(F,t)
    else: F,R,T=nguoi(F,t)
    p,r=bongo(t)
    if t>TS:
        for i in range(1,9):
            z=p-np.array([-2500,900])*.009*i
            if z[0]<P0[0]+5: q=np.zeros((H,W),'f4'); cv2.circle(q,tuple(int(v) for v in z),int(r*(1-.07*i)),1,-1,16); F=F*(1-.12*q[...,None])+250*.12*q[...,None]
    e=abs(t-TS); dat(F,*p,r,rot((.3,-1,.2),(t-TS)*(9 if t<TS else -26)),sq=(1.2,.76) if e<.02 else None)
    if 0<=t-TS<.07:
        k=(t-TS)/.07; L=F.copy()
        for i in range(13): an=2*np.pi*i/13+.2*np.sin(i*5); a0,a1=60+90*k,90+190*k; w=.05*(1-k)+.01; cv2.fillPoly(L,[np.int32([(P0[0]+a0*np.cos(an-w),P0[1]+a0*np.sin(an-w)),(P0[0]+a1*np.cos(an),P0[1]+a1*np.sin(an)),(P0[0]+a0*np.cos(an+w),P0[1]+a0*np.sin(an+w))])],(255,255,255),16)
        F=F*.25+L*.75
    # máy: đẩy vào lúc chạm bóng
    z=1+.05*ss(0,1.3,f)+.13*ss(1.45,2.2,f)-.13*ss(2.3,2.5,f); cx,cy=560,820; M=np.float32([[z,0,(1-z)*cx],[0,z,(1-z)*cy]]); return cv2.warpAffine(F,M,(W,H),flags=1,borderMode=1)
def nguoi_cho(F,t):
    # lùi hai bước ngắn đón bóng, mắt không rời bóng
    R=R1; G=np.zeros((H,W,3),'f4'); A=np.zeros((H,W),'f4'); x,y=hip(0); u=np.clip((t+.48)/.48,0,1); k=ss(.72,1,u); w=np.sin(u*4*np.pi)*(1-k); b=0; x+=190*(1-u)**1.0*(1-k*0); y-=11*abs(w)
    r=dict(than=2+3.5*w-3*(1-k),dau=-6-3*w,dT=-3+15*max(w,0)-5*max(-w,0),oT=3-22*max(w,0)+4*max(-w,0),dP=3-15*max(-w,0)+5*max(w,0),oP=-3+22*max(-w,0)-4*max(w,0),tayTt=6-11*w,tayPt=-6-11*w,tayTd=-5*w,tayPd=-5*w)
    q=ZF*R.k; T=np.array([[q,0,x+14*b*(1-k)-q*R.J['hong'][0]],[0,q,y+5*abs(b)*(1-k)-q*R.J['hong'][1]]]); R.ve(G,A,T,r); return vien(F,G,A),R,T
def co_phat(F,t):
    """cờ trọng tài biên bật lên ở tiền cảnh"""
    k=ss(0,.22,t); o=.10*np.exp(-max(t-.2,0)/.18)*np.sin(max(t-.2,0)*30); an=np.deg2rad(62*(1-k)+4)+o; bx,by=930,2060+500*(1-k); L=1000; ux,uy=-np.sin(-an),-np.cos(an); vx,vy=-uy,ux; top=(bx+ux*L,by+uy*L); G=F.copy()
    n=28; hgt=330; wid=430; pt=lambda u,v:(top[0]-vx*u*wid*(.96)+ -ux*v*hgt,top[1]-vy*u*wid-uy*v*hgt+ (26*np.sin(u*6.5-t*15)*u+34*u*u))
    for a in (0,1):
        for b in (0,1):
            U=np.linspace(a/2,a/2+.5,n); P=[pt(u,b/2) for u in U]+[pt(u,b/2+.5) for u in U[::-1]]; cv2.fillPoly(G,[np.int32(np.array(P)*8)],((40,215,250) if (a+b)%2 else (36,40,222)),16,3)
    for u0 in (.28,.62): 
        P=[pt(u0+.07*np.sin(t*9+u0*8)+.0*v,v) for v in np.linspace(0,1,12)]+[pt(u0+.10+.07*np.sin(t*9+u0*8),v) for v in np.linspace(1,0,12)]; q=G.copy(); cv2.fillPoly(q,[np.int32(np.array(P)*8)],(20,20,60),16,3); G=G*.80+q*.20
    U=np.linspace(0,1,n); P=[pt(u,0) for u in U]+[pt(u,1) for u in U[::-1]]; cv2.polylines(G,[np.int32(np.array(P)*8)],True,(14,12,16),8,16,3)
    p0=(int(bx),int(by)); p1=(int(top[0]+ux*22),int(top[1]+uy*22)); G=np.ascontiguousarray(G,dtype='f4'); cv2.line(G,p0,p1,(14,12,16),34,16); cv2.line(G,p0,p1,(225,225,230),20,16); cv2.line(G,(p0[0]+4,p0[1]),(p1[0]+4,p1[1]),(150,150,160),6,16); return G
def viet_vi(f):
    """Ronaldo nằm, bóng văng ra, cờ bật lên"""
    F=nen(f+3,0); F=bounou(F,f,look=1-.35*ss(.2,.8,f)); F=koul(F,1.5+.4*ss(0,.5,f)); 
    bx=L(f,(0,430),(1.9,1250)) if 0 else 330+620*f; k=abs(np.sin(np.pi*min(f,1.2)/.6))*np.exp(-f*1.6); by=1385-230*k; F=bong_do(F,bx,1408,34,8); 
    e=ss(0,.16,f); y=1545-150*(1-e)+14*np.exp(-max(f-.16,0)/.1)*np.sin(max(f-.16,0)*28); F=bong_do(F,560,1640,430,34)
    h=ss(.45,.85,f); b=np.sin(f*4.4); r=dict(than=-9*(1-e)-3*h+5*ss(.95,1.3,f)+1.2*b,dau=16*(1-e)-10*h+31*ss(.92,1.22,f)-1.5*b,tayTt=0,dP=-16*(1-e)-7*ss(.3,.9,f),oP=20*(1-e)+13*ss(.3,.9,f),dT=8*(1-e),oT=-10*(1-e)+2*b)
    F=dat(F,bx,by,30,rot((0,.2,1),f*9)); F=ai(F,R6,1.16*R6.k,560,y,r,0,7)
    F=co_phat(F,f-.42) if f>.42 else F
    z=1.03+.05*np.clip(f/1.7,0,1); M=np.float32([[z,0,(1-z)*600],[0,z,(1-z)*1500]]); return cv2.warpAffine(F,M,(W,H),flags=1,borderMode=1)
if __name__=='__main__':
    o=[]
    for v in sys.argv[1:]: o.append(cv2.resize(np.clip(cu_da(float(v[1:])) if v[0]=='a' else viet_vi(float(v[1:])),0,255).astype('u1'),None,fx=.3,fy=.3,interpolation=3))
    n=(len(o)+1)//2; cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(o[:n]),np.hstack((o[n:]+[o[-1]]*n)[:n])]))
