from inchung import *
s=Tam('m10moi.jpg'); d=s.dat; N=lambda t,m=W:chuanh(t,90,m); XB=(30,70,150); V='vang'; K=s.K
def co_(x0,y0,x1,y1,P=None,mo=0):
    """xoa vach trang tren co: chi diem sang, lap tu co ngay tren va duoi"""
    q=s.vung(x0,y0,x1,y1); c=s.o[q]; h=cv2.cvtColor(c.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); nen=cv2.medianBlur(h[...,2],61).astype(np.float32); m=((h[...,1]<150)&(h[...,2]>nen+7)&(h[...,0]>22)&(h[...,0]<100)).astype(np.uint8)
    if P is not None: z=np.zeros(m.shape,np.uint8); cv2.fillPoly(z,[np.int32((np.float32(P)-[x0,y0])*K)],1); m*=z
    fg=(((h[...,0]<31)|(h[...,0]>170))&(h[...,1]>95)&(h[...,2]>70)); fg=cv2.morphologyEx(cv2.morphologyEx(fg.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((7,7))); fg=cv2.dilate(fg,np.ones((7,7))); m=cv2.dilate(m,np.ones((9,9)))*(1-fg); cc=c.clip(0,255).astype(np.uint8).copy(); xa=cv2.GaussianBlur(c*(1-np.maximum(fg,m))[...,None],(0,0),25)/np.maximum(cv2.GaussianBlur((1-np.maximum(fg,m)).astype(np.float32),(0,0),25)[...,None],1e-3); cc[fg>0]=xa[fg>0].clip(0,255).astype(np.uint8); b=cv2.inpaint(cc,m,7,cv2.INPAINT_TELEA).astype(np.float32); r=np.random.default_rng(4); b+=cv2.GaussianBlur(r.normal(0,30,m.shape).astype(np.float32),(0,0),1.6)[...,None]; f=(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)*(1-fg))[...,None]; s.o[q]=c*(1-f)+b*f
# A Ronaldo dang tay
d(KF,199,438,74,0,V); d(HH,229,407,20,0,V); d(NK,170,409,18,0,V); d(AR,198,415,26,0,V,alp=.85); d(N('7',XB),166,600,8,0,V); d(HH,167,613,8,0,V); d(KF,63,519,30,0,V); d(HH,75,504,8,0,V); d(KF,341,522,30,0,V); d(HH,354,507,8,0,V)
s.tocsam([(45,436),(78,436),(78,458),(45,458)])
# B Al-Hassan sut, may cao phia sau: bo vach 16,5m va cung tron vi bong dat o cham phat den
co_(408,520,792,615,[(408,536),(792,536),(792,602),(408,602)]); co_(588,468,614,484)
d(N('AL-HASSAN',XB),536,541,44,6,V); d(N('19',XB),537,564,28,6,V); d(N('SAVVY'),604,362,22,0,'den')
cv2.ellipse(s.o,(int(678*K),int(751*K)),(int(23*K),int(6*K)),0,0,360,(214,226,222),-1,cv2.LINE_AA); z=s.vung(560,700,672,775); g=s.G[z]; hm=(cv2.inRange(cv2.cvtColor(g.astype(np.uint8),cv2.COLOR_BGR2HSV),(30,60,20),(85,256,256))==0).astype(np.float32); hm=cv2.GaussianBlur(hm,(0,0),.7)[...,None]; s.o[z]=s.o[z]*(1-hm)+g*hm
d(BG,667,733,2*21.5)
# D chan cham bong
P1=[(1212,725),(1310,725),(1310,768),(1212,768)]; co_(1212,722,1600,770,P1); co_(1212,722,1600,770,[(1462,722),(1600,722),(1600,770),(1462,770)])
q=s.vung(1212,700,1600,772); h=cv2.cvtColor(s.o[q].clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); p=np.zeros(h.shape[:2],np.uint8); cv2.fillPoly(p,[np.int32((np.float32([(1452,730),(1470,722),(1600,722),(1600,772),(1462,772),(1456,752)])-[1212,700])*K)],1); m=cv2.GaussianBlur(((h[...,1]<115)&(p>0)).astype(np.float32),(0,0),3)[...,None]; g=s.o[q].max(2,keepdims=True); s.o[q]=s.o[q]*(1-m)+np.float32([.50,.88,.70])*(g*.45+42)*m
giay=np.zeros(s.h.shape[:2],np.uint8); cv2.fillPoly(giay,[np.int32(np.float32([(1300,640),(1362,650),(1400,684),(1440,712),(1455,735),(1450,748),(1310,745)])*K)],1); giay=cv2.GaussianBlur(giay.astype(np.float32),(0,0),1)
d(BG,1456,665,2*66,20,cat=giay)
if __name__=='__main__': s.xuat([(3,388,175),(406,791,190),(809,1194,100),(1213,1597,170)],['M10-A','M10-B','M10-C','M10-D'])
