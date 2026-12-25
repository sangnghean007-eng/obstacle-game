"""Ep73 one-boot sounds, made in code (0 credits): python3 make_sfx.py -> ../sfx/el/ep73/*.wav (48 kHz mono)"""
import os, subprocess, numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, '..', 'sfx', 'el', 'ep73'); S = 48000; R = np.random.default_rng(73); os.makedirs(O, exist_ok=True)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=S, output='sos'), x)
def t(d): return np.arange(int(d * S)) / S
def dec(d, tau, att=.002): x = t(d); return np.minimum(1, x / att) * np.exp(-x / tau)
def nz(d): return R.normal(size=int(d * S))
def put(b, x, at, g=1): i = int(at * S); n = min(len(x), len(b) - i); b[i:i + n] += x[:n] * g
def save(n, x, pk=.8):
    f = int(.01 * S); x = x - x.mean(); x[-f:] *= np.linspace(1, 0, f); x = x / np.abs(x).max() * pk
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-', f'{O}/{n}.wav'], input=x.astype(np.float32).tobytes(), check=True); print(n, round(len(x) / S, 2))
def pop(d=.28, f0=190, f1=620):   # a cork leaving a bottle: pitch jumps up, then rubbery thunk
    x = t(d); f = f0 + (f1 - f0) * (1 - np.exp(-x / .018)); return np.sin(2 * np.pi * np.cumsum(f) / S) * dec(d, .035) + .5 * bp(nz(d), 700, 3500) * dec(d, .008)
def step(kind):                   # studs: click + turf; sock: soft damp slap, no click
    if kind == 'boot': d = .16; return .9 * np.sin(2 * np.pi * 78 * t(d)) * dec(d, .03) + .5 * bp(nz(d), 1800, 6500) * dec(d, .012) + .3 * bp(nz(d), 300, 1200) * dec(d, .03)
    d = .2; w = bp(nz(d), 500, 2600) * dec(d, .02, .001) + .6 * bp(nz(d), 180, 520) * dec(d, .035); put(w, bp(nz(.05), 900, 3200) * dec(.05, .01), .028, .5); return w
b = np.zeros(int(.9 * S)); x = t(.34); sq = np.sin(2 * np.pi * np.cumsum(520 + 900 * (x / .34) ** 2 + 35 * np.sin(2 * np.pi * 31 * x)) / S) * np.minimum(1, x / .05) * np.minimum(1, (.34 - x) / .02)
put(b, sq, 0, .28); put(b, pop(), .34); save('boot_pop', b)                       # stretch squeak, then off it comes
d = 1.1; x = t(d); fl = np.maximum(0, np.sin(2 * np.pi * (6.5 - 1.6 * x) * x)) ** 2; n = nz(d); save('boot_spin', (bp(n, 350, 1100) * .7 + bp(n, 1100, 2600) * .5) * fl * np.sin(np.pi * x / d) ** .7, .6)   # spinning through the air
b = np.zeros(int(.8 * S))
for at, g in ((0, 1), (.19, .5), (.31, .22)): put(b, np.sin(2 * np.pi * 105 * t(.14)) * dec(.14, .03), at, g); put(b, bp(nz(.12), 400, 2400) * dec(.12, .018), at, .8 * g)
save('boot_land', b)
save('sock_step', step('sock'), .7); save('boot_step', step('boot'), .7)
b = np.zeros(int(2.6 * S)); st = .27                                              # the limp gait: CLACK, slap, CLACK, slap
for i in range(9): put(b, step('boot' if i % 2 == 0 else 'sock'), i * st, 1 if i % 2 == 0 else .85)
save('run_one_boot', b, .75)
x = t(.3); save('ball_touch', np.sin(2 * np.pi * (150 * x + 2.2 * (1 - np.exp(-x / .02)))) * dec(.3, .045) + .3 * bp(nz(.3), 1200, 4200) * dec(.3, .007), .75)
