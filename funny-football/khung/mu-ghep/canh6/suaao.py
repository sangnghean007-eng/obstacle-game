import cv2,numpy as np
D='/mnt/project-files/mu-sunderland/sau-tran/lam-lai/nhan-vat/'; a=cv2.imread(D+'bruno-long-trong.jpg').astype(np.float32); b=cv2.imread('/mnt/user-data/uploads/Downloads/Gemini_Generated_Image_5b7d14418df86b8b.jpeg').astype(np.float32)
for x0,x1,y0,y1 in((270,400,405,502),(990,1111,411,502),(1597,1726,425,517),(2232,2354,414,509)):       # cổ áo lấy lại tờ trước
    m=np.zeros(a.shape[:2],np.float32); m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),2)[...,None]; b=b*(1-m)+a*m
P=lambda c,x,y:((x-475*c)/.66+(40,740,1340,1960)[c],(y-422)/.66+260)
for c,(x0,y0,x1,y1) in((0,(62,672,98,710)),(0,(328,726,374,760)),(1,(522,720,564,758)),(1,(806,682,858,711)),(2,(988,736,1028,778)),(3,(1445,512,1478,552)),(3,(1486,658,1510,700)),(3,(1806,685,1848,715))):
    X0,Y0=map(int,P(c,x0,y0)); X1,Y1=map(int,P(c,x1,y1)); r=b[Y0:Y1,X0:X1]; mn=r.min(2); sat=r.max(2)-mn; m=((mn>95)&(sat<48)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(s[1:,4]); m=cv2.morphologyEx((l==k).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7))); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))).astype(np.float32),(0,0),1.)[...,None]; g=r.mean(2,keepdims=True)/238; r[:]=r*(1-m)+np.clip(g,0,1.03)*np.array((44,38,214))*m
cv2.imwrite(D+'bruno-long-trong-2.jpg',b.clip(0,255).astype(np.uint8),[1,97])
