"""Speech and level check of the finished film mix: python3 check_audio.py [dir] [phone]: 'phone' listens through a small speaker"""
import sys, subprocess, json, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import voicecheck as v; r = v.model(); O = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/messi-mot-giay/audio/v9'
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', O + '/mix.wav', *(['-af', 'highpass=f=400,highpass=f=300,lowpass=f=9000'] if 'phone' in sys.argv else []), '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); db = lambda y: round(float(20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)), 1)
for k, l in sorted(json.load(open(O + '/lens.json'))['lines'].items(), key=lambda a: a[1]['t']):
    y = x[int(max(0, l['t'] - .1) * 16000):int((l['t'] + l['len'] + .12) * 16000)]; q = r.create_stream(); q.accept_waveform(16000, np.pad(y, (4000, 8000))); r.decode_stream(q); print(k, l['t'], l['len'], db(y), '|', q.result.text)
print('per half second |', [db(x[i * 8000:(i + 1) * 8000]) for i in range(len(x) // 8000)])
