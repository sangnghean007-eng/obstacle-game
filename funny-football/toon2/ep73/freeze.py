"""Ep73 v10 "THE WORLD STOPS", draft sound of the freeze (film 6 s to the goal), 0 credits. python3 freeze.py <out.wav> [length of the freeze in s, default 8]
The commentator is cut in half by the freeze and finishes his sentence when the world restarts: by then it is an assist. Inside: one boot, one sock, breath, and frozen people humming as we pass them."""
import os, sys, json, subprocess, numpy as np
OUT, L = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 8.; sys.argv = [sys.argv[0], '/tmp/_scene']
from scene_boot import filt, piece, rd, nrm, S, tt, hz
Z = 2.; HIT = Z + L; D = HIT + 4.1; N = int(D * S); T = np.arange(N) / S; R = np.random.default_rng(10); B = {k: np.zeros((2, N)) for k in ('voice', 'fx', 'crowd')}; LEN = {}      # Z: the world stops; draft 0 s = film 6 s
RUN, PLANT = Z + 1.25, HIT - 1.9 * L / 8 - .35; VID, NET = HIT + 1.45, HIT + 2.
def put(b, x, t, g=1., pan=0.):
    i = int(t * S); n = min(len(x), N - i)
    if n > 0:
        for c, s in ((0, -1), (1, 1)): B[b][c, i:i + n] += x[:n] * g * np.cos(np.pi / 4 * (1 - s * pan)) * 1.414
