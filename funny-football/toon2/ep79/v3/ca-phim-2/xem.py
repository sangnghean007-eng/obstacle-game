import cv2,numpy as np,sys
# python3 xem.py out d/ten:x0,y0,s ...
R=[]
for q in sys.argv[2:]:
    n,b=q.split(':') if ':' in q else (q,''); i=cv2.imread(n+'.png')
    if b:
        x,y,s=map(int,b.split(',')); i=i[y:y+s,x:x+s]; i=cv2.copyMakeBorder(i,0,s-i.shape[0],0,s-i.shape[1],0); i=cv2.resize(i,(500,500),interpolation=2)
        for k in range(5): cv2.putText(i,str(x+k*s//5),(k*100,12),0,.4,(0,255,255),1); cv2.putText(i,str(y+k*s//5),(0,k*100+12),0,.4,(0,255,255),1)
    else: i=cv2.resize(i,(500,889))
    R.append(i)
h=max(i.shape[0] for i in R); rows=[]
for k in range(0,len(R),4): 
    r=[cv2.copyMakeBorder(i,0,max(j.shape[0] for j in R[k:k+4])-i.shape[0],0,0,0) for i in R[k:k+4]]; r+= [np.zeros_like(r[0])]*(4-len(r)); rows.append(np.hstack(r))
cv2.imwrite(sys.argv[1],np.vstack(rows))
