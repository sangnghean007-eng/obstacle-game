import cv2,numpy as np,sys
from cutall import curls
N={'m_kick':('6',1),'c_calm':('4',1),'c_dive':('4',3),'c_sit':('4',8),'l_sing':('8',3),'dante':('8',1)}
P=8
for n,(s,i) in N.items():
    R=cv2.imread(f'r{s}.png',-1); k,l,st,_=cv2.connectedComponentsWithStats((R[...,3]>40).astype(np.uint8)); x,y,w,h=st[i][:4]
    m=cv2.dilate((l==i).astype(np.uint8),np.ones((3,3)))>0; R[~m,3]=0; y0,x0=max(0,y-P),max(0,x-P); q=R[y0:y+h+P,x0:x+w+P].copy()
    if n=='l_sing': curls(q[:530,:]) 
    if n=='dante': curls(q[:480,:])
    cv2.imwrite(f'f2/{n}.png',q); H,W=q.shape[:2]; a=q[...,3:]/255.; v=(q[...,:3]*a+np.array([60,170,40])*(1-a)).astype(np.uint8)
    for t in range(0,max(H,W),100):
        cv2.line(v,(t,0),(t,H),(255,0,255),1); cv2.line(v,(0,t),(W,t),(255,0,255),1); cv2.putText(v,str(t),(t+2,12),0,.45,(0,0,0),1); cv2.putText(v,str(t),(2,t+12),0,.45,(0,0,0),1)
    cv2.imwrite(f'f2/{n}_g.jpg',v); print(n,W,H)
