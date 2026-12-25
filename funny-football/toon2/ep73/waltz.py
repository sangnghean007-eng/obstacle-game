"""Ep73 fairy-tale sounds, made in code (0 credits). python3 waltz.py [out_dir]
waltz_demo.wav: a court waltz (harpsichord, strings, music box; own melody) that goes further off with every rejection, swells when the boot fits, then dies like a pulled plug.
boot_*.wav: the boot's wordless voice (leather creak, hmph, sneeze, happy squeak, faint)."""
import os, sys, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, sosfilt
H = os.path.dirname(os.path.abspath(__file__)); O = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/messi-mot-giay/audio/v3'; os.makedirs(O, exist_ok=True); S = 48000; R = np.random.default_rng(12)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def filt(x, a, b=None): return sosfiltfilt(butter(2, a if b is None else [a, b], 'low' if b is None else 'band', fs=S, output='sos'), x)
def save(n, x, pk=.8):
    x = x / (np.abs(x).max() + 1e-9) * pk; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-', f'{O}/{n}.wav'], input=x.astype(np.float32).tobytes(), check=True); print(n, round(len(x) / S, 2))
def harps(m, d, c=0):    # harpsichord: bright plucked partials with fast upper decay, plus a jack click
    t = np.arange(int(d * S)) / S; f = hz(m + c); y = sum(np.sin(2 * np.pi * f * k * t * (1 + 2e-5 * k * k)) * np.exp(-t * (1.6 + .55 * k)) / k ** .75 for k in range(1, 15) if f * k < 14000); y[:240] += R.normal(size=240) * np.linspace(.5, 0, 240); return y * np.minimum(1, t / .001) * np.minimum(1, (d - t) / .03)
def box(m, d, c=0):      # music box: struck comb
    t = np.arange(int(d * S)) / S; f = hz(m + 12 + c); return (np.sin(2 * np.pi * f * t) * np.exp(-3 * t) + .3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-9 * t) + .12 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-20 * t)) * np.minimum(1, (d - t) / .03)
def strs(m, d, c=0):     # small string section: five detuned players with vibrato
    t = np.arange(int(d * S)) / S; y = 0
    for i in range(5): v = 1 + .004 * np.sin(2 * np.pi * (5.1 + .3 * i) * t + i); p = np.cumsum(hz(m + c + (i - 2) * .06) * v) / S; y = y + 2 * ((p + i * .37) % 1) - 1
    return filt(y, 3200) * np.minimum(1, t / .07) * np.minimum(1, (d - t) / .12) / 3
def pizz(m, d, c=0): t = np.arange(int(d * S)) / S; f = hz(m + c); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t)) * np.exp(-6 * t) * np.minimum(1, t / .003) * np.minimum(1, (d - t) / .03)
BPM = 176; b = 60 / BPM
CH = [(48, (64, 67, 72)), (43, (62, 67, 71)), (45, (60, 64, 69)), (40, (59, 64, 67)), (41, (60, 65, 69)), (48, (60, 64, 67)), (43, (59, 62, 67)), (43, (59, 65, 67))]          # C G Am Em F C G G7
ME = [(76, 2), (79, 1), (74, 2), (71, 1), (72, 1), (76, 1), (81, 1), (79, 3), (77, 2), (81, 1), (79, 2), (76, 1), (74, 1), (76, 1), (77, 1), (74, 3)]
def waltz(d, off, big=lambda t: 0.):   # off(t): how badly out of tune and out of step, 0-3; big(t): 0 court trio, 1 full swell
    y = np.zeros(int((d + 2) * S))
    def put(x, t, g): i = int(max(0, t) * S); n = min(len(x), len(y) - i); y[i:i + n] += x[:n] * g if n > 0 else 0
    t = 0; bar = 0
    while t < d:
        ba, ch = CH[bar % 8]; o = off(t); B = big(t); j = lambda s: R.normal() * .012 * s; c = lambda s: R.normal() * .16 * s
        put(pizz(ba, b * 1.4, c(o) * .6), t + j(o), .5 + .25 * B)
        for q in (1, 2):
            wrong = 1 if o >= 2 and R.random() < .3 else 0
            for n in ch: put(harps(n + wrong, b * .95, c(o)), t + q * b + j(o) + (.05 * o * (q == 2)), .13)
        if B > 0: [put(strs(n, 3 * b, 0), t, .16 * B) for n in ch]
        t += 3 * b; bar += 1
    t = 0; i = 0
    while t < d:
        m, l = ME[i % len(ME)]; o = off(t); B = big(t); bad = int(R.choice([-1, 1, 6])) if o >= 1 and R.random() < .13 * o else 0; c = R.normal() * .2 * o
        put(box(m + bad, l * b * 1.5, c), t + R.normal() * .014 * o, .30); put(harps(m + bad, l * b, c), t + R.normal() * .01 * o, .10)
        if B > 0: put(strs(m, l * b * 1.02), t, .34 * B); put(strs(m + 12, l * b * 1.02), t, .12 * B)
        t += l * b; i += 1
    return y[:int(d * S)]
