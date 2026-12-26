import sys; sys.path.insert(0,'/tmp/w/snd/funny-football/toon2/ep74/sound'); from kit import *
import subprocess
L=57.8; d=Desk(L); V={}
def v(n,t,g=.16,muf=False,pan=0):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/w/an/v_{n}.wav','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    if muf: x=tiles(filt(x,250,1500),.5)
    d.put(nrm(x,g),t,1,pan); V[n]=(t,t+len(x)/S)
tense=nrm(rd('boo_fade_mutter.mp3'),.02); bed=np.zeros(d.N); c=filt(R.normal(size=d.N),250,1600); bed+=c/np.sqrt((c**2).mean())*.012*(1+.3*np.sin(np.arange(d.N)/S*1.1)); 
q=np.arange(d.N)/S; duck=np.where((q>17.0)&(q<20.4),.0,1.)*np.where((q>41.7)&(q<44.1),.15,1.)*np.where(q>53,.25,1.); d.put(bed*filt(duck,4),0)       # the match on the television
roar=rd('goal_roar.mp3'); roar=roar[np.argmax(np.abs(roar)>.1*np.abs(roar).max()):]
def goal(t,g=.12,l=2.0): x=nrm(roar[:int(l*S)],g); x*=np.minimum(1,(len(x)-np.arange(len(x)))/(.6*S)); kick(d,t-.32,.5); net(d,t,.3); d.put(filt(x,200,5000),t+.02)
def groan(t,k=3,g=.10):                                                  # the family's "ohh", made of falling saw tones
    for f in (150,205,280)[:k]:
        n=tt(.8); p=2*np.pi*np.cumsum(f*(1.1-.35*n/.8))/S; s=sum(np.sin(h*p)/h for h in range(1,12)); d.put((filt(s,380,640)+.5*filt(s,800,1100))*np.sin(np.pi*n/.8)**.6*g,t)
def door(t,g=.5): d.boom(t,120,70,.05,g); d.hiss(t,.012,500,4000,g*.7)
def creak(t,l=.35): squeak(d,t,.05,True,l,.4)
def drip(t,g=.22): n=tt(.09); d.put(tiles(np.sin(2*np.pi*np.cumsum(900+900*(n/.09)**2)/S)*np.exp(-n/.025),.5),t,g,.3)
def flush(t,l=1.7): n=tt(l); d.put((filt(R.normal(size=len(n)),300,2600)+.5*filt(R.normal(size=len(n)),90,400))*np.minimum(1,n/.12)*np.exp(-np.maximum(0,n-.7)/.4)*(1+.3*np.sin(2*np.pi*9*n)),t,.35,.3)
def steps(t,n,gap): [d.boom(t+i*gap,130,60,.035,.32) or d.hiss(t+i*gap,.008,400,2500,.12) for i in range(n)]
v('q',.35,.17); goal(3.0,.10,1.5); groan(3.15); v('relax',4.4); steps(5.5,5,.26); creak(6.3); door(7.38)
for t,n,dt in ((8.3,'g2',.62),(10.6,'g3',.6),(12.5,'g4',.6),(14.7,'g5',.5)): goal(t); groan(t+.1,2 if t>9 else 3,.09); v(n,t+dt,.12,True,.3)
flush(15.7); door(17.0,.8); d.hiss(17.0,.03,900,7000,.3); v('five',17.35,.19); cr=rd('crickets_silence.mp3'); d.put(nrm(cr[:int(1.6*S)],.05),18.85); drip(19.6,.12)
v('boy1',20.35,.16); flap(d,22.55,4,.3); d.boom(22.75,90,45,.2,.4); v('sit',23.85,.18); d.boom(24.25,120,50,.09,.6); squeak(d,24.2,.1,False)
# second half: a clock, and water wherever he listens
for i in range(14): n=tt(.03); d.put(np.sin(2*np.pi*(1900 if i%2 else 1500)*n)*np.exp(-n/.006),25.3+i*.52-(i*i*.004),.14,-.3)
n=tt(1.2); d.put(filt(R.normal(size=len(n)),900,5000)*np.sin(np.pi*n/1.2)**.5*(1+.5*np.sin(2*np.pi*14*n)),26.4,.13,-.2)
for i,t in enumerate((28.0,29.5,30.1,30.6)): drip(t,.2+.03*i)
v('fine',28.2,.13); steps(31.2,5,.27); creak(32.75,.2); goal(33.0,.14); groan(33.15); v('touch',33.75,.17); v('tie',35.85,.18); d.hiss(36.6,.09,800,5000,.35); squeak(d,36.7,.14,True,.25)
for i in range(12): d.boom(37.2+i*(.42-.012*i),75,44,.07,.28+.02*i)
kick(d,39.45,.9)
n=tt(.9); d.put(sum(np.sin(2*np.pi*f*n)*np.exp(-n/k) for f,k in((523,.3),(1310,.2),(2210,.1)))/3,39.8,.5,-.2)
goal(41.2,.10,.6); n=tt(1.3); d.put(tiles(filt(R.normal(size=len(n)),1200,4200)*np.minimum(1,n/.1)*np.minimum(1,(1.3-n)/.3),.1),41.4,.10,.3); drip(42.4,.3); v('sorry',42.75,.14)
v('boy2',44.2,.17); v('go',46.35,.19); steps(46.5,5,.2); door(47.8,.7); 
t=tt(1.35); d.put(snr:=np.concatenate([snare(.25+.05*i)[:int(.06*S)] for i in range(22)])*1.,47.95,.5)
goal(49.2,.2,3.6); fw=rd('crowd_laugh_jeer.mp3'); d.band(49.35,8,.42,.75); v('miss',51.2,.15,True,.3)
v('q',53.4,.17); v('no',55.65,.13,True,.2); drip(57.35,.3)
d.save('/tmp/w/an/mix.wav',5)
