# every figure as one flat cut-out for camera tests: b/<name>.png (run in the work folder, after cutall.py)
import cv2,numpy as np,os,crops0,gloves
os.makedirs('b',exist_ok=True)
def hair(c):
    b,g,r=[c[...,i].astype(int) for i in range(3)]; mx=c[...,:3].max(2).astype(int); sat=mx-c[...,:3].min(2); soft=sat*255<130*mx; e=cv2.erode((c[...,3]>200).astype(np.uint8),np.ones((9,9)))==0
    m=soft&(b-r>14)&(b>=g-6)&(g>60)&(c[...,3]>0); y=np.arange(c.shape[0])[:,None]<c.shape[0]*.5; m=(cv2.dilate((m&y).astype(np.uint8),np.ones((3,3)))>0)&(b-r>-8)&(b>=g-14)&soft; L=c[...,:3].mean(2)[m]; c[m,:3]=np.stack([L*.12+12,L*.17+15,L*.25+22],1).clip(0,255); c[m,3]=(c[m,3]*np.clip(1.15-L/235,.12,1)).astype(np.uint8); return c
F={'m_run':('3',1),'klose':('3',3),'schu3':('3',12),'khed':('3',13),'calm':('4',1),'dive':('4',3),'sit':('4',8),'crun':('4',5),'wag':('5',1),'vol5':('5',2),'shrug':('5',11),'srun':('5',13),'m_kick':('6',1),'s_kick':('6',2),'s_vol':('6',4),'oscar':('6',3),'dante':('8',1),'lsing':('8',3),'ferna':('8',58),'marc':('8',36),'m2':('2',1),'k2':('2',2),'kh2':('2',4),'kroos':('2',5),'cb_set':('9',1),'cb_dive':('9',3),'cb_reach':('9',4),'cb_rush':('9',5),'l_back':('10',1),'l_front':('10',2),'marc_set':('10',17),'maic':('10',34),'boat':('11',1),'neuer':('11',2),'ozil':('11',4),'s_right':('11',5)}
for n,(s,i) in F.items(): i_=hair(crops0.get(s,i)); cv2.imwrite(f'b/{n}.png',gloves.glove(i_) if s=='4' else i_)
M='/home/user/obstacle-game/funny-football/toon2/ep74/tilt/film/m/'; C=lambda n:cv2.imread(M+n+'.png',-1)
for n in ('luiz','mull'): cv2.imwrite(f'b/{n}.png',C(n))
def over(a,b,x,y):
    h,w=b.shape[:2]; q=a[y:y+h,x:x+w]; b=b[:q.shape[0],:q.shape[1]]; k=b[...,3:]/255.; q[...,:3]=q[...,:3]*(1-k)+b[...,:3]*k; q[...,3]=np.maximum(q[...,3],b[...,3])
A=np.zeros((1300,620,4),np.uint8); ox,oy=60,300; over(A,C('c_back'),ox,oy); P=np.zeros((1300,72,4),np.uint8); P[...,:3]=np.linspace(255,190,72)[None,:,None]; P[...,3]=255; P[:,[0,1,2,3,-1,-2,-3,-4],:3]=15; over(A,P,ox+153-36,0)
h=C('h_scream'); h=cv2.resize(h,None,fx=.86,fy=.86,interpolation=3); over(A,h,ox+290-int(180*.86),oy+316-int(412*.86))
for n in ('c_col','c_leg','c_hand','c_arm'): over(A,C(n),ox,oy)
cv2.imwrite('b/cling.png',A)

SL=48
def turn(n,out,quad,sg):   # sg +1 light print, -1 dark print   # quad: name-and-number patch (centre x, y, w, h, degrees) on the original
    i=cv2.imread(f'b/{n}.png',-1); W=i.shape[1]; cx,cy,w,h,a=quad; f=i[:,::-1].copy(); mask=np.zeros(i.shape[:2],np.uint8); M=lambda x,an:cv2.boxPoints(((float(x),float(cy)),(float(w),float(h)),float(an))).astype(np.int32)
    # clean shirt under the mirrored print, then the print turned the other way
    cv2.fillPoly(mask,[M(W-1-cx,-a)],255); g=f[...,:3].copy(); L=cv2.cvtColor(g,cv2.COLOR_BGR2GRAY).astype(int); med=int(np.median(L[mask>0])); pr=((sg*(L-med)>SL)&(mask>0)).astype(np.uint8); pr=cv2.dilate(pr,np.ones((9,9))); g=cv2.inpaint(g,pr,7,cv2.INPAINT_TELEA)
    R=cv2.getRotationMatrix2D((cx,cy),2*a,1); R[0,2]+=W-1-2*cx; p=cv2.warpAffine(i[...,:3],R,(W,i.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); pl=cv2.cvtColor(p,cv2.COLOR_BGR2GRAY).astype(int); pm=((sg*(pl-med)>SL)&(mask>0)).astype(np.float32); pm=cv2.GaussianBlur(cv2.dilate(pm,np.ones((3,3))),(0,0),1)[...,None]
    f[...,:3]=(g*(1-pm)+p*pm).astype(np.uint8); cv2.imwrite(f'b/{out}.png',f)
turn('neuer','neuer_r',(467,333,158,190,-21),1); turn('cb_dive','cb_dive_r',(485,238,160,190,-27),-1)
o_=cv2.imread('b/oscar.png',-1); yy,xx=np.mgrid[:o_.shape[0],:o_.shape[1]]; o_[((xx-866)**2+(yy-868)**2<89**2)&(xx>793),3]=0; o_[:,803:][700:,:,3]=0; cv2.imwrite('b/oscar.png',o_)
