"""Puppet sheets for the final: 7 Ronaldo, 19 Al-Hassan, 30 Al-Nemer, 15 Telles in yellow; 29 Al-Dawsari in blue. Source: S21 (Ronaldo MU), nine pieces."""
from ao import *; import shutil,sys
from khau import _near,_depth,_da,lum
K='/tmp/kho/roi/'
P={'N7':('RONALDO','7',YEL,BLU,None,None),'N19':('ALHASSAN','19',YEL,BLU,(196,144,108),(26,22,22)),'N30':('ALNEMER','30',YEL,BLU,(168,112,78),(24,20,20)),'N15':('TELLES','15',YEL,BLU,(206,150,112),(52,36,28)),'N29':('GHAREEB','29',YEL,BLU,(180,126,92),(24,20,20)),'N78':('LAJAMI','78',YEL,BLU,(160,106,74),(24,20,20)),'H29':('ALDAWSARI','29',np.array([30,104,222.]),np.array([250,250,250.]),(164,108,76),(22,19,20)),'N2':('ALGHANNAM','2',YEL,BLU,(208, 156, 120),(24,20,20)),'N17':('ALKHAIBARI','17',YEL,BLU,(146, 96, 68),(24,20,20)),'N14':('ALNAJEI','14',YEL,BLU,(158, 104, 74),(24,20,20)),'H16':('ALDAWSARI','16',np.array([30,104,222.]),np.array([250,250,250.]),(124, 82, 60),(24,20,20)),'H8':('NEVES','8',np.array([30,104,222.]),np.array([250,250,250.]),(222, 168, 130),(24,20,20)),'H9':('MITROVIC','9',np.array([30,104,222.]),np.array([250,250,250.]),(226, 172, 136),(24,20,20)),'H28':('KANNO','28',np.array([30,104,222.]),np.array([250,250,250.]),(96, 62, 46),(24,20,20)),'H87':('ALTAMBAKTI','87',np.array([30,104,222.]),np.array([250,250,250.]),(134, 88, 62),(24,20,20)),'H66':('ABDULHAMID','66',np.array([30,104,222.]),np.array([250,250,250.]),(142, 92, 64),(24,20,20)),'H14':('ALHAMDAN','14',np.array([30,104,222.]),np.array([250,250,250.]),(170, 114, 80),(24,20,20)),'REF':(' ',' ',np.array([206,34,44.]),np.array([250,250,250.]),(206, 150, 112),(24,20,20)),'BOY':(' ',' ',np.array([120,226,90.]),np.array([20,20,24.]),(170, 114, 80),(24,20,20))}
def piece(i,who):
    name,num,C,T,skin,hair=P[who]; a=cv2.imread(f'{K}S21_{i}.png',-1)[...,[2,1,0,3]].copy(); a=clean(a); h,w=a.shape[:2]; Y,X=np.mgrid[:h,:w]; d=_depth(a); c=a[...,:3].astype(int); r,g,b=c[...,0],c[...,1],c[...,2]
    sk=(r-g>18)&(r-g<96)&(r-b>30)&(r>105)&(g>66)&(r-b<140)
    if i==1:
        mk=(g>95)&(d>24)&(Y>270)&(Y<1010)&(X>90)&(X<640); n,lb,st,_=cv2.connectedComponentsWithStats(mk.astype('u1')); mk=np.isin(lb,[q for q in range(1,n) if st[q,4]>500]); a=_near(a,cv2.dilate(mk.astype('u1'),np.ones((21,21)))>0,6)
        gold=(a[...,0]>190)&(a[...,1]>120)&(Y>200)&(Y<1330); a=_near(a,cv2.dilate((gold&(d>8)).astype('u1'),np.ones((9,9)))>0,5); c=a[...,:3].astype(int); r,g,b=c[...,0],c[...,1],c[...,2]; sk=sk&(Y<215)
    if i in(2,4): sk&=Y>380; go=(Y>330)&(Y<560)&(r-b>70)&(g>1.0*r*.765)&(b<150); sk&=~go
    if i==4: sk&=~((Y>330)&(Y<480-.20*(X-83)-4))
    if i in(0,3,5): sk[:]=True
    if i==6: sk&=Y>560
    boot=np.zeros((h,w),bool)
    if i in(7,8): sk&=Y<240; boot=Y>845
    L=lum(a); red=(r-g>60)&(g<110)&~sk; white=(c.min(2)>120)&(c.max(2)-c.min(2)<40)&~sk; dark=(L>24)&(L<75)&(c.max(2)-c.min(2)<25)&(i in(7,8))&(Y>200)&(d>8)&~sk; other=~sk&~red&~white&~dark&(L>60)&(d>6)
    o=a[...,:3].astype(float)
    def dye(m,base,lo=.62):
        if m.any(): f=np.clip(.35+.65*L/base,lo,1.05)[...,None]; o[m]=(C*f)[m]
    dye(red&~boot,np.median(L[red&~boot]) if (red&~boot).any() else 1); dye(white&~boot,244.); dye(other&~boot,190.); dye(dark&~boot,np.median(L[dark&~boot]) if (dark&~boot).any() else 1,.8)
    if i in(7,8):                                                                          # ankle: the sock goes down to the boot; one clean top
        m=(Y>212)&(Y<310)&(d>9); o[m&~sk]=C
        if who[0]=='N': m=(Y>790)&(Y<=868)&(c.min(2)>120)&(d>8); o[m]=C*.97
        m=boot&(r-g>50); f=np.clip(.35+.65*L/110.,.5,1.35)[...,None]; o[m]=np.clip((np.array([226,232,236.]) if who in('N15','N78','N17') or who[0] in 'HRB' else {'N7':np.array([112,214,84.]),'N19':np.array([246,92,58.]),'N30':np.array([120,196,240.]),'N29':np.array([246,92,58.]),'N2':np.array([246,92,58.]),'N14':np.array([120,196,240.])}[who])*f,0,255)[m]; sw=boot&(c.min(2)>195)&(Y>905)&(Y<1010)&(X>190)&(X<420); o[sw]=np.array([30,34,44.])
    a[...,:3]=np.clip(o,0,255).astype('u1')
    if who in('REF','BOY') and i in(1,6,7,8): m=~sk&(d>6)&(((i==1)&(Y>1345))|(i==6)|((i>6)&(Y<850)&(Y>205))); a[m,:3]=np.clip(np.array([38,38,44.])*np.clip(L/150.,.5,1.3)[...,None],0,255)[m]
    if i==1:
        im=Image.new('L',(w,h),0); f=ImageFont.truetype(CB,int(150*min(1,6.4/len(name)))); cx,R0=345,760; adv=[f.getlength(q)+4 for q in name]; a0=-sum(adv)/2
        for q,v in zip(name,adv): an=(a0+v/2)/R0; G=Image.new('L',(260,260),0); ImageDraw.Draw(G).text((130,130),q,255,f,anchor='mm'); G=G.rotate(-np.degrees(an),Image.BICUBIC); im.paste(255,(int(cx+R0*np.sin(an)-130),int(365+R0*(1-np.cos(an))-130)),G); a0+=v
        ImageDraw.Draw(im).text((345,690),num,255,ImageFont.truetype(CB,560 if len(num)<2 else 480),anchor='mm'); a=put(a,[(np.array(im)/255.,T)])
        if who[0]=='N': m=(Y>200)&(Y<1330)&(d>14)&(np.abs(a[...,:3].astype(int)-C).max(2)<50); Tq=np.zeros((h,w),'f4'); [np.maximum(Tq,np.clip(3-np.abs(X-x-14*np.sin(Y/420.)),0,1),out=Tq) for x in range(110,720,105)]; a=put(a,[(Tq*m*.40,BLU)])
    if who=='N7' and i in(2,4) and i==4: m=(Y>380-0*X)&(Y<458)&(d>12); a[m,:3]=BLU*np.where(X<w*.35,.8,1.)[m][:,None]           # captain, left arm
    if who=='N7' and i==5: m=(Y>520)&(Y<590)&(d>9); a[m,:3]=(244,244,242)               # white wristband, left wrist
    a0_=a.copy()
    if skin:
        if i==1: q=_da(a,skin); a[:235]=np.where((Y<235)[...,None][:235],q[:235],a[:235]) if who!='x' else a[:235]
        else: a=_da(a,skin)
    if i==0:
        c=a0_[...,:3].astype(int); k=lum(a0_); m=(a[...,3]>0)&(k>24)&(k<110)&(c[...,0]<150)&(c[...,0]-c[...,2]<75)&(Y<h*.66)&~((X>w*.80)&(Y>150)); m=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_CLOSE,np.ones((7,7))); n,lb,st,_=cv2.connectedComponentsWithStats(m); m=lb==1+int(st[1:,4].argmax()); hc=np.array(hair or (38,30,27),float); f=np.clip(k/max(1,np.median(k[m])),.7,1.35)[...,None]; a[...,:3]=np.where(m[...,None],np.clip(hc*f,0,255),a[...,:3]).astype('u1')
        al=a[...,3].copy(); q=int(h*.5); al[:q]=cv2.morphologyEx(np.pad(al,60),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(61,61) if who!='N7' else (31,31)))[60:-60,60:-60][:q]; ed=(al>127)&(cv2.distanceTransform((al>127).astype('u1'),cv2.DIST_L2,5)<13)&(Y<q); a[ed,:3]=(17,15,19); a[...,3]=np.minimum(a[...,3],al)
    return a
if __name__=='__main__':
    R=[]
    for who in (sys.argv[1:] or P):
        L=[]
        for i in range(9):
            a=piece(i,who); cv2.imwrite(f'{K}{who}_{i}.png',a[...,[2,1,0,3]]); shutil.copy(f'{K}S21_{i}.npy',f'{K}{who}_{i}.npy'); m=a[...,3:]/255.; b=(a[...,:3]*m+np.array([120,180,110])*(1-m)).astype('u1'); k=min(420/b.shape[0],260/b.shape[1]); b=cv2.resize(b,None,fx=k,fy=k,interpolation=3); q=np.zeros((430,220,3),'u1'); q[:b.shape[0],:min(220,b.shape[1])]=b[:,:220]; L.append(q)
        R.append(np.hstack(L))
    cv2.imwrite('/tmp/a.jpg',np.vstack(R)[...,::-1])
