# một lần: tách bóng, bỏ ám xanh ngọc còn ở viền, mặt Pochettino
from PIL import Image;import numpy as np,cv2
C='/mnt/project-files/mu-sunderland/sau-tran/cat/'
im=np.asarray(Image.open(C+'hull-danh-dau_2.png')).copy();h,w=im.shape[:2];Y,X=np.mgrid[0:h,0:w]
d=np.hypot(X-632,Y-82.5);a=np.clip(80.5-d,0,1);b=im.copy();b[...,3]=(b[...,3]*a).astype(np.uint8);Image.fromarray(b[1:165,550:714]).save(C+'bong.png')
o=im.copy();o[...,3]=(o[...,3]*np.clip(d-81,0,1)).astype(np.uint8);Image.fromarray(o).save(C+'hull-danh-dau_2b.png')
