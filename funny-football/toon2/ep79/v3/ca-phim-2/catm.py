# cat to Gemini 4 cot -> khung 1080x1920 (cot bi ep ngang, keo lai 9:16)
import cv2,numpy as np,sys
def cat(f,ten):
    a=cv2.imread(f); H,W=a.shape[:2]; m=a.min(2).astype(float); w=np.percentile(m,3,axis=0); x=np.where(w>205)[0]; vs=[]
    for i in x:
        if not vs or i-vs[-1][-1]>6: vs.append([i])
        else: vs[-1].append(i)
    vs=[v for v in vs if len(v)>3 and W*.15<v[0]<W*.85]; print(f[-24:],W,H,[(v[0],v[-1]) for v in vs]); c=[0]+[t for v in vs for t in (v[0]-3,v[-1]+4)]+[W]
    for i,n in enumerate(ten):
        x0,x1=c[2*i],c[2*i+1]
        if n: cv2.imwrite('m/%s.png'%n,cv2.resize(a[:,x0:x1],(1080,1920),interpolation=cv2.INTER_CUBIC))
if __name__=='__main__': cat(sys.argv[1],sys.argv[2].split(','))
