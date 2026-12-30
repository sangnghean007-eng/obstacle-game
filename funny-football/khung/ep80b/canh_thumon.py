# canh_thumon.py: "Four-nil down. Twice." Lammens ở Anfield, 3 cú máy từ clip thumon-1.mp4. python3 canh_thumon.py ra.mp4 [wav] | --soi sheet.jpg fps t0 t1
import sys; from phim import *
f='thumon-1.mp4'; HIT=.70; NET2=1.36; END=3.55                                # .70 bóng qua đầu găng; 1.36 bóng căng lưới sát máy
C=[(0.,f,[(0,.45),(.34,1.45),(.70,2.62),(1.33,5.45)],[(0,1.0,540,960),(.70,1.03,560,940),(1.33,1.07,570,1010)],[(1.16,16)]),
   (1.33,f,[(0,5.99),(.14,6.55),(.38,7.25),(.72,8.35)],[(0,1.16,470,960),(.12,1.0,540,960),(.72,1.04,540,980)],[(.03,30)]),
   (2.05,f,[(0,11.1),(1.50,13.9)],[(0,1.0,540,960),(1.50,1.13,520,1010)])]
CAP=[dict(at=.06,a=0,b=1.18,words=[('FOUR-NIL',.0),('DOWN.',.44)],y=150,size=150,hold=.02),dict(at=1.36,a=0,b=.60,words=[('*TWICE.',0.)],y=230,size=230,hold=.02)]
def mau():                                                                   # bóng vàng mẫu từ khung tĩnh cũ
    a=cv2.cvtColor(cv2.imread(HERE+'/mau/may-thumon-2.jpg'),cv2.COLOR_BGR2RGB); r=54.5; return cv2.warpAffine(a,np.float32([[380/r,0,400-577*380/r],[0,380/r,400-334*380/r]]),(800,800),flags=cv2.INTER_CUBIC).astype(np.float32)
SP=mau(); Y_,X_=np.mgrid[0:1920,0:1080]
def ve(o,x,y,r,q,che=None):
    L=3.+r*.02; M=cv2.getRotationMatrix2D((400,400),q,r/380); M[:,2]+=[x-400,y-400]; b=cv2.warpAffine(SP,M,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); d=np.hypot(X_-x,Y_-y); g=1 if che is None else 1-che
    k=lambda R:(np.clip(R-d+.5,0,1)*g)[...,None].astype(np.float32); o=o*(1-k(r+L))+np.array([18,18,24],np.float32)*k(r+L); return o*(1-k(r))+b*k(r)
def cam_M(i,v):
    z,x,y=lerp(C[i][3],v)
    for h,k in (C[i][4] if len(C[i])>4 else ()):
        d=v-h
        if d>=0: x+=k*np.exp(-d*14)*np.sin(d*95); y+=k*np.exp(-d*14)*np.cos(d*80)
    z=max(z,1.); hx,hy=W/2/z,H/2/z; x=clip(x,hx,W-hx); y=clip(y,hy,H-hy); return np.float32([[z,0,540-z*x],[0,z,960-z*y]])
def bongbay(o,v):                                                            # từ sau máy, bay qua đầu máy vào góc cao, chạm lưới trong rồi rơi sau lưng anh
    if v<.44: return
    if v<HIT+.06: u=(v-.44)/(HIT+.06-.44); r=1/(1/170+(1/62-1/170)*u); x=640+(872-640)*u**.9; y=-190+(470+190)*u**.85; q=-160*u
    else: e=v-HIT-.06; r=62-10*min(1,e/.1); x=872-125*(1-np.exp(-e*5)); y=470+2000*max(0,e-.03)**2; q=-160-e*90
    n=int(round(lerp(C[0][2],v)[0]*30)); im=src(f)[n]; h=cv2.cvtColor(im,cv2.COLOR_RGB2HSV); m=((h[...,0]>18)&(h[...,0]<40)&(h[...,1]>95)&(h[...,2]>90)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)),np.ones((9,9),np.uint8)).astype(np.float32)
    o[:]=cv2.warpAffine(ve(im.astype(np.float32),x,y,r,q,m if v>HIT else None).astype(np.float32),cam_M(0,v),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def over(o,t,i,v):
    if i==0: bongbay(o,v); (t<1.15) and name(o,t,.05,'LAMMENS',190,560)
    caption(o,t,CAP)
if __name__=='__main__':
    if sys.argv[1]=='--soi':
        fp,a,b=map(float,sys.argv[3:6]); L=[]
        for t in np.arange(a,b,1/fp): o,i,v=khung(C,t); over(o,t,i,v); L.append(cv2.resize(np.clip(o,0,255).astype(np.uint8),(236,420),interpolation=cv2.INTER_AREA))
        n=8
        while len(L)%n: L.append(np.zeros_like(L[0]))
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(L[k:k+n]) for k in range(0,len(L),n)]),cv2.COLOR_RGB2BGR))
    else: render(C,END,over,sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None)
