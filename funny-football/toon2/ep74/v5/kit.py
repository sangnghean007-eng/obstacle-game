"""Ep74 sound kit, all made in code (0 credits): the whistled tune, the brass band that picks it up, a stereo desk."""
import os, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, fftconvolve
S = 48000; R = np.random.default_rng(74); EL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sfx', 'el')
hz = lambda m: 440 * 2 ** ((m - 69) / 12); tt = lambda d: np.arange(int(d * S)) / S
def filt(x, a, b=None): return sosfiltfilt(butter(2, a if b is None else [a, b], 'low' if b is None else 'band', fs=S, output='sos'), x)
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, f), '-ac', '1', '-ar', str(S), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def nrm(x, r): e = x[np.abs(x) > .02 * np.abs(x).max()]; return x / np.sqrt((e ** 2).mean()) * r
# The tune: own melody, C major, swung. (midi, beats); 0 = rest. It STARTS on C, so the two slow notes that end the film (G, B) are its pick-up.
A = [(84, 1), (88, .67), (88, .33), (91, 1), (88, .67), (84, .33), (93, 1), (91, .67), (88, .33), (91, 1.6), (0, .4)]
B = [(89, .67), (89, .33), (86, 1), (88, .67), (88, .33), (84, 1), (86, .67), (88, .33), (86, .67), (81, .33), (79, 1), (83, 1)]
TUNE = A + B; BARS = [(48, 'M'), (45, 'm'), (41, 'M'), (43, 'M')]
def whistle(notes, beat, slur=.045, vib=.008):
    """notes -> a man whistling: one gliding sine, a little breath round it, tongue between repeated notes"""
    d = sum(l for _, l in notes) * beat + .3; n = int(d * S); f = np.zeros(n); a = np.zeros(n); t = 0; last = next(m for m, _ in notes if m)
    for m, l in notes:
        i, j = int(t * S), int((t + l * beat) * S); f[i:j] = hz(m or last)
        if m:
            u = np.arange(j - i) / S; L = (j - i) / S; a[i:j] = np.minimum(1, u / .018) * np.minimum(1, np.maximum(0, (L - .022 - u)) / .03) * (1 - .25 * u / L); last = m
        t += l * beat
    f[int(t * S):] = hz(last); k = int(slur * S); f = np.exp(np.convolve(np.pad(np.log(f), (k, k), 'edge'), np.hanning(k) / np.hanning(k).sum(), 'same')[k:-k])      # lips move, they do not jump
    x = np.arange(n) / S; f *= 1 + vib * np.sin(2 * np.pi * 5.6 * x) * np.clip(np.sin(np.pi * np.clip(a, 0, 1) / 2), 0, 1) + .002 * filt(R.normal(size=n), 8) / .02; p = 2 * np.pi * np.cumsum(f) / S; a = filt(a, 60)
    air = filt(R.normal(size=n), 700, 5000); return (np.sin(p) + .035 * np.sin(2 * p) + .08 * air * np.sin(p) + .005 * air) * np.maximum(a, 0)
def tiles(x, wet=.26, dec=.13, lo=5200):     # a small hard room: a football ground's toilet
    t = tt(.7); ir = filt(R.normal(size=len(t)), 500, lo) * np.exp(-t / dec); ir[:int(.006 * S)] = 0; ir /= np.sqrt((ir ** 2).sum()); y = fftconvolve(x, ir)[:len(x) + int(.5 * S)]; y[:len(x)] = y[:len(x)] * wet + x; y[len(x):] *= wet; return y
def horn(m, d, br=1.):      # trumpet / trombone: a buzz that opens as it gets louder
    t = tt(d); f = hz(m) * (1 - .02 * np.exp(-t / .02)) * (1 + .004 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / .25)); p = 2 * np.pi * np.cumsum(f) / S; e = np.minimum(1, t / .015) * (.72 + .28 * np.exp(-t / .09)) * np.minimum(1, (d - t) / .03); y = 0
    for k in range(1, 13):
        if hz(m) * k < 11000: y = y + np.sin(k * p) / k ** (1.55 - .5 * br * e)
    return y * e * .5
