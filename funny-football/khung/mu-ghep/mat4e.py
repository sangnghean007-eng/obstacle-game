"""Nét mặt có thời gian cho cảnh 4e: mắt Bruno vẽ bằng mã (mở trân trân -> sụp -> giật), khẩu hình Roefs khớp tiếng."""
from ghep import *
SS=4
def lop(x0,y0,x1,y1): return np.zeros(((y1-y0)*SS,(x1-x0)*SS),np.uint8)
def to_(a,x0,y0,z,mau,ma=None):
    m=cv2.resize(z,(z.shape[1]//SS,z.shape[0]//SS),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
    if ma is not None: m=m*ma
    r=a[y0:y0+m.shape[0],x0:x0+m.shape[1],:3]; r[:]=r*(1-m)+np.array(mau,np.float32)*m
def cong(P,n=40): P=np.array(P,float); t=np.linspace(0,1,n)[:,None]; return (1-t)**2*P[0]+2*t*(1-t)*(2*P[1]-.5*(P[0]+P[2]))+t*t*P[2]        # đi qua điểm giữa
def mat_bruno(a,L,e,R=(18,30,46)):
    """L=(góc trái, góc phải, đáy, tâm tròng, bán kính, màu mí BGR, vùng phủ); e: 1 = như tranh, 1.35 trợn, .5 sụp"""
    g1,g2,day,tr,r,mi,phu=L; x0,y0,x1,y1=int(g1[0]-22),int(day[1]-78),int(g2[0]+22),int(day[1]+14); q=lambda P:np.int32((np.array(P,float)-(x0,y0))*SS*16)
    def poly(P): z=lop(x0,y0,x1,y1); cv2.fillPoly(z,[q(P)],255,cv2.LINE_AA,4); return z
    def net(P,w): z=lop(x0,y0,x1,y1); cv2.polylines(z,[q(P)],False,255,int(w*SS),cv2.LINE_AA,4); return z
    h=day[1]-phu['dinh']; tren=cong([g1,(phu['xd'],day[1]-h*e),g2]); duoi=cong([g1,day,g2]); nep=tren+(0,-10-4*(e>1))*np.ones((40,1)); nep[:,1]-=0; nep=nep[4:-3]
    z=poly(phu['che']); to_(a,x0,y0,cv2.GaussianBlur(z,(0,0),1.2*SS),mi)
    mm=poly(np.r_[tren,duoi[::-1]]); to_(a,x0,y0,mm,(247,248,250))
    z=lop(x0,y0,x1,y1); c=tuple(int(v) for v in q([tr])[0]); cv2.circle(z,c,int(r*SS*16),255,-1,cv2.LINE_AA,4); to_(a,x0,y0,np.minimum(z,mm),(34,46,74))
    z[:]=0; cv2.circle(z,c,int(r*.52*SS*16),255,-1,cv2.LINE_AA,4); to_(a,x0,y0,np.minimum(z,mm),(14,12,14))
    z[:]=0; cv2.circle(z,(int(c[0]-r*.35*SS*16),int(c[1]-r*.35*SS*16)),int(r*.24*SS*16),255,-1,cv2.LINE_AA,4); to_(a,x0,y0,np.minimum(z,mm),(250,250,250))
    z=net(tren+(0,3),6); to_(a,x0,y0,np.minimum(z,mm),(150,140,150))                                # bóng mí lên lòng trắng
    to_(a,x0,y0,net(duoi,2.6),(20,18,30)); to_(a,x0,y0,net(tren,5.2),(14,12,16)); to_(a,x0,y0,net(nep,2.6),(22,24,44))
BT=((257,347),(313,341),(287,360),(284,343),13.5,(112,148,205),dict(dinh=328,xd=286,che=[(256,344),(262,326),(278,314),(298,314),(311,326),(314,341),(303,357),(285,361),(266,356)]))
BP=((374,347),(441,344),(408,360),(404,341),14.5,(112,148,205),dict(dinh=327,xd=407,che=[(373,345),(379,326),(394,312),(418,314),(434,326),(443,343),(428,356),(408,361),(388,357)]))
# ---- khẩu hình Roefs: (giây, độ mở dọc, độ rộng, kiểu)
KHAU=[(-.1,.0,1.,0),(.03,.0,1.,0),(.09,1.,.62,1),(.24,.95,.6,1),(.32,.18,.8,1),(.41,.18,.85,1),(.47,.62,1.,1),(.56,.5,1.,1),(.62,.15,.9,1),(.68,.5,.5,1),(.80,.55,.45,1),(.93,.25,.6,1),(1.02,.0,1.,0)]
def khau(t):
    if t<=KHAU[0][0] or t>=KHAU[-1][0]: return 0,0,1.
    for a,b in zip(KHAU,KHAU[1:]):
        if t<=b[0]: k=float(muot(t,a[0],b[0])); return (1 if (a[3] if k<.5 else b[3]) else 0),a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k
def mieng_roefs(a,mo,rong):
    cx,cy,g=532,484,24; x0,y0,x1,y1=420,390,650,580; F=[]
    def el(rx,ry,dy=0,cat=None):
        z=lop(x0,y0,x1,y1); n=np.deg2rad(g); c=(cx-dy*np.sin(n),cy+dy*np.cos(n)); cv2.ellipse(z,tuple(int((v-o)*SS*16) for v,o in zip(c,(x0,y0))),(int(rx*SS*16),int(ry*SS*16)),g,0,360,255,-1,cv2.LINE_AA,4); return z
    rx,ry=58*rong,6+36*mo; d=ry*.25
    to_(a,x0,y0,el(rx+9,ry+9,d),(118,132,205)); to_(a,x0,y0,el(rx+4.5,ry+4.5,d),(14,12,16)); trong=el(rx,ry,d); to_(a,x0,y0,trong,(34,22,92))
    if rong>.7: to_(a,x0,y0,np.minimum(trong,el(rx*.82,ry*.55,d-ry*.75)),(248,250,250))                                     # hàm răng trên
    to_(a,x0,y0,np.minimum(trong,el(rx*.7,ry*.5,d+ry*.75)),(92,92,205))                                                     # lưỡi
