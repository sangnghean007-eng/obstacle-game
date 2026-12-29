import sys
from mk2 import *; from ron import bo; from xuong import *
R=bo(L); C=[]; D=Do('Running_4',250,True); S=Do('Scissor_Kick',250)
for d,f in [(D,x) for x in (0,3,6,9,12,15,18)]+[(S,x) for x in(0,4,8,11,13,15,17)]:
    F=np.full((1700,1300,3),205,'f4'); r=R['chay']; J=r.khop(d.at(f),1.); r.ve(F,J,(620,850),1.); C.append(cv2.resize(F,(325,425),interpolation=cv2.INTER_AREA))
cv2.imwrite('t1.jpg',np.vstack([np.hstack(C[:7]),np.hstack(C[7:])]))
