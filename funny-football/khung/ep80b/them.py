"""phần vẽ bằng mã trên từng cảnh: tỉ số, số thang máy"""
import numpy as np,cv2
import rap as R
def ve(o,t,c,v,M,s):
    if c['clip'].startswith('d4d'):
        n=[q for a,q in R.T['floors'] if a<=t][-1:] or [20]; a=[a for a,q in R.T['floors'] if a<=t][-1:] or [t]; k=1+.35*(1-min(1,(t-a[0])/.12))
        x,y=c.get('man',[540,360]); p=M@np.float32([x,y,1]); R.dan(o,R.chu(str(n[0]),330,(255,60,45) if n[0]>15 else R.VANG,.05),p[0],p[1],k*M[0,0])
def tren(o,t):
    g=R.g
    R.bien(o,t,g('rash')+.05,g('pen'),'0-0','1-0'); R.bien(o,t,g('bruno')+.05,g('dau'),'1-0','2-0')
