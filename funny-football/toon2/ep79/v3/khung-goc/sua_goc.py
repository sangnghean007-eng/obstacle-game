# sua_goc.py: in tên, số, huy hiệu, mắt nhìn bóng lên các khung góc máy mới (k7/*.png) -> goc/*.png 1080x1920
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from sua7 import chu,swoosh,IN
import os; os.makedirs('goc',exist_ok=True)
DV='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
T=(240,244,248); D=lambda n:cv2.cvtColor(cv2.imread(f'k7/{n}.png'),cv2.COLOR_BGR2RGB).astype(np.float32)
def xoa(a,x0,y0,x1,y1,kieu='sang',ng=22,g=3):
    """xoá chữ trong ô: nét khác nền trung vị cục bộ"""
    c=a[y0:y1,x0:x1]; L=c.mean(2) if kieu!='sac' else c.min(2); nen=cv2.medianBlur(np.clip(L,0,255).astype(np.uint8),31).astype(np.float32)
    d=L-nen; m=(d>ng) if kieu in('sang','sac') else (d<-ng); m=cv2.dilate(m.astype(np.uint8),np.ones((g,g))); M=np.zeros(a.shape[:2],np.uint8); M[y0:y1,x0:x1]=m
    return cv2.inpaint(np.clip(a,0,255).astype(np.uint8),M,3,cv2.INPAINT_TELEA).astype(np.float32)
def poly(a,P,col,al=1.):
    m=np.zeros((a.shape[0]*4,a.shape[1]*4),np.uint8); [cv2.fillPoly(m,[np.int32(np.array(p)*4)],255) for p in P]; m=cv2.resize(m,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)[...,None]/255.*al; return a*(1-m)+np.array(col,np.float32)*m
def hilal(a,x,y,s,col=T):
    """huy hiệu Al-Hilal giản lược: hai cột nối ngang, đáy nhọn"""
    P=[[(-.45,-.6),(-.2,-.68),(-.2,-.02),(.2,-.02),(.2,-.68),(.45,-.6),(.45,.3),(.14,.68),(.14,.2),(-.14,.2),(-.14,.68),(-.45,.3)]]; return poly(a,[np.array(p)*s+[x,y] for p in P],col)
def mat(a,x,y,rx,ry,dx,dy,mau=(66,40,24),r=.62):
    """mắt: lòng trắng rồi con ngươi lệch (dx,dy) tính theo rx"""
    b=np.zeros(a.shape[:2],np.float32); S=8; X0,Y0=int(x-3*rx),int(y-3*rx); n=int(6*rx); 
    e=np.zeros((n*S,n*S),np.uint8); cv2.ellipse(e,(int((x-X0)*S),int((y-Y0)*S)),(int(rx*S),int(ry*S)),0,0,360,255,-1); i=np.zeros_like(e); c=(int((x-X0+dx*rx)*S),int((y-Y0+dy*rx)*S)); cv2.circle(i,c,int(ry*r*1.55*S),255,-1); p=np.zeros_like(e); cv2.circle(p,c,int(ry*r*.8*S),255,-1); h=np.zeros_like(e); cv2.circle(h,(c[0]+int(.25*ry*S),c[1]-int(.3*ry*S)),int(ry*.22*S),255,-1)
    f=lambda m:cv2.resize(cv2.GaussianBlur(m,(0,0),S*.3),(n,n),interpolation=cv2.INTER_AREA)[...,None]/255.; e_,q=f(e),a[Y0:Y0+n,X0:X0+n]
    o=q*(1-e_)+np.array([228,222,214])*e_; o=o*(1-f(cv2.bitwise_and(i,e)))+np.array(mau)*f(cv2.bitwise_and(i,e)); o=o*(1-f(cv2.bitwise_and(p,e)))+np.array([14,10,8])*f(cv2.bitwise_and(p,e)); k=f(cv2.bitwise_and(h,e)); a[Y0:Y0+n,X0:X0+n]=o*(1-k)+245*k; return a
