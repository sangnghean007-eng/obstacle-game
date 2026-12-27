# every sound of the film. Code-made, except the voices (vo/D,E,H = narrator Nathaniel, vo/C = commentator; vo/A,B = the first narrator, not used) and the crowd and prop takes in toon2/sfx.
# python3 sound.py <out.wav>      times = the ones in open.js, goals.js, rest.js, end.js
import sys, re, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample
R = 44100; DUR = dict((k, float(v)) for k, v in re.findall(r'(s\d\d): ([\d.]+)', open('rest.js').read().split('/* END */')[0])); AT = {}; _f = 559
for _k, _d in DUR.items(): AT[_k] = _f / 30; _f += round(_d * 30)
END = _f / 30; G1 = 6.7; HIT = G1 + .95; NETT = HIT + .42; ASK = G1 + 2.35; NOT = ASK + 1.15; CH = ASK + .30; N = int(R * END); g = np.random.default_rng(7); OUT = sys.argv[1]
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
def load(p, af='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', af, '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').astype(float)
E = lambda n: norm(load(f'../../../sfx/el/{n}.mp3'))
def cut(f, *ab, tempo=1.0):                                              # pieces of one take, joined, a little faster if the picture needs it; every line at the same loudness
    x = load(f'vo/{f}.mp3'); x = np.concatenate([fade(x[int(a * R):int(b * R)], .008, .02) for a, b in ab])
    if tempo != 1: x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-i', '-', '-af', f'atempo={tempo}', '-f', 'f32le', '-'], input=x.astype('f4').tobytes(), capture_output=True).stdout, 'f4').astype(float)
    x = bp(x, 85, 14000); a = np.abs(x); x = np.tanh(x / (np.sqrt((x[a > a.max() * .1] ** 2).mean()) * 3.0)); return x
LN = dict(a=cut('D', (0.17, 2.42)), b=cut('D', (2.98, 3.91), (4.01, 5.6), tempo=1.13), c=cut('D', (6.13, 7.32), (7.56, 8.26), tempo=1.22), d=cut('D', (8.73, 9.42)), e=cut('D', (9.78, 10.7)), g=cut('D', (11.12, 11.7)), h=cut('D', (12.1, 13.17), tempo=1.08), i=cut('D', (13.54, 14.44)), j=cut('D', (14.75, 15.22), tempo=1.12), k=cut('D', (15.44, 16.0)),
  again=cut('D', (16.45, 17.51)), three=cut('D', (17.79, 18.97)), five=cut('D', (19.36, 20.68), tempo=1.2), eight=cut('D', (21.07, 22.19), tempo=1.1), over=cut('D', (22.71, 23.46)), brazil=cut('D', (23.89, 24.62)),
  half=cut('H', (0.12, 0.88)), promise=cut('H', (1.34, 2.76)), legend=cut('H', (3.22, 4.37)), toilet=cut('H', (4.65, 6.43), tempo=1.1), ask=cut('H', (6.92, 7.43), (7.58, 8.26), tempo=1.04), no=cut('H', (8.62, 9.24)), ten=cut('E', (0.08, 1.12), tempo=1.12), him=cut('E', (1.4, 1.89), (2.1, 2.87), tempo=1.05), stood=cut('E', (3.38, 5.3), tempo=1.17), appl=cut('E', (5.72, 7.14)), last=cut('E', (7.65, 8.57)), ask2=cut('E', (8.82, 9.47), (9.66, 10.37)), still=cut('E', (10.79, 11.5), tempo=1.16), nott=cut('E', (12.14, 12.82), tempo=1.18), yet=cut('E', (13.2, 13.91)), fin=cut('E', (14.14, 16.22)), sat=cut('E', (16.55, 17.45), tempo=1.06),
  mu=cut('C', (0, .80)), saved=cut('C', (2.16, 3.0)), kl=cut('C', (3.6, 4.34)), kr=cut('C', (5.82, 6.56)), kr4=cut('C', (7.88, 9.14)), kh=cut('C', (10.54, 12.24)), s6=cut('C', (12.96, 14.62), tempo=1.1), s7=cut('C', (15.2, 15.88)), seven=cut('C', (16.3, 17.12)), osc=cut('C', (17.82, 18.4)), one=cut('C', (18.8, 19.24)))
