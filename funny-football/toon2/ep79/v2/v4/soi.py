import sys; from mk3 import *
def cua(i,ai,w,dy=0,dx=0):
    t=i/30; P,p=dict(ron=(lambda t:ron_at(t),1.),koul=(lambda t:tai(PK,t),1.),dong=(lambda t:tai(PD_,t),PD),bou=(lambda t:tai(PB,t)+[-175*float(ss(1.95,2.42,t)),0],PG))[ai]; O=P(t)+np.array([troi(t,p)+(290 if ai=='dong' and t>3.3 else 0),0.]); z=ek(t,((0,.98),(1.4,1.0),(1.95,.985),(2.15,.985),(2.45,1.03),(2.8,1.03),(3.7,1.08))); cx=ek(t,((0,850),(1.3,860),(1.6,872),(1.98,965),(2.1,965),(2.4,880),(2.6,852),(2.8,750),(3.7,830)))+OX0-100; cy=ek(t,((0,1480),(1.35,1440),(2.05,1180),(2.3,1220),(2.7,1480),(3.7,1540))); s=.75*z; cx=np.clip(cx,540/s,1640-540/s); cy=np.clip(cy,960/s,2560-960/s); h=w//2; return int(np.clip(540+(O[0]-cx)*s+dx,h,1080-h)),int(np.clip(960+(O[1]-cy)*s+dy,h,1920-h))
def tam(ra,V,cot=4,co=480):
    with Pool(4) as p: Q=p.map(anh,[v[1] for v in V])
    a=[]
    for v,q in zip(V,Q):
        w=v[2]; h=w//2; x,y=cua(v[1],v[0],w,*v[3:]) ; c=cv2.resize(q[y-h:y+h,x-h:x+h],(co,co)); cv2.putText(c,f'{v[1]/30:.2f}',(5,25),0,.8,(255,255,255),2); a.append(c)
    while len(a)%cot: a.append(np.zeros_like(a[0]))
    cv2.imwrite(ra,np.vstack([np.hstack(a[j:j+cot]) for j in range(0,len(a),cot)]))
if __name__=='__main__': tam('z1.jpg',[('ron',i,540,-250) for i in(3,10,18,30,40,46,51,55)]+[('koul',i,420,-330) for i in(0,51,58,65,71,78)]+[('bou',i,360,-60) for i in(10,45,78)]+[('dong',i,420,-130) for i in(40,103,110)])
