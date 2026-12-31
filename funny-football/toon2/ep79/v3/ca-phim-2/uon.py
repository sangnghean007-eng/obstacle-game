import cv2,numpy as np
from dau import sach
a=sach('/tmp/w/bn3.png').clip(0,255).astype(np.float32); H,W=a.shape[:2]
a[:260,250:352][ (np.abs(a[:260,250:352]-np.array([222,150,112])).sum(2)<0)]=0
Y,X=np.mgrid[:H,:W].astype(np.float32); my=Y.copy(); mx=X.copy()
g=lambda x,y,s,t=None:np.exp(-((X-x)/s)**2-((Y-y)/(t or s))**2)
# mày ngang, khóe miệng nâng
my-=15*g(303,196,34,20)-9*g(220,228,24,18)+11*g(350,192,16,18)-7*g(394,212,14,16)
my+=9*g(292,372,16,12)
b=cv2.remap(a,mx,my,cv2.INTER_CUBIC)
# rút cằm 1/4, thon cằm
ys=np.interp(Y[:,0],[0,388,451,640],[0,388,470,659-0]).astype(np.float32); my=np.repeat(ys[:,None],W,1); k=np.interp(Y[:,0],[0,390,450,475,640],[0,0,1,0,0])[:,None]; mx=X+(X-325)*.10*k*(np.abs(X-325)<70)
b=cv2.remap(b,mx.astype(np.float32),np.minimum(my,639),cv2.INTER_CUBIC)
# xóa vệt má, nếp giữa mày
q=b.clip(0,255).astype(np.uint8)[...,::-1].copy(); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([(200,288),(214,286),(262,345),(248,352),(206,300)]),np.int32([(312,176),(326,176),(326,206),(316,206)]),np.int32([(338,176),(346,176),(344,206),(338,206)])],1); q=cv2.inpaint(q,m,5,cv2.INPAINT_TELEA)
cv2.imwrite('/tmp/w/uon.png',q)
