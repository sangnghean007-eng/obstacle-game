"""trộn tiếng hai đoạn, bản 2: ít nhạc tính"""
import sys,os; sys.path.insert(0,'/tmp/snd'); os.chdir('/tmp/snd')
from lib import *
def lufs(f,o): subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','44100',o],check=True)
def nen(M,T,k):
    for p in (.4,-.4): add(M,fade(lp(crowd(T,.5),2600),.02,.15),0,k,p)
def mo(kc=.05):
    T=6.47; M=np.zeros((int(R*T),2)); nen(M,T,kc)
    for a in (.25,.8,1.35,1.9): add(M,fade(lp(nz(.12),1500)*np.exp(-t_(.12)*32),.002,.02),a,.10,-.5)
    for a in (2.36,2.76,3.14): add(M,fade(lp(nz(.12),1500)*np.exp(-t_(.12)*32),.002,.02),a,.16,0)
    add(M,fade(bp(nz(.5),500,2600)*np.sin(np.pi*np.linspace(0,1,int(R*.5)))**2,.05,.1),3.2,.10); add(M,fade(lp(nz(.25),500)*np.sin(np.pi*np.linspace(0,1,int(R*.25)))**2,.02,.05),5.85,.5); add(M,fade(bp(nz(.7),600,3000)*np.sin(np.pi*np.linspace(0,1,int(R*.7)))**2,.1,.1),5.15,.03); y_=fade(crowd(1.6,.9)*np.linspace(.1,1,int(R*1.6)),.3,.03); add(M,y_,4.85,.10)
    finish('/tmp/v4/mo_.wav',M,[(voice('/tmp/v3/v.mp3',0,6.42),.02,.62)]); lufs('/tmp/v4/mo_.wav','/tmp/v4/mo.wav')
def moc(kc=.05,kr=.10):
    T=6.9; M=np.zeros((int(R*T),2)); nen(M,T,kc)
    add(M,fade(lp(nz(.12),420)*np.exp(-t_(.12)*30),.001,.03),2.16,1.6); add(M,fade(lp(nz(.1),2600)*np.exp(-t_(.1)*40),.001,.02),2.16,.5)
    t=t_(.35); ring=sum(a*np.sin(6.283*f*t)*np.exp(-t*d) for f,a,d in ((212,1,16),(566,.7,18),(1090,.42,22),(1830,.22,26))); add(M,fade(ring,.001,.1),2.86,kr*3,-.2); add(M,fade(lp(nz(.1),3200)*np.exp(-t_(.1)*45),.001,.02),2.86,.7)
    add(M,fade(lp(nz(.3),900)*np.exp(-t_(.3)*14),.004,.05),2.49,.45); x_=fade(crowd(1.5,.9)*np.exp(-t_(1.5)*1.7),.12,.2); add(M,x_,2.9,.09,.3); add(M,x_[::-1]*0+x_,2.93,.08,-.3)
    for a in (3.80,3.92,4.10,4.28): add(M,swish(.2),a,.16,.2)
    for a in (.15,.50,.86,1.20,1.42,1.80): add(M,fade(lp(nz(.12),1500)*np.exp(-t_(.12)*32),.002,.02),a,.2,0)
    finish('/tmp/v4/moc_.wav',M,[(voice('/tmp/v3/v.mp3',14.25,21.1),0.,.62)]); lufs('/tmp/v4/moc_.wav','/tmp/v4/moc.wav')
if __name__=='__main__': mo(*[float(x) for x in sys.argv[1:2]]); moc(*[float(x) for x in sys.argv[1:3]])
