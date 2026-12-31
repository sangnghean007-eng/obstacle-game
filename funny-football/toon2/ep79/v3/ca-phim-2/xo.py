from cao import *
L=[]
for n in (2,6,10,14,17,19,22,25):
    a=khoa(F(n)); c=ota_clip(n); L.append(np.hstack([q[480:880,360:800,:3][:, ::-1] for q in (a,c)]))
cv2.imwrite('z.jpg',np.vstack([np.hstack(L[i:i+2]) for i in (0,2,4,6)]))