def seven(a,x,y,w,g):
    h=w*.24; c,s=np.cos(np.radians(g)),np.sin(np.radians(g)); R=np.array([[c,s],[-s,c]]); a=poly(a,[np.array([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)])@R+[x,y]],(236,238,240)); a=chu(a,'SEVEN',x+.12*w*c,y+.12*w*s,h*.42,(52,58,92),g,1.05); return chu(a,'Y',x-.32*w*c,y-.32*w*s,h*.66,(200,60,70),g,.8)
def ra(a,n):
    a=a[:,6:-8]; H,W=a.shape[:2]; h=int(W*16/9); y={'C':None,'A':H-h-30,'E':(H-h)//2-60}.get(n,(H-h)//2); c=a[255:1481] if y is None else a[y:y+h]
    c=np.clip(c,0,255).astype(np.uint8); c=cv2.resize(c,(1080,1920),interpolation=cv2.INTER_LANCZOS4); c=np.clip(c+.35*(c.astype(np.float32)-cv2.GaussianBlur(c,(0,0),2)),0,255).astype(np.uint8); cv2.imwrite(f'goc/{n}.png',c[...,::-1])
def giay(a,o,mau,k):
    x0,y0,x1,y1=o; c=a[y0:y1,x0:x1]; r,g,b=c[...,0],c[...,1],c[...,2]; L=c.mean(2)
    m=((r>g+28)&(r>b+8)&(L>60)) if k=='do' else ((b>g-2)&(b-r<62)&(L>38)&(L<150)); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2))); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((2,2))).astype(np.float32),(0,0),.6)[...,None]
    t=np.clip(L/(165. if k=='do' else 88.),.3,1.08)[...,None]; a[y0:y1,x0:x1]=c*(1-m)+np.clip(np.array(mau)*t,0,250)*m; return a
