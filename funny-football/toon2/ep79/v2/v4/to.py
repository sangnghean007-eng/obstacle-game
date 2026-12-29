import sys; from mk3 import *
ts=[float(x) for x in sys.argv[1:]]
with Pool(4) as p: Q=p.map(anh,[round(x*30) for x in ts],chunksize=1)
cv2.imwrite('o.jpg',np.hstack([cv2.resize(q[560:1700],None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA) for q in Q]))
