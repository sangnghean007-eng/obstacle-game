# every sound of the opening and goal 1, made by code except the narrator (vo.py) and three crowd voices from toon2/sfx.
# python3 sound.py <vo dir> <out.wav>      times = the ones in open.js
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample
R = 44100; END = 11.7; G1 = 6.7; HIT = G1 + .95; NETT = HIT + .42; ASK = G1 + 2.35; NOT = ASK + 1.25; CH = ASK + .30; N = int(R * END); g = np.random.default_rng(7); VO, OUT = sys.argv[1:3]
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
# ---- 0-2.9: five goals, five balls
A = np.zeros((int(2.95 * R), 2)); t = t_(2.95)
add(A, crowd(2.95, .3) * (.55 + .35 * np.clip(t / 3, 0, 1)), 0, .13); add(A, crowd(2.95, .3), 0, .05, -.6)
for h, p in ((.32, -.3), (.84, -.4), (1.24, -.2), (1.60, -.45)): add(A, thump(120, .12), h - .36, .22, .5); add(A, whoosh(.34, 500, 1900), h - .32, .24, .3); add(A, thump(74), h, .55, p); add(A, swish(), h + .01, .34, p); add(A, fade(bp(nz(.16), 700, 2600)), h + .10, .06, -.2)
add(A, S('ooh_crowd'), .36, .15); add(A, S('ooh_crowd'), 1.62, .22, .2); add(A, S('laugh_m'), 1.0, .07, .5); add(A, S('gasp'), 2.0, .24)
add(A, whistle(.7, 1100, 420), 1.95, .07, -.2)
v = np.zeros((len(A), 2)); add(v, vo('a'), .10, .62)
duck = 1 - .35 * np.clip(lp(np.abs(v[:, 0]), 6) * 9, 0, 1); M[:len(A)] += A * duck[:, None] + v; M[int(2.9 * R):] = 0
# ---- everything we just heard runs backwards
back = (A + .5 * v)[::-1]; k = resample(back, int(1.18 * R)); k = np.stack([bp(k[:, i], 250, 7000) for i in (0, 1)], 1); u = np.linspace(0, 1, len(k)); k *= (np.sin(np.pi * u) ** .5)[:, None] * 1.25; i = int(2.99 * R); M[i:i + len(k)] += k
add(M, whoosh(1.2, 2600, 420), 2.98, .22); add(M, thump(120, .09), 2.92, .4)
for j, b in enumerate((1.60, 1.24, .84, .32, -.5)):                       # one tick as each goal is taken back: solve TA(t) = b
    q = np.linspace(0, 1, 4000); s = q * q * (3 - 2 * q); x = q[np.searchsorted(s, (2.9 - b) / 4.6)]; T = 2.98 + 1.2 * x; tt = t_(.09); add(M, np.sin(6.283 * (1300 - 130 * j) * tt) * np.exp(-tt * 55) + .4 * thump(120, .09), T, .22)
