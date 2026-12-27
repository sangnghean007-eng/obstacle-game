# sound of the sample scene: python3 sound.py <out.wav>. Voices: vo/nar (narrator), vo/sarri, vo/kepa; everything else is made by code or comes from toon2/sfx.
import sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
R = 44100; T1, T2, T3, END = 4.3, 8.1, 11.2, 17.4; ST, WV, RG, LB, KN, MK, TH = T1 + 2.22, T1 + 3.02, T3 - 1.72, T3 + 1.18, T3 + 1.55, T3 + 3.35, T3 + 4.6
N = int(R * END); g = np.random.default_rng(5); OUT = sys.argv[1]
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
S = lambda n: norm(sf.read(f'../../sfx/{n}.wav')[0].astype(float))
def load(p, af='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', af, '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').astype(float)
E = lambda n: norm(load(f'../../sfx/el/{n}.mp3'))
def cut(f, *ab, tempo=1.0):                                              # pieces of one take, joined, a little faster if the picture needs it; every line at the same loudness
    x = load(f'vo/{f}.mp3'); x = np.concatenate([fade(x[int(a * R):int(b * R)], .008, .02) for a, b in ab])
    if tempo != 1: x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-i', '-', '-af', f'atempo={tempo}', '-f', 'f32le', '-'], input=x.astype('f4').tobytes(), capture_output=True).stdout, 'f4').astype(float)
    x = bp(x, 85, 14000); a = np.abs(x); x = np.tanh(x / (np.sqrt((x[a > a.max() * .1] ** 2).mean()) * 3.0)); return x
M = np.zeros((N, 2)); V = np.zeros((N, 2)); t = t_(END)
# ---- voices
for f, ab, at, tempo, k in (('nar', (.12, 4.95), .08, 1.1, .62), ('nar', (5.55, 6.7), T1 + 1.0, 1.08, .62), ('nar', (6.9, 7.8), ST - .02, 1.0, .70), ('sarri', (.38, .68), T2 + .45, 1, .55), ('sarri', (1.2, 2.96), RG - .04, 1.03, .85), ('kepa', (.36, .60), T3 + .04, .85, .80), ('nar', (8.65, 10.68), LB - .02, 1.15, .62), ('nar', (10.82, 12.55), MK - .32, 1.12, .62), ('kepa', (1.2, 2.32), TH + .10, 1, .80)): add(V, cut(f, ab, tempo=tempo), at, k)
# ---- the ground: loud, holds its breath at "NO", dies at Sarri's face, comes back
env = np.interp(t, [0, .3, 4.2, ST - .1, ST + .1, T2 - .05, T2 + .08, RG - .05, RG + .1, T3, TH, END], [.9, .7, .9, .6, .95, .8, .06, .03, .7, .6, .75, 1.0])
for p in (-.5, .5): add(M, crowd(END, .7) * env, 0, .11, p)
add(M, S('cheer_crowd'), 0, .14); add(M, S('gasp'), ST + .05, .30); add(M, S('ooh_crowd'), ST + .22, .26); add(M, S('laugh_crowd'), WV + .1, .13, .4); add(M, S('ooh_crowd'), T3 + 1.6, .10); add(M, S('laugh_crowd'), TH + .55, .20); add(M, S('laugh_m'), T3 + 1.9, .07, .6)
add(M, E('cough_single'), T2 + .84, .30, .4); add(M, fade(E('crickets_silence')[:int(1.2 * R)], .05, .1), T2 + .1, .10)
# ---- music: a sneaky plucked bass walk that stops dead whenever somebody is lost for words
def pluck(f, d=.34): q = t_(d); return fade((np.sin(6.283 * f * q) + .5 * np.sin(12.566 * f * q) * np.exp(-q * 9) + .22 * np.sin(18.85 * f * q) * np.exp(-q * 15)) * np.exp(-q * 8), .003, .04)
def tick(): return fade(bp(nz(.05), 5000, 12000) * np.exp(-t_(.05) * 80), .001, .01)
B = 60 / 132 / 2; walk = [98, 0, 116.5, 123.5, 146.8, 0, 123.5, 116.5, 98, 0, 87.3, 92.5, 98, 146.8, 0, 73.4]
def groove(a, b, k, hi=0):
    n = 0
    while a + n * B < b - .05:
        x = a + n * B; f = walk[n % 16]
        if f: add(M, pluck(f), x, k)
        if n % 2: add(M, tick(), x, k * .35, .3)
        if n % 4 == 2: add(M, thump(180, .1), x, k * .5); [add(M, pluck(f2, .2), x, k * hi, p) for f2, p in ((392, -.4), (466, .4))]
        n += 1
