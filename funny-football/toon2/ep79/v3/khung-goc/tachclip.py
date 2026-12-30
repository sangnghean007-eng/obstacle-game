# tach clip Canva: python3 tachclip.py t1 -> t1/NNN.jpg (chi khung that 24/giay), in cho cat canh
import sys,os,cv2,numpy as np
n=sys.argv[1]; os.makedirs(n,exist_ok=True); c=cv2.VideoCapture(n+'.mp4'); k=j=0; t=None; Rn=lambda n:5*(n//4)+(0,2,3,4)[n%4]
while 1:
    r,f=c.read()
    if not r: break
    if k==Rn(j):
        s=cv2.resize(f,(54,96),interpolation=3).astype(float); d=0 if t is None else np.abs(s-t).mean(); t=s
        if d>22: print(j,round(d,1),end=' | ')
        cv2.imwrite(f'{n}/{j:03d}.jpg',f,[1,97]); j+=1
    k+=1
print('tong',k,j)
