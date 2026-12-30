from chay import *
R=[]
for t,L in (('VB',[(5,3),(5,4),(6,4),(16,6),(16,7),(17,8),(18,8),(4,2)]),('VI',[(2,2),(2,4),(3,4),(3,3),(5,5),(6,1),(16,1),(15,1)])):
    m=Man(t)
    for n,i in L: b=flat(m.bend(i,m.at(n/24*3.4)))[60:1260,330:1230].copy(); cv2.putText(b,f'{t}{n}<{i}>',(10,50),0,1.6,(255,255,255),3); R.append(b)
cv2.imwrite('z.jpg',cv2.resize(np.vstack([np.hstack(R[:8]),np.hstack(R[8:])]),None,fx=.275,fy=.275,interpolation=3))
