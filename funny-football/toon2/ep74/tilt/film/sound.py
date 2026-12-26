# every sound of the opening, made by code except the narrator (vo.py) and three crowd voices from toon2/sfx.
# python3 sound.py <vo dir> <out.wav>      times = the ones in scene.js
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample
R = 44100; END = 8.0; CL2 = 6.4; N = int(R * END); g = np.random.default_rng(7); VO, OUT = sys.argv[1:3]
t_ = lambda d: np.arange(int(R * d)) / R
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=R, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, fs=R, output='sos'), x)
def add(M, x, at, k=1.0, pan=0.0):
    i = int(at * R); x = x[max(0, -i):]; i = max(0, i); n = min(len(x), len(M) - i)
    if n > 0: M[i:i + n, 0] += x[:n] * k * (1 - max(0, pan)); M[i:i + n, 1] += x[:n] * k * (1 + min(0, pan))
def nz(d): return g.standard_normal(int(R * d))
def fade(x, a=.005, b=.03): x = x.copy(); na, nb = int(a * R), int(b * R); x[:na] *= np.linspace(0, 1, na); x[-nb:] *= np.linspace(1, 0, nb); return x
def norm(x, p=1.0): return x / (np.abs(x).max() + 1e-9) * p
def crowd(d, bright):
    x = bp(nz(d), 260, 900) + .7 * bp(nz(d), 700, 1900 + 1500 * bright) * bright; m = lp(nz(d), 5); return norm(x * (1 + .35 * norm(m)))
def thump(f=70, d=.28): t = t_(d); return np.sin(6.283 * (f * t + f * .9 * .03 * (1 - np.exp(-t / .03)))) * np.exp(-t * 14) + .25 * lp(nz(d), 1800) * np.exp(-t * 60)
def swish(d=.4): t = t_(d); return norm(bp(nz(d), 2200, 7500) * np.exp(-((t - .06) / .09) ** 2) + .5 * bp(nz(d), 900, 3000) * np.exp(-t * 9))
def whoosh(d, f0, f1):                                                    # eight noise bands, each loud while the sweep passes it
    x = nz(d); u = np.linspace(0, 1, len(x)); c = np.linspace(0, 1, 8)
    return norm(sum(bp(x, f * .7, f * 1.4) * np.exp(-((u - q) / .11) ** 2) / np.sqrt(f) for q, f in ((q, f0 * (f1 / f0) ** q) for q in c)) * np.sin(np.pi * u) ** 1.2)
def clack():
    t = t_(.9); w = sum(a * np.sin(6.283 * f * t) * np.exp(-t * d) for f, a, d in ((410, 1, 38), (655, .8, 46), (1130, .6, 60), (1890, .4, 80)))
    return norm(w + 1.2 * np.sin(6.283 * (46 * t + 1.6 * (1 - np.exp(-t * 16)))) * np.exp(-t * 6) + .7 * bp(nz(.9), 900, 5000) * np.exp(-t * 90) + .35 * lp(nz(.9), 380) * np.exp(-t * 5))
