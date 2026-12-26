import soundfile as sf,json
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/w/tts/k.onnx','/tmp/w/tts/v.bin');D={}
def m(n,v,s,t,l='en-us'):
    a,r=k.create(t,voice=v,speed=s,lang=l);sf.write(f'v_{n}.wav',a,r);D[n]=round(len(a)/r,2)
m('us','pm_alex',.92,'Are they clapping... us?');m('no1','pm_santa',.9,'No.');m('no2','pm_santa',.75,'No.')
for i,v in enumerate(['pf_dora','pm_alex','pm_santa']): m(f'ole{i}',v,1.0,'Olé!','pt-br');m(f'eu{i}',v,1.0,'Eu! Acredito!','pt-br')
print(D)
m('them','pm_santa',.85,'No. Them.')
