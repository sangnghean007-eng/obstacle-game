# Gio tay tu MOT hinh, khong keo mang nach: tay la lop rieng (xoay quanh vai), than duoc va vai ao duoi nach.
import numpy as np,cv2,sys
im=cv2.resize(cv2.imread('/mnt/project-files/kho/ronaldo-mat-goc/toan-than/5-mau-nen-trong.png',-1),(800,1900),interpolation=cv2.INTER_AREA)
TAY=np.int32([(232,437),(262,455),(270,500),(256,560),(268,612),(262,645),(248,648),(266,700),(245,770),(218,850),(220,940),(222,1000),(216,1105),(130,1112),(122,1010),(145,940),(150,820),(185,690),(190,645),(168,625),(182,550),(195,490),(205,450)])
m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[TAY],255)
hsv=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV); vang=((hsv[:,:,0]>=18)&(hsv[:,:,0]<=36)&(hsv[:,:,1]>150)&(hsv[:,:,2]>150)).astype(np.uint8)
quan=cv2.morphologyEx(vang,cv2.MORPH_OPEN,np.ones((5,5))); quan[:880]=0; m[cv2.dilate(quan,np.ones((5,5)))>0]=0
tay=im.copy(); tay[:,:,3]=np.minimum(im[:,:,3],m)
than=im.copy(); than[:,:,3][(cv2.dilate(m,np.ones((11,11)))>0)&(quan==0)]=0
g=cv2.dilate(m,np.ones((11,11))); g[:,262:]=0; g[quan>0]=0; than[:,:,3][g>0]=0
# va vai ao duoi nach: lay mau vai ao canh do, ke net muc mep than
va=np.int32([(232,442),(300,450),(300,700),(262,700),(250,640),(255,540),(240,480)])
vm=np.zeros(m.shape,np.uint8); cv2.fillPoly(vm,[va],255); cho=(vm>0)&((m>0)|(im[:,:,3]<200))
mau=np.median(im[520:640,300:330,:3].reshape(-1,3),0)
than[cho,:3]=mau; than[cho,3]=255
k_=(vm>0)&(m==0)&(im[:,:,3]>=200); than[k_]=im[k_]
n,l,st,_=cv2.connectedComponentsWithStats((than[:,:,3]>30).astype(np.uint8)); than[l!=1+np.argmax(st[1:,4]),3]=0
cv2.polylines(than,[va[[0,6,5,4,3]]],False,(20,18,25,255),4,cv2.LINE_AA)
def xoay(lop,goc,tam,pad):
    c=cv2.copyMakeBorder(lop,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=0)
    return cv2.warpAffine(c,cv2.getRotationMatrix2D((tam[0]+pad,tam[1]+pad),goc,1),(c.shape[1],c.shape[0]),flags=cv2.INTER_LINEAR)
def ve(goc,pad=420):
    a=cv2.copyMakeBorder(than,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=0).astype(float)
    # xoay thuan: goc duong = tay dua ra ngoai va len
    b=xoay(tay,-goc,(245,480),pad).astype(float)
    k=b[:,:,3:]/255; o=a[:,:,:3]*(a[:,:,3:]/255)+255*(1-a[:,:,3:]/255); o=b[:,:,:3]*k+o*(1-k)
    return np.uint8(o)
R=[]
for g in (0,20,45,90,140):
    f=cv2.resize(ve(g),(410,685)); cv2.putText(f,f'tay {g}',(8,30),0,.8,(0,0,0),2); R.append(f)
cv2.imwrite('mot-hinh-tay-2.jpg',np.hstack(R))
