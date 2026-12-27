"""Sound made by code, from the Ep74 film (sound.py), plus the takes in toon2/sfx. No credits. An episode's sound.py does: from lib import *"""
import os, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
R = 44100; g = np.random.default_rng(7); SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../toon2/sfx/')
t_ = lambda d: np.arange(int(R * d)) / R
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=R, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, fs=R, output='sos'), x)
def nz(d): return g.standard_normal(int(R * d))
def norm(x, p=1.0): return x / (np.abs(x).max() + 1e-9) * p
def fade(x, a=.005, b=.03): x = x.copy(); na, nb = int(a * R), int(b * R); x[:na] *= np.linspace(0, 1, na); x[-nb:] *= np.linspace(1, 0, nb); return x
def add(M, x, at, k=1.0, pan=0.0):                                        # pan -1 left, 1 right
    i = int(at * R); x = x[max(0, -i):]; i = max(0, i); n = min(len(x), len(M) - i)
    if n > 0: M[i:i + n, 0] += x[:n] * k * (1 - max(0, pan)); M[i:i + n, 1] += x[:n] * k * (1 + min(0, pan))
def crowd(d, bright): x = bp(nz(d), 260, 900) + .7 * bp(nz(d), 700, 1900 + 1500 * bright) * bright; return norm(x * (1 + .35 * norm(lp(nz(d), 5))))
def thump(f=70, d=.28): t = t_(d); return np.sin(6.283 * (f * t + f * .9 * .03 * (1 - np.exp(-t / .03)))) * np.exp(-t * 14) + .25 * lp(nz(d), 1800) * np.exp(-t * 60)
def swish(d=.4): t = t_(d); return norm(bp(nz(d), 2200, 7500) * np.exp(-((t - .06) / .09) ** 2) + .5 * bp(nz(d), 900, 3000) * np.exp(-t * 9))
def whoosh(d, f0, f1): x = nz(d); u = np.linspace(0, 1, len(x)); c = np.linspace(0, 1, 8); return norm(sum(bp(x, f * .7, f * 1.4) * np.exp(-((u - q) / .11) ** 2) / np.sqrt(f) for q, f in ((q, f0 * (f1 / f0) ** q) for q in c)) * np.sin(np.pi * u) ** 1.2)
def steps(d, rate=4.4):                                                   # running feet for d seconds
    x = np.zeros(int(R * d))
    for k in range(int(d * rate)):
        s = thump(95, .1) * (.7 + .3 * g.random()); i = int(R * k / rate); n = min(len(s), len(x) - i); x[i:i + n] += s[:n]
    return norm(x)
def whistle(d=.8): x = t_(d); return fade(norm(np.sin(6.283 * (2950 * x + 1.2 * np.sin(238.8 * x))) + .7 * np.sin(6.283 * (3120 * x + 1.2 * np.sin(238.8 * x))) + .25 * bp(nz(d), 2000, 6000)), .01, .06)
def load(p, af='anull'):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', af, '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True)
    if r.returncode: raise SystemExit(f'{p}: {r.stderr.decode()[:200]}')
    return norm(np.frombuffer(r.stdout, 'f4').astype(float))
def take(name):                                                           # a wav of toon2/sfx or an mp3 of toon2/sfx/el, by name
    w = SFX + name + '.wav'; return load(w if os.path.exists(w) else SFX + f'el/{name}.mp3')
def voice(p, a=0, b=None, tempo=1.0):                                     # every line equally loud; a, b in seconds of the file
    x = load(p, f'atempo={tempo}')[int(a / tempo * R):int(b / tempo * R) if b else None]; x = bp(fade(x, .008, .02), 85, 14000); q = np.abs(x); return np.tanh(x / (np.sqrt((x[q > q.max() * .1] ** 2).mean()) * 3.0))
def finish(out, M, say=(), levels=None):
    """say: [(voice, at, loudness)]; everything else steps back while someone speaks. levels: [(second, dB)], goals at 0, quiet beats -5 to -9 (a flat mix loses viewers)."""
    V = np.zeros_like(M)
    for x, at, k in say: add(V, x, at, k)
    M = M * (1 - .45 * np.clip(lp(np.abs(V[:, 0]), 7) * 6, 0, 1))[:, None] + V; M = np.tanh(M * 1.2) / np.tanh(1.2)
    if levels: M *= (10 ** (np.interp(np.arange(len(M)) / R, *zip(*levels)) / 20))[:, None]
    M *= .89 / np.abs(M).max(); M[-300:] *= np.linspace(1, 0, 300)[:, None]; sf.write(out, M, R, subtype='PCM_16')