add(M, thump(60, .4), 4.14, .6)
# ---- 4.2-6.7: everybody happy: a small samba that knows nothing yet
B = np.zeros((int(2.5 * R), 2)); t = t_(2.5); add(B, crowd(2.5, .8) * np.clip(t / .35, 0, 1), 0, .11); add(B, S('cheer_crowd'), .02, .16); add(B, S('cheer_crowd'), 1.3, .10, .4)
s16 = 60 / 104 / 4; prog = [(146.8, 220, 277.2, 370), (164.8, 246.9, 293.7, 392)]
for n in range(17):
    a = .05 + n * s16; add(B, bp(nz(.05), 5000, 11000) * np.exp(-t_(.05) * 70), a, .05 * (1.6 if n % 4 == 2 else 1), .4)
    if n % 8 == 0: add(B, thump(82, .22), a, .16)
    if n % 8 == 4: add(B, thump(62, .34), a, .26)
    if n % 8 in (0, 3, 6):
        d = t_(.32)
        for f in prog[(n // 8) % 2]: add(B, (np.sin(6.283 * f * d) + .5 * np.sin(12.566 * f * d) + .2 * np.sin(18.85 * f * d)) * np.exp(-d * 11), a, .055, -.3)
v = np.zeros((len(B), 2)); add(v, vo('b'), .0, .66); duck = 1 - .45 * np.clip(lp(np.abs(v[:, 0]), 6) * 9, 0, 1); B = B * duck[:, None] + v; e = np.clip((2.5 - t_(2.5)) / .35, 0, 1); B *= e[:len(B), None]; i = int(4.24 * R); M[i:i + len(B)] += B
add(M, thump(95, .16), 4.36, .25, .5); add(M, swish(.2), 4.80, .10)
add(M, fade(bp(nz(.95), 300, 1400) * np.linspace(1, 0, int(R * .95)) ** 1.4, .05, .1), 5.0, .10, .3); add(M, thump(95, .12), 5.0, .16, .5)
for a, f0, f1 in ((4.80, 1175, 1480), (5.38, 1480, 1319), (5.90, 1319, 1760)): add(M, whistle(.34, f0, f1), a, .075, -.15)
# ---- goal 1: the crowd rises with the corner, almost nothing at the back-swing, then the strike
add(M, thump(105, .16), G1 - .55, .40, .5); add(M, whoosh(.95, 380, 900), G1 - .45, .12, .4)
C = crowd(1.45, .5) * np.linspace(.25, 1, int(1.45 * R)) ** 2; C[int((HIT - .30 - G1 + .5) * R):] *= .18; add(M, C, G1 - .5, .20)
for n in range(5): add(M, thump(88, .10), G1 - .1 + n * .13, .13, .3)
add(M, whoosh(.26, 300, 1500), HIT - .27, .20, .3); add(M, thump(66, .34), HIT, .85, .2); add(M, fade(bp(nz(.05), 900, 5000)), HIT, .30, .2); add(M, whoosh(.40, 1500, 500), HIT + .02, .22)
add(M, thump(84), NETT, .45, -.2); add(M, swish(.6), NETT, .42, -.2); add(M, S('gasp'), NETT + .05, .30)
D = crowd(END - NETT, .15); add(M, D * np.exp(-t_(END - NETT)[:len(D)] * .5), NETT, .14); add(M, S('ooh_crowd'), NETT + .10, .22); add(M, S('cheer_crowd'), NETT + .35, .06, .8)     # one small German corner cheers
add(M, thump(70, .22), HIT + .13 + .95, .28, -.3); add(M, thump(74, .2), HIT + .13 + 1.45, .20, .1)          # Cesar, then Luiz, drop to their knees
add(M, thump(48, .5), ASK, .30)
for j, f in enumerate((523, 659, 784)): d = t_(.7 - .1 * j); add(M, np.sin(6.283 * f * d) * np.exp(-d * 5) + .3 * np.sin(12.566 * f * d) * np.exp(-d * 8), CH + .02 + .11 * j, .10, -.2)      # a small hopeful chime
add(M, thump(60, .3), NOT + .17, .55, -.3); add(M, thump(70, .25), NOT + .24, .35, .2); add(M, S('ooh_crowd'), NOT + .2, .14)
for n in range(6): add(M, thump(92, .09), HIT + .85 + n * .17, .10 + .03 * n, .5)      # Muller runs past us
add(M, thump(44, .7), NOT, .85); add(M, whoosh(.3, 400, 2400), NOT - .28, .18)
for n in range(11): tt = t_(.05); add(M, np.sin(6.283 * (1500 + 40 * n) * tt) * np.exp(-tt * 90), NOT + .06 + n / 16, .16, .1)       # the clock runs on to 22'
for n, a, k in (('c', G1 - .44, .66), ('d', ASK - .62, .70), ('e', NOT + .02, .80)): add(M, vo(n), a, k)
M = np.tanh(M * 1.35) / np.tanh(1.35); M *= .89 / np.abs(M).max(); M[-300:] *= np.linspace(1, 0, 300)[:, None]; sf.write(OUT, M, R, subtype='PCM_16')
for a in np.arange(0, END - .5, .6): x = M[int(a * R):int((a + .6) * R)]; print(f'{a:.1f}s {20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9):.1f} dB')
