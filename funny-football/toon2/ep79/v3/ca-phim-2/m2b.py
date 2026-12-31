from inchung import *
s=Tam('m2moi.jpg'); d=s.dat; N=lambda t,m=W:chuanh(t,90,m)
# toc hau ve vang -> den nau
_h=s.h.copy(); _p=np.zeros(s.h.shape[:2],np.uint8); cv2.fillPoly(_p,[np.int32(np.float32([(283,335),(281,312),(290,297),(315,290),(340,303),(342,328),(330,334),(322,327),(306,322),(296,328),(291,342)])*s.K)],1); s.h[_p==0]=0
s.tay(s.vung(270,280,350,350),(8,70,45),(30,256,256),(40,46,66),190); s.h=_h; d(BG,279,179,2*31)
# 1 Mitrovic, hau ve, Ospina lung
d(N('SAVVY'),178,298,80,14,'xanh'); d(H,218,274,19,14,'xanh'); d(PM,160,252,26,14,'xanh'); d(N('9'),108,412,14,18,'xanh'); d(H,200,412,12,0,'xanh')
d(KF,270,388,66,16,'vang'); d(HH,295,368,20,14,'vang'); d(NK,253,352,20,14,'vang'); d(HH,240,478,11,6,'vang'); d(NK,318,512,16,14,'vang')
d(N('OSPINA'),122,638,86,4); d(N('26'),120,682,58,4)
# 2
d(N('SAVVY'),511,408,42,0,'xanh'); d(H,528,388,9,0,'xanh'); d(PM,495,388,12,0,'xanh'); d(N('9'),489,466,8,0,'xanh')
d(np.dstack([np.full_like(KF[...,:3],235),KF[...,3]]),643,468,60,30,'luc'); d(HH,672,452,20,30,'luc'); d(np.dstack([np.full_like(NK[...,:3],235),NK[...,3]]),640,440,18,30,'luc'); d(N('26'),585,522,20,20,'luc')
d(BG,681,670,2*85)
# 3 Malcom 77, bong duoi gang
d(N('SAVVY'),980,374,78,-20,'xanh'); d(H,1002,338,19,-20,'xanh'); d(PM,950,352,26,-20,'xanh'); d(N('77'),1014,478,20,20,'xanh'); d(H,1112,440,12,20,'xanh')
h=s.h; v=np.zeros(h.shape[:2],np.uint8); q=s.vung(1000,600,1160,712)
g=((cv2.inRange(h,(105,110,60),(130,256,256))>0)|(cv2.inRange(h,(0,120,90),(12,256,256))>0)|(cv2.inRange(h,(170,120,90),(180,256,256))>0)).astype(np.uint8); v[q]=g[q]; v=cv2.morphologyEx(v,cv2.MORPH_CLOSE,np.ones((17,17))); n_,l_,st,_=cv2.connectedComponentsWithStats(v); v=np.isin(l_,[i for i in range(1,n_) if st[i,4]>2500]).astype(np.uint8); v=cv2.dilate(v,np.ones((7,7))); v=cv2.GaussianBlur(v.astype(np.float32),(0,0),.8)
d(BG,1107,670,2*45,20,cat=v)
# 4 dong doi, Ospina nam
d(KF,1560,596,62,-6,'vang'); d(NK,1522,556,18,-6,'vang'); d(N('26'),1300,706,64,-4,'luc',nen=.62)
s.co(228,250,48,6); s.jahez(192,270,24,14); s.co(512,368,20,3); s.jahez(511,392,10); s.co(975,318,40,6); s.jahez(975,346,24,-20)
s.xuat([(0,390,104),(408,792,120),(808,1194,110),(1210,1598,80)],['M2-A','M2-B','M2-C','M2-D'])
