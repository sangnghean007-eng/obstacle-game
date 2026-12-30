"""phần vẽ bằng mã trên từng cảnh: tỉ số, số thang máy"""
import numpy as np,cv2
import sys; R=sys.modules.get("rap") or sys.modules["__main__"]
BB=None; BP=None; XB=(311,1106,71)
def ve(o,t,c,v,M,s):
    if c['clip'].startswith('d4d'):
        n=[q for a,q in R.T['floors'] if a<=t][-1:] or [20]; a=[a for a,q in R.T['floors'] if a<=t][-1:] or [t]; k=1+.35*(1-min(1,(t-a[0])/.12))
        x,y=c.get('man',[540,360]); p=M@np.float32([x,y,1]); R.dan(o,R.chu(str(n[0]),330,(255,60,45) if n[0]>15 else R.VANG,.05),p[0],p[1],k*M[0,0])
    if c['clip'].startswith('d3c') and v<.5:
        # bóng cuộn về phía ống kính, xoay, lớn dần rồi ra khỏi khung
        global BB
        if BB is None: import suaclip; BB=suaclip.bong('d3c',605,975,73)
        u=min(1,v/.42); e=u**1.35; x=907+(1010-907)*e-60*np.sin(np.pi*u); y=1460-1050*e; r=105+260*u**2.2; p=M@np.float32([x,y,1]); L=BB
        if v>.03:   # vệt nhòe ngắn theo đường bay
            for k,al in((.03,.18),(.015,.3)):
                w=max(0,v-k)/.42; f=w**1.35; q=M@np.float32([907+103*f-60*np.sin(np.pi*w),1460-1050*f,1]); R.dan(o,L,q[0],q[1],(105+260*w**2.2)/73*M[0,0],-w*200,al)
        R.dan(o,L,p[0],p[1],r/73*M[0,0],-u*200)
    if c['clip'].startswith('d2c') and v>.38:
        global BP
        if BP is None: import suaclip; BP=suaclip.bong('d2c',XB[0],XB[1],XB[2])
        u=min(1,(v-.38)/.17); L=BP
        q=u; p=M@np.float32([560-185*q,1730-195*q,1]); R.dan(o,L,p[0],p[1],(112+320*q**.6)/XB[2]*M[0,0],q*70)
def tren(o,t):
    g=R.g
    R.bien(o,t,g('rash')+.05,g('pen'),'0-0','1-0'); R.bien(o,t,g('bruno')+.05,g('truot'),'1-0','2-0')