vo = LN.get; VN = .62; VC = .60
M = np.zeros((N, 2))
# ---- 0-2.9: five goals, five balls
A = np.zeros((int(2.95 * R), 2)); t = t_(2.95)
add(A, crowd(2.95, .3) * (.55 + .35 * np.clip(t / 3, 0, 1)), 0, .13); add(A, crowd(2.95, .3), 0, .05, -.6)
for h, p in ((.32, -.3), (.84, -.4), (1.24, -.2), (1.60, -.45)): add(A, thump(120, .12), h - .36, .22, .5); add(A, whoosh(.34, 500, 1900), h - .32, .24, .3); add(A, thump(74), h, .55, p); add(A, swish(), h + .01, .34, p); add(A, fade(bp(nz(.16), 700, 2600)), h + .10, .06, -.2)
add(A, S('ooh_crowd'), .36, .15); add(A, S('ooh_crowd'), 1.62, .22, .2); add(A, S('laugh_m'), 1.0, .07, .5); add(A, S('gasp'), 2.0, .24)
add(A, whistle(.7, 1100, 420), 1.95, .07, -.2)
v = np.zeros((len(A), 2)); add(v, vo('a'), .10, VN)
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
v = np.zeros((len(B), 2)); add(v, vo('b'), .0, VN); duck = 1 - .45 * np.clip(lp(np.abs(v[:, 0]), 6) * 9, 0, 1); B = B * duck[:, None] + v; e = np.clip((2.5 - t_(2.5)) / .35, 0, 1); B *= e[:len(B), None]; i = int(4.24 * R); M[i:i + len(B)] += B
add(M, thump(95, .16), 4.36, .25, .5); add(M, swish(.2), 4.80, .10)
add(M, fade(bp(nz(.95), 300, 1400) * np.linspace(1, 0, int(R * .95)) ** 1.4, .05, .1), 5.0, .10, .3); add(M, thump(95, .12), 5.0, .16, .5)
for a, f0, f1 in ((4.80, 1175, 1480), (5.38, 1480, 1319), (5.90, 1319, 1760)): add(M, whistle(.34, f0, f1), a, .075, -.15)
# ---- goal 1: the crowd rises with the corner, almost nothing at the back-swing, then the strike
add(M, thump(105, .16), G1 - .55, .40, .5); add(M, whoosh(.95, 380, 900), G1 - .45, .12, .4)
C = crowd(1.45, .5) * np.linspace(.25, 1, int(1.45 * R)) ** 2; C[int((HIT - .30 - G1 + .5) * R):] *= .18; add(M, C, G1 - .5, .20)
for n in range(5): add(M, thump(88, .10), G1 - .1 + n * .13, .13, .3)
add(M, whoosh(.26, 300, 1500), HIT - .27, .20, .3); add(M, thump(66, .34), HIT, .85, .2); add(M, fade(bp(nz(.05), 900, 5000)), HIT, .30, .2); add(M, whoosh(.40, 1500, 500), HIT + .02, .22)
add(M, thump(84), NETT, .45, -.2); add(M, swish(.6), NETT, .42, -.2); add(M, S('gasp'), NETT + .05, .30)
D = crowd(3.2, .15); add(M, fade(D * np.exp(-t_(3.2) * .5), .01, .5), NETT, .14); add(M, S('ooh_crowd'), NETT + .10, .22); add(M, S('cheer_crowd'), NETT + .35, .06, .8)     # one small German corner cheers
add(M, thump(70, .22), HIT + .13 + .95, .28, -.3); add(M, thump(74, .2), HIT + .13 + 1.45, .20, .1)          # Cesar, then Luiz, drop to their knees
add(M, thump(48, .5), ASK, .30)
for j, f in enumerate((523, 659, 784)): d = t_(.7 - .1 * j); add(M, np.sin(6.283 * f * d) * np.exp(-d * 5) + .3 * np.sin(12.566 * f * d) * np.exp(-d * 8), CH + .02 + .11 * j, .10, -.2)      # a small hopeful chime
add(M, thump(60, .3), NOT + .17, .55, -.3); add(M, thump(70, .25), NOT + .24, .35, .2); add(M, S('ooh_crowd'), NOT + .2, .14)
for n in range(6): add(M, thump(92, .09), HIT + .85 + n * .17, .10 + .03 * n, .5)      # Muller runs past us
add(M, thump(44, .7), NOT, .85); add(M, whoosh(.3, 400, 2400), NOT - .28, .18)
for n in range(11): tt = t_(.05); add(M, np.sin(6.283 * (1500 + 40 * n) * tt) * np.exp(-tt * 90), NOT + .06 + n / 16, .16, .1)       # the clock runs on to 22'
SAY = [('c', G1 - .30, VN), ('mu', NETT + .02, VC), ('d', ASK - .20, VN), ('e', NOT + .02, VN)]
# ---- goal 2: two hits, a breath of hope between them
G2 = 11.0; S1 = G2 + .84; SV = G2 + 1.02; S2 = G2 + 1.52; N2 = S2 + .34; OV2 = N2 + .85; NO2 = OV2 + .62; G3 = NO2 + .85; S3 = G3 + .72; H3 = S3 + .42; N3 = H3 + .09; OV3 = N3 + .95; NO3 = OV3 + .34
def kick(at, pan, k=1.0): add(M, whoosh(.22, 300, 1500), at - .22, .18 * k, pan); add(M, thump(68, .3), at, .80 * k, pan); add(M, fade(bp(nz(.05), 900, 5000)), at, .30 * k, pan); add(M, whoosh(.34, 1500, 500), at + .02, .20 * k)
def chime(at, notes, k=.10):
    for j, f in enumerate(notes): d = t_(.5); add(M, np.sin(6.283 * f * d) * np.exp(-d * 6) + .3 * np.sin(12.566 * f * d) * np.exp(-d * 9), at + .09 * j, k, -.2)
