# Bang dang nguoi that: khung xuong mocap + chieu dai xuong theo Drillis-Contini, nguoi 1,87 m.
# python3 bang_dang.py ra.png Ten:khung:goc ...
import sys,numpy as np,cv2
D='/mnt/project-files/kho/xuong-that/dong-tac/'; K='/mnt/project-files/kho/khung-xuong/'
H=1.87
L=dict(thigh=.245*H,shank=.246*H,uarm=.186*H,farm=.146*H,hand=.085*H,torso=.288*H,neck=.052*H,sh=.23*H,hip=.105*H,foot=.152*H)
def nap(t):
    import os
    p=D+t+'.npz'; p=p if os.path.exists(p) else K+t+'.npz'
    z=np.load(p,allow_pickle=True); N=[str(n).split(':')[-1] for n in z['N']]; P=z['P']
    return N,P
def dung(N,P):
    J=lambda n:P[N.index(n)].astype(float)
    u=lambda a,b:(b-a)/(np.linalg.norm(b-a)+1e-9)
    o={'hip':J('Hips')}
    o['neck']=o['hip']+u(J('Hips'),J('Neck'))*L['torso']
    o['head']=o['neck']+u(J('Neck'),J('HeadTop_End'))*L['neck']
    for s,m in (('L','Left'),('R','Right')):
        o[s+'s']=o['neck']+u(J('Neck'),J(m+'Arm'))*L['sh']/2
        o[s+'e']=o[s+'s']+u(J(m+'Arm'),J(m+'ForeArm'))*L['uarm']
        o[s+'w']=o[s+'e']+u(J(m+'ForeArm'),J(m+'Hand'))*L['farm']
        o[s+'h']=o[s+'w']+u(J(m+'Hand'),J(m+'HandMiddle1'))*L['hand']*.7
        o[s+'p']=o['hip']+u(J('Hips'),J(m+'UpLeg'))*L['hip']
        o[s+'k']=o[s+'p']+u(J(m+'UpLeg'),J(m+'Leg'))*L['thigh']
        o[s+'a']=o[s+'k']+u(J(m+'Leg'),J(m+'Foot'))*L['shank']
        o[s+'t']=o[s+'a']+u(J(m+'Foot'),J(m+'Toe_End'))*L['foot']*.9
    return o
def ve(img,o,goc,cx,nen,px):
    g=np.radians(goc)
    # truc dung = z (neu dau cao theo y thi doi)
    up=np.argmax(np.abs(o['head']-(o['La']+o['Ra'])/2)) if False else UP
    a,b=[i for i in range(3) if i!=up]
    def pr(v):
        x=v[a]*np.cos(g)+v[b]*np.sin(g); d=-v[a]*np.sin(g)+v[b]*np.cos(g); return np.array([x,v[up],d])
    q={k:pr(v) for k,v in o.items()}
    low=min(q[k][1] for k in ('Lt','Rt','La','Ra'))
    xy=lambda p:(cx+(p[0]-q['hip'][0])*px, nen-(p[1]-low)*px)
    def capsule(p,r0,r1,col):
        A=np.array(xy(p[0]));B=np.array(xy(p[1]));r0*=px;r1*=px
        d=B-A;n=np.array([-d[1],d[0]])/(np.linalg.norm(d)+1e-9)
        for pad,c in ((3,(40,40,40)),(0,col)):
            poly=np.int32([A+n*(r0+pad),B+n*(r1+pad),B-n*(r1+pad),A-n*(r0+pad)])
            cv2.fillConvexPoly(img,poly,c,cv2.LINE_AA);cv2.circle(img,tuple(np.int32(A)),int(r0+pad),c,-1,cv2.LINE_AA);cv2.circle(img,tuple(np.int32(B)),int(r1+pad),c,-1,cv2.LINE_AA)
    parts=[]
    for s in 'LR':
        col=(150,150,235) if s=='L' else (235,170,130)
        parts+=[((q[s+'p'],q[s+'k']),.098,.062,col),((q[s+'k'],q[s+'a']),.064,.040,col),((q[s+'a'],q[s+'t']),.045,.034,col),
                ((q[s+'s'],q[s+'e']),.062,.042,col),((q[s+'e'],q[s+'w']),.044,.028,col),((q[s+'w'],q[s+'h']),.035,.032,col)]
    ch=q['hip']+(q['neck']-q['hip'])*.72
    parts+=[((q['hip'],ch),.125,.150,(190,190,190)),((q['Ls'],q['Rs']),.075,.075,(190,190,190)),((ch,q['neck']),.14,.062,(190,190,190)),((q['Lp'],q['Rp']),.09,.09,(190,190,190))]
    hc=q['head']+(q['head']-q['neck'])/np.linalg.norm(q['head']-q['neck'])*.075
    parts+=[((q['neck'],q['head']),.060,.055,(190,190,190)),((q['head'],hc),.085,.105,(190,190,190))]
    for p,r0,r1,c in sorted(parts,key=lambda t:-(t[0][0][2]+t[0][1][2])): capsule(p,r0,r1,c)
W,Hh=1344,756
img=np.full((Hh,W,3),255,np.uint8)
specs=sys.argv[2:]
for i,s in enumerate(specs):
    t,f,goc=s.split(':'); N,P=nap(t)
    F=P[min(int(f),len(P)-1)]
    N2,P2=nap('Soccer_Idle'); F0=P2[0]; UP=int(np.argmax(np.abs(F0[N2.index('HeadTop_End')]-F0[N2.index('LeftFoot')])))
    ve(img,dung(N,F),float(goc),W*(i+.5)/len(specs),Hh-50,290)
cv2.imwrite(sys.argv[1],img)
