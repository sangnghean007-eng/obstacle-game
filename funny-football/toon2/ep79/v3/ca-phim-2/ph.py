import canh_moc as c,cv2,sys,numpy as np
L=[cv2.resize(c.anh(float(t)),(470,836),interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]
while len(L)%4: L.append(L[0]*0)
cv2.imwrite(sys.argv[1],cv2.cvtColor(np.vstack([np.hstack(L[k:k+4]) for k in range(0,len(L),4)]),cv2.COLOR_RGB2BGR))
