# may quay cao cua tran that (45:49): do tu diem vach san, he 960x540; goc: tam khung thanh, X doc vach goi (duong=gan may), Y ra san, Z cao
import numpy as np,cv2
from scipy.optimize import least_squares
P=[((9.16,5.5,0),(556,317)),((9.16,0,0),(706,298)),((-9.16,5.5,0),(240,222)),((-9.16,0,0),(378,209)),((20.16,16.5,0),(430,452)),((20.16,0,0),(958,373)),((-3.66,0,0),(465,232)),((3.66,0,0),(600,268)),((-3.66,0,2.44),(465,157)),((3.66,0,2.44),(600,187)),((-34,0,0),(55,121))]
A=np.array([p[0] for p in P],float);B=np.array([p[1] for p in P],float)
def chieu(q,X):
    f,cx,cy,cz,a,b,c=q; R=cv2.Rodrigues(np.array([a,b,c]))[0]; Y=(np.asarray(X,float).reshape(-1,3)*[1,-1,1]-[cx,cy,cz])@R.T; return np.stack([f*Y[:,0]/Y[:,2]+480,f*Y[:,1]/Y[:,2]+270],1)
def nhin(cam,toi):
    z=np.array(toi)-cam; z/=np.linalg.norm(z); x=np.cross(z,[0,0,1.]); x/=np.linalg.norm(x); y=np.cross(z,x); return cv2.Rodrigues(np.array([x,y,z]))[0].ravel()
if __name__=='__main__':
    best=None
    for d in (45,60,80):
        for y in (20,35,50):
            c=np.array([d,-y,18.]); q0=np.r_[1500,c,nhin(c,(0,-8,0))]; r=least_squares(lambda q:(chieu(q,A)-B).ravel(),q0,x_scale=[100,10,10,5,.1,.1,.1],max_nfev=400)
            if best is None or r.cost<best.cost: best=r
    print(best.cost,best.x.round(3)); print(np.c_[B,chieu(best.x,A)].round(0)); np.save('/tmp/v8/may3d.npy',best.x)
