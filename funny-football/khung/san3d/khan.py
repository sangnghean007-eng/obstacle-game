# python3 khan.py khan.png dai_khan_gia.png ra.png : đặt dải khán giả vẽ bằng code (khangia.js) vào tầng dưới
import sys,cv2,numpy as np
o=cv2.imread(sys.argv[1]); a=cv2.imread(sys.argv[2])[-929:].astype('f4'); 
f=np.clip((np.arange(929)-10)/30,0,1)[:,None,None]; dk=np.array([26.,20,24])
o[2067-26:2067]=(o[2067-26:2067]*np.linspace(1,0,26)[:,None,None]+dk*np.linspace(0,1,26)[:,None,None]); o[2067:2996]=dk*(1-f)+a*f; cv2.imwrite(sys.argv[3],o)
