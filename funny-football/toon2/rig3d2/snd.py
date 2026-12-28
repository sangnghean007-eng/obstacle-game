import sys;sys.path.insert(0,'/root/w/au/funny-football/khung/audio')
import lib;from lib import *
END=7.1;M=np.zeros((int(R*END),2));EL='/home/user/obstacle-game/funny-football/toon2/sfx/el/';VO='/mnt/project-files/ronaldo-nhay-mat/canh-mau/giong-titan.mp3'
def tone(f,d,dec):x=t_(d);return norm(np.sin(6.283*f*x)*np.exp(-x*dec))
def ping():return norm(tone(2093,.9,6)+.7*tone(3136,.9,7)+.4*tone(4699,.9,9))
def boom(d=1.1):x=t_(d);return norm(np.sin(6.283*(42*x+26*.08*(1-np.exp(-x/.08))))*np.exp(-x*3.6)+.2*lp(nz(d),500)*np.exp(-x*9))
def bed(a,b,br,k,f0=.1,f1=.25):add(M,fade(crowd(b-a,br),f0,f1),a,k);add(M,fade(crowd(b-a,br),f0,f1),a,k*.5,-.6)
def beat():
    b=thump(52,.3);y=np.zeros(int(.6*R));y[:len(b)]+=b;i=int(.2*R);y[i:i+len(b)]+=.7*b;return norm(y)
def step(l):return norm(thump(88,.14)+.35*bp(nz(.14),1200,5200)*np.exp(-t_(.14)*45))*l
add(M,ping()[:int(.5*R)],0,.12);add(M,boom(),.08,.6);bed(0,5.75,.8,.30,.02,.35)
roar=load(EL+'boo_stadium_8s.mp3');add(M,roar[:int(3*R)]*np.linspace(1,.35,int(3*R)),.05,.24,.3)
# boots: Ronaldo steps twice every 19 frames, Rooney twice every 18; louder as the camera nears
for P,o,pan in((19,3,.35),(18,7,-.35)):
    k=0
    while (o+k*P/2)/30<END-.2:
        s=(o+k*P/2)/30;add(M,step(.8+.2*(k%2)),s,.20+.05*s if s<5.7 else .16,pan);k+=1
for s in(.0,.95,2.6):add(M,whoosh(.5,300,1800),s+.1,.16)
for i,s in enumerate((3.55,4.15,4.65,5.05,5.4)):add(M,beat(),s,.35+.08*i)
r=t_(1.5);add(M,norm(np.sin(6.283*(80*r+70*r*r))*r**2+.6*bp(nz(1.5),600,3000)*r**2),4.22,.24)
add(M,boom(),5.74,.7);add(M,whoosh(.35,500,3000),5.66,.4)
add(M,ping(),6.14,.42,.2);bed(6.35,END,1.,.34,.12,.08);add(M,load(EL+'goal_roar.mp3')[:int(.8*R)],6.38,.16)
say=[(voice(VO,4.72,5.76),.2,1.05),(voice(VO,5.99,7.28),1.30,1.05),(voice(VO,7.76,10.80),2.75,1.05)]
finish('/tmp/snd.wav',M,say,[(0,0),(2.5,-1),(3.4,-4),(5.0,-1),(5.6,0),(5.9,-4),(6.1,-2),(6.3,0),(END,0)])
