# python3 khan.py khan.png dai_khan_gia.png ra.png : đặt dải khán giả vẽ bằng code (khangia.js) vào tầng dưới
import sys,cv2,numpy as np
o=cv2.imread(sys.argv[1]); a=cv2.imread(sys.argv[2])[-929:].astype('f4'); g=a.mean(2,keepdims=True); a=(g+(a-g)*.86)*.86+np.array([14,10,12.])
f=np.clip((np.arange(929)-10)/30,0,1)[:,None,None]; dk=np.array([26.,20,24])
for x0 in range(0,8192,2560):
    for y in range(130,929,38):
        d=a[y:y+30,x0:x0+78]
        if d.size and d.std()<16: c=.35+.65*y/929; a[y:y+30,x0:x0+78]=np.array([58,62,70])*c; a[y:y+5,x0:x0+78]=np.array([70,150,175])*c
o[2067-26:2067]=(o[2067-26:2067]*np.linspace(1,0,26)[:,None,None]+dk*np.linspace(0,1,26)[:,None,None]); o[2067:2996]=dk*(1-f)+a*f; cv2.imwrite(sys.argv[3],o)
