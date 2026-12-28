import json,sys; sys.path.insert(0,'/tmp/snd'); from lib import *
IG='nhac' not in sys.argv                                                                    # one mix for every platform: no music, heartbeat only where nobody speaks, so that Instagram's translation accepts it
T=json.load(open('/tmp/ep79/times.json')); END=T['end']; M=np.zeros((int(R*END),2)); EL=SFX+'el/'; H=lambda n:load(SFX+n+'.wav')
V='/tmp/snd/v1.mp3'; L=[(0,1.68,.02),(1.9,3.42,1.99),(3.58,5.3,3.42),(5.42,6.78,5.72),(6.96,8.06,7.2),(8.24,9.3,T['drop']+.10),(9.42,11.06,T['cupw']+.06),(11.2,12.12,T['kick']+1.20),(12.22,13.16,T['post']+.34),(13.2,13.86,T['post2']+.19),(13.94,15.28,T['win']+.1),(15.56,16.82,T['kneel']+.12),(17.02,18.1,T['kneel']+1.54),(18.35,19.1,T['norm']+.07),(19.3,20.4,T['norm']+1.65),(20.6,22.36,T['turn']+.12)]
say=[(voice(V,a,b),t,k) for (a,b,t),k in zip(L,(1,1,1.05,1,1.12,.95,1,1.2,1.35,1.4,1.1,.85,.85,.95,.95,1))]
def bed(a,b,br,k,f0=.1,f1=.2): [add(M,fade(crowd(b-a,br),f0,f1),a,k,p) for p in(.3,-.3)]
def boom(d=1.1): z=t_(d); return norm(np.sin(6.283*(42*z+26*.08*(1-np.exp(-z/.08))))*np.exp(-z*3.6)+.2*lp(nz(d),500)*np.exp(-z*9))
def tone(q,d,dec): z=t_(d); return norm(np.sin(6.283*q*z)*np.exp(-z*dec))
def bar(): return norm(tone(523,.7,6)+.8*tone(1378,.7,8)+.5*tone(2590,.7,11))
def riser(d):
    if IG: return np.zeros(int(R*d))
    r=t_(d)/d; z=t_(d); return norm(np.sin(6.283*(90*z+110*z*z/d))*r**2+.6*bp(nz(d),700,4000)*r**3)
def swell(d,f0,f1): u=t_(d)/d; f=f0*(f1/f0)**u; return fade(norm(np.sin(6.283*np.cumsum(f)/R)*(1+.5*np.sin(6.283*23*u*d))+.35*bp(nz(d),500,2600)),.02,.06)   # a balloon being filled
def bass(q,d=.3): z=t_(d); return norm(np.tanh(2.2*np.sin(6.283*q*z))*np.exp(-z*7)*np.minimum(1,z*400))
def strg(q,d): z=t_(d); s=sum(np.sin(6.283*q*m*(1+.004*np.sin(31*z))*z+m)/m for m in range(1,7)); return fade(norm(lp(s,1800)*(1+.25*np.sin(6.283*9*z))),.04,.12)
def tune(a,b,step,k0,k1,root,mel,dr=1):
    if IG: return
    n=int((b-a)/step)
    for i in range(n):
        k=k0+(k1-k0)*i/max(1,n-1); q=root*2**(mel[i%len(mel)]/12); add(M,bass(q,step*1.6),a+i*step,k); add(M,strg(q*4,step*.9),a+i*step,k*.32,.35 if i%2 else -.35)
        if dr and i%2==0: add(M,thump(58,.3),a+i*step,k*1.4)
        if dr>1 and i%4==2: add(M,norm(bp(nz(.2),900,6000)*np.exp(-t_(.2)*22)),a+i*step,k*.7)
EF,BF,LF=.62,.7,.7
_tone=tone
if IG:                                                                              # as in Ep78's Instagram mix: real short sounds stay, everything a machine hears as music goes
    _bed,_add,_th,_fin,_goal=bed,add,thump,finish,None
    swell=strg=lambda d,*a:np.zeros(int(R*d)); tone=lambda q,d,dec:np.zeros(int(R*d)); bass=lambda q,d=.3:np.zeros(int(R*d)); boom=lambda d=1.1:np.zeros(int(R*d))
    def bed(a,b,br,k,f0=.1,f1=.2): _bed(a,b,br,k*BF,f0,f1)
    def add(M_,x,at,k=1.,*p): _add(M_,x,at,k*EF,*p)
    def steps(d,rate=4.4):
        x=np.zeros(int(R*d))
        for i in range(int(d*rate)): s=bp(nz(.06),300,2500)*np.exp(-t_(.06)*60)*(.6+.4*g_.random()); a_=int(R*(i+.12*g_.random())/rate); n=min(len(s),len(x)-a_); x[a_:a_+n]+=s[:n]
        return norm(x)
    def bar(): return norm(_tone(523,.45,12)+.8*_tone(1378,.45,14)+.5*_tone(2590,.45,16)+.35*bp(nz(.45),1500,7000)*np.exp(-t_(.45)*40))      # wood and metal, dead within a third of a second
    g_=np.random.default_rng(3)
    def thump(q,d=.3): return np.zeros(int(R*d)) if q<78 else norm(bp(nz(d),120,900)*np.exp(-t_(d)*30))
    def finish(p,M_,say_,lv_): return _fin(p,M_,say_,[(a,v*LF) for a,v in lv_])