def creak(d, f0, f1, seed=0):                                             # stick and slip of old wood
    t = t_(d); f = f0 + (f1 - f0) * t / d + 9 * np.sin(t * 21 + seed); p = np.cumsum(f) / R; k = np.exp(-(p % 1) * 9); return norm(bp(k * (1 + .3 * nz(d)), 280, 2300)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6
def scrape(d): t = t_(d); return norm(bp(nz(d), 700, 3600) * (1 + .7 * np.sign(np.sin(t * 170))) * np.exp(-((t - d * .35) / (d * .3)) ** 2))
def whistle(d, f0, f1): t = t_(d); f = f0 * (f1 / f0) ** ((t / d) ** 1.3) * (1 + .018 * np.sin(t * 46)); return fade((np.sin(6.283 * np.cumsum(f) / R) + .16 * np.sin(12.566 * np.cumsum(f) / R)) * (1 + .12 * nz(d)), .03, .05)
S = lambda n: norm(sf.read(f'../../../sfx/{n}.wav')[0].astype(float))
def vo(n): x, r = sf.read(f'{VO}/{n}_bm_george.wav'); return norm(resample(x, int(len(x) * R / r)))
M = np.zeros((N, 2))
# ---- 0-3: the slope
A = np.zeros((int(3.05 * R), 2)); t = t_(3.05)
add(A, crowd(3.05, .3) * (.55 + .35 * np.clip(t / 3, 0, 1)), 0, .13); add(A, crowd(3.05, .3), 0, .05, -.6)
add(A, norm(sum(np.sin(6.283 * f * t + i) * (1 + .3 * np.sin(t * (2 + i))) for i, f in enumerate((55, 58.3, 82.4, 110.6)))) * np.clip(t / .4, 0, 1), 0, .13)
for a, d, f0, f1 in ((.02, .7, 60, 44), (1.0, .5, 48, 66), (1.75, .8, 70, 40), (2.55, .45, 50, 90)): add(A, creak(d, f0, f1, a), a, .17, -.3)
for h, p in ((.45, -.3), (1.25, -.4)): add(A, whoosh(.42, 500, 1700), h - .38, .20, .3); add(A, thump(74), h, .55, p); add(A, swish(), h + .01, .30, p)
add(A, S('ooh_crowd'), .50, .16); add(A, S('ooh_crowd')[::1], 1.32, .20, .2)
for a in (.52, 1.32, 2.02): add(A, scrape(.38), a, .24, .3)
add(A, whistle(1.05, 1500, 520), 1.12, .085, .2); add(A, thump(58, .4), 2.14, .6, -.4); add(A, swish(.55), 2.15, .40, -.4); add(A, S('laugh_m'), 2.2, .10, -.5); add(A, S('gasp'), 2.44, .22)
v = np.zeros((len(A), 2)); add(v, vo('a'), .22, .62)
duck = 1 - .35 * np.clip(lp(np.abs(v[:, 0]), 6) * 9, 0, 1); M[:len(A)] += A * duck[:, None] + v
M[int(3.0 * R):] = 0
# ---- the clack, then everything we just heard runs backwards
add(M, clack(), 3.0, .85); back = (A + .5 * v)[::-1]; k = resample(back, int(1.18 * R)); k = np.stack([bp(k[:, i], 250, 7000) for i in (0, 1)], 1); u = np.linspace(0, 1, len(k)); k *= (np.sin(np.pi * u) ** .5)[:, None] * 1.25; i = int(3.13 * R); M[i:i + len(k)] += k
add(M, whoosh(1.2, 2600, 420), 3.12, .20)
for j, b in enumerate((1.25, .45, -1.5, -2.3, -3.1)):                     # one tick as each goal is taken back: solve TA(t) = b
    q = np.linspace(0, 1, 4000); s = q * q * (3 - 2 * q); x = q[np.searchsorted(s, (3.0 - b) / 7.4)]; T = 3.12 + 1.2 * x; tt = t_(.09); add(M, np.sin(6.283 * (1300 - 130 * j) * tt) * np.exp(-tt * 55) + .4 * thump(120, .09), T, .22)
add(M, thump(52, .5), 4.26, .8); add(M, .5 * clack(), 4.26, .5)
# ---- 4.4-7: flat, everybody happy: crowd, a small samba that knows nothing yet
B = np.zeros((int(2.7 * R), 2)); t = t_(2.7); add(B, crowd(2.7, .8) * np.clip(t / .35, 0, 1), 0, .11); add(B, S('cheer_crowd'), .02, .16); add(B, S('cheer_crowd'), 1.3, .10, .4)
s16 = 60 / 104 / 4; prog = [(146.8, 220, 277.2, 370), (164.8, 246.9, 293.7, 392)]
for n in range(18):
    a = .05 + n * s16; add(B, bp(nz(.05), 5000, 11000) * np.exp(-t_(.05) * 70), a, .05 * (1.6 if n % 4 == 2 else 1), .4)
    if n % 8 == 0: add(B, thump(82, .22), a, .16)
    if n % 8 == 4: add(B, thump(62, .34), a, .26)
    if n % 8 in (0, 3, 6): 
        d = t_(.32)
        for f in prog[(n // 8) % 2]: add(B, (np.sin(6.283 * f * d) + .5 * np.sin(12.566 * f * d) + .2 * np.sin(18.85 * f * d)) * np.exp(-d * 11), a, .055, -.3)
v = np.zeros((len(B), 2)); add(v, vo('b'), .02, .66); duck = 1 - .45 * np.clip(lp(np.abs(v[:, 0]), 6) * 9, 0, 1); B = B * duck[:, None] + v; B[int((CL2 - .03 - 4.38) * R):] = 0; i = int(4.38 * R); M[i:i + len(B)] += B
add(M, thump(95, .16), 4.5, .25, .5); add(M, swish(.2), 4.85, .10)
# ---- 6.4: clack. The music is cut, a hush, one slow creak and a ball that begins to roll
add(M, clack(), CL2, .95); T = END - CL2 - .1; t = t_(T); add(M, crowd(T, .0) * np.clip(t / 1.2, 0, 1), CL2 + .1, .035); add(M, creak(.9, 34, 78), CL2 + .22, .26, -.2); sp = np.clip(t / T, 0, 1) ** 1.5; r = lp(nz(T), 210) * (1 + .6 * np.sin(6.283 * np.cumsum(2 + 9 * sp) / R)); add(M, norm(r) * sp, CL2 + .1, .42, .3); add(M, S('gasp'), 7.5, .36, -.1)
M = np.tanh(M * 1.35) / np.tanh(1.35); M *= .89 / np.abs(M).max(); M[-300:] *= np.linspace(1, 0, 300)[:, None]; sf.write(OUT, M, R, subtype='PCM_16')
for a in np.arange(0, END - .5, .6): x = M[int(a * R):int((a + .6) * R)]; print(f'{a:.1f}s {20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9):.1f} dB')
