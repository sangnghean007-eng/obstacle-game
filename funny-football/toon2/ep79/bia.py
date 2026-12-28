from canh import *; import roi; from roi import Roi
from ao import vang,rd,clean,put,text,BLU,YEL
def cau(who,F,C,x,d,mv='dung-cho',t=.2,sc=None):
    X,Y,p=C(x,d,0); Roi(who,mv,scale=p*1.80/3428,ground=Y,x=X)(F,t)
B=[(lambda a:Sp(a,(-a.shape[1]/2,-a.shape[0])))(cv2.imread(f'/tmp/ep79/cut/B{i}.png',-1)[...,[2,1,0,3]]) for i in range(6)]
def keeper(F,C,i,x,hh,H0):  # hh metres tall, H0 its drawing height
    X,Y,p=C(x,.2,0); shadow(F,X,Y+3,hh*p*.7,.4); hinh(F,B[i],X,Y+4,hh*p/H0)
def ron(n,wipe,items):
    a=clean(rd(n)); a[:, :]=a; return vang(a,wipe,items)
if __name__=='__main__':
    L=[]
    C=Cam(f=1650,dc=16.2,gy=1330); F=nen(C); khung(F,C,0); keeper(F,C,0,.25,5.0,1117); khung(F,C,1); cau('alhassan-nassr-19',F,C,-.75,12.2,'di-bo',.3); bong(F,C,.25,11,RB); chu(F,9,'WOULD YOU',170,WH,150); chu(F,9,'SHOOT?!',230,YE,320); L.append(F)
    C=Cam(f=1500,dc=15,gy=1180); F=nen(C); khung(F,C,0); keeper(F,C,5,.0,4.4,1384); khung(F,C,1)
    a=ron('S30_2',[[(90,950),(220,950),(220,1040),(90,1040)],[(345,890),(500,890),(500,1100),(345,1100)],[(190,1060),(350,1060),(350,1153),(190,1153)]],[('KAFD',330,1080,150,0,BLU)]); s=Sp(a,(-a.shape[1]/2,-a.shape[0])); hinh(F,s,560,1925,.80); chu(F,9,'HE SCORED HIS.',130,WH,110); chu(F,9,'SO WHY?!',200,YE,250); L.append(F)
    C=Cam(f=1900,dc=17.5,gy=1400); F=nen(C); khung(F,C,0); keeper(F,C,0,0,4.6,1117); khung(F,C,1); cau('ronaldo-nassr-7',F,C,-.62,12.4,'dung-cho',.2); bong(F,C,.05,11.2,RB); chu(F,9,'THE GOALKEEPER',128,WH,120); chu(F,9,'WHO KEPT GROWING',128,YE,260); L.append(F)
    cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(f,(648,1152),interpolation=3) for f in L])[...,::-1])
