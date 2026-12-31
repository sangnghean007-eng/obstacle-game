# python3 khan.py khan.png dai_khan_gia.png ra.png : đặt dải khán giả vẽ bằng code (khangia.js) vào tầng dưới
import sys,cv2,numpy as np
o=cv2.imread(sys.argv[1]); a=cv2.imread(sys.argv[2])[-929:].astype('f4'); 
def loidi(a,buoc,rong,cao):        # lối đi bậc thang xám, lan can có nét
    H,W=a.shape[:2]; I=(26,20,24)
    for x in range(buoc//2,W,buoc):
        ng=int(rong*.5); P=np.array([[x,0],[x+rong,0],[x+rong+ng,H],[x+ng-6,H]],'i4'); cv2.fillPoly(a,[P],(74,70,68),cv2.LINE_AA)
        for y in range(6,H,cao): d=int(ng*y/H); cv2.line(a,(x+d,y),(x+d+rong,y),(112,108,104),max(2,cao//6),cv2.LINE_AA); cv2.line(a,(x+d,y+cao//3),(x+d+rong,y+cao//3),(48,44,46),2,cv2.LINE_AA)
        for e in(0,1): q=(x+e*rong,0); r=(x+e*rong+ng,H); cv2.line(a,q,r,I,9,cv2.LINE_AA); cv2.line(a,q,r,(140,138,136),3,cv2.LINE_AA)
    return a
a=loidi(np.ascontiguousarray(a),1365,62,26)
f=np.clip((np.arange(929)-10)/30,0,1)[:,None,None]; dk=np.array([26.,20,24])
o[2067-26:2067]=(o[2067-26:2067]*np.linspace(1,0,26)[:,None,None]+dk*np.linspace(0,1,26)[:,None,None]); o[2067:2996]=dk*(1-f)+a*f; b=np.roll(cv2.resize(a[:880],(8192,600)),2700,1)*np.linspace(.6,.86,600)[:,None,None]; f=np.clip(np.arange(600)/24,0,1)[:,None,None]; o[1296:1896]=o[1296:1896]*(1-f)+b*f     # tầng trên
cv2.imwrite(sys.argv[3],o.clip(0,255).astype('u1'))