C = crowd(SV - G2 + .5, .5) * np.linspace(.2, 1, int((SV - G2 + .5) * R)) ** 1.6; add(M, fade(C, .05, .1), G2 - .1, .20)
add(M, scrape(.3), G2 + .24, .10, -.4); add(M, swish(.2), G2 + .28, .10, -.3)
for n in range(6): add(M, thump(92, .09), G2 + .05 + n * .10, .10 + .02 * n, .4)
kick(S1, .3); add(M, thump(150, .14), SV, .60, -.1); add(M, fade(bp(nz(.09), 500, 2400)), SV, .35, -.1); add(M, S('gasp'), SV, .20); add(M, S('cheer_crowd')[:int(.42 * R)], SV + .04, .17); add(M, thump(74, .2), SV + .22, .35, -.2)
kick(S2, .2, 1.15); add(M, thump(84), N2, .45, -.6); add(M, swish(.6), N2, .45, -.6); add(M, S('ooh_crowd'), N2 + .05, .30); add(M, S('cheer_crowd'), N2 + .30, .06, .8)
D = crowd(2.4, .15); add(M, fade(D * np.exp(-t_(2.4) * .6), .01, .4), N2, .13)
for n in range(7): add(M, thump(92, .09), N2 + .15 + n * .16, .14 - .012 * n, .5)
chime(OV2 + .10, (587, 740)); add(M, thump(44, .6), NO2, .80); add(M, thump(62, .3), NO2 + .08, .55, -.2); add(M, fade(bp(nz(.12), 400, 2000)), NO2 + .08, .16, -.2)
# ---- goal 3: faster, less hope
add(M, whoosh(.3, 400, 2600), G3 - .22, .20)
C = crowd(S3 - G3 + .3, .4) * np.linspace(.3, 1, int((S3 - G3 + .3) * R)) ** 1.5; add(M, fade(C, .05, .1), G3, .18)
for n in range(5): add(M, thump(90, .09), G3 + .02 + n * .13, .12 + .02 * n)
kick(S3, .1, 1.1); add(M, whoosh(.5, 600, 1800), S3 + .02, .24, .4); add(M, thump(140, .08), H3, .28, .3); add(M, thump(80), N3, .60, .5); add(M, swish(.7), N3, .60, .5); add(M, S('ooh_crowd'), N3 + .05, .32)
D = crowd(2.5, .15); add(M, fade(D * np.exp(-t_(2.5) * .5), .01, .3), N3, .13); add(M, thump(70, .22), H3 + .30, .35, .1); add(M, S('cheer_crowd'), N3 + .3, .05, -.8)
add(M, thump(40, .8), NO3, 1.0); add(M, fade(bp(nz(.10), 500, 3000)), NO3 + .08, .35, .3); add(M, thump(130, .12), NO3 + .49, .22, .5); add(M, fade(bp(nz(.06), 600, 4000)), NO3, .30)
SAY += [('saved', SV + .02, VC), ('kl', N2, VC), ('g', OV2, VN), ('h', NO2 + .02, VN), ('i', G3 + .16, VN), ('kr', N3, VC), ('j', OV3 - .02, VN), ('k', NO3 + .02, VN)]
# ---- goal 4: nobody even gasps as loudly any more
def gust(a, b, k=.18): C = crowd(b - a, .35) * np.linspace(.3, 1, int((b - a) * R)) ** 1.5; add(M, fade(C, .05, .08), a, k)
def netted(T, pan, big=1.0): add(M, thump(80), T, .60 * big, pan); add(M, swish(.7), T, .55 * big, pan); D = crowd(2.0, .15); add(M, fade(D * np.exp(-t_(2.0) * .8), .01, .3), T, .13)
def bell(at, f, k=.1, d=1.2, pan=0): x = t_(d); add(M, sum(a * np.sin(6.283 * f * m * x) * np.exp(-x * q) for m, a, q in ((1, 1, 3.2), (2, .35, 5), (3.01, .12, 8))), at, k, pan)
def steps(a, n, gap, k=.12, pan=0): [add(M, thump(92, .09), a + q * gap, k, pan) for q in range(n)]
Z = AT['s03']; add(M, whoosh(.6, 400, 1900), Z + .02, .22); steps(Z + .1, 6, .19); gust(Z + .3, Z + 1.3); add(M, swish(.2), Z + .55, .12, .4); kick(Z + .98, .4, .7); kick(Z + 1.32, -.2, 1.1); netted(Z + 1.62, -.4); add(M, S('ooh_crowd'), Z + 1.68, .26); add(M, thump(60, .3), Z + 1.95, .3, -.5)
SAY += [('again', Z + .28, VN), ('kr4', Z + 1.62, VC)]
# ---- goal 5: the biggest one; then the stand breaks down
Z = AT['s04']; add(M, whoosh(.3, 500, 2600), Z - .1, .2); steps(Z + .05, 7, .15, .13, .2); gust(Z + .1, Z + 1.2, .22); kick(Z + .62, -.5, .7); add(M, scrape(.4), Z + .6, .10, .5); kick(Z + 1.22, 0, 1.25); netted(Z + 1.62, -.2, 1.2); add(M, thump(40, .9), Z + 1.62, .8); add(M, E('goal_roar')[int(.45 * R):int(2.1 * R)] * np.linspace(1, .1, int(2.1 * R) - int(.45 * R)), Z + 1.64, .13, .7); add(M, S('gasp'), Z + 1.66, .26)
add(M, thump(66, .3), Z + 2.02, .5, -.2); add(M, thump(62, .35), Z + 2.6, .6, -.1); add(M, thump(74, .2), Z + 2.75, .35, .4); steps(Z + 1.95, 6, .17, .16, .1)
SAY += [('three', Z + .36, VN), ('kh', Z + 1.62, VC)]
Z = AT['s05']; x = E('fans_bawling'); add(M, fade(x[:int(2.0 * R)], .01, .12), Z, .17); add(M, S('wail'), Z + .45, .06, .6); add(M, thump(120, .1), Z + .12, .3); add(M, thump(100, .12), Z + 1.02, .4)
SAY += [('five', Z + .04, VN * 1.05), ('eight', Z + 1.16, VN * 1.05)]
# ---- it's over: the noise drops out; the little samba of the opening, slow, in minor, on one string
Z = AT['s06']; add(M, fade(lp(nz(3.1), 420) * .6, .3, .3) / 3, Z, .05); add(M, thump(38, 1.2), Z, .75); add(M, E('crickets_silence')[:int(3.0 * R)], Z + .1, .035, .5)
for a, f in ((.10, 220.0), (.62, 261.6), (1.02, 246.9), (1.55, 174.6), (2.05, 220.0), (2.45, 164.8)): bell(Z + a, f, .15, 1.6, -.2)
x = fade(bp(nz(1.4), 900, 2400) * .5, .1, .1); add(M, x * (.5 + .5 * np.sin(6.283 * 9 * t_(1.4))), Z + .5, .03, .3); add(M, thump(74, .3), Z + 1.9, .45, -.2)
for a in (2.05, 2.42, 2.78): add(M, S('grumble_sad')[:int(.3 * R)], Z + a, .10, -.2)
SAY += [('over', Z + .42, VN), ('brazil', Z + 1.25, VN)]
# ---- half-time: a tiled corridor, tiptoe strings, one toilet
Z = AT['s07']; SL, Q2, FL, OP = .62, 2.40, 5.30, 5.95; hum = np.sin(6.283 * 100 * t_(7.7)) * .4 + .25 * np.sin(6.283 * 200 * t_(7.7)); add(M, fade(hum, .05, .2), Z, .018)
def pizz(at, f, k=.12, pan=-.2): x = t_(.32); add(M, (np.sin(6.283 * f * x) + .6 * np.sin(12.566 * f * x) * np.exp(-x * 14) + .3 * np.sin(18.85 * f * x) * np.exp(-x * 22)) * np.exp(-x * 13), at, k, pan)
for q, f in enumerate((146.8, 0, 174.6, 0, 164.8, 0, 138.6, 0, 146.8, 0, 174.6, 0, 220, 207.7)):
    if f: pizz(Z + 1.05 + q * .27, f)
