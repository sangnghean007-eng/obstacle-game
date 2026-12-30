from dau import *
import dau
PH=dict(VI={2:0,3:.3,4:.64,5:1.1,6:1.7,7:1.95,8:2.2,1:2.8})
def go(t,out,ids,LS,SH,HK,dy):
    m=Runner(t); h=HD[t]; at0=m.at0
    def at(d):
        o=at0(d); o=dict(o); o['L']=o['L']*LS
        for k in ('Nsh','Fsh'): v=np.array(o[k],float); v[1]*=LS; v[0]*=SH; o[k]=v
        for k in ('Nua','Fua'): v=np.array(o[k],float); v[1]*=1.06; o[k]=v
        return o
    m.at=at; print(t,[(i,round(float(x)%3.4,2)) for i,x in zip(m.o,m.X)])
    G=[]
    for i in ids:
        x=PH.get(t,{}).get(i,float(m.X[list(m.o).index(i)])); o=m.at(x); f=m.close(m.bend(i,o)); q=fk(o); nx,ny=q['T1']; im,(px,py),k=m.sp[1]; k=k/2*HK; a=o['a']*.55; c,s=np.cos(a)*k,np.sin(a)*k; X,Y=nx-4,ny+dy
        Mx=np.float32([[c,-s,X-c*px+s*py],[s,c,Y-s*px-c*py]]); b=cv2.warpAffine(cv2.GaussianBlur(im,(0,0),1.6),Mx,(CW,CH),flags=cv2.INTER_LINEAR); f=b+f*(1-b[...,3:]/255); G.append(f[40:1260,250:1290])
    z=np.hstack(G); bg=np.array([130,128,0]); z=(z[...,:3]+bg*(1-z[...,3:]/255)).clip(0,255).astype('u1'); cv2.imwrite(out,cv2.copyMakeBorder(cv2.resize(z,(1920,int(z.shape[0]*1920/z.shape[1])),interpolation=3),260,257,0,0,cv2.BORDER_CONSTANT,value=(130,128,0)))
if __name__=='__main__':
    for t,L,S,H,dy in (('VI',1.13,1.12,.90,14),('VB',1.02,1.0,1.0,0)):
        m=Runner(t); o=[i for _,i in sorted((float(x)%3.4,i) for i,x in zip(m.o,m.X))]
        go(t,f'/tmp/g_{t}a.png',o[::2],L,S,H,dy); go(t,f'/tmp/g_{t}b.png',o[1::2],L,S,H,dy)
