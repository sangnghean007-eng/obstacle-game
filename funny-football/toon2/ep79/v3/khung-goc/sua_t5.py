# sua clip t5: xoa bong thu hai o chan nguoi sut (M7-A); bong bat cot bay ra ngoai, khong che mat Bounou (M7-B)
import cv2,numpy as np,shutil,os
shutil.rmtree('t5s',ignore_errors=True); shutil.copytree('t5','t5s'); R=lambda n:cv2.imread(f't5/{n:03d}.jpg')
Y,X=np.mgrid[0:1920,0:1080].astype(np.float32)
s=R(19)
for n in range(2,18):
    x=np.interp(n,[0,4,8,12,18],[965,996,1040,1079,1150]); y=np.interp(n,[0,4,8,12,18],[1215,1150,1065,990,890])
    m=(np.hypot(X-x,Y-y)<74)&(X>np.interp(n,[2,4,6,8],[952,972,977,985])); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]
    o=R(n); cv2.imwrite(f't5s/{n:03d}.jpg',(o*(1-m)+s*m).astype(np.uint8),[1,97])
nen=R(45+51); _p=R(45+30); nen[800:1005,80:375]=_p[800:1005,80:375]
b=R(45+36); bx,by,rx,ry=421,694,203,229
bong=np.dstack([b,255*np.clip((1-np.hypot((X-bx)/rx,(Y-by)/ry))*200+.5,0,1)]).astype(np.uint8)[by-240:by+240,bx-240:bx+240]
cv2.imwrite('bong_cot.png',bong)
for n in range(32,52):       # xoa bong khoi clip, tu day ve bong rieng
    if n>43: continue
    cx=np.interp(n,[30,33,36,39,42,43],[565,503,421,333,222,190]); cy=np.interp(n,[30,33,36,39,42,43],[672,678,694,723,770,790])
    m=np.clip((1.13-np.hypot((X-cx)/rx,(Y-cy)/ry))*18,0,1); m=np.maximum(m,np.clip((n-31)/3,0,1)*np.clip((800-X)/8,0,1)*np.clip((925-Y)/20,0,1)); m=(m*np.clip((1000-Y)/12,0,1))[...,None]; o=R(45+n); cv2.imwrite(f't5s/{45+n:03d}.jpg',(o*(1-m)+nen*m).astype(np.uint8),[1,97])
if __name__=='__main__':
    cv2.imwrite('b2.png',np.hstack([cv2.resize(cv2.imread(f't5s/{n:03d}.jpg')[850:1400,650:],None,fx=.7,fy=.7) for n in (4,6,8)]+[cv2.resize(cv2.imread(f't5s/{45+n:03d}.jpg')[300:1500],None,fx=.33,fy=.321)  for n in (32,36,40,42)]))
