"""ống quần đúng ảnh thật: ống phải số + huy hiệu, ống trái Nike nhỏ sát gấu"""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from sua7 import IN
B=np.array([28,76,150.])
def dan(a,st,c,d,h,sx=1.,al=.95,mau=B):
    """st: mặt nạ đứng 0..1; c tâm; d hướng xuống của hình; h cao px"""
    d=np.array(d,float); d/=np.hypot(*d); r=np.array([d[1],-d[0]]); k=h/st.shape[0]; s=cv2.GaussianBlur(st.astype(np.float32),(0,0),max(.35/k,.1)); M=np.float32(np.c_[r*k*sx,d*k,np.zeros(2)]); M[:,2]=np.array(c)-M[:,:2]@np.array([st.shape[1]/2,st.shape[0]/2])
    m=cv2.warpAffine(s,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR)[...,None]*al; L=cv2.GaussianBlur(a.mean(2),(0,0),1.)[...,None]; m0=np.median(L[m>.4]); return a*(1-m)+mau*np.clip(L/m0,.75,1.1)*m
def so(t):
    f=ImageFont.truetype(IN,200); im=Image.new('L',(400,400)); ImageDraw.Draw(im).text((200,200),t,font=f,fill=255,anchor='mm'); a=np.asarray(im)/255.; y,x=np.where(a>.5); return a[y.min():y.max()+1,x.min():x.max()+1]
def huy():
    a=np.zeros((260,200),np.uint8); cv2.circle(a,(100,160),88,255,16); cv2.circle(a,(100,160),58,255,11); cv2.fillPoly(a,[np.int32([(78,135),(105,122),(128,140),(122,165),(130,185),(98,196),(76,172)])],255); cv2.fillPoly(a,[np.int32([(56,62),(48,18),(76,36),(100,4),(124,36),(152,18),(144,62),(100,54)])],255); return a/255.
def nike():
    p=np.array([(0,.30),(.05,.52),(.13,.66),(.24,.70),(.45,.62),(1,.30),(.42,.49),(.24,.52),(.13,.47),(.10,.36),(.14,.12)]); a=np.zeros((130,220),np.uint8); cv2.fillPoly(a,[np.int32(p*[200,170]+[10,-8])],255); return a/255.
def sach(a,P,r=6):
    """xóa hình in: lấy màu nền vải quanh đó"""
    m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(P)],1); q=cv2.inpaint(a.clip(0,255).astype(np.uint8),m,r,cv2.INPAINT_TELEA).astype(np.float32); s=cv2.GaussianBlur(q,(0,0),3); k=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None]; return a*(1-k)+s*k
def xoaxanh(a,x0,y0,x1,y1):
    u=a[y0:y1,x0:x1].clip(0,255).astype(np.uint8).copy(); w=(u[...,2].astype(int)>u[...,0].astype(int)-55).astype(np.uint8); w=cv2.dilate(w,np.ones((5,5),np.uint8)); a=a.copy(); q=cv2.inpaint(u,w,6,cv2.INPAINT_TELEA).astype(np.float32); s=cv2.GaussianBlur(q,(0,0),2); a[y0:y1,x0:x1]=np.where(w[...,None]>0,s,a[y0:y1,x0:x1]); return a
def k63(a):
    T=lambda x,y:(400+x/1.5,620+y/1.5)
    a=xoaxanh(a,543,934,592,988)
    a=dan(a,nike(),T(212,572),(-.7,.7),15)
    a=dan(a,so('7'),T(243,166),(-.6,-.8),22); a=dan(a,huy(),T(207,117),(-.6,-.8),22)
    return dan(a,so('10'),(819,455),(-.16,1),18,.68)
def k62(a):
    T=lambda x,y:(360+(x-450)/1.725,650+y/1.725)
    a=xoaxanh(a,486,928,545,992); a=sach(a,[T(650,512),T(678,512),T(678,540),T(650,540)]); a=sach(a,[T(674,588),T(698,588),T(698,610),T(674,610)])
    a=dan(a,nike(),T(672,585),(-.89,.45),20)
    a=dan(a,so('7'),T(706,150),(-.96,-.28),31); return dan(a,huy(),T(638,125),(-.96,-.28),33)
if __name__=='__main__':
    rd=lambda f:cv2.imread(f)[...,::-1].astype(np.float32); wr=lambda f,a:cv2.imwrite(f,a.clip(0,255).astype(np.uint8)[...,::-1])
    g=k63(rd('goc/K6-3d.png')); f=k62(rd('goc/K6-2.png')); wr('goc/K6-3q.png',g); wr('goc/K6-2q.png',f)
    r=lambda i,h:cv2.resize(i.clip(0,255).astype(np.uint8)[...,::-1],None,fx=h/i.shape[0],fy=h/i.shape[0],interpolation=3)
    cv2.imwrite('z.jpg',np.hstack([r(g[620:1080,400:700],690),r(f[650:1050,360:720],690),r(g[380:560,770:1040],690)]))