def xam(a,o,seed=3):
    x0,y0,x1,y1=o; c=a[y0:y1,x0:x1]; L=c.mean(2); m=((c[...,0]>c[...,2]+30)&(c[...,0]>c[...,1]+18)&(L>70)); m=cv2.GaussianBlur(cv2.erode(m.astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),.8)
    q=np.random.RandomState(seed); n=cv2.resize(q.rand((y1-y0)//3+2,(x1-x0)//3+2).astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC); w=np.clip((np.abs(n-.5)<.1)*1.+(n>.72)*.9,0,1).astype(np.float32); w=cv2.GaussianBlur(w,(0,0),.5)*m*.55; w=w[...,None]; a[y0:y1,x0:x1]=c*(1-w)+np.array([52,46,52])*w; return a
if __name__=='__main__':
    # C: từ trên cao qua lưng Koulibaly (xTc6LYxOXG4, 46:38)
    a=D('s7-1'); a=chu(a,'بنك الرياض',531,1254,15,T,-5,.92,font=DV); a=poly(a,[[(446,1254),(456,1252),(452,1270),(442,1272)]],(120,225,215));
    a=xoa(a,66,756,154,778); a=chu(a,'GAMES GROUP',111,767,5.4,T,-6,1.12); a=hilal(xoa(a,140,682,168,726,ng=30),154,700,20)
    a=mat(a,460,383.6,5.2,2.7,-.42,-.16); a=mat(a,485.2,384.2,5.2,2.7,-.42,-.16); ra(a,'C')
    # D: từ sân nhìn vào khung thành (HFpv9OtAXSU, 46:22)
    a=D('s7-2'); W=(214,212,204); a=giay(a,(555,1000,640,1050),W,'navy'); a=xam(a,(5,1012,46,1086)); a=xam(a,(158,1016,216,1096),5)
    h=a[852:902,212:264]; L=h.mean(2); m=((h[...,0]>h[...,1])&(L<120)&(h[...,1]<h[...,0]*.97)).astype(np.float32); m[30:,46:]=0; m[8:,54-0:]=0; m=cv2.GaussianBlur(m,(0,0),.7)[...,None]; q=np.random.RandomState(1).rand(50,52).astype(np.float32); q=cv2.warpAffine(cv2.GaussianBlur(cv2.warpAffine(q,cv2.getRotationMatrix2D((26,25),40,1),(52,50),borderMode=cv2.BORDER_REFLECT),(0,0),sigmaX=3.2,sigmaY=.55),cv2.getRotationMatrix2D((26,25),-40,1),(52,50),borderMode=cv2.BORDER_REFLECT); q=np.clip((q-.5)*7+.35,0,1)[...,None]; a[852:902,212:264]=h*(1-m)+(np.array([27,20,17])*(1-q)+np.array([72,54,42])*q)*m
    a= a=hilal(cv2.inpaint(a.astype(np.uint8),cv2.rectangle(np.zeros(a.shape[:2],np.uint8),(407,497),(425,522),1,-1),3,cv2.INPAINT_TELEA).astype(np.float32),416,510,15); a=xoa(a,368,540,424,552,ng=16); a=chu(a,'GAMES GROUP',396,546,4.3,T,-1,1.15)
    a=poly(a,[[(395,492),(406,492),(406,497),(395,497)]],(206,44,58)); a=mat(a,376.5,452.4,4.2,1.9,-.15,.35,(40,26,18)); a=mat(a,394,452.6,4.2,1.9,-.35,.35,(40,26,18))
    a=xoa(a,55,1042,125,1066); a=seven(a,92,1062,58,5); a=chu(a,'بنك الرياض',96,952,9,T,4,.92,font=DV)
    a=xoa(a,236,966,306,1008,'toi',14); a=chu(a,'RONALDO',270.5,987,16,(44,88,140),-20,.72)
    b=a[1008:1046,212:256]; w=(b.min(2)>135)&(b.max(2)-b.min(2)<45); w=cv2.GaussianBlur(cv2.morphologyEx(cv2.dilate(w.astype(np.uint8),np.ones((2,2))),cv2.MORPH_CLOSE,np.ones((5,5))).astype(np.float32),(0,0),.7)[...,None]; a[1008:1046,212:256]=b*(1-w)+np.array([38,84,178])*np.clip(b.mean(2,keepdims=True)/225,.62,1)*w
    a=xoa(a,602,764,652,776,ng=14); a=hilal(xoa(a,628,712,646,742,ng=26),637,726,15)
    k=D('s7-1'); s=31/59.5; M=np.float32([[s,0,350-s*280.5],[0,s,582-s*328.5]]); m=np.zeros(k.shape[:2],np.float32); cv2.circle(m,(int(280.5*16),int(328.5*16)),int(60*16),1,-1,cv2.LINE_AA,4); g=cv2.GaussianBlur(k,(0,0),.8)*m[...,None]; m=cv2.warpAffine(m,M,(a.shape[1],a.shape[0]))
    g=cv2.warpAffine(g,M,(a.shape[1],a.shape[0])); xg=((a[...,1]>a[...,0]+25)&(a[...,1]>a[...,2]+25)&(a[...,1]>70)); xg[:578]=0; xg=cv2.dilate(cv2.morphologyEx(xg.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))),np.ones((5,5))); xg=cv2.GaussianBlur(xg.astype(np.float32),(0,0),.6); g=g*(1-xg)[...,None]; m=(m*(1-xg))[...,None]; a=a*(1-m)+g
    # bảng quảng cáo: موجز hồng tím, nằm sau lưới và người
    q=a.copy()
    for x,s in((60,.9),(228,1.),(560,1.)): q=chu(q,'موجز',x,484,44,(196,62,130),1.5,s,font=DV)
    k=((a.min(2)>205)&(np.arange(a.shape[0])[:,None]>430)&(np.arange(a.shape[0])[:,None]<540)); luoi=(a.min(2)>243); k=cv2.GaussianBlur(k.astype(np.float32)*(1-.65*luoi),(0,0),.5); k[:, 92:108]=0; k[:, 312:470]=0; k=k[...,None]; a=a*(1-k)+q*k; ra(a,'D')
    # E: sau khung thành, sát cột trái
    a=D('s7-3'); a=giay(a,(5,1078,60,1120),(214,212,204),'navy'); a=giay(a,(140,1090,205,1120),(214,212,204),'navy'); a=chu(a,'37',467,917,40,T,-7,.74,toi=True); a=chu(a,'BOUNOU',474,953,12.5,T,-7,.74,toi=True); a=chu(a,'بنك الرياض',461,887,8.5,T,-7,.9,font=DV,toi=True)
    a=xoa(a,36,872,92,892); a=chu(a,'KOULIBALY',63,881,7.6,T,3,.74); a=chu(a,'بنك الرياض',66,812,6,T,3,.9,font=DV); a=xoa(a,138,862,168,884); a=chu(a,'SAVVY',153,872,7,T,1,.86); b=np.zeros(a.shape[:2],np.uint8); b[150:240,590:]=((a[150:240,590:].mean(2)<120)&(np.arange(a.shape[1])[None,590:]>594)); Image.fromarray(a[100:300,480:].astype(np.uint8)).resize((900,1000)).save('w.png'); ra(a,'E')
    # B: sát cỏ hất lên
    a=D('s6b-3'); m=np.zeros(a.shape[:2],np.uint8); cv2.rectangle(m,(82,847),(100,882),1,-1); a=cv2.inpaint(a.astype(np.uint8),m,3,cv2.INPAINT_TELEA).astype(np.float32); a=hilal(a,91,860,15); a=xoa(a,4,903,84,926,ng=12); a=chu(a,'GAMES GROUP',44,914,6,T,7,1.15); ra(a,'B')
    # A: truyền hình trên cao
    a=D('s6b-1'); K=lambda a,x0,y0,x1,y1:cv2.inpaint(np.clip(a,0,255).astype(np.uint8),cv2.rectangle(np.zeros(a.shape[:2],np.uint8),(x0,y0),(x1,y1),1,-1),3,cv2.INPAINT_TELEA).astype(np.float32)
    a=K(a,266,523,311,540); a=chu(a,'SAVVY',287,528,9,T,5,.95); a=chu(a,'GAMES GROUP',286,536,3.2,(200,204,208),5,1.1); a=K(a,299,506,309,520); a=hilal(a,304,513,9)
    a=K(a,269,509,284,518); a=poly(a,[[(270,516),(274,512),(279,511),(284,508),(281,512),(277,514),(275,518),(274,515)]],T); a=poly(a,[[(292,503),(296,503),(296,506),(292,506)]],(206,44,58))
    a=xoa(a,390,668,444,688,'toi',24); a=chu(a,'KAFD',416,678,11,(28,74,112),6,1.2)
    a=xoa(a,78,1282,122,1300,ng=18); a=seven(a,99,1292,40,-8)
    a=K(a,518,266,600,342); XB=(84,176,214); a=giay(a,(20,955,52,1000),XB,'do'); a=giay(a,(126,980,172,1004),XB,'do'); W=(214,212,204); a=giay(a,(150,1080,182,1140),W,'do'); a=giay(a,(252,1096,302,1124),W,'do'); a=xam(a,(188,940,220,1000)) if 0 else a
    q=a.copy()
    for x,y in((122,466),(576,388)): q=chu(q,'موجز',x,y,31,(196,62,130),-10.5,1.,font=DV)
    k=cv2.GaussianBlur(((a.min(2)>200)&(np.arange(a.shape[0])[:,None]<560)).astype(np.float32),(0,0),.5); k[:,488:512]=0; k[:,40:62]=0; k[430:,215:330]=0; k=k[...,None]; a=a*(1-k)+q*k; ra(a,'A')
    ra(D('s6b-2'),'G'); a=D('s6b-4'); c=a[850:935,618:664]; w=(c.min(2)>120)&(c.max(2)-c.min(2)<60); w=cv2.dilate(w.astype(np.uint8),np.ones((4,4))); print(w.sum()); a[850:935,618:664]=cv2.inpaint(c.astype(np.uint8),w,3,cv2.INPAINT_TELEA); ra(a,'H'); ra(D('s7-4'),'F'); ra(D('s8-4'),'F2')