add(M, norm(bp(nz(.12), 700, 6000) * np.exp(-t_(.12) * 40)), Z + SL, .50); add(M, thump(120, .15), Z + SL, .6)
for q in range(5): add(M, clack()[:int(.12 * R)], Z + 3.35 + q * .36, .045, .1)                                 # the feet behind the door
x = t_(1.3); add(M, fade(bp(nz(1.3), 900, 4200) * (1 + .8 * np.sin(6.283 * 11 * x)) * np.exp(-x * 1.8), .02, .2) / 3, Z + 4.25, .14, .3); add(M, thump(180, .08), Z + 4.27, .22, .2)      # the toilet roll
add(M, fade(E('toilet_flush')[int(.12 * R):int(2.4 * R)], .01, .7), Z + FL - .10, .75)
for q in (0, .28, .5): add(M, thump(150, .1), Z + FL + q, .28, .1)
add(M, norm(bp(nz(.05), 1500, 6000) * np.exp(-t_(.05) * 80)), Z + OP - .28, .40); add(M, creak(.55, 95, 160, 2), Z + OP, .20, -.3); add(M, thump(64, .3), Z + OP + .14, .45, -.5)
for q in range(5): add(M, thump(170, .07), Z + OP + .35 + q * .33, .16, .3)
for a, d, f0, f1 in ((.52, .20, 1175, 1175), (.76, .16, 1319, 1319), (.96, .16, 1480, 1480), (1.16, .22, 1760, 1760), (1.42, .28, 1480, 1319)): add(M, whistle(d, f0, f1), Z + OP + a, .10, .3)     # Schurrle whistles the samba of the opening
SAY += [('half', Z + .02, VN), ('promise', Z + SL + .15, VN), ('legend', Z + Q2, VN), ('toilet', Z + Q2 + 1.26, VN)]
# ---- "So, is it over?" "No."
Z = AT['s08']; add(M, crowd(2.1, .2), Z, .06)
for n in range(12): tt = t_(.05); add(M, np.sin(6.283 * (1400 + 30 * n) * tt) * np.exp(-tt * 90), Z + .05 + n / 13 * 1.2, .06, .1)
add(M, thump(46, .6), Z + 1.18, .8); chime(Z + 1.18, (784, 988, 1175), .12)
for q in range(4): add(M, swish(.12), Z + 1.25 + q * .185, .10, .4)
SAY += [('ask', Z + .01, VN), ('no', Z + 1.17, VN * 1.1)]
# ---- goal 6
Z = AT['s09']; add(M, whoosh(.3, 400, 2600), Z - .12, .2); steps(Z + .02, 5, .15, .14, .2); gust(Z, Z + .98, .2); kick(Z + 1.0, .2, 1.15); add(M, swish(.3), Z + 1.08, .14, -.3); netted(Z + 1.40, -.3); add(M, thump(66, .28), Z + 1.50, .5, -.2); add(M, S('ooh_crowd'), Z + 1.44, .16); add(M, S('laugh_m'), Z + 1.9, .06, .7); add(M, thump(72, .2), Z + 1.78, .35, .4)
SAY += [('s6', Z + 1.38, VC)]; tt = [thump(130, .1), .02]; add(M, tt[0], Z, .3)
# ---- goal 7: slow, almost silent, then the bar rings
Z = AT['s10']; add(M, whoosh(.3, 400, 2600), Z - .12, .18); steps(Z + .02, 3, .17, .13, .2); C = crowd(1.2, .3) * np.linspace(.8, .05, int(1.2 * R)); add(M, C, Z, .12)
for q in range(3): add(M, thump(52, .22), Z + .62 + q * .22, .30 + .08 * q)                                             # a heartbeat under the wind-up
kick(Z + 1.26, .3, 1.1); add(M, whoosh(.62, 1600, 300), Z + 1.30, .22); x = E('crossbar_clang'); x = norm(np.tanh(x[int(.30 * R):] * 2.2)); add(M, x, Z + 1.92, .60); add(M, thump(84, .3), Z + 1.92, .7); x = t_(1.6); add(M, (np.sin(6.283 * 523 * x) + .6 * np.sin(6.283 * 1287 * x) + .4 * np.sin(6.283 * 2210 * x)) * np.exp(-x * 3.2), Z + 1.92, .13)
netted(Z + 2.28, -.1, 1.1); add(M, S('gasp'), Z + 2.30, .18); add(M, thump(60, .35), Z + 2.78 + .25, .55, -.4); x = E('paper_flutter_wind')[int(.68 * R):int(1.7 * R)]; add(M, norm(x), Z + 2.75, .16, .4); add(M, S('cheer_crowd'), Z + 2.5, .05, .8)
SAY += [('ten', Z + .34, VN), ('s7', Z + 1.24, VC), ('seven', Z + 2.24, VC), ('him', Z + 2.80, VN)]
# ---- the ovation: one pair of hands, then all of them
Z = AT['s11']; x = E('ovation_grow'); add(M, fade(x[int(1.0 * R):int(4.3 * R)], .1, .35), Z, .24)
def clap(at, k, pan): add(M, norm(bp(nz(.09), 700, 3800) * np.exp(-t_(.09) * 55)), at, k, pan)
for a, hz, pan, k in ((.35, 2.9, -.5, .17), (.7, 3.1, .6, .10), (1.0, 2.7, -.7, .09), (1.2, 3.0, .7, .08)):
    q = a + .5 / hz
    while q < 3.15: clap(Z + q + .01 * g.standard_normal(), k, pan); q += 1 / hz
