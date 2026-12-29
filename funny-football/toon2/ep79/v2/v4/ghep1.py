import cv2,numpy as np
S=1.225; GX,GY=1026,2075  # phóng ba người quanh điểm chân
OX,OY=850,2140            # điểm chân trên khung 1440
def L(n): z=np.load(f'L_{n}.npz'); return z['im'].astype('f4'),z['a'].astype('f4')/255,z['o']
def dat(F,im,a,o,s,g,t,H=2559,W=1440):
    A=np.float32([[s,0,(o[0]-g[0])*s+t[0]],[0,s,(o[1]-g[1])*s+t[1]]]); p=cv2.warpAffine(np.dstack([im*a[...,None],a]),A,(W,H),flags=cv2.INTER_CUBIC); q=np.clip(p[...,3:],0,1); F[:]=F*(1-q)+np.clip(p[...,:3],0,255*q); return q[...,0]
def so19():
    M=cv2.imread('/tmp/v3/M1.png'); a=cv2.imread('a_19.png',0).astype('f4')/255; b=(30,1190,200,1520); c=M[b[1]:b[3],b[0]:b[2]].copy(); a=a[b[1]:b[3],b[0]:b[2]]; a[a<.35]=0
    n,l,st,_=cv2.connectedComponentsWithStats((a>.35).astype('u1')); a=a*(l==1+np.argmax(st[1:,4])); a[1230-1190:1300-1190,60-30:78-30]*=(cv2.cvtColor(c,cv2.COLOR_BGR2HSV)[40:110,30:48,1]>110)
    hb=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); Y,X=np.mgrid[0:c.shape[0],0:c.shape[1]]; ln=((abs(Y+1190-1252)<7)&(X+30<104)&(hb[...,1]<150))|((abs(X+30-66)<7)&(Y+1190<1290)&(hb[...,1]<150)); a[cv2.dilate(ln.astype('u1'),np.ones((3,3)))>0]=0; n,l,st,_=cv2.connectedComponentsWithStats((a>.35).astype('u1')); a=a*(l==1+np.argmax(st[1:,4]))
    h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV).astype('f4'); y=np.mgrid[0:c.shape[0],0:c.shape[1]][0]+1190; q=((y>1352)&(y<1424)&(a>.4)&(h[...,0]>95)&(h[...,0]<130)&(h[...,1]>90)).astype('f4'); q=cv2.GaussianBlur(cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((5,5))),(0,0),.7)[...,None]
    v=c.max(2,keepdims=True).astype('f4'); v=np.clip((v-14)/62,0,1.05); c=c*(1-q)+np.clip(np.array([12,150,205])*(.35+.72*v),0,255)*q; a=np.clip((cv2.GaussianBlur(a,(0,0),1.1)-.35)*2.2,0,1); return c.astype('f4'),a,(b[0],b[1])
def bong(H=2559,W=1440):
    """bóng đổ về phía máy, tỏa ra như hai giàn đèn"""
    B=np.zeros((H,W),'f4')
    f=lambda x,y:((x-GX)*S+OX,(y-GY)*S+OY)
    for n,cs,w in (('R',((688,2005),(902,2060)),64),('M',((1036,2000),(1160,2045)),52),('P',((1296,2000),(1410,2052)),52)):
        for i,(x,y) in enumerate(cs):
            x0,y0=f(x,y); dx=(x0-760)*.55; m=np.zeros((H,W),'f4'); P=np.int32([(x0-w*.8,y0-12),(x0+w*.8,y0-12),(x0+dx+w*2.0,H+20),(x0+dx-w*2.0,H+20)]); cv2.fillPoly(m,[P],1.,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),11); B=np.maximum(B,m)
            c=np.zeros((H,W),'f4'); cv2.ellipse(c,(int(x0),int(y0+4)),(int(w*1.6),20),0,0,360,1.,-1,cv2.LINE_AA); B=np.maximum(B,cv2.GaussianBlur(c,(0,0),9)*1.15)
    return np.clip(B,0,1.15)
if __name__=='__main__':
    F=cv2.imread('nen1.png').astype('f4'); im,a,o=so19(); bs=np.zeros(F.shape[:2],'f4'); cv2.ellipse(bs,(118,1572),(95,11),0,0,360,.6,-1); F*=1-cv2.GaussianBlur(bs,(0,0),6)[...,None]
    dat(F,im,a,o,1.62,(110,1505),(120,1570)); F*=1-.62*bong()[...,None]
    for n in 'PMR': dat(F,*L(n),S,(GX,GY),(OX,OY))
    F=F.astype('u1'); cv2.imwrite('A1.png',F); cv2.imwrite('z.jpg',cv2.resize(F,None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA)); r=lambda x: cv2.resize(x,(760,760),interpolation=cv2.INTER_CUBIC); cv2.imwrite('z2.jpg',np.vstack([np.hstack([r(F[1050:1610,0:560]),r(F[1050:1430,1060:1440])]),np.hstack([r(F[1500:1880,1060:1440]),r(F[1860:2240,1060:1440])])]))
