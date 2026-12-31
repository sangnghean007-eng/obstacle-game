"""canh4.py : các cảnh hành động 2012 dựng bằng hình nguyên người"""
from canh3 import *
CV=Day([(0,'V1_1'),(.12,'V1_2'),(.25,'V1_3'),(.42,'V1_4'),(.64,'V2_1'),(.82,'V2_2'),(1.6,'V2_2')])
def c6g(t):
    ta=.42; cf=((.35,-4.8,1.1),(-.1,8,1.75),66); s=San_('6g2',*cf,dem=1,cot=False); s.ts=cf; r=rung(t,ta,20); cam=cam_(s,540+KH(t,[(0,-20),(.8,75)])+r[0],960+r[1],1.16); O=nen(s,t,cam,2.)
    for f in PHUG: f(O,s,cam,t)
    PP=[(0,(-.25,9.5,.7)),(ta,(0,.2,2.12)),(ta+.12,(0,-1.15,2.3)),(1.0,(.05,-1.0,1.3)),(1.35,(.1,-1.0,.11))]; P=KH(t,PP,'t'); b=lambda:bongx(O,s,cam,P,(-t*12,2,0),1,keo=[tuple(KH(max(0,t-.09),PP,'t'))] if t<ta+.1 else None)
    if P[1]>.6: b()
    xH=float(KH(t,[(0,-.12),(.12,.0),(.42,.50),(.82,.92),(1.4,.98)])); d=CV.cao(t); hz=d if t<.16 else d+float(KH(t,[(.16,0),(.40,.42),(.52,.36),(.72,.05),(.82,0)])) if t<.42 else d+(.20-d)*float(muot(t,.42,.82))+float(KH(t,[(.40,.42),(.52,.36),(.72,.05),(.82,0)]))*(1-float(muot(t,.5,.82)))
    X,Y,p=rakhung(s.p((xH,.5,hz)),cam); Q=CV.Q(t); xs=[Q[k][0] for k in('aG','aX','N','H')]; g=rakhung(s.p((xH,.5,0)),cam); bongde(O,g[0]+(min(xs)+max(xs))/2*p,g[1],p*max(.32,(max(xs)-min(xs))/2+.1),p*.10,.6/(1+max(0,hz-d)*2)); CV.ve(O,t,p,{'H':(X,Y)})
    if P[1]<=.6: b()
    L=luoitruoc(s,'6g2'); z9=cam[2]; L=cv2.warpAffine(L,np.float32([[z9,0,540-cam[0]*z9],[0,z9,960-cam[1]*z9]]),(W,H)); a=22*np.exp(-(t-ta-.1)*4)*(t>ta+.1); X,Y,_=rakhung(s.p((0,-1.1,2.2)),cam)
    if a>1: yy,xx=np.mgrid[0:H,0:W].astype(np.float32); yx=max(rakhung(s.p((0,z_,2.44)),cam)[1] for z_ in(0,-1.,-2.))+26; d_=np.exp(-((xx-X)**2+(yy-Y)**2)/(2*150**2))*np.clip((yy-yx)/110,0,1); L=cv2.remap(L,(xx-(xx-X)*d_*.02*a).astype(np.float32),(yy-(yy-Y)*d_*.02*a+d_*a*2.2).astype(np.float32),cv2.INTER_LINEAR)
    O[:]=O*(1-L[...,3:]/255)+L[...,:3]; loe(O,t,ta+.1,.1,.3); CH(O,'DOWN THE',170,170,t,.1); CH(O,'MIDDLE!',350,240,t,.5,VA); c2c.hz=0; return O
PHUG=[]
# 2d: Lampard chạy về phía máy, giơ tay ăn mừng, cuối cảnh tay hạ dần vì không nghe còi
LFD=Day([(-.06,'LF1_2'),(.12,'LF1_3'),(.30,'LF1_2'),(.48,'LF1_3'),(.66,'LF1_2'),(.84,'LF2_1'),(1.3,'LF2_1')])
D08F,D17F=Day([(-.5,'DB_4'),(.5,'DB_1'),(2,'DB_1')]),Day([(-.5,'DA_4'),(.62,'DA_1'),(2,'DA_1')])
def c2d(t):
    s=San_('2d2',(.4,13.4,.95),(-.1,24,1.45),56,cot=False); y=20.2-2.5*t+.55*max(0,t-.7); x=-.35+.35*t; g=rakhung(s.p((x,y,1.05)),(540,960,1.)); cam=cam_(s,g[0]+30*np.sin(t*2),g[1]-60,KH(t,[(0,1.55),(1.1,1.45)])); O=nen(s,t,cam,2.2)
    nguoi_(O,s,cam,D08F,t+.05,1.45-.1*t,27.5-1.2*t); nguoi_(O,s,cam,D17F,t,-2.3+.1*t,29.5-1.2*t)
    nguoi_(O,s,cam,LFD,t,x,y,nh=.07*abs(np.sin(np.pi*(t+.06)/.18))*(t<.75))
    CH(O,'“YES!”',230,250,t,.02,VA); return O
if __name__=='__main__': xem_(globals(),sys.argv[1:])
