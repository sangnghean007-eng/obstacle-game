import sys
from mk2 import *; from ron import bo; from xuong import *
R=bo(L); C=[]; D=Do('Running_4',250,True); S=Do('Scissor_Kick',250)
for d,n,k,f in [(D,'chay',1.,x) for x in (0,5,10,15)]+[(S,'chay',1.,x) for x in(11,15,18)]+[(S,'moc',.82,x) for x in(17,19,21,23,25,27,29)]+[(S,'roi',.93,x) for x in(29,31,33,35,37,39,41)]:
    F=np.full((1700,1500,3),205,'f4'); r=R[n]; J=r.khop(d.at(f),k); r.ve(F,J,(750,900),k); F=cv2.resize(F,(375,425),interpolation=cv2.INTER_AREA).astype('u1'); cv2.putText(F,f'{n}{f}',(4,16),0,.5,(0,0,255),1); C.append(F)
cv2.imwrite('t1.jpg',np.vstack([np.hstack(C[i:i+7]) for i in(0,7,14)]))
