import sys,cv2; sys.path.insert(0,'/tmp/khop'); sys.argv=['x']; import tach
a=cv2.imread('/tmp/mau/mau-bruno.png'); u=tach.phong(a); cv2.imwrite('u2.png',cv2.resize(u,(2160,3840),interpolation=cv2.INTER_AREA))
