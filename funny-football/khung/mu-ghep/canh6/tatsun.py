# đổi tất đen, giày đen của hậu vệ bật nhảy thành tất nâu cát, giày vàng chanh cho khớp hai dáng kia
import cv2,numpy as np
N='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nhan-vat/roi/'
a=cv2.imread(N+'sunderland-canh6_2.png',-1); r=a[...,:3].astype(np.float32); al=a[...,3]>0; hsv=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2HSV); skin=(hsv[...,0]<25)&(hsv[...,1]>50)&(hsv[...,2]>120)
def P(*p): m=np.zeros(al.shape,np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],1); return (m>0)&al&~skin
tat=P((150,560),(207,600),(190,650),(150,708),(100,702),(118,640))|P((262,580),(335,600),(310,640),(250,700),(208,678),(245,630))
giay=P((85,703),(152,710),(150,809),(80,809))|P((190,672),(262,704),(262,809),(190,760)); giay&=~tat
v=r.max(2)
def to(m,c,lo,hi):
    k=np.clip((v-lo)/(hi-lo),0,1)[...,None]; k=.72+.28*k; net=np.clip((v-22)/16,0,1)[...,None]; q=np.array(c,np.float32)*k; r[m]=(q*net+np.array((18,16,18))*(1-net))[m]
to(tat,(78,120,168),40,80); to(giay,(72,226,216),40,95)
for(x,y,g)in((158,632,28),(268,640,35)):                    # hai vạch chữ V xanh
    for d in(0,17):
        p=np.array([(-20,-7),(0,8),(20,-7)],float)+(0,d); c,s=np.cos(np.radians(g)),np.sin(np.radians(g)); p=(p@np.array(((c,s),(-s,c))))+(x,y); L=np.zeros(al.shape,np.uint8); cv2.polylines(L,[np.int32(p*8)],False,255,7,cv2.LINE_AA,3); k=(L/255.*tat)[...,None]; r=r*(1-k)+np.array((78,52,36))*k
o=a.copy(); o[...,:3]=r.clip(0,255); cv2.imwrite(N+'sunderland-canh6_2.png',o)
