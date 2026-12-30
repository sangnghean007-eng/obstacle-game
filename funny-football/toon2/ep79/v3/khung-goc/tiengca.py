"""tieng ca phim: loi dan truoc, khan dai len xuong theo tran, khong nhac. python3 tiengca.py ra.wav"""
import sys,os; sys.path[:0]=['/tmp/v8']; os.chdir('/tmp/v8'); ra=sys.argv[1] if len(sys.argv)>1 else '/tmp/v8/ca.wav'; sys.argv=['x']
import phimca; from lich import T,LOI,HET,NHIP,sau
sys.path.insert(0,'/tmp/snd'); os.chdir('/tmp/snd')
from lib import *
EL='el/'; V='/tmp/v3/v.mp3'; N=int(R*HET); M=np.zeros((N,2)); tt=np.arange(N)/R; K=T['K']
b=lambda a,k,p=0:add(M,0.5*fade(lp(nz(.12),1500)*np.exp(-t_(.12)*32),.002,.02),a,k,p)                                     # buoc chan
def sut(a,k=1.,p=0): add(M,fade(lp(nz(.14),420)*np.exp(-t_(.14)*28),.001,.03),a,3.2*k,p); add(M,fade(lp(nz(.1),2600)*np.exp(-t_(.1)*40),.001,.02),a,.6*k,p)   # da bong
def da(a,k=1.,p=0): add(M,fade(lp(nz(.12),900)*np.exp(-t_(.12)*30),.001,.02),a,1.6*k,p); add(M,fade(lp(nz(.06),3200)*np.exp(-t_(.06)*60),.001,.02),a,.45*k,p)  # dau / gang
def nga(a,k=1.,p=0): add(M,fade(lp(nz(.3),900)*np.exp(-t_(.3)*14),.004,.05),a,.85*k,p)
def vut(a,k=.2,p=0,d=.3): add(M,swish(d),a,0.45*k,p)
def keng(a,k=.62,p=.2):
    t=t_(.9); add(M,fade(sum(c*np.sin(6.283*f*t)*np.exp(-t*d*3) for f,c,d in ((212,1,9),(566,.7,11),(1090,.42,15),(1830,.22,20))),.001,.1),a,k*0.55,p); add(M,fade(lp(nz(.1),3200)*np.exp(-t_(.1)*45),.001,.02),a,k*1.4,p)
def luoi(a,k=.4): x=bp(nz(.5),1800,6500)*np.exp(-t_(.5)*9)*(1+.6*np.sin(6.283*31*t_(.5))); add(M,fade(norm(x),.01,.1),a,k,.2)
def coi(a,d=.45,k=.16): add(M,whistle(d),a,k,-.2)
def do_(a,k,d=2.,s=.95):   # khan dai vo oa
    x=fade(crowd(d,s)*np.exp(-t_(d)*1.2),.05,.4); add(M,x,a,k,.3); add(M,x,a+.03,k*.9,-.3)
# --- nen khan dai: len xuong theo tran (giay, muc)
P=[(0,.75),(T['10']-.05,.7),(T['10']+.3,.35),(T['ro']+.6,.22),(T['dh'],.12),(T['mit']-.02,.15),(T['mit'],.8),(T['mi2']+.1,.95),(T['mi3']+.12,1.7),(K-.05,1.3),(K,.55),(K+1.7,.9),(K+2.8,.12),(K+3.15,.10),(K+3.3,.2),(K+3.5,.4),(K+3.66,1.7),(K+4.6,.75),(K+5.6,.4),
(T['mal'],.7),(T['ma2'],1.),(T['ma2']+.4,1.4),(T['do'],1.),(T['do']+.6,.5),(T['do']+.7,1.5),(T['hoi'],.8),(T['hoi']+.4,.45),(T['bu1'],.6),(T['bu3']+1,1.),(T['v1'],.8),(T['v3'],1.5),(T['nem']-.05,1.),(T['nem']+.2,.5),(T['ne2'],.7),(T['ya1']-.05,.25),(T['ya2']+.5,.35),(T['ya2']+.64,1.9),(T['ko2'],1.0),(T['kou'],.9),(T['ko3'],1.2),(T['ai'],.7),(T['pen'],.4),
(T['pen'],.45),(T['ne1'],.35),(T['nev']-.05,.1),(T['nev']+.3,.15),(T['nev']+.42,1.6),(T['tho'],.5),(T['tho']+.7,.12),(T['gam']+.02,1.5),(T['bang'],.9),(T['bang']+1.3,.5),(T['bang']+1.5,1.4),(T['has'],.6),(T['has']+1.2,.2),(T['ha3'],.03),(T['cuu']+.0,.03),(T['cuu']+.14,1.7),(T['bit'],.8),(T['qat'],.10),(T['ne3']-.05,.10),(T['ne3'],.45),(T['ne4']+.6,.2),(T['gan']+.2,.5),(T['cot']-.3,.05),(T['cot']+.18,.05),(T['cot']+.32,1.7),(T['cup'],1.9),(T['het'],.9),(T['het']+.8,.45),(HET-.4,.45),(HET,.75)]
e=np.interp(tt,*zip(*P))
for br,k in ((.35,.10),(.75,.07)):
    for p in (.45,-.45): x=lp(crowd(HET+.05,br),2600 if br<.5 else 5200)[:N]; add(M,0.5*x*e*(1 if br<.5 else np.clip(e-.4,0,2)),0,k,p)
