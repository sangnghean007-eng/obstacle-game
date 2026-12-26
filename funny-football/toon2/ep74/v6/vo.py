import sys,json,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/w/tts/k.onnx','/tmp/w/tts/v.bin');L={
'q':('am_michael',.95,'Do you remember this match?'),
'relax':('pm_santa',1.0,"Relax! It is only one. I'll be right back."),
'g2':('pm_santa',1.05,'Goal? Is it us?'),'g3':('pm_santa',1.1,'Another one! Yes!'),'g4':('pm_santa',1.1,'Four! Come on, Brazil!'),'g5':('pm_santa',1.1,'Five!'),
'five':('pm_santa',.95,'Five! We scored five!'),
'boy1':('af_sky',1.0,'Grandpa. You were gone six minutes.'),'sit':('pf_dora',.9,'Sit. Down.'),
'fine':('pm_santa',.95,"I'm fine."),'touch':('pm_santa',1.1,'I only touched the door!'),'tie':('pf_dora',1.0,'Tie him up.'),
'sorry':('pm_santa',.85,'Sorry.'),'boy2':('af_sky',1.0,'Wait. What if he goes, for us?'),'go':('pf_dora',1.15,'Go! Go! Go! Go!'),
'miss':('pm_santa',1.05,'What? What did I miss?'),'no':('pm_santa',.9,'No. I was in the toilet.')}
D={}
for n,(v,s,t) in L.items():
    a,r=k.create(t,voice=v,speed=s,lang='en-us');sf.write(f'v_{n}.wav',a,r);D[n]=round(len(a)/r,2)
print(D);json.dump(D,open('vo.json','w'))
