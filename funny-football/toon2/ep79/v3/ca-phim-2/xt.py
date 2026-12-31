"""python3 xt.py nhan:a,b,c ... -> /tmp/anh/z.png khung cua canh theo nhan (khung thu a,b,c)"""
import sys,cv2,numpy as np
sys.argv,A=['phimca.py'],sys.argv[1:]
import phimca as p
from lich import NHAN
R=[]
for a in A:
    n,k=a.split(':'); i=NHAN.index(n); R+= [cv2.resize(np.asarray(p.khung(int(p.BD[i])+int(q))).astype(np.uint8),(270,480),interpolation=cv2.INTER_AREA) for q in k.split(',')]
m=int(__import__('os').environ.get('M',9)); R+=[np.zeros_like(R[0])]*(-len(R)%m); cv2.imwrite('/tmp/anh/z.png',np.vstack([np.hstack(R[i:i+m]) for i in range(0,len(R),m)]))