for f in (146.8, 220, 277.2, 370): x = t_(3.3); add(M, fade((np.sin(6.283 * f * x) + .4 * np.sin(6.283 * f * 1.004 * x)) * np.sin(np.pi * x / 3.3), .3, .5), Z, .028)
SAY += [('stood', Z + .22, VN * 1.08), ('appl', Z + 1.86, VN * 1.08)]
# ---- Oscar
Z = AT['s12']; add(M, whoosh(.3, 400, 2600), Z - .12, .18); steps(Z + .02, 7, .14, .13, -.2); gust(Z, Z + 1.1, .16); add(M, scrape(.6), Z + .3, .16, .4); kick(Z + 1.12, 0, 1.1); add(M, swish(.25), Z + 1.2, .12, .4); netted(Z + 1.48, .2); add(M, S('cheer_crowd'), Z + 1.55, .16); add(M, E('cough_single')[int(.02 * R):int(.55 * R)], Z + 2.35, .22, .6)
SAY += [('last', Z + .04, VN), ('osc', Z + 1.50, VC * .85), ('one', Z + 2.14, VC * .8)]
# ---- "So... is it over?"
Z = AT['s13']; add(M, crowd(1.4, .15), Z, .05); chime(Z + .10, (523, 659, 784, 1047), .10); add(M, thump(44, .7), Z + 1.35, .7)
for q in range(5): add(M, clack()[:int(.05 * R)], Z + 1.45 + q * .42, .14, .3)                                       # the watch
for a in (1.57, 2.17, 2.73): add(M, thump(58, .3), Z + a, .55)
SAY += [('ask2', Z + .06, VN), ('still', Z + 1.55, VN * 1.05), ('nott', Z + 2.16, VN * 1.05), ('yet', Z + 2.72, VN * 1.1)]
# ---- the whistle, the front page, a breath, Saturday
Z = AT['s14']; x = t_(.86); w = np.sin(6.283 * (2950 * x + 1.2 * np.sin(6.283 * 38 * x))) + .7 * np.sin(6.283 * (3120 * x + 1.2 * np.sin(6.283 * 38 * x))); add(M, fade(norm(w + .25 * bp(nz(.86), 2000, 6000)), .01, .06), Z + .10, .26); add(M, crowd(1.0, .3), Z, .07)
add(M, whoosh(.22, 500, 2600), Z + .95, .30); add(M, norm(bp(nz(.16), 400, 5000) * np.exp(-t_(.16) * 30)), Z + 1.15, .50); add(M, thump(54, .5), Z + 1.15, .95)
s16 = 60 / 104 / 4
for n in range(11):                                                       # the samba comes back, relieved ... and stops on the small print
    a = Z + 1.30 + n * s16; add(M, bp(nz(.05), 5000, 11000) * np.exp(-t_(.05) * 70), a, .05, .4)
    if n % 8 in (0, 3, 6):
        d = t_(.32)
        for f in (146.8, 220, 277.2, 370): add(M, (np.sin(6.283 * f * d) + .5 * np.sin(12.566 * f * d)) * np.exp(-d * 11), a, .05, -.3)
