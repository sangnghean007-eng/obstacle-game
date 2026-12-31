"""tiếng cú móc bóng bản v8: nền lặng dần trước cú chạm, bụp, keng cột, vỡ òa rồi hụt"""
import sys,os; sys.path.insert(0,'/tmp/snd'); os.chdir('/tmp/snd')
from lib import *
T=6.95; CH,CO,NG,TAY,CC=3.0333,3.9,4.9,5.35,6.15     # chạm, cột, Bounou đập cỏ, tay lên đầu, cờ
M=np.zeros((int(R*T),2)); n=len(M)
e=np.interp(np.arange(n)/R,[0,1.6,2.35,2.75,3.03,3.4,3.9,4.03,5.0,6.95],[.5,1.1,.9,.12,.12,.2,.5,1.6,.8,.55])
for p in (.4,-.4): add(M,lp(crowd(T,.55),2600)*e[:len(crowd(T,.55))]*1.0,0,.10,p)
buoc=lambda a,k,p=0:add(M,fade(lp(nz(.12),1500)*np.exp(-t_(.12)*32),.002,.02),a,k,p)
for a in (.20,.52,.86,1.18): buoc(a,.2,-.1)
for a in (.35,.62,.9,1.15,1.4): buoc(a,.13,.4)
add(M,swish(.25),2.58,.16,0)                                  # bật khỏi cỏ
add(M,swish(.22),CH-.14,.22,0)
add(M,fade(lp(nz(.14),420)*np.exp(-t_(.14)*28),.001,.03),CH,3.2); add(M,fade(lp(nz(.1),2600)*np.exp(-t_(.1)*40),.001,.02),CH,.6)
t=t_(.9); ring=sum(a*np.sin(6.283*f*t)*np.exp(-t*d*.7) for f,a,d in ((212,1,9),(566,.7,11),(1090,.42,15),(1830,.22,20))); add(M,fade(ring,.001,.1),CO,.62,.2); add(M,fade(lp(nz(.1),3200)*np.exp(-t_(.1)*45),.001,.02),CO,.9)
add(M,swish(.5),CH+.12,.12,0)
add(M,fade(lp(nz(.12),1300)*np.exp(-t_(.12)*30),.002,.02),4.533,.6,.35)   # tay cham co
add(M,fade(lp(nz(.3),900)*np.exp(-t_(.3)*14),.004,.05),NG,.85,.3)
x=fade(crowd(2.4,.95)*np.exp(-t_(2.4)*1.1),.06,.4); add(M,x,CO+.08,.17,.3); add(M,x,CO+.11,.15,-.3)
buoc(TAY,.3)
for a in (CC,CC+.32,CC+.55): add(M,swish(.16),a,.16,.35)
finish('/tmp/v8/k_.wav',M,[(voice('/tmp/v3/v.mp3',14.42,17.88),0.,.62),(voice('/tmp/v3/v.mp3',18.02,19.38),4.05,.62),(voice('/tmp/v3/v.mp3',19.40,20.85),5.44,.62)])
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/v8/k_.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','44100','/tmp/v8/k7.wav'],check=True)