def boom(t0, f, lo, dec, g, b='fx'): t = tt(dec * 6); put(b, np.sin(2 * np.pi * np.cumsum(f * np.exp(-t / .05) + lo) / S) * np.exp(-t / dec), t0, g)
def hiss(t0, d, a, b, g, pan=0.): t = tt(d * 6); put('fx', filt(R.normal(size=len(t)), a, b) * np.exp(-t / d), t0, g, pan)
ss, bs = rd('ep73/sock_step.wav'), rd('ep73/boot_step.wav'); kn = rd('penalty_kick_net.mp3'); kick = kn[:int(.28 * S)]; crowd = rd('ep70/crowd_tense.mp3'); tk = rd('ep73/c_take1.mp3'); tk = tk / np.abs(tk).max()
def stud(t0, g=1.): put('fx', nrm(bs, .2), t0 - .012, g, .2); hiss(t0, .01, 1800, 7000, .5 * g, .2)
def sock(t0, g=1.): put('fx', filt(nrm(ss, .2), 1600), t0 - .012, 1.35 * g, -.2); hiss(t0, .022, 250, 1400, .6 * g, -.2)
def breath(t0, d, g, out): t = tt(d); put('fx', filt(R.normal(size=len(t)), *((350, 1500) if out else (900, 3200))) * np.sin(np.pi * (t / d) ** (.6 if out else 1.4)), t0, g, 0)
# ---- before: everything at once, everybody running, a roar on the way up
bed = np.concatenate([nrm(crowd, .05)] * 4)[:N]; roar = nrm(rd('goal_roar.mp3'), .1); rr = np.concatenate([roar[int(.4 * S):int(2.6 * S)]] * 2); e = np.interp(T, [0, 1., Z, Z + .004, D], [2.4, 3.2, 4.4, 0, 0]); B['crowd'][0] += bed * e; B['crowd'][1] += np.roll(bed, 900) * e
n = int(Z * S); put('crowd', rr[:n] * np.linspace(.35, 1.5, n), 0)
for i in range(6): put('fx', nrm(bs, .2), .08 + i * .17, .55, (-.35, .35)[i % 2])
for i in range(12): t = tt(.12); put('fx', filt(2 * (hz((38, 50, 45, 50)[i % 4]) * t % 1) - 1, 900 + 90 * i) * np.exp(-t / .05), .08 + i * .085, .16)
boom(1.02, 130, 50, .1, .9); hiss(1.02, .03, 200, 3000, .8); put('fx', nrm(rd('ep73/boot_pop.wav')[int(.1 * S):int(.6 * S)], .16), 1.1)                               # stamp, pop
a = nrm(tk[int(.0 * S):int(1.62 * S)], .24); q = int(.86 * S); say1, say2 = a[:q].copy(), a[q:].copy(); say1[-96:] *= np.linspace(1, 0, 96); put('voice', say1, Z - q / S); LEN['c_first'] = {'t': Z - q / S, 'len': q / S}
for k in B: B[k][:, int(Z * S):] = 0        # not a fade: a cut
# ---- the freeze. First nothing (.45 s), then a ring in the ears, then only him
t = tt(L - 1.); p = 2 * np.pi * np.cumsum(2900 * 2 ** (-t * .05)) / S; put('fx', np.sin(p) * np.interp(t, [0, .3, 1.6, t[-1]], [0, 1, .25, .12]), Z + .45, .016)
leo = nrm(piece('leo'), .1); put('voice', filt(leo, 2600), Z + .62, 1., .45); LEN['leo'] = {'t': Z + .62, 'len': round(len(leo) / S, 3)}            # a boot hanging in the air, only its eyes can move
t0, k = RUN, 0
while t0 < PLANT - .12: (stud if k % 2 == 0 else sock)(t0, .5 + .025 * k); boom(t0, 80, 44, .05, .14); t0 += (.27 if k % 2 == 0 else .36) * (1 - .012 * k); k += 1               # it limps: the sock side is always late
i, b0 = 0, RUN - .5
while b0 < PLANT + .5: breath(b0, .3, .13, i % 2); b0 += .46; i += 1
sl = filt(nrm(crowd[int(2 * S):int(2.6 * S)], .1), 200, 2500); st = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-', '-af', 'rubberband=tempo=.3:pitch=.62,highpass=f=120', '-f', 'f32le', '-'], input=np.concatenate([sl, nrm(tk[int(4.85 * S):int(5.4 * S)], .16)]).astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)
def statue(tc, src, g):                      # a shout stuck in someone's throat; it swells and swings past as the camera goes by, and drops in pitch
    d = 1.1; t = tt(d); u = t / d; pos = np.cumsum(1.06 - .14 / (1 + np.exp(-(u - .5) * 14))); x = np.interp(int(src * S) + pos, np.arange(len(st)), st) * np.exp(-((u - .5) / .17) ** 2) * g; pn = np.clip((u - .5) * 3, -1, 1); i = int((tc - d / 2) * S)
    for c, s in ((0, -1), (1, 1)): B['fx'][c, i:i + len(x)] += x * np.cos(np.pi / 4 * (1 - s * pn)) * 1.414
span = PLANT - RUN
for f, s0, g in ((.24, .1, 2.2), (.52, 2.05, 1.3), (.8, .6, 2.4)): statue(RUN + span * f, s0, g)
t = tt(HIT - .4 - RUN); u = t / t[-1]; put('fx', sum(np.sin(2 * np.pi * np.cumsum(55 * 2 ** (n + u * .5)) / S) * a for n, a in ((0, 1), (1, .5), (2, .25))) * np.interp(u, [0, .5, .97, 1], [0, .4, 1, 0]), RUN, .05)     # the floor rising
# ---- the plant: sock in the grass, breath held, the heart gets slower instead of faster
sock(PLANT, .8); t = tt(.3); put('fx', filt(R.normal(size=len(t)), 250, 1100) * (R.random(len(t)) > .98) * np.exp(-t / .12), PLANT + .02, 2., -.1); breath(PLANT + .3, .35, .12, 0)
w = HIT - .42 - (PLANT + .55)
for f, g in ((0, .5), (.38, .55), (.9, .6)):
    for d, h in ((0, 1), (.17, .65)):
        if PLANT + .55 + w * f + d < HIT - .3: boom(PLANT + .55 + w * f + d, 75, 50, .055, g * h); boom(PLANT + .55 + w * f + d, 150, 105, .045, .2 * g * h); hiss(PLANT + .55 + w * f + d, .016, 330, 900, .55 * g * h)      # the knock is what a phone speaker can play
