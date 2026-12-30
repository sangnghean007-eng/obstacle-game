"""Áo thật của Lammens ở Anfield 22/11/2026 (ảnh Getty trên The National 23/11): vàng chanh, ba sọc đen trên vai và cạnh quần, găng đen, giày bạc.
In lên ba khung TRƯỚC khi cho cử động. Khung 3 lật gương (nhìn từ sau lưới, anh bay về bên trái hình) và trả dây lưới trắng trên bóng."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def vai(o): h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); return cv2.morphologyEx(((h[...,0]>=19)&(h[...,0]<=36)&(h[...,1]>105)&(h[...,2]>85)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
def cuc(o,rect,dk,nho=25):                                                  # các mảng kín trong ô, không chạm mép ô
    x0,y0,x1,y1=rect; p=dk(cv2.cvtColor(o[y0:y1,x0:x1],cv2.COLOR_BGR2HSV)).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(p,connectivity=4); m=np.zeros(o.shape[:2],np.uint8)
    for i in range(1,n):
        x,y,w,h,a=s[i]
        if a>nho and x>0 and y>0 and x+w<x1-x0 and y+h<y1-y0: m[y0:y1,x0:x1][l==i]=1
    return m
def gang(o,rects,them=()):
    for r in rects:
        m=cuc(o,r,lambda h:(h[...,2]>115)&(h[...,1]<75)); m=cv2.dilate(m,np.ones((3,3),np.uint8)); g=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY).astype(np.float32); v=30+np.clip((g-110)/145,0,1)**1.6*62
        w=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None]; o[:]=(o*(1-w)+np.dstack([v*1.06,v,v*.97])*w).astype(np.uint8)
def giay(o,hinh):
    for P in hinh:
        z=np.zeros(o.shape[:2],np.uint8); cv2.fillPoly(z,[np.int32(P)],1); h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); m=((h[...,2]>30)&(h[...,2]<125)&(h[...,1]<95)&(z>0)).astype(np.uint8); g=cv2.cvtColor(o,cv2.COLOR_BGR2GRAY).astype(np.float32); v=135+np.clip((g-30)/70,0,1)*95
        w=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None]; o[:]=(o*(1-w)+np.dstack([v,v*.985,v*.96])*w).astype(np.uint8)
def chanh(o,bo=None):                                                       # vàng nghệ thành vàng chanh, chỉ trên áo quần tất
    m=cv2.GaussianBlur(vai(o).astype(np.float32)*(1 if bo is None else 1-bo),(0,0),1); h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,0]+=4.5*m; h[...,2]=np.minimum(255,h[...,2]*(1+.10*m)); o[:]=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
def phu(o,lop,mau,m):                                                       # in mực lên vải, giữ nếp gấp
    g=cv2.GaussianBlur(cv2.cvtColor(o,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32)/200; w=(lop/255.*m)[...,None]*.95; o[:]=(o*(1-w)+np.clip(np.array(mau,np.float32)*np.clip(g,.55,1.15)[...,None],0,255)*w).astype(np.uint8)
def soc(o,L,m,d=(5,12,19),w=4.2):                                           # ba sọc song song một đường
    S=4; k=np.zeros((o.shape[0]*S,o.shape[1]*S),np.uint8)
    for P,s in L:
        P=np.array(P,np.float32); t=np.linspace(0,1,40); c=np.cumsum(np.r_[0,np.hypot(*np.diff(P,axis=0).T)]); c/=c[-1]; Q=np.c_[np.interp(t,c,P[:,0]),np.interp(t,c,P[:,1])]; Q=cv2.blur(Q.astype(np.float32),(1,9)); T=np.gradient(Q,axis=0); N=np.c_[-T[:,1],T[:,0]]/np.hypot(*T.T)[:,None]*s
        for e in d: cv2.polylines(k,[np.int32((Q+N*e)*S)],False,255,int(w*S),cv2.LINE_AA)
    phu(o,cv2.resize(k,o.shape[1::-1],interpolation=cv2.INTER_AREA),(34,32,32),m)
def chu(o,t,x,y,co,goc,m,mau=(34,32,32)):
    S=4; i=Image.new('L',(1200,400)); d=ImageDraw.Draw(i); d.text((600,200),t,font=ImageFont.truetype(F,int(co*S)),fill=255,anchor='mm'); k=np.array(i); M=cv2.getRotationMatrix2D((600,200),-goc,1/S); M[:,2]+=(x-600,y-200); phu(o,cv2.warpAffine(k,M,o.shape[1::-1],flags=cv2.INTER_AREA),mau,m)
def adidas(o,x,y,c,goc,m):
    S=8; k=np.zeros((60*S,60*S),np.uint8)
    for i,h in enumerate((.42,.72,1.0)): a=(i-1)*.36*c; cv2.fillPoly(k,[np.int32([[ (30+a-.15*c-h*c*.28)*S,(30+c*.4-h*c*.75)*S ],[(30+a+.10*c-h*c*.28)*S,(30+c*.4-h*c*.75-.12*c)*S],[(30+a+.19*c)*S,(30+c*.4)*S],[(30+a-.10*c)*S,(30+c*.4)*S]])],255,cv2.LINE_AA)
    M=cv2.getRotationMatrix2D((30*S,30*S),-goc,1/S); M[:,2]+=(x-30*S,y-30*S); phu(o,cv2.warpAffine(k,M,o.shape[1::-1],flags=cv2.INTER_AREA),(34,32,32),m)
def huyhieu(o,x,y,c,goc,m):
    e=np.deg2rad(goc); R=np.array([[np.cos(e),-np.sin(e)],[np.sin(e),np.cos(e)]]); P=lambda L:np.int32((np.array(L)*c@R.T+(x,y))*16); lop=lambda f:(lambda k:(f(k),k)[1])(np.zeros(o.shape[:2],np.uint8))
    ngoai=lop(lambda k:cv2.fillPoly(k,[P([(-.5,-.55),(0,-.62),(.5,-.55),(.5,.1),(.32,.42),(0,.62),(-.32,.42),(-.5,.1)])],255,cv2.LINE_AA,4)); phu(o,ngoai,(34,32,32),m)
    phu(o,lop(lambda k:cv2.fillPoly(k,[P([(-.3,-.32),(.3,-.32),(.3,.08),(.18,.28),(0,.42),(-.18,.28),(-.3,.08)])],255,cv2.LINE_AA,4)),(40,235,245),m)
    phu(o,lop(lambda k:cv2.fillPoly(k,[P([(-.12,-.2),(.12,-.2),(.16,.1),(0,.28),(-.16,.1)])],255,cv2.LINE_AA,4)),(34,32,32),m)
def main():
    # khung 2, bay
    o=cv2.imread('mau/may-thumon-2-khongbong.jpg'); gang(o,[(55,472,185,575),(585,405,712,550)]); giay(o,[[(22,858),(30,832),(72,816),(82,842),(56,864),(28,875)],[(42,1012),(50,975),(80,932),(106,932),(100,965),(72,1008),(46,1014)]]); chanh(o); m=vai(o)
    soc(o,[([(462,612),(505,594),(560,556),(606,520)],1),([(388,574),(330,572),(270,562),(205,548)],-1),([(248,712),(200,730),(158,752)],-1),([(346,795),(300,850),(252,884)],1)],m)
    adidas(o,352,612,24,20,m); huyhieu(o,436,640,24,20,m); chu(o,'Snapdragon',372,668,17,24,m); cv2.imwrite('mau/tm-bay.jpg',o,[1,95]); R=[o]
    # khung 4, ôm đầu
    o=cv2.imread('mau/may-thumon-4.jpg'); B=np.zeros(o.shape[:2],np.float32)
    for x,y,r in ((95,825,46),(12,797,28),(35,920,50),(665,847,50),(695,977,68),(575,1104,88),(90,1215,110),(680,1200,130)): cv2.circle(B,(x,y),r,1,-1)
    gang(o,[(262,465,372,655),(378,465,502,660)]); giay(o,[[(12,1030),(80,1000),(110,982),(182,1012),(180,1068),(20,1068)],[(366,1095),(398,1060),(420,1028),(472,1035),(470,1068),(455,1105),(440,1130),(368,1130)]]); chanh(o,B); m=vai(o)*(B<.5)
    soc(o,[([(498,588),(552,610),(584,662),(588,712)],1),([(592,850),(597,920),(578,978)],1)],m)
    adidas(o,372,690,22,0,m); huyhieu(o,452,690,24,0,m); chu(o,'Snapdragon',424,732,16.5,0,m); cv2.imwrite('mau/tm-omdau.jpg',o,[1,95]); R.append(o)
    # khung 3, bóng căng lưới (lật gương)
    o=cv2.flip(cv2.imread('mau/may-thumon-3.jpg'),1); g=cv2.flip(cv2.imread('/tmp/tm3goc.png'),1); k=np.zeros(o.shape[:2],np.uint8)
    for L in ([(160,53),(210,47),(275,48),(340,50),(410,57)],[(95,170),(137,149),(188,150),(238,155),(303,158),(369,165),(430,176)],[(100,258),(140,269),(190,278),(243,283),(305,287),(370,290),(430,294)],
              [(178,40),(150,100),(137,149),(135,210),(142,269),(165,330),(192,385)],[(283,35),(255,100),(240,155),(237,220),(243,283),(262,340),(285,400)],[(408,50),(385,110),(370,165),(366,230),(371,290),(386,350)]):
        cv2.polylines(k,[np.int32([(x,y+380) for x,y in L])],False,255,15,cv2.LINE_AA)
    w=k[...,None]/255.; o=(o*(1-w)+g*w).astype(np.uint8); C=np.zeros(o.shape[:2],np.float32); cv2.circle(C,(264,571),166,1,-1)
    gang(o,[(15,990,110,1055),(135,1010,265,1075)]); giay(o,[[(474,896),(496,894),(504,940),(484,938)],[(610,916),(650,924),(692,965),(686,980),(640,970),(612,936)]]); chanh(o,C); m=vai(o)*(C<.5)
    soc(o,[([(262,915),(300,945),(325,1000)],1),([(395,925),(450,935),(505,945)],1)],m,(4,10,16),3.6); cv2.imwrite('mau/tm-luoi.jpg',o,[1,95]); R.append(o)
    cv2.imwrite('/tmp/x.png',np.hstack([R[0][340:1040],R[1][420:1120],R[2][380:1080]]))
if __name__=='__main__': main()
