"""chuẩn hóa 5 dáng chạy (hinh-v2/v5/chay.png): đầu to vừa như bộ hình cũ, tên + số 7, băng, giày cùng màu; ghi L_R1..R5.npz"""
import sys; sys.path.insert(0,'/tmp/v5')
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from cat import tach
V=1500/760; PAD=140
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
R=tach('/tmp/v5/chay.png')
d=np.load('L_K1.npz'); K,Ka,o=d['im'].astype('f4'),d['a'],d['o']; h=cv2.cvtColor(K.astype('u1'),cv2.COLOR_BGR2HSV)
# số 7 lấy từ hình K1
y0,y1,x0,x1=int(90/.291),int(145/.291),int(122/.291),int(160/.291); q=K[y0:y1,x0:x1]; m=((q[...,2]<120)&(q[...,0]>40)).astype('u1'); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((11,11),'u1')); n,l,s,_=cv2.connectedComponentsWithStats(m); i=1+np.argmax(s[1:,4]); m=(l==i).astype('u1')*255; x,y,w,hh,_=s[i]; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(27,27)));m=cv2.medianBlur(m,15); BAY=cv2.GaussianBlur(m[y:y+hh,x:x+w],(0,0),1.2); navy=np.median(q[l==i],0); print('7',w,hh,navy)
bi=(h[...,0]>98)&(h[...,0]<118)&(h[...,1]>150)&(h[...,2]>110)&(Ka>200); print('băng',np.median(K[bi],0) if bi.any() else None)
gi=(h[...,0]>45)&(h[...,0]<75)&(h[...,1]>120)&(h[...,2]>90)&(Ka>200); print('giày',np.median(h[gi],0))
ft=ImageFont.truetype('/tmp/kho/ma/bangers.ttf',90)
def ten():
    t=Image.new('L',(460,130),0); ImageDraw.Draw(t).text((230,65),'RONALDO',font=ft,fill=255,anchor='mm'); t=np.asarray(t); ys,xs=np.nonzero(t>30); return t[ys.min():ys.max()+1,xs.min():xs.max()+1]
TEN=ten()
def dan(I,M,tam,rong,goc,xien=0.,cong=.0):
    """đặt mặt nạ M (chữ) vào I; tam: tâm, rong: bề ngang, goc: độ nghiêng, xien: vải xoay (hẹp dần)"""
    H_,W_=M.shape; s=rong/W_; a=np.deg2rad(goc); A=np.array([[np.cos(a)*s,-np.sin(a)*s*1.0+xien*s],[np.sin(a)*s,np.cos(a)*s*1.12]]); A=np.c_[A,np.array(tam)-A@np.array([W_/2,H_/2])]; m=cv2.warpAffine(M,A.astype('f4'),(I.shape[1],I.shape[0]),flags=cv2.INTER_AREA).astype('f4')[...,None]/255; sh=np.clip(cv2.GaussianBlur(I[...,:3].max(2),(0,0),5)/215,.6,1.06)[...,None]; I[...,:3]=I[...,:3]*(1-m)+navy*sh*m