for k in B: i, j = int((HIT - .2) * S), int(HIT * S); B[k][:, i:j] *= np.linspace(1, 0, j - i) ** 3
# ---- left foot: the world comes back all at once, and the commentator finishes his sentence
t = tt(.17); boom(HIT, 150, 34, .4, 1.6); hiss(HIT, .03, 300, 6000, 1.2); put('fx', nrm(kick, .34), HIT); tb = rd('ep70/trailer_boom.mp3'); n = int(1.1 * S); put('fx', nrm(tb, .2)[:n] * np.linspace(1, 0, n), HIT)
e = np.interp(T, [HIT, HIT + .01, HIT + .5, NET, NET + .02, D], [0, 4., 3., 4.2, .5, .3]); B['crowd'][0] += bed * e; B['crowd'][1] += np.roll(bed, 900) * e
n = int((NET - HIT) * S); put('crowd', rr[:n] * np.interp(np.arange(n) / n, [0, .02, .3, 1], [0, 1.3, .8, 1.5]), HIT)
put('voice', say2, HIT + .42); LEN['c_rest'] = {'t': HIT + .42, 'len': round(len(say2) / S, 3)}
t = tt(VID - HIT - .5); u = t / t[-1]; put('fx', filt(R.normal(size=len(t)), 700, 5000) * u ** 2, HIT + .5, .3, -.3); put('fx', nrm(kick, .26), VID, 1., .3); hiss(VID, .02, 600, 5000, .5, .3)
v = piece('c_vidal'); g = piece('c_goal'); put('voice', v, VID - .03); put('voice', g, NET + .04); LEN['c_vidal'] = {'t': VID - .03, 'len': round(len(v) / S, 3)}; LEN['c_goal'] = {'t': NET + .04, 'len': round(len(g) / S, 3)}
net = kn[int(.3 * S):int(1.1 * S)]; put('fx', nrm(net, .16) * np.linspace(1, 0, len(net)), NET); boom(NET, 110, 45, .12, .8); oo = nrm(rd('../ooh_crowd.wav'), .08); put('crowd', oo[:int(1.2 * S)] * np.linspace(1, 0, min(len(oo), int(1.2 * S))), NET + .1)        # it is an away goal: the home crowd groans
vv = np.zeros(N)
for l in LEN.values(): vv = np.maximum(vv, np.interp(T, [l['t'] - .1, l['t'], l['t'] + l['len'], l['t'] + l['len'] + .15], [0, 1, 1, 0], left=0, right=0))
y = B['voice'] + B['fx'] * (1 - .35 * vv) + B['crowd'] * (1 - .6 * vv); n = int(.3 * S); y[:, -n:] *= np.linspace(1, 0, n)
json.dump({'film_offset': 6, 'freeze': Z, 'run': RUN, 'plant': round(PLANT, 3), 'touch': HIT, 'vidal': VID, 'net': NET, 'lines': LEN}, open(OUT.rsplit('.', 1)[0] + '.json', 'w'), indent=1)
raw = y.T.astype(np.float32).tobytes(); I = ['-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-']
o = subprocess.run(['ffmpeg', '-hide_banner', *I, '-af', 'highpass=f=38,ebur128', '-f', 'null', '-'], input=raw, capture_output=True).stderr.decode(errors='ignore'); lu = float(o.rsplit('I:', 1)[1].split()[0])
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-af', f'highpass=f=38,volume={-13.5 - lu:.2f}dB,alimiter=limit=.84:level=0:release=60', '-ar', str(S), '-c:a', 'pcm_s16le', OUT], input=raw, check=True); print('LUFS before gain', lu, RUN, PLANT, HIT)
