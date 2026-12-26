"""python3 check.py <dir> : each line heard back (full, and through a small speaker), and the level of every half second"""
import sys, subprocess, json, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); import voicecheck as v; r = v.model(); O = sys.argv[1]
db = lambda y: round(float(20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)), 1)
for name, af in (('full', 'anull'), ('phone', 'highpass=f=400,highpass=f=300,lowpass=f=9000')):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', O + '/mix.wav', '-af', af, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    for k, l in json.load(open(O + '/lens.json'))['lines'].items(): y = x[int(max(0, l['t'] - .1) * 16000):int((l['end'] + .12) * 16000)]; q = r.create_stream(); q.accept_waveform(16000, np.pad(y, (4000, 8000))); r.decode_stream(q); print(name, k, l['t'], l['end'], db(y), '|', q.result.text)
    print(name, [db(x[i * 8000:(i + 1) * 8000]) for i in range(len(x) // 8000)])
