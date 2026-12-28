"""Bounou, 37: the store's grey keeper (S32) in his colours, with a full short beard. C1 shirt, C2 sleeves and sides, C3 number."""
from ao import *; from khau import lum,_depth,_near
C1,C2,C3,CT=np.array([52,176,92.]),np.array([24,92,54.]),(250,250,250),np.array([52,176,92.])          # set from a photo of the final
FACE={0:(575,175,130),1:None}                                                      
NUM={0:(575,480,190,0),1:(372,455,150,30),2:(640,475,150,14),3:(395,530,150,0),4:(960,420,120,-28),5:(690,500,170,0)}
def bono(i):
    a=rd(f'S32_{i}'); q_=a[...,:3].astype(int); a[cv2.dilate(((q_[...,2]>q_[...,0]+16)&(q_[...,2]>185)&(a[...,3]>0)).astype('u1'),np.ones((5,5)))>0,3]=0; h,w=a.shape[:2]; Y,X=np.mgrid[:h,:w]; c=a[...,:3].astype(int); L=lum(a); d=_depth(a); sat=c.max(2)-c.min(2)
    br=(c[...,0]>c[...,2]+28)&(c[...,0]<215)&(c[...,1]<130)&(sat>35)                                   # the old crest, reddish brown
    o=a[...,:3].astype(float); hd=np.zeros((h,w),bool); hx={0:(455,0,695,228),1:(40,0,325,240),2:(580,0,820,215),3:(170,0,440,290),4:(980,0,1240,155),5:(530,0,770,285)}[i]; hd[hx[1]:hx[3],hx[0]:hx[2]]=1
    grey=(sat<26)&(L>105)&(L<232)&(c[...,2]>=c[...,0]-3); dark=(sat<30)&(L>30)&(L<=105)&~hd&(d>7)
    boot={0:Y>.88*h,1:X>.86*w,2:Y>.81*h,3:Y>.79*h,4:X<.15*w,5:Y>.91*h}[i]
    dark2=cv2.morphologyEx((dark&~boot).astype('u1'),cv2.MORPH_OPEN,np.ones((13,13)))>0; dark=cv2.dilate(dark2.astype('u1'),np.ones((9,9)))>0; dark&=(L>28)&(L<112)&(sat<34)&~hd&~boot
    old=np.zeros((h,w),'u1')
    crest=cv2.dilate(cv2.morphologyEx((br&~hd&~boot).astype('u1'),cv2.MORPH_OPEN,np.ones((3,3))),np.ones((15,15)))>0; sk=(c[...,0]-c[...,2]>45)&(c[...,0]>190)&(c[...,1]>118); crest&=~sk
    m=grey; o[m]=(C1*np.clip(.32+.68*L/168.,.55,1.08)[...,None])[m]; m=dark; o[m]=(C2*np.clip(.4+.6*L/60.,.7,1.3)[...,None])[m]
    for x,y,r_ in {0:[(660,400,62),(396,636,42),(756,623,46)],1:[(373,348,62),(615,653,46),(676,390,52)],2:[(702,404,62),(492,625,52)],3:[(450,441,62),(296,935,56)],4:[(1083,418,52),(539,485,46),(668,666,52)],5:[(763,417,62),(556,882,48),(830,855,52)]}[i]:
        m=(np.hypot(X-x,Y-y)<r_)&(d>13)&~((c[...,0]>175)&(c[...,1]>112)&(sat>45)); o[m]=C1
    x,y,z,r=NUM[i]; k=np.zeros((h,w),'u1'); cv2.ellipse(k,(x,y),(int(z*.42),int(z*.5)),r,0,360,1,-1); k=(k>0)&(L<100)&(sat<40); o[cv2.dilate(k.astype('u1'),np.ones((11,11)))>0]=C1
    J={0:(460,175,692,322),1:(120,170,330,318),2:(640,165,830,325),3:(205,185,470,372),4:(1060,95,1250,190),5:(560,205,770,372)}[i]; j=np.zeros((h,w),bool); j[J[1]:J[3],J[0]:J[2]]=1
    ne=j&grey&(Y<{0:305,1:322,2:325,3:350,4:190,5:340}[i]); o[ne]=(150,100,76); st=j&(sat>14)&(sat<82)&(L>95)&(L<182)&(c[...,0]>c[...,2]); st=cv2.morphologyEx(st.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5))); st=cv2.morphologyEx(st,cv2.MORPH_CLOSE,np.ones((7,7)))>0; o[st&(L>60)]=(44,34,32)
    b=a.copy(); b[...,:3]=np.clip(o,0,255).astype('u1'); return b
if __name__=='__main__':
    L=[]
    for i in range(6):
        a=bono(i); cv2.imwrite(f'cut/B{i}.png',a[...,[2,1,0,3]]); m=a[...,3:]/255.; q=(a[...,:3]*m+np.array([150,170,200])*(1-m)).astype('u1').copy()
        for j in range(0,max(q.shape),200): cv2.line(q,(j,0),(j,q.shape[0]),(0,0,0),1); cv2.line(q,(0,j),(q.shape[1],j),(0,0,0),1)
        k=620/max(q.shape); q=cv2.resize(q,None,fx=k,fy=k,interpolation=3); z=np.zeros((620,620,3),'u1'); z[:q.shape[0],:q.shape[1]]=q; L.append(z)
    cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(L[:3]),np.hstack(L[3:])])[...,::-1])