groove(.12, T1, .24, .3); groove(T1, ST - .08, .20); groove(WV, T2, .24, .35); groove(LB, TH - .06, .22, .3); groove(TH + .5, END, .26, .4)
# ---- props and bodies
q = t_(.12); [add(M, np.sin(6.283 * f * q) * np.exp(-q * 26), a, .22) for f, a in ((1320, .02), (1760, .12), (1320, 2.22), (1760, 2.32))]
for j in range(4): add(M, np.sin(6.283 * 1320 * q) * np.exp(-q * 30), 2.6 + j * .43, .08)
for j in range(int(T1 * 4.6)): add(M, thump(100, .10), (j + 1) / 4.6, .11, .5)                                           # Caballero jogging
for j in range(3): add(M, thump(80, .16), 1.1 + (j + 1) * .36, .30, -.3)                                             # Sarri marching
for j in range(5): add(M, fade(bp(nz(.09), 500, 2600)), T1 + (j + 1) / 2.5 - .06, .10)                                 # Kepa's studs
add(M, whoosh(.30, 400, 2000), ST - .16, .30); add(M, thump(58, .5), ST, .8); [add(M, whoosh(.22, 700, 1500), WV + j * .209, .10, (-1) ** j * .5) for j in range(4)]
add(M, thump(50, .35), T2 + .02, .5); add(M, whoosh(.25, 300, 1500), RG - .2, .26); add(M, clack(), T2 + .3, .16, -.5)
for j in range(9): add(M, thump(62, .26), RG + j / 5.2, .55); add(M, fade(bp(nz(.08), 300, 1800)), RG + j / 5.2, .10)
add(M, thump(74, .3), T3 + .02, .45)
for j in range(5): add(M, thump(92, .13), T3 + .1 + (j + 1) / 4.4 - .1, .22 + .04 * j, -.6)                               # David Luiz arriving
add(M, scrape(.4), LB - .12, .12, -.5)
for j in range(6): add(M, thump(70, .18), MK - 1.4 + j / 4.2, .20 + .05 * j, .6)                                         # the referee arriving, heavier
add(M, scrape(.45), MK - .1, .14, .5); add(M, whistle(.16, 2350, 2300), MK - 1.15, .05, .5); add(M, whistle(.34, 2350, 2250), MK - .9, .06, .5)
for a in (KN, KN + .45, KN + .9, KN + 1.35, MK + .55): add(M, whoosh(.14, 900, 1900), a, .09)
add(M, whoosh(.3, 500, 2400), TH - .2, .28); q = t_(.9); add(M, sum(np.sin(6.283 * f * q) for f in (1568, 2349, 3136)) / 3 * np.exp(-q * 6), TH + .02, .26); add(M, S('cheer_crowd'), TH + .7, .10)
# ---- mix: the voices push the rest down
duck = 1 - .45 * np.clip(lp(np.abs(V[:, 0]), 6) * 8, 0, 1); M = M * duck[:, None] + V; M[-int(.03 * R):] *= np.linspace(1, 0, int(.03 * R))[:, None]; M = np.tanh(M * 1.15 / max(1, np.abs(M).max() * .8)); M *= .89 / np.abs(M).max(); sf.write(OUT, M.astype('f4'), R)
a = lambda x, y: 20 * np.log10(np.sqrt((M[int(x * R):int(y * R)] ** 2).mean()) + 1e-9); print('dB bench %.0f walk %.0f no %.0f silence %.0f rage %.0f end %.0f' % (a(0, T1), a(T1, ST), a(ST, T2), a(T2 + .75, RG - .15), a(RG, T3), a(TH, END)))
