import cv2,numpy as np,sys
# python3 xemt.py thu_muc y0 y1 x0 x1 w khung...
d,y0,y1,x0,x1,w=sys.argv[1],*map(int,sys.argv[2:7]); r=[]
for j in map(int,sys.argv[7].split(',')):
    q=cv2.imread(f'{d}/{j:03d}.jpg')[y0:y1,x0:x1]; q=cv2.resize(q,(w,(y1-y0)*w//(x1-x0)),interpolation=3); cv2.putText(q,str(j),(4,18),0,.55,(255,255,255),2); r.append(q)
n=1920//w
while len(r)%n: r.append(r[0]*0)
cv2.imwrite(sys.argv[8] if len(sys.argv)>8 else 'z.jpg',np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]),[1,90])
