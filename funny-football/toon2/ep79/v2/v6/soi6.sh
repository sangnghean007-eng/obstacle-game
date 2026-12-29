# phóng to từng người: soi6.sh t1 t2 ...
python3 - "$@" <<'P'
import sys; ts=[float(x) for x in sys.argv[1:]]; sys.argv=['x']
from mk6 import *
with Pool(4) as p: Q=p.map(anh4,[round(t*30)-BO for t in ts])
Q=[q[560:1680] for q in Q]; Q=[cv2.resize(q,(660,684),interpolation=cv2.INTER_AREA) for q in Q]
cv2.imwrite('z.jpg',np.vstack([np.hstack(Q[i:i+3]) for i in range(0,len(Q),3)]))
P
