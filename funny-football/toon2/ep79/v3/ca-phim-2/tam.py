import subprocess,numpy as np,cv2,sys
f='/tmp/v8/clip/cu-moc-1.mp4'
r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout; S=np.frombuffer(r,np.uint8).reshape(-1,1920,1080,3); np.save('/tmp/v8/clip/S.npy',S); print(S.shape)
def to(L,crop,w,n,ra):
    x0,y0,x1,y1=crop; k=[]
    for i in L:
        q=cv2.resize(S[i][y0:y1,x0:x1],(w,int(w*(y1-y0)/(x1-x0))),interpolation=cv2.INTER_AREA).copy(); cv2.putText(q,str(i),(4,22),0,.7,(255,255,0),2); k.append(q)
    while len(k)%n: k.append(np.zeros_like(k[0]))
    cv2.imwrite(ra,cv2.cvtColor(np.vstack([np.hstack(k[i:i+n]) for i in range(0,len(k),n)]),cv2.COLOR_RGB2BGR))
to(range(116,140,2),(0,0,1080,1920),240,12,'b.jpg')
to(range(238,286,4),(200,500,900,1100),300,6,'c.jpg')
to(range(352,412,6),(0,150,1080,700),380,5,'d.jpg')
