import cv2,numpy as np,subprocess,sys
L=lambda c:list(np.load(f'/tmp/v8/seg{c}.npy')); K=[cv2.imread(f'/tmp/v8/dc{i}.png') for i in range(7)]
S=[('A',L('A')),('K',K),('B',L('B')[:10]),('E',L('E')[2:]),('D',L('D'))]; F=[f for _,s in S for f in s]
p=subprocess.Popen('ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 15 -pix_fmt yuv420p -movflags +faststart /tmp/v8/moc5-nhap.mp4'.split(),stdin=subprocess.PIPE)
for f in F: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); r=[]
for i,f in enumerate(F): q=cv2.resize(f,(216,384),interpolation=cv2.INTER_AREA); cv2.putText(q,str(i),(5,20),0,.55,(255,255,255),2); r.append(q)
while len(r)%12: r.append(r[0]*0)
cv2.imwrite('/tmp/v8/moc5-dai.jpg',np.vstack([np.hstack(r[i:i+12]) for i in range(0,len(r),12)]),[1,90]); print([(n,len(s)) for n,s in S],len(F))
