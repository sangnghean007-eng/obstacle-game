"""Sound for the painted volley: recorded commentary and library effects only, 0 new credits. python mix.py out.wav HIT HAND NET END S2 S4"""
import sys, subprocess, numpy as np, os
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 48000; E = os.path.dirname(os.path.abspath(__file__)) + '/../sfx/el/'; HIT, HAND, NET, END, S2, S4 = map(float, sys.argv[2:8]); N = int(END * SR)
def el(f, a=0, b=None, sp=1): x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), *(['-t', str(b - a)] if b else []), '-i', E + f, '-af', f'atempo={sp}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float); return x / (np.abs(x).max() + 1e-9)
def put(bus, x, t, g=1, fi=.005, fo=.03): x = x.copy() * g; n = int(fi * SR); m = int(fo * SR); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); i = int(t * SR); k = min(len(x), N - i); bus[i:i + k] += x[:k]
env = lambda pts: np.interp(np.arange(N) / SR, *zip(*pts))
vox, bed, fx = np.zeros(N), np.zeros(N), np.zeros(N)
LINES = [('a', 5.45, 6.10, 1.0, .13), ('a', 6.33, 7.40, 1.0, HIT - 1.12), ('b', .05, 1.02, 1.1, HIT + .04), ('b', 1.12, 2.23, 1.25, HIT + .98), ('b', 2.37, 3.48, 1.0, NET + .06), ('b', 6.30, 8.45, 1.2, NET + 1.32)]; last = 0
for f, a, b, sp, t in LINES: x = el(f'rig7/{f}.mp3', a, b, sp); print(f'line {f} {a}: {t:.2f} -> {t + len(x) / SR:.2f}', 'OVERLAP' if t < last else ''); last = t + len(x) / SR; put(vox, x, t, .85, .01, .03)
crowd = np.tile(el('ep70/crowd_tense.mp3'), 3)[int(6 * SR):][:N]; bed += crowd * env([(0, .30), (S2 + .6, .34), (S2 + 1.0, .10), (HIT - .02, .07), (HIT, .32), (NET, .35), (END, .30)])
mus = el('ep72/tango_chase_34s.mp3', 6, 6 + END + .5)[:N]; bed[:len(mus)] += mus * env([(0, .30), (S2 + .5, .32), (S2 + .9, 0), (NET, 0), (NET + .1, .30), (END, .26)])[:len(mus)]
beat = lambda: (lambda u: np.sin(2 * np.pi * (46 * u + 14 * (1 - np.exp(-u * 30)) / 30)) * np.exp(-u * 13))(np.arange(int(.35 * SR)) / SR)
for k in (1.42, 1.18, .72, .48): put(fx, beat(), HIT - k, .9)
kick = el('penalty_kick_net.mp3', 0, .5); put(fx, kick, HIT, 1.1); put(fx, beat(), HIT, 1.); put(fx, el('fire_ball_whoosh.mp3', 0, .7), HIT + .05, .45, .02, .3); put(fx, el('bellyflop_grass.mp3', 0, .6), HIT + .50, .30, .01, .2)
put(fx, kick[:int(.14 * SR)], HAND, .8, .002, .08); put(fx, el('penalty_kick_net.mp3', .5, 1.6), NET - .02, .5, .01, .4); put(fx, el('bellyflop_grass.mp3', 0, .6), HAND + .62, .28, .01, .2); put(fx, el('goal_roar.mp3', 0, END - NET), NET, .75, .05, .3); put(fx, el('bellyflop_grass.mp3', .05, .6), S4 + .92, .30, .01, .2)
vox = sosfilt(butter(2, 90, 'hp', fs=SR, output='sos'), vox); e = np.abs(vox); w = int(.12 * SR); duck = 1 - .55 * np.clip(np.convolve(e, np.ones(w) / w, 'same') * 9, 0, 1); mix = vox * 1.05 + (bed + fx * .8) * duck; f = int(.12 * SR); mix[-f:] *= np.linspace(1, 0, f)
tmp = sys.argv[1] + '.raw.wav'; wavfile.write(tmp, SR, (mix / np.abs(mix).max() * .9).astype(np.float32)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9,alimiter=limit=0.84:level=false', '-ac', '2', '-ar', str(SR), sys.argv[1]], check=True); os.remove(tmp)