# --- mo dau
do_(0,.10,1.6); a=T['10']; nga(a+.25,.5); [b(a+q,.35) for q in (.75,1.05,1.35)]
for q in (.18,.52): da(T['bou']+q,.75,.1)
add(M,fade(norm(bp(nz(.16),300,1500)*np.sin(np.pi*t_(.16)/.16)),.02,.05),T['ro']+.42,.10)                              # nuot nuoc bot
a=T['dh']; add(M,whoosh(.55,4200,500),a+.05,.28); [add(M,fade(bp(nz(.02),1800,6000),.001,.01),a+q,.16) for q in np.arange(.10,.72,.055)]; add(M,fade(lp(nz(.3),700)*np.exp(-t_(.3)*18),.002,.05),a+.76,1.3); add(M,fade(bp(nz(.18),900,4000)*np.exp(-t_(.18)*28),.001,.03),a+.76,.35)
# --- Mitrovic
a=T['mit']; [b(a+q,.16,.2) for q in (.05,.27,.49,.7)]; vut(a+.35,.14); da(T['mi2']+.20,1.2); vut(T['mi3']-.12,.2); luoi(T['mi3']+.10,.45); add(M,load(SFX+EL+'goal_roar.mp3')[:int(1.*R)]*np.linspace(1,0,int(1.*R)),T['mi3']+.10,.32); do_(T['mi3']+.12,.12,1.2)
# --- moc bong
a=K; sut(a+.37,.45,-.4); [b(a+q,.16,-.2) for q in (.5,.8,1.1,1.4)]; [b(a+q,.12,.4) for q in (.6,.95,1.25)]; vut(a+2.35,.18,0,.35); vut(a+3.0,.22,0,.18); sut(a+3.17,1.15); vut(a+3.24,.14,0,.3); keng(a+3.55,.8); add(M,fade(lp(nz(.12),1300)*np.exp(-t_(.12)*30),.002,.02),a+3.6,.5,.35); nga(a+4.05,1.,.3); do_(a+3.62,.17,2.3); add(M,load(SFX+'ooh_crowd.wav'),a+3.7,.20,-.3); b(a+4.85,.3); [vut(a+q,.16,.35,.16) for q in (5.65,5.97,6.2)]; coi(a+5.62,.4,.12)
# --- Ospina
a=T['mal']; [b(a+q,.22,.1) for q in np.arange(.05,1.05,.19)]; vut(a+.9,.12); a=T['ma2']; da(a+.42,1.2,.1); nga(a+.55,1.); vut(a+.2,.2); nga(a+.95,.6,.3); coi(T['ma2']+1.1,.5,.17); vut(T['do']+.42,.25,0,.18); do_(T['do']+.66,.13,1.6)
# --- Al-Bulaihi
add(M,load(SFX+'grumble_angry.wav'),T['bu1']+.15,.10,-.3); [da(T[n]+q,.35,.2) for n,q in (('bu1',.7),('bu2',.55),('bu3',.4))]; add(M,load(SFX+EL+'boo_explosion.mp3')[:int(2.2*R)],T['bu2']+.2,.10,.3)
coi(T['v1'],.22,.17); vut(T['v1']+.02,.28,0,.16); coi(T['v2']+.02,.22,.15); vut(T['v2']+.1,.22,0,.16); coi(T['v3']-.02,.55,.18); vut(T['v3'],.32,0,.18); do_(T['v3']+.08,.15,1.4)
# --- Yahya
a=T['nem']; b(a+.12,.35); b(a+.36,.35); vut(a+.72,.3,0,.35); [b(T['ne2']+q,.15,.2) for q in (.1,.3,.5,.72)]; vut(T['ya1']-.12,.16); da(T['ya1']+.30,1.7); da(T['ya2']+.27,1.2); vut(T['ya2']+.3,.2,.2,.3); luoi(T['ya2']+.60,.6); add(M,load(SFX+EL+'goal_roar.mp3')[:int(1.5*R)]*np.linspace(1,0,int(1.5*R)),T['ya2']+.58,.42)
# --- Koulibaly
a=T['kou']; [b(a+q,.16,.2) for q in (.1,.3,.5,.7)]; nga(T['ko2']+.20,1.3,-.1); da(T['ko2']+.18,.8); nga(T['ko2']+.62,.6); coi(T['ko2']+.72,.5,.17); add(M,load(SFX+'gasp.wav'),T['ko2']+.28,.14,.3); do_(T['ko3']+.25,.10,1.3)
# --- luan luu
coi(T['pen']-.05,.35,.14); a=T['nev']; [b(T['ne1']+q,.28) for q in (.4,.68,.92)]; sut(a+.13,1.); vut(a+.17,.18); keng(a+.38,.72,.3); do_(a+.44,.14,1.3); add(M,load(SFX+'ooh_crowd.wav'),T['nev']+.5,.16,.3)
a=T['tho']; add(M,fade(norm(bp(nz(.55),700,3000)*np.sin(np.pi*t_(.55)/.55)**1.5),.03,.1),a+.12,.06); sut(T['gam']-.10,.9); luoi(T['gam']+.02,.4); do_(T['gam']+.06,.14,1.)
a=T['bang']; [add(M,fade(bp(nz(.05),1200,5000)*np.exp(-t_(.05)*70),.001,.01),a+q/30,.16) for q in np.interp([1,3,6,8,11,13,16,18,21,23],[0,37],[0,43])]; add(M,fade(lp(nz(.35),600)*np.exp(-t_(.35)*14),.002,.05),a+43/30,.7); add(M,load(SFX+'ooh_crowd.wav'),a+1.5,.18); do_(a+1.52,.10,1.)
# --- Al-Hassan: khan dai nin tho
a=T['has']; [b(a+q,.26) for q in (.15,.5,.85,1.18)]; [b(T['ha2']+q,.24+.05*i) for i,q in enumerate((.25,.5,.72,.92,1.08))]; sut(T['ha3']+.08,1.15); da(T['cuu']+.10,1.6,.3); nga(T['cuu']+.62,1.1,-.2); do_(T['cuu']+.14,.18,1.5); add(M,load(SFX+'gasp.wav'),T['cuu']+.16,.2,-.3)
add(M,load(SFX+EL+'tunnel_doors_boom.mp3')[:int(.8*R)],T['qat']+.0,.10); [add(M,fade(bp(nz(.14),250,1600)*np.exp(-t_(.14)*22),.002,.03),T['qat']+q,.28*(1-.12*i),.2) for i,q in enumerate((.35,.9,1.45))]
nga(T['ne3']+.35,.5); add(M,fade(norm(bp(nz(.5),700,3000)*np.sin(np.pi*t_(.5)/.5)**1.5),.03,.1),T['ne4']+.45,.09)
a=T['gan']; sut(T['ne5']+.17,.8,.3); da(a+.38,1.2,.3); vut(a+.1,.2,.2); keng(T['cot']+.22,.75,.4); nga(T['cot']+.35,.9,-.2); do_(T['cot']+.3,.18,1.6)
add(M,load(SFX+EL+'goal_roar.mp3')[:int(2.4*R)]*np.linspace(1,.0,int(2.4*R)),T['cup']-.12,.42); [nga(T['cup']+q,.6,p) for q,p in ((.12,-.3),(.4,.3))]
add(M,load(SFX+'grumble_sad.wav'),T['het']+.9,.05,-.2); b(T['het']+.3,.3)
say=[(voice(V,l[2],l[3],l[4] if len(l)>4 else NHIP),T[l[0]]+l[1],.62) for l in LOI]
finish('/tmp/v8/ca_.wav',M,say)
# to nho theo tran (dB), khong ep deu bang loudnorm
import soundfile as sf
x,sr=sf.read('/tmp/v8/ca_.wav'); G=[(0,0),(T['bou'],0),(T['ro'],-3),(T['dh'],-2.5),(T['mit'],-1),(T['mi3'],1.5),(K,-2),(K+2.8,-3),(K+3.1,1.5),(K+4.8,0),(T['mal'],-1.5),(T['ma2']+.4,1),(T['hoi'],-3.5),(T['bu1'],-2),(T['bu3'],.0),(T['v3'],1),(T['nem'],-2.5),(T['ya2']+.4,-1),(T['ya2']+.55,2),(T['kou'],0),(T['ai'],-3),(T['pen'],-4),(T['ne1'],-5),(T['nev'],-4),(T['nev']+.36,1),(T['tho'],-3),(T['gam'],1),(T['bang'],-2.5),(T['bang']+1.4,-.5),(T['has'],-4.5),(T['ha3'],-4),(T['cuu']+.1,2),(T['bit'],-2),(T['qat'],-5),(T['ne3'],-5),(T['ne4'],-5),(T['ne5'],-3),(T['gan']+.35,-1.5),(T['ganb']+.5,-4),(T['cot']+.2,2),(T['cup'],2),(T['het'],-2.5),(T['hetc'],-3.5),(HET,-3)]
x=x*(10**(np.interp(np.arange(len(x))/sr,*zip(*G))/20))[:,None]; sf.write('/tmp/v8/cb_.wav',x,sr,subtype='FLOAT')
do=lambda f:float([l for l in subprocess.run(['ffmpeg','-i',f,'-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr.splitlines() if ' I:' in l][-1].split()[1]); g=-14-do('/tmp/v8/cb_.wav')
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/v8/cb_.wav','-af',f'volume={g:.2f}dB,aresample=176400,alimiter=limit=.85:attack=3:release=60:level=0','-ar','44100',ra],check=True); g+=-14-do(ra)
print(ra,HET)