def stop(x, d=.55):      # the plug is pulled: speed falls to nothing
    n = int(d * S); u = np.linspace(0, 1, n); p = np.cumsum((1 - u) ** 1.4); return np.interp(p, np.arange(len(x)), x) * (1 - u) ** .5
def sn(n, x): save(n, x, .7)
def creak(d, f0, f1, rough=60):  # leather under strain: stick-slip pulses through two body resonances
    t = np.arange(int(d * S)) / S; r = np.interp(t, [0, d], [rough, rough * 2.2]) * (1 + .15 * np.sin(2 * np.pi * 3 * t)); p = np.cumsum(r) / S; pu = np.diff(np.floor(p), prepend=0) * R.uniform(.5, 1, len(t)); y = np.zeros(len(t))
    k = np.arange(int(.02 * S)) / S
    for i in np.where(pu > 0)[0]:
        f = np.interp(i / len(t), [0, 1], [f0, f1]); g = np.sin(2 * np.pi * f * k) * np.exp(-k * 260) + .5 * np.sin(2 * np.pi * f * 2.3 * k) * np.exp(-k * 380); n = min(len(g), len(y) - i); y[i:i + n] += g[:n] * pu[i]
    return y * np.sin(np.pi * t / d) ** .5
def voice(d, f, form, breath=.2):   # a small grumpy throat: buzz through moving formants
    t = np.arange(int(d * S)) / S; u = t / d; p = np.cumsum(np.interp(u, np.linspace(0, 1, len(f)), f)) / S; s = 2 * (p % 1) - 1 + breath * R.normal(size=len(t)); y = 0
    for a, w in form: y = y + filt(s, a * .85, a * 1.15) * w
    return y * np.sin(np.pi * u) ** .6
if __name__ == '__main__':
    # demo timing follows concept v3: calm court, two rejections, the fit, the plug
    off = lambda t: 0 if t < 4 else 1 if t < 7 else 2.6 if t < 11 else 0; big = lambda t: 1. if t >= 11 else 0.
    w = waltz(15, off, big); w = w / np.abs(w).max() * .8; g = int(10.55 * S); h = int(11 * S); w[g:h] *= np.linspace(1, .05, h - g); w[h:] *= 1.0
    save('waltz_demo', np.concatenate([w, stop(waltz(1.2, lambda t: 0, lambda t: 1.) / 2.2), np.zeros(int(.6 * S))]))
    sn('boot_creak', creak(.7, 420, 760)); sn('boot_hmph', np.concatenate([voice(.28, [210, 250, 150], [(500, 1), (1300, .6), (2500, .25)], .5), np.zeros(4000)]))
    a = voice(.42, [240, 300, 420], [(700, 1), (1500, .6), (2700, .3)], .35); z = filt(R.normal(size=int(.34 * S)), 1800, 8000) * np.exp(-np.arange(int(.34 * S)) / S / .07); z[:1500] += voice(1500 / S, [500, 300], [(900, 1)])[:1500] * 3
    sn('boot_sneeze', np.concatenate([a / np.abs(a).max() * .45, np.zeros(int(.12 * S)), z / np.abs(z).max(), np.zeros(4000)]))
    k = np.arange(int(.5 * S)) / S; sn('boot_happy', np.sin(2 * np.pi * np.cumsum(700 + 500 * np.abs(np.sin(2 * np.pi * 4 * k)) + 200 * k) / S) * np.abs(np.sin(2 * np.pi * 4 * k)) ** .5)
    k = np.arange(int(1.0 * S)) / S; fa = np.sin(2 * np.pi * np.cumsum(900 * np.exp(-1.7 * k) + 18 * np.sin(2 * np.pi * 7 * k)) / S) * (1 - k) ** .4; th = np.sin(2 * np.pi * 95 * k[:9000]) * np.exp(-k[:9000] / .05) * 1.6; sn('boot_faint', np.concatenate([fa * .6, th]))
