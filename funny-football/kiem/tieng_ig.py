"""Instagram translation (must-have 16): how much speech and how much music a listener program hears.   python3 tieng_ig.py film.mp4 [more...]
Our own yardstick, not Instagram's: Ep78 with music under the voice was refused at music 0.54 and 90% of seconds with music; its Instagram mix measures 0.04 and 5%.
Aim: music mean under 0.10, seconds with music under 10%, speech over 85%. What counts as music: tunes, strings, risers, steady heartbeats or drums, low booms. Real crowd, whistle, kicks and laughter do not.
Recipe: mute those in the mix, crowd to half, effects to 0.45; see ronaldo-nhay-mat/phim/code/instagram/ig.py"""
import sys,os,subprocess,numpy as np,sherpa_onnx as so
T_=os.path.expanduser('~/.cache/kiem/ig/'); N_='sherpa-onnx-ced-mini-audio-tagging-2024-04-19'; D=T_+N_+'/'; U='https://github.com/k2-fsa/sherpa-onnx/releases/download/'
if not os.path.exists(T_+'silero_vad.onnx'): os.makedirs(T_,exist_ok=True); subprocess.run(f'cd {T_} && curl -fsSLO {U}audio-tagging-models/{N_}.tar.bz2 && tar xjf {N_}.tar.bz2 && curl -fsSLO {U}asr-models/silero_vad.onnx',shell=True,check=True)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],stdout=-1).stdout,'f4')
def noi(x):
    c=so.VadModelConfig(); c.silero_vad.model=T_+'silero_vad.onnx'; c.silero_vad.min_silence_duration=.25; c.silero_vad.threshold=.5; c.sample_rate=16000
    v=so.VoiceActivityDetector(c,buffer_size_in_seconds=200); o=[]
    for i in range(0,len(x)-512,512): v.accept_waveform(x[i:i+512])
    v.flush()
    while not v.empty(): s=v.front; o.append((s.start/16000,(s.start+len(s.samples))/16000)); v.pop()
    return o
A=so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=D+'model.onnx',num_threads=4),labels=D+'class_labels_indices.csv',top_k=527))
def the(x,w=3.):
    r=[]
    for i in range(0,len(x)-16000,16000):
        s=A.create_stream(); s.accept_waveform(16000,x[i:i+int(w*16000)]); e={q.name:q.prob for q in A.compute(s)}; r.append((e.get('Music',0),e.get('Speech',0)))
    return np.array(r)
if __name__=='__main__':
    for f in sys.argv[1:]:
        x=load(f); T=len(x)/16000; o=noi(x); r=the(x); g=[(round(a,1),round(b,1)) for a,b in zip([0]+[q[1] for q in o],[q[0] for q in o]+[T]) if b-a>.8]
        print(f.split('/')[-1],f'{T:.1f}s | có lời {sum(b-a for a,b in o)/T:.0%} | nhạc: tb {r[:,0].mean():.2f}, giây nhạc>0.3 {(r[:,0]>.3).mean():.0%}, giây nhạc>lời {(r[:,0]>r[:,1]).mean():.0%} | lời tb {r[:,1].mean():.2f} | khoảng không lời >0,8s {g}')