roar=load(EL+'goal_roar.mp3'); ch=H('cheer_crowd'); ooh=H('ooh_crowd'); gasp=H('gasp'); doors=load(EL+'tunnel_doors_boom.mp3'); boo=load(EL+'boo_stadium_8s.mp3')
if IG: doors=np.zeros(R*2); _w=whoosh; whoosh=lambda d,f0,f1:_w(d,f0,f1)*.6
def goal(t,k,d): add(M,fade(roar[:int(d*R)],.01,d*.5),t,k); add(M,ch[:int(d*R)],t+.05,k*.5,-.4)
kick=lambda t,k=.7:(add(M,thump(125,.2),t,k),add(M,bp(nz(.05),1500,6000)*np.exp(-t_(.05)*80),t,k*.25))
# the giant: low boom, his weight from foot to foot
add(M,boom(1.3),0,.85); bed(0,T['small'],.5,.22); tune(0.05,T['small']-.1,.21,.10,.16,49,(0,0,1,0,6,0,1,0)); add(M,gasp,.25,.22,.4)
# the tape runs back
r=whoosh(.34,4500,500); z=t_(.34); add(M,norm(r+(0 if IG else .6)*np.sin(6.283*(1800*z-1500*z*z)*(1+.02*np.sin(260*z)))),T['small'],.55); s=T['small']+.34; bed(s,T['r1'],.2,.13); add(M,tone(660,.5,9),s+.03,.12); add(M,tone(495,.6,8),s+.25,.10)
# Ronaldo's goal, then the balloon
a=T['r1']; bed(a,a+1.05,.45,.2); add(M,steps(.55,5),a+.03,.3); kick(a+.62,.85); add(M,swish(.4),a+1.02,.6); goal(a+1.03,.6,1.5)
a=T['puff']; [add(M,swell(.15,150*k,260*k),a+q,.34) for q,k in((.24,1),(.42,1.5))]
# up and up: pulse quickens
tune(T['b1'],T['miss'],.17,.16,.30,55,(0,0,3,0,7,3,8,7),2)
a=T['b1']; h=a+.20; bed(a,T['miss'],.7,.22); kick(a,.4); add(M,swish(.35),h,.4); add(M,swell(.12,200,420),h-.02,.3); add(M,bar(),h+.05,.65); add(M,doors[:int(.7*R)],h+.10,.4); add(M,tone(1400,.35,7),h+.16,.10)
a=T['b2']; add(M,swish(.35),a+.02,.4); add(M,swell(.16,170,420),a+.10,.3); add(M,bar(),a+.12,.2); add(M,tone(1400,.35,7),a+.14,.10);
a=T['b3']; add(M,swish(.35),a+.02,.4); add(M,swell(.28,150,560),a+.10,.42); add(M,tone(1400,.35,7),a+.12,.10); add(M,doors[:int(.9*R)],a+.3,.4); add(M,boom(.9),a+.5,.6); goal(a+.15,.35,1.)
# the red cross
a=T['miss']; b=a+1.30; bed(a,b,.05,.06); [add(M,thump(52,.25),a+q,.5) for q in(.15,.5,.82,1.10)]; add(M,riser(1.1),a+.15,.18)
add(M,norm(sum(tone(f,.45,5) for f in(155,164,233))),b,.5); add(M,thump(65,.4),b,.8); add(M,ooh,b+.06,.4,.3); goal(b+.12,.45,.8)
# the goal falls round him
a=T['drop']; add(M,whoosh(.3,2500,250),a+.1,.4); add(M,boom(1.),a+.38,1.); add(M,bar(),a+.38,.45); add(M,bar(),a+.60,.2); bed(a+.4,T['eye'],.3,.16,.1,.5); add(M,steps(.8,2.4),a+.45,.22)
a=T['cupw']; [add(M,tone(f,1.,4),a+.12+i*.07,.13,.3) for i,f in enumerate((1047,1319,1568,2093))]; tune(a+.2,T['eye']-.1,.27,.09,.17,52,(0,1,0,3),0); add(M,riser(1.1),T['eye']-1.1,.32)
# his eyes: only a heart; the crowd holds its breath
a=T['eye']; b=T['kick']+.78
# no heartbeat: a listener program hears it as a drum machine; near silence and a breath carry this moment
for q in np.arange(a+.05,b-.1,.40): add(M,thump(50,.3),q,.62); add(M,thump(50,.3),q+.13,.4)
bed(a,b+.4,.05,.05); add(M,norm(bp(nz(.5),700,3000)*np.sin(np.pi*t_(.5)/.5)**2),a+.35,.07); add(M,steps(.6,5),T['kick']+.15,.16); kick(b,1.); add(M,H('gasp'),T['hope']+.05,.18,.3); add(M,whoosh(.40,300,1600),b+.02,.5)
g=b+.42; add(M,thump(65,.45),g,1.2); add(M,norm(bp(nz(.12),300,2500)*np.exp(-t_(.12)*30)),g,.7); add(M,boom(1.2),g,.8); goal(g+.08,.62,1.3); bed(g,T['they'],1,.35,.02,.3)
a=T['they']; add(M,tone(1568,.7,6),a+.12,.22); goal(a+.05,.5,.8); bed(a,T['post'],1,.25)
# last one: struck at once, glove, post
a=T['post']; h=a+T['hit30']; bed(a,h+.4,.05,.05); add(M,riser(1.),a+.1,.2); [add(M,thump(52,.25),a+q,.5) for q in np.cumsum([.1,.3,.26,.22,.18])]; add(M,steps(.75,6),a+.35,.2); kick(h,.7); add(M,whoosh(.32,300,1500),h,.25); add(M,thump(75,.3),h+.34,.6)
u=T['tuong']; goal(u,.6,.55); add(M,swell(.36,300,700),u+.02,.22)                             # for a blink it is in
p=T['post2']+.20; add(M,bar(),p,1.); add(M,boom(.8),p,.6); add(M,ooh,p+.30,.55); add(M,gasp,p+.28,.3,.3)   # post; half a second of nothing; then the groan
u=T['fall']; bed(u,T['win'],.1,.1); add(M,tone(110,.7,3),u+.05,.3); add(M,thump(60,.4),u+.45,.5)
a=T['win']; goal(a,.72,1.9); add(M,ch,a+.1,.4,.4); bed(a,T['kneel']+.1,1,.4,.05,.3); add(M,boom(1.2),a,.8); tune(a,T['kneel']-.1,.17,.18,.2,65.4,(0,4,7,12,7,4,7,12),2)
# he cries: far crowd, two slow strings
a=T['kneel']; bed(a,T['norm'],.02,.07,.3,.2); IG or [add(M,strg(q,.95),a+.05+i*.62,.15,.2*(-1)**i) for i,q in enumerate((220,207.65,174.61,164.81))]; add(M,H('grumble_sad'),a+1.2,.10)
# the air goes out
a=T['norm']; k=a+T.get('air',.95); bed(a,T['turn'],.1,.08); z=t_(1.05); u=z/1.05; fart=norm(bp(nz(1.05),250,1500)[:len(z)]*(.6+.4*np.sin(6.283*23*z))) if IG else norm(np.tanh(3*np.sin(6.283*np.cumsum(330*(1-.62*u)+45*np.sin(6.283*(17+9*u)*z))/R))*(.7+.3*np.sin(6.283*31*z))+.4*bp(nz(1.05),900,5000)[:len(z)]); add(M,fade(fart,.02,.08),k,.5); add(M,thump(90,.3),k+1.05,.8); [add(M,norm(bp(nz(.05),700,3000)*np.exp(-t_(.05)*50)),k+1.3+i*.21,.2) for i in range(0 if IG else 2)]
# and up again: straight back into the first frame
a=T['turn']; f=END-1.05; tune(a+.05,END,.21,.08,.17,49,(0,0,1,0,6,0,1,0)); bed(a,END,.3,.16,.1,.02); [add(M,swell(.2,130*k,240*k),f+q,.36) for q,k in((0,1),(.28,1.4),(.56,1.9))]; add(M,riser(1.),END-1.02,.35)
lv=[(0,-1),(T['small'],-1),(T['small']+.5,-4),(T['r1']+.9,-3.5),(T['r1']+1.1,-1),(T['b1'],-2),(T['b3'],-.5),(T['drop'],-2),(T['drop']+.4,-1),(T['cupw'],-3),(T['eye'],-4),(b-.02,-4),(g,0),(T['they'],-1),(T['post'],-1),(T['tuong'],-2),(p-.03,-3),(p,0),(T['fall'],-3),(T['win']-.03,-3),(T['win'],0),(T['kneel']-.05,0),(T['kneel']+.4,-5),(T['norm'],-4),(k,-3),(k+.9,-3),(T['turn'],-3),(END-.4,-1),(END,-1)]
import os
V2='/tmp/snd/v2.mp3'                                                                   # the four short lines added later: (start, end) in v2.mp3, second of the film, loudness
if os.path.exists('/tmp/snd/v2.json'): say+=[(voice(V2,a,b,*tp),T[k]+o,g_) for a,b,k,o,g_,*tp in json.load(open('/tmp/snd/v2.json'))]
finish('/tmp/snd/mix.wav' if IG else '/tmp/snd/mix_nhac.wav',M,say,lv)