def tuba(m, d): t = tt(d); p = 2 * np.pi * hz(m) * t; return sum(np.sin(k * p) / k ** 1.25 for k in range(1, 9)) * np.minimum(1, t / .012) * np.exp(-t / .3) * np.minimum(1, (d - t) / .04) * .5
def snare(g=1.): t = tt(.12); return (filt(R.normal(size=len(t)), 1400, 9000) * np.exp(-t / .035) + .5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / .03)) * g
def bdrum(): t = tt(.35); return np.sin(2 * np.pi * np.cumsum(52 + 70 * np.exp(-t / .03)) / S) * np.exp(-t / .1)
class Desk:
    def __init__(s, d): s.N = int(d * S); s.y = np.zeros((2, s.N)); s.cue = []
    def put(s, x, t, g=1., pan=0., name=None):
        if name: s.cue.append((name, round(float(t), 3)))
        i = int(round(t * S)); a = max(0, -i); i = max(0, i); n = min(len(x) - a, s.N - i)
        if n > 0:
            for c, q in ((0, -1), (1, 1)): s.y[c, i:i + n] += x[a:a + n] * g * np.cos(np.pi / 4 * (1 - q * pan)) * 1.414
    def boom(s, t0, f, lo, dec, g, name=None, pan=0.): t = tt(dec * 6); s.put(np.sin(2 * np.pi * np.cumsum(f * np.exp(-t / .05) + lo) / S) * np.exp(-t / dec), t0, g, pan, name)
    def hiss(s, t0, d, a, b, g, pan=0., name=None): t = tt(d * 6); s.put(filt(R.normal(size=len(t)), a, b) * np.exp(-t / d), t0, g, pan, name)
    def cut(s, t, ms=2.): i = int(t * S); k = int(ms / 1000 * S); s.y[:, i - k:i] *= np.linspace(1, 0, k); s.y[:, i:] = 0
    def band(s, t0, beats, beat, g=1., start=0, lead=True):      # oom-pah: tuba on the beat, trombones off it, trumpets in thirds with the tune
        for q in range(int(np.ceil(beats))):
            root, k = BARS[((q + start) // 4) % 4]; tq = t0 + q * beat; third = root + (4 if k == 'M' else 3)
            s.put(tuba((root if (q + start) % 2 == 0 else root - 5) - 0, beat * .8), tq, .30 * g, -.1); s.put(bdrum(), tq, .32 * g)
            for m in (third + 12, root + 19): s.put(horn(m, beat * .3, .3), tq + beat * .667, .09 * g, .35)
            s.put(snare(), tq + beat * .667, .10 * g, .15); s.put(snare(.6), tq + beat * .333, .05 * g, .15)
        t = -start
        for m, l in TUNE * 3:
            if m and lead and 0 <= t < beats - .01: s.put(horn(m - 12, l * beat * .92), t0 + t * beat, .17 * g, -.25); s.put(horn(m - (16 if (m % 12) in (4, 11, 9) else 15), l * beat * .92, .7), t0 + t * beat, .07 * g, .3)
            t += l
    def save(s, p, db=0., lim=.84): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-', '-af', f'highpass=f=38,volume={db}dB,alimiter=limit={lim}:level=0:release=60', '-ar', str(S), *(['-c:a', 'pcm_s16le'] if p.endswith('wav') else ['-c:a', 'libmp3lame', '-q:a', '2']), p], input=s.y.T.astype(np.float32).tobytes(), check=True)
# ---- objects heard in more than one version of the film
def flap(d, t0, n, g, pan=0., name=None):          # paper
    for q in range(n): d.hiss(t0 + q * .055, .018, 1500, 7000, g * (1 - .1 * q), pan, name if q == 0 else None)
def pen(d, t0, l, pan=0., name=None): t = tt(l); d.put(filt(R.normal(size=len(t)), 2200, 7000) * np.maximum(0, np.sin(2 * np.pi * 11 * t)) ** .5 * np.sin(np.pi * t / l) ** .5, t0, .16, pan, name)
def net(d, t0, g, name='net'): t = tt(.34); d.put(filt(R.normal(size=len(t)), 1300, 6500) * (np.exp(-((t - .03) / .025) ** 2) + .55 * np.exp(-((t - .12) / .05) ** 2) + .2 * np.exp(-((t - .24) / .05) ** 2)), t0 - .01, g, .1, name)
def kick(d, t0, g=1., name='kick'): k = rd('penalty_kick_net.mp3'); k = k[np.argmax(np.abs(k) > .12 * np.abs(k).max()):][:int(.09 * S)]; d.put(k / np.abs(k).max(), t0, .7 * g, 0, name); d.boom(t0, 150, 48, .08, g); d.hiss(t0, .014, 700, 6000, .9 * g)
def whoosh(d, t0, l, g, pan=0., name=None, a=400, b=3500): t = tt(l); d.put(filt(R.normal(size=len(t)), a, b) * np.sin(np.pi * (t / l) ** 1.3), t0, g, pan, name)
def box(m, l): t = tt(l); f = hz(m); return (np.sin(2 * np.pi * f * t) * np.exp(-2.6 * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-9 * t) + .12 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-22 * t)) * np.minimum(1, (l - t) / .05)
def clap(br=1.): t = tt(.09); e = sum(np.exp(-np.maximum(0, t - o) / .0035) * (t >= o) for o in (0, .007, .015)) * .5 + np.exp(-t / .016) * (t > .015); y = filt(R.normal(size=len(t)), 750 * br, 3000 * br) * e; return y / np.abs(y).max()
def hall(x): t = tt(.9); ir = filt(R.normal(size=len(t)), 300, 3500) * np.exp(-t / .22); ir /= np.sqrt((ir ** 2).sum()); return np.pad(x, (0, len(t))) + np.pad(fftconvolve(x, ir), (0, 1)) * .5
def squeak(d, t0, g=.12, up=True, l=.16, pan=0., name=None): t = tt(l); d.put(np.sin(2 * np.pi * np.cumsum(np.linspace(700, 1050, len(t))[::1 if up else -1] + 40 * np.sin(2 * np.pi * 38 * t)) / S) * np.sin(np.pi * t / l) ** .6, t0, g, pan, name)      # bench
