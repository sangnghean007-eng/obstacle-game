"""tên sau lưng: chép chữ RONALDO rõ nhất (r22) sang r12, r25; xóa vết đỏ nhỏ sau cổ ở r21, r11"""
import numpy as np,cv2
src=np.load('G_r22.npz')['im'][140:200,140:250].astype('f4'); L=src@np.array([.114,.587,.299],'f4'); K=4
M=np.clip((130-cv2.resize(L,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC))/80,0,1); M[:14*K]=0; M[40*K:]=0; M[:,:5*K]=0; M[:,83*K:]=0
sq=np.float32([(9,16),(80,16),(80,38.5),(7,38.5)])*K
for n,(ox,oy),q in(('r12',(280,105),[(18,13),(85,28),(74,50),(9,30)]),('r25',(80,365),[(13,52),(72,16),(82,33),(22,68)])):
    g=f'G_{n}_goc.npz'
    import os,shutil
    if not os.path.exists(g): shutil.copy(f'G_{n}.npz',g)
    d=np.load(g); im=d['im'].copy(); q=np.float32(q)+[ox,oy]; m=np.zeros(im.shape[:2],'u1'); c=q.mean(0); cv2.fillPoly(m,[np.int32(c+(q-c)*1.10)],255); l=im@np.array([.114,.587,.299]); b=((l<150)&(m>0)).astype('u1')*255; b=cv2.dilate(b,np.ones((3,3),'u1')); im=cv2.inpaint(im,b,4,cv2.INPAINT_TELEA)
    T=cv2.getPerspectiveTransform(np.float32(sq),np.float32(q*K)); h,w=im.shape[:2]; a=cv2.resize(cv2.warpPerspective(M,T,(w*K,h*K)),(w,h),interpolation=cv2.INTER_AREA)[...,None]; im=im*(1-a)+np.array([84,32,14.])*a; np.savez_compressed(f'G_{n}.npz',im=np.clip(im,0,255).astype('u1'),a=d['a'],o=d['o'])
for n,(x0,y0,x1,y1) in(('r21',(293,122,314,134)),('r11',(241,121,260,132))):
    d=np.load(f'G_{n}.npz'); im=d['im'].copy(); h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); r=np.zeros(im.shape[:2],'u1'); s=(slice(y0,y1),slice(x0,x1)); r[s]=((h[s][...,0]<14)|(h[s][...,0]>165)|(im[s].mean(-1)<110)).astype('u1')*255; r=cv2.dilate(r,np.ones((3,3),'u1')); im=cv2.inpaint(im,r,4,cv2.INPAINT_TELEA); np.savez_compressed(f'G_{n}.npz',im=im,a=d['a'],o=d['o'])
