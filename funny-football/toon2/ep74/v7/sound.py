import sys; sys.path.insert(0,'/tmp/w/snd/funny-football/toon2/ep74/sound'); from kit import *
L=71.6; d=Desk(L); B=Desk(L); cut=lambda x,a,b:x[int(a*S):int(b*S)]
def ed(x,a=.012,b=.03): x=x.copy(); n=int(a*S); m=int(b*S); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
def wavf(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def v(p,t,g=.18): d.put(nrm(ed(wavf(p)),g),t)
def loop(x,a,b,g0,g1=None,fi=.08,fo=.15):
    n=int((b-a)*S); y=np.tile(x,int(n/len(x))+1)[:n]*np.linspace(g0,g1 if g1 is not None else g0,n); f=int(fi*S); h=int(fo*S); y[:f]*=np.linspace(0,1,f); y[-h:]*=np.linspace(1,0,h); B.put(y,a)
tense=nrm(rd('ep70/crowd_tense.mp3'),1); chant=nrm(rd('ep70/crowd_chant.mp3'),1); boo=nrm(rd('boo_stadium_8s.mp3'),1); boox=nrm(rd('boo_explosion.mp3'),1); roar=rd('goal_roar.mp3'); roar=nrm(roar[np.argmax(np.abs(roar)>.1*np.abs(roar).max()):],1); ooh=nrm(rd('../ooh_crowd.wav'),1)
nar,c1,c3,c5,c6,c7=[rd('ep74/'+f) for f in('nar_take1.mp3','com_take1.mp3','com_take3.mp3','com_take5.mp3','com_take6.mp3','com_take7.mp3')]
say=lambda t,g,*p:[d.put(nrm(ed(cut(*q[:3])),g),t+q[3]) for q in p]
# 1 the anthem, the stands, the first chance: loud, sure of itself
loop(chant,0,8.1,.10,.12,.01); d.band(3.6,5,.42,.7); v('/tmp/w/an/v_q.wav',.35,.2)
kick(d,6.85,.8); d.put(ooh[:int(1.4*S)],7.3,.16); loop(tense,8.1,9.9,.06); kick(d,8.45,.7)
def goal(t,kt,com=(),g=.09,k=1.): kick(d,kt,k); net(d,t,.55); d.put(ed(roar[:int(1.3*S)],.01,.7),t+.03,g); com and say(t+.12,.21,*com)
goal(9.95,9.78,[(c7,3.37,4.13,0),(c6,.75,1.64,.78)],.08); d.put(ooh[:int(1.0*S)],10.0,.12)
loop(chant,11.4,13.2,.12,.10); d.band(11.5,3,.5,.6)
# 2 the six minutes: no breath between them, the crowd gets quieter as the net gets louder
loop(tense,13.1,23.6,.07,.02); whoosh(d,13.0,.25,.2); kick(d,13.69,.8); d.boom(13.91,170,70,.05,.7); goal(14.49,14.31,[(c5,2.02,2.80,0),(c5,2.85,3.41,.78)],.05); d.put(ooh[:int(1.1*S)],15.6,.10)
kick(d,17.17,.6); goal(18.08,17.85,[(c5,3.93,4.62,0)],.03,1.2); d.hiss(19.03,.03,900,5000,.4); goal(19.55,19.38,[(c5,5.96,6.66,0),(c5,6.90,7.44,.68)],.02)
kick(d,21.05,.4); kick(d,21.75,.5); goal(22.42,22.25,[(c5,8.09,9.76,0)],.0)
for i in range(11): t=13.1+i*.95; d.boom(t,60,44,.09,.5); d.boom(t+.2,60,42,.07,.3)       # a heart
for i in range(5): d.boom(23.75+i*.09,140,75,.05,.5); d.hiss(23.75+i*.09,.01,500,3000,.2)
wind=nrm(rd('paper_flutter_wind.mp3'),1); d.put(ed(wind[:int(2.2*S)],.2,.5),24.2,.025)
d.put(ed(boox[:int(2.6*S)],.05,.4),26.4,.2)
# 3 half-time, the promise and the man who is missing
say(29.0,.19,(nar,.19,1.32,0)); say(30.35,.2,(nar,5.88,7.42,0)); d.hiss(30.3,.08,600,4000,.4); door=lambda t,g=.6:(d.boom(t,120,70,.05,g),d.hiss(t,.012,500,4000,g*.6))
d.put(filt(tiles(whistle(TUNE,.36)),1900)[:int(2.45*S)],32.05,.09,.2); say(32.75,.2,(nar,1.73,3.08,0))
# 4 second half
loop(tense,34.6,39.6,.06); kick(d,35.55,.6)
for q in(35.8,36.6,37.2): kick(d,q,.8); d.boom(q+.3,180,75,.05,1.); d.hiss(q+.3,.02,500,4500,.6); d.put(ed(ooh[:int(.6*S)],.01,.3),q+.32,.1)
door(38.0); d.band(38.05,4,.36,.6); whoosh(d,38.9,.3,.25)
loop(tense,39.6,43,.05,.04); kick(d,40.02,.5); goal(40.77,40.55,[(c3,2.5,3.3,0),(c1,.87,1.78,.85)],.04); squeak(d,41.6,.1,False,.5); d.put(ed(boo[:int(1.4*S)],.1,.6),41.7,.05)
# ole: every pass one shout of the whole stadium
OL=[0,.52,1.04,1.56,2.02,2.42,2.9,3.38,3.7,4.0]; ole=np.zeros(int(1.0*S)); eu=np.zeros(int(1.7*S)); rs=np.random.default_rng(3)
def crowdify(names,out,n):
    for i in range(n):
        x=wavf(names[i%len(names)]); f=rs.uniform(.84,1.16); x=np.interp(np.arange(0,len(x),f),np.arange(len(x)),x); o=int(rs.uniform(0,.07)*S); m=min(len(x),len(out)-o); out[o:o+m]+=x[:m]*rs.uniform(.5,1)
crowdify([f'v_ole{i}.wav' for i in range(3)],ole,26); crowdify([f'v_eu{i}.wav' for i in range(3)],eu,30); ole=nrm(hall(ole),1); eu=nrm(hall(eu),1)
loop(chant,43,47.4,.03,.06)
for i,o in enumerate(OL): kick(d,43+o,.35); d.put(ole,43.02+o+.1,.10+.012*i,.2*(-1)**i)
# 5 the seventh
loop(tense,47.4,50.5,.05,.03); kick(d,48.9,.4); kick(d,50.15,1.3)
t=tt(2.2); d.put(sum(np.sin(2*np.pi*f*t)*np.exp(-t/k)*a for f,k,a in((620,.7,1),(1660,.45,.6),(2990,.25,.35),(4310,.14,.2))),50.5,.24)
hb=nrm(rd('heartbeat_hush.mp3'),1); d.put(ed(hb[:int(1.6*S)],.05,.2),50.85,.10); net(d,52.25,.4); d.boom(52.43,110,60,.06,.7)
one=clap(1.); t0=53.95
for i in range(4): d.put(hall(one),t0+i*.31,.32)
C=np.zeros(int(6*S)); cs=[clap(rs.uniform(.8,1.25)) for _ in range(12)]
for i in range(2600):
    q=min(5.8,.25+rs.exponential(1.)*0+rs.uniform(0,5.6)); x=cs[i%12]; j=int(q*S); C[j:j+len(x)]+=x[:len(C)-j]*min(1,q/1.3)*rs.uniform(.3,1)
C=nrm(C,1); d.put(ed(C,.01,1.0),54.35,.13); d.put(ed(roar[:int(3.0*S)],.6,1.5),54.7,.10)
v('v_us.wav',57.05,.2); v('v_them.wav',58.4,.22)
# 6 one back, and the joke of the stands
loop(tense,60.5,61.5,.05); kick(d,61.25,1.); net(d,61.45,.5); say(61.5,.22,(c5,10.10,11.25,0)); d.put(ed(boo[:int(1.4*S)],.05,.5),61.8,.05)
d.put(eu,62.95,.17); d.put(eu,63.82,.14); 
flap(d,64.7,5,.35); d.put(ed(rd('../gasp.wav')),65.4,.35); 
d.put(ed(rd('ref_whistle_long.mp3')[:int(1.2*S)]),66.75,.22); d.put(ed(wind[:int(2.8*S)],.3,.9),67.2,.03); v('/tmp/w/an/v_q.wav',68.0,.17); v('v_no2.wav',70.15,.2)
d.y+=B.y; d.save('/tmp/w/b/mix.wav',3)
