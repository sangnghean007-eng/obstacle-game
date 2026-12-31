import sys,cv2; sys.path.insert(0,'/tmp/khop'); sys.argv=['x']; import tach
a=cv2.imread('san/old-trafford-dem-mua-ngang.png')[330:790]; cv2.imwrite('ot4.png',tach.phong(a),[cv2.IMWRITE_PNG_COMPRESSION,1])
g=cv2.imread('san/gelsenkirchen-mai-dong.png')[640:1344]; cv2.imwrite('g4.png',tach.phong(g),[cv2.IMWRITE_PNG_COMPRESSION,1])
