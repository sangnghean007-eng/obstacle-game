"""Speech check of every line inside the finished mix: python3 check_audio.py"""
import sys,subprocess,json,os,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); import voicecheck as v; r=v.model(); O='/mnt/project-files/messi-mot-giay/audio/v5/'; Q={c['id']:c['t'] for c in json.load(open(O+'../../script.json'))['cues']}
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',O+'mix.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); db=lambda y:round(20*np.log10(np.sqrt((y**2).mean())),1); at=lambda a,b:x[int(a*16000):int(b*16000)]
for k,l in json.load(open(O+'lens.json')).items():
    y=at(max(0,l['t']-.15),l['t']+l['len']+.2); q=r.create_stream(); q.accept_waveform(16000,np.pad(y,(4000,8000))); r.decode_stream(q); print(k,db(y),'|',q.result.text)
print('silence',db(at(Q['silence']+.2,21.3)),'| goals',[db(at(Q[g],Q[g]+.8)) for g in ('goal1','goal2','goal3')])