# (hông, cổ, tên(x,y,rộng,góc), số(x,y,rộng,góc)) theo tọa độ xem
P={1:((205,350),(270,112),(250,136,96,8),(236,205,56,9)),2:((240,370),(290,112),(272,138,96,7),(258,206,56,10)),3:((255,370),(300,112),(282,138,96,7),(268,206,56,10)),4:((290,370),(320,110),(312,136,96,6),(300,204,56,10)),5:((250,370),(315,120),None,None)}
if __name__=='__main__':
    out=[]
    for k,(im,_) in enumerate(R,1):
        hip,co,tn,so=P[k]; I=im.astype('f4').copy(); a=I[...,3]
        b=I.shape[0]-46; z=(a[b:]>90).astype('u1'); z2=cv2.dilate(cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((15,3),'u1')),np.ones((3,7),'u1')); a[b:]*=cv2.GaussianBlur(z2.astype('f4'),(0,0),.8)
        n,l,s,_=cv2.connectedComponentsWithStats((a>60).astype('u1')); big=1+np.argmax(s[1:,4]); a*=(cv2.dilate((l==big).astype('u1'),np.ones((3,3),'u1')))
        hv=cv2.cvtColor(np.clip(I[...,:3],0,255).astype('u1'),cv2.COLOR_BGR2HSV).astype('f4')
        yy,xx=np.mgrid[:I.shape[0],:I.shape[1]].astype('f4'); arm=((hv[...,0]>100)&(hv[...,0]<130)&(hv[...,1]>120)&(yy>100*V)&(yy<230*V)&(xx<(260 if k==5 else 232 if k==4 else 190)*V)).astype('u1'); arm=cv2.morphologyEx(arm,cv2.MORPH_OPEN,np.ones((9,9),'u1')); arm=cv2.morphologyEx(arm,cv2.MORPH_CLOSE,np.ones((41,41),'u1')); w=cv2.GaussianBlur(arm.astype('f4'),(0,0),1.5)[...,None]; v=cv2.GaussianBlur(cv2.erode(hv[...,2],np.ones((13,13))),(0,0),9)[...,None]; I[...,:3]=I[...,:3]*(1-w)+np.array([178,92,24])*np.clip(.8+(v-np.median(v[w>.5]))/(220 if k!=4 else 700)+(.12 if k==4 else 0),.6,1.15)*w
        g=((hv[...,0]>30)&(hv[...,0]<60)&(hv[...,1]>90)&(yy>430*V)).astype('f4'); hs=hv.copy(); hs[...,0]+=13*g; c2=cv2.cvtColor(np.clip(hs,0,255).astype('u1'),cv2.COLOR_HSV2BGR).astype('f4'); g=cv2.GaussianBlur(g,(0,0),1)[...,None]; I[...,:3]=I[...,:3]*(1-g)+c2*g
        if tn: dan(I,TEN,(tn[0]*V,tn[1]*V),tn[2]*V,tn[3])
        if so: dan(I,BAY,(so[0]*V,so[1]*V),so[2]*V,so[3])
        # đầu to vừa
        J=cv2.copyMakeBorder(I,PAD,0,40,60,cv2.BORDER_CONSTANT); cx,cy=co[0]*V+40,co[1]*V+PAD; yy,xx=np.mgrid[:J.shape[0],:J.shape[1]].astype('f4'); w=1-sm(cy-26*V,cy+10*V,yy); e=1+.24*w; pm=J.copy(); pm[...,:3]*=pm[...,3:]/255; pm=cv2.remap(pm,cx+(xx-cx)/e,cy+(yy-cy)/e,cv2.INTER_CUBIC); A=np.clip(pm[...,3],0,255); C=np.clip(pm[...,:3]*255/np.maximum(A,1)[...,None],0,255); H=np.array([hip[0]*V+40,hip[1]*V+PAD])
        if k==5: q=np.zeros(A.shape,'u1'); cv2.ellipse(q,(468,897),(58,58),0,0,360,255,-1); C=C.astype('u1'); C2=np.zeros_like(C)+np.uint8([10,205,246]); C2=cv2.seamlessClone(C2,C,q,(468,897),cv2.NORMAL_CLONE); C=C2.astype('f4')
        np.savez_compressed(f'L_R{k}.npz',im=C.astype('u1'),a=A.astype('u1'),o=np.array([0,0]),hip=H)
        t=(C*(A[...,None]/255)+np.array([70,120,60])*(1-A[...,None]/255)).astype('u1'); t=cv2.resize(t,None,fx=.5,fy=.5,interpolation=3); u=np.full((810,520,3),(70,120,60),'u1'); u[:t.shape[0],:min(520,t.shape[1])]=t[:810,:520]; out.append(u)
    cv2.imwrite('z.jpg',np.hstack(out))