for q, f in enumerate((293.7, 277.2, 261.6)): pizz(Z + 2.80 + q * .14, f, .14)
add(M, norm(bp(nz(.3), 1800, 5200) * (1 + np.sin(t_(.3) * 150))), Z + 3.10, .13, .2)
x = t_(.62); add(M, fade(bp(nz(.62), 500, 2200) * np.sin(np.pi * x / .62) ** .8, .05, .15), Z + 3.95, .035, -.1); add(M, E('crickets_silence')[int(.5 * R):int(1.5 * R)], Z + 3.76, .05, .5)      # he breathes out; crickets
M[int((Z + 4.70) * R):int((Z + 4.715) * R)] = 0; add(M, thump(42, .8), Z + 4.72, 1.0); add(M, whoosh(.18, 600, 3000), Z + 4.56, .15); add(M, S('gasp'), Z + 4.72, .30); add(M, S('wail'), Z + 4.85, .12, -.3)
SAY += [('fin', Z + 1.22, VN), ('sat', Z + 4.74, VN * 1.15)]
# ---- the voices on top; everything else steps back while someone speaks
V = np.zeros_like(M); print()
for n, a, k in sorted(SAY, key=lambda q: q[1]): x = vo(n); print(f'{n:8s}{a:7.2f} -> {a + len(x) / R:6.2f}'); add(V, x, a, k)
duck = 1 - .45 * np.clip(lp(np.abs(V[:, 0]), 7) * 6, 0, 1); M = M * duck[:, None] + V
# loud and quiet: how far each stretch sits below the goals, in dB (the goals themselves stay at 0)
A = AT; LV = [(0, 0), (2.9, 0), (4.2, -3), (6.3, -3), (7.0, -4), (HIT - .05, -5), (HIT, 0), (ASK - .3, 0), (ASK - .2, -5), (NOT - .05, -5), (NOT, -1), (G2 - .1, -3), (S1, 0), (OV2 - .1, 0), (OV2, -4), (NO2, -1), (G3, -3), (S3, 0), (OV3 - .1, 0), (OV3, -3), (NO3, 0),
  (A['s03'], -5), (A['s03'] + 1.2, -4), (A['s03'] + 1.32, 0), (A['s04'], -1), (A['s04'] + .3, -5), (A['s04'] + 1.15, -4), (A['s04'] + 1.22, 1), (A['s05'], 0), (A['s05'] + 1.9, -1), (A['s06'], -6), (A['s07'] - .1, -8), (A['s07'], -4), (A['s07'] + SL - .02, -4), (A['s07'] + SL, -1), (A['s07'] + 1.0, -4), (A['s07'] + Q2, -6), (A['s07'] + FL - .15, -5), (A['s07'] + FL, 0), (A['s07'] + OP, -1), (A['s07'] + 6.6, -5),
  (A['s08'], -5), (A['s08'] + 1.12, -5), (A['s08'] + 1.18, 0), (A['s09'], -4), (A['s09'] + .95, -3), (A['s09'] + 1.0, 0), (A['s10'], -4), (A['s10'] + .55, -8), (A['s10'] + 1.2, -9), (A['s10'] + 1.26, -1), (A['s10'] + 1.88, -4), (A['s10'] + 1.92, 1.5), (A['s10'] + 2.6, 0), (A['s10'] + 3.7, -5), (A['s11'], -7), (A['s11'] + 1.6, -5), (A['s11'] + 3.2, -4), (A['s12'], -5), (A['s12'] + 1.08, -4), (A['s12'] + 1.12, -1), (A['s12'] + 2.0, -5),
  (A['s13'], -7), (A['s13'] + 1.3, -6), (A['s13'] + 1.35, -3), (A['s13'] + 3.4, -1), (A['s14'], 0), (A['s14'] + 1.1, 0), (A['s14'] + 1.15, 1), (A['s14'] + 1.6, -3), (A['s14'] + 2.8, -6), (A['s14'] + 3.7, -9), (A['s14'] + 4.69, -9), (A['s14'] + 4.72, 1.5), (END, 0)]
M = np.tanh(M * 1.2) / np.tanh(1.2); M *= (10 ** (np.interp(np.arange(N) / R, *zip(*LV)) / 20))[:, None]; M *= .89 / np.abs(M).max(); M[-300:] *= np.linspace(1, 0, 300)[:, None]; sf.write(OUT, M, R, subtype='PCM_16')
for a in np.arange(0, END - .5, .6): x = M[int(a * R):int((a + .6) * R)]; print(f'{a:.1f}s {20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9):.1f} dB')
