import numpy as np,cv2; from scipy.optimize import least_squares; from san import San
a=cv2.imread('/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nen/4e-ban-2.png')
obs=[(60,1100.6,0),(560,1096.5,0),(1060,1092.5,0),(60,1254.5,5.5),(560,1248.6,5.5),(1060,1242.7,5.5)]
def res(p):
    s=San((p[0],p[1],1.3),(p[2],0,p[3]),p[4]); r=[]
    for x,y,Y in obs: P=s.diem((-3,Y,0));Q=s.diem((3,Y,0)); r.append(P[1]+(Q[1]-P[1])*(x-P[0])/(Q[0]-P[0])-y)
    return r+[s.diem((3.72,0,1.2))[0]-3,s.diem((0,0,2.5))[1]-470]
b=min((least_squares(res,[x1,y0,x0,.6,25]) for y0 in(15,18) for x1 in(-1,1.6,3) for x0 in (0,1.6)),key=lambda q:q.cost); print(b.x,b.cost)
for q in [b.x,np.round(b.x,1)]: print(np.round(res(q),1))
s=San((b.x[0],b.x[1],1.3),(b.x[2],0,b.x[3]),b.x[4]); np.save('cam.npy',b.x); v=s.ve()[...,::-1]; cv2.imwrite('z.jpg',np.hstack([a,v,cv2.absdiff(a,v)])[:1300:2,::2])
