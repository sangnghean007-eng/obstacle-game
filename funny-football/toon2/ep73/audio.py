"""Ep73 HOW TO STOP MESSI (3 PLANS): the whole mix from script.json times, 0 credits beyond the one recorded take. python3 audio.py [out_dir]
Writes each line, lens.json (real lengths), stems and mix.wav (48 kHz) into the shared audio folder."""
import os, sys, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); EL = os.path.join(H, '..', 'sfx', 'el'); P = '/mnt/project-files/messi-mot-giay'; OUT = sys.argv[1] if len(sys.argv) > 1 else P + '/audio/v5'
_a = sys.argv; sys.argv = [_a[0], '/tmp/_waltz']; from waltz import filt, strs, pizz, hz, stop; sys.argv = _a      # instruments
S = 48000; SC = json.load(open(P + '/script.json')); D = float(SC['dur']); N = int(D * S); T = np.arange(N) / S
TL = {l['id']: l['t'] for l in SC['lines']}; Q = {c['id']: c['t'] for c in SC['cues']}; R = np.random.default_rng(73)
TL['b3'] = 7.0; Q['red_card'] = 9.2   # the line needs 1.9 s, so the hush before the card is 8.95-9.2 (told the picture side)
PC = dict(map(tuple, next(l for l in SC['lines'] if l['id'] == 'c1')['pieces']))
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, f), '-ac', '1', '-ar', str(S), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def cut(x, a, b, fi=.008, fo=.05): y = x[int(a * S):int(b * S)].copy(); i, o = int(fi * S), int(fo * S); y[:i] *= np.linspace(0, 1, i); y[-o:] *= np.linspace(1, 0, o); return y
def nrm(x, r): e = x[np.abs(x) > .02 * np.abs(x).max()]; return x / np.sqrt((e ** 2).mean()) * r
def loop(x, d, xf=.8):
    n, k = int(d * S), int(xf * S); r = np.sin(np.linspace(0, np.pi / 2, k)); o = x.copy()
    while len(o) < n: o = np.concatenate([o[:-k], o[-k:] * r[::-1] + x[:k] * r, x[k:]])
    return o[:n]
B = {k: np.zeros(N) for k in ('boot', 'com', 'fx', 'crowd', 'music')}
def put(b, x, t, g=1.): i = int(t * S); j = max(0, -i); i = max(0, i); n = min(len(x) - j, N - i); B[b][i:i + n] += x[j:j + n] * g if n > 0 else 0
# ---- voices: (bus, start, sound). The commentator's phrases are cut from his single take at the breaths
def boot(k, r=.15): x = rd(f'ep73/boot/{k}.wav'); i = np.where(np.abs(x) > .02)[0]; return nrm(cut(x, max(0, i[0] / S - .01), min(len(x) / S, i[-1] / S + .06)), r)
tk = rd('ep73/c_take1.mp3'); tk = tk / np.abs(tk).max() * .85; c = Q['boot_off']; V = []
V += [('b1', 'boot', TL['b1'], boot('b1')), ('b2', 'boot', TL['b2'], boot('b2')), ('b3', 'boot', TL['b3'], boot('b3')), ('b4', 'boot', TL['b4'], boot('b4')), ('b4x', 'boot', TL['b4'] + 1.08, boot('b4x', .19)),
      ('c_boot', 'com', PC["His boot's come off!"], cut(tk, .46, 1.62)), ('c_going', 'com', PC["He's still going!"], cut(tk, 1.76, 2.76)), ('c_vidal', 'com', PC['Vidal!'], cut(tk, 3.98, 4.75, .02)), ('c_goal', 'com', PC['GOAL!'], cut(tk, 4.75, 5.71, .01, .04)),
      ('b5', 'boot', TL['b5'], boot('b5', .16)), ('b6', 'boot', TL['b6'], boot('b6', .13))]
os.makedirs(OUT, exist_ok=True); LEN = {}; vv = np.zeros(N)
for k, b, t0, x in V:
    put(b, x, t0); LEN[k] = {'t': round(t0, 3), 'len': round(len(x) / S, 3)}; e = t0 + len(x) / S; vv = np.maximum(vv, np.interp(T, [t0 - .12, t0, e, e + .4], [0, 1, 1, 0], left=0, right=0))
json.dump(LEN, open(OUT + '/lens.json', 'w'), indent=1); o = sorted(V, key=lambda v: v[2])
for p, q in zip(o, o[1:]): assert p[2] + len(p[3]) / S <= q[2] + .02, ('lines overlap', p[0], q[0], round(p[2] + len(p[3]) / S, 2), q[2])
# ---- heist band: walking bass, finger snaps, brushes, muted vibes. D minor, 128 bpm. Each goal breaks it; it creeps back a semitone higher, a little less sure
bt = 60 / 128; walk = [38, 41, 45, 44, 43, 41, 40, 37]; vib = [None, 69, None, 68, None, 65, 62, None]
def snap(): t = np.arange(int(.09 * S)) / S; return filt(R.normal(size=len(t)), 1500, 4200) * np.exp(-t / .012) * 3
def brush(): t = np.arange(int(.14 * S)) / S; return filt(R.normal(size=len(t)), 4500, 11000) * np.sin(np.pi * t / .14) * .5
def vb(m): t = np.arange(int(.5 * S)) / S; f = hz(m); return (np.sin(2 * np.pi * f * t) + .25 * np.sin(8 * np.pi * f * t) * np.exp(-14 * t)) * np.exp(-5 * t) * (1 + .3 * np.sin(2 * np.pi * 5.5 * t))
def band(a, b, up=0, g=1., slop=0.):
    i = 0
    while a + i * bt < b - .06:
        q = a + i * bt; j = lambda: R.normal() * slop
        put('music', pizz(walk[i % 8] + up, .42), q + j(), .17 * g); put('music', pizz(walk[i % 8] + up + 12, .3), q + j(), .05 * g)
        if i % 2: put('music', snap(), q + j(), .22 * g)
        put('music', brush(), q, .05 * g); put('music', brush(), q + bt * .66, .035 * g)
        if vib[i % 8]: put('music', vb(vib[i % 8] + up), q + bt * .5 + j(), .055 * g)
        i += 1
def brass(ns, d, f1=0):           # two wah-muted trombones, for the sad stab and the fake fanfare
    t = np.arange(int(d * S)) / S; y = 0
    for n in ns: p = np.cumsum(hz(n) * 2 ** (f1 * (t / d) ** 2 / 12) * (1 + .006 * np.sin(2 * np.pi * 5.5 * t))) / S; y = y + 2 * (p % 1) - 1
    return filt(y, 1500) * np.minimum(1, t / .025) * np.minimum(1, (d - t) / .08) * .06
def tick(n, t0):                  # the counting sign: n stamps on the file, always the same sound, so 1, 2, 3 can be heard
    t = np.arange(int(.16 * S)) / S; k = np.sin(2 * np.pi * 120 * t) * np.exp(-t / .03) + filt(R.normal(size=len(t)), 900, 5000) * np.exp(-t / .008) * 1.3
    for i in range(n): put('fx', k, t0 + i * .13, .3)
G = [Q['goal1'], Q['goal2'], Q['goal3']]; pl = [Q['plan1'], Q['plan2'], Q['plan3']]; sil = Q['silence']
band(.1, G[0]); band(pl[1], Q['red_card'] - .27, 1, 1, .008); band(pl[2], Q['boot_off'], 2, 1, .016)
for i in range(3): tick(i + 1, pl[i] - .13 * i - .06)
for i, g in enumerate(G):              # the band trips: one sad stab, then two lower and longer, then the whole floor gives way
    for j in range(min(i + 1, 2)): put('music', brass((49 + i - 2 * j, 52 + i - 2 * j), .42 + .1 * i, -2 - i), g + .14 + j * .34, .95 + .15 * i)
    put('music', pizz(26, 1.1), g, .12 + .1 * i)
f0 = Q['trophy']; F = ((0, (62, 66, 69), .16), (.18, (62, 66, 69), .16), (.36, (62, 66, 69), .16), (.54, (66, 69, 74), .5), (1.1, (64, 67, 71), .24), (1.36, (66, 69, 74), .9))
for a, n, d in F + tuple((a + 2.4, n, d) for a, n, d in F[:4]): put('music', brass(n, d), f0 + a, .55)                                                                     # Marcelo's fanfare plays on while the goal happens behind him
# ---- football
kick = cut(rd('penalty_kick_net.mp3'), 0, .3, .004, .12); net = cut(rd('penalty_kick_net.mp3'), .3, 1.5, .02, .5); sfx = lambda n: rd(f'ep73/{n}.wav'); bs, ss = sfx('boot_step'), sfx('sock_step')
for i in range(5): put('fx', bs, .15 + i * .62, .16)                                                                                                                     # strolling
for i in range(8): put('fx', bs, pl[0] + .5 + i * .3, .14); put('fx', bs, pl[0] + .55 + i * .3, .10)                                                                         # two men, one walk
for g in G: put('fx', nrm(kick, .15), g - .32); put('fx', nrm(net, .12), g)
put('fx', nrm(rd('ref_whistle_long.mp3'), .07), Q['red_card'] - .05, .9)
put('fx', cut(sfx('boot_pop'), .1, .9, .004), Q['boot_off'] - .2, .55); put('fx', sfx('boot_spin'), Q['boot_off'] + .3, .35)
x, k = Q['trophy'] - .5, 0
while x < Q['pass'] - .2: put('fx', bs if k % 2 == 0 else ss, x, .24 if k % 2 == 0 else .4); x += .265; k += 1
put('fx', sfx('ball_touch'), Q['pass'], .55)
t = np.arange(int(.3 * S)) / S; th = np.sin(2 * np.pi * np.cumsum(130 * np.exp(-t / .05) + 55) / S) * np.exp(-t / .06); put('fx', th, Q['bump'], .5); put('fx', sfx('boot_land'), Q['bump'] + .02, .16)     # Kovacic walks into Messi
put('fx', th, Q['red_card'], .55); from waltz import creak
put('fx', nrm(creak(.75, 300, 560, 34), .05), Q['turn'] + .08)                                                                                                             # Marcelo's neck turns
t = np.arange(int(1.1 * S)) / S; put('fx', sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * a for f, d, a in ((2637, 5, 1), (5274, 9, .4), (7120, 14, .25))) * np.minimum(1, t / .002), Q['left_boot_wink'], .09)   # ting
for i in range(3): put('fx', ss, sil + .12 + i * .33, .42 * .85 ** i)
def pop(): t = np.arange(int(.12 * S)) / S; return filt(R.normal(size=len(t)), 700, 6000) * np.exp(-t / .012) * 1.5
for a in (0, .22, .5, 1.5): put('fx', pop(), Q['trophy'] + a, .3)                                                                                                                # confetti cannons
# ---- crowd: a home crowd that groans at each goal, whistles at the card, and is simply gone in the silence
bed = nrm(loop(rd('ep70/crowd_tense.mp3'), D), .04); lv = [(0, .7), (G[0] - .5, 1), (G[0] + .3, .5), (pl[1], .8), (Q['red_card'] - .32, .9), (Q['red_card'] - .24, .03), (Q['red_card'], .03), (Q['red_card'] + .05, 1), (G[1] - .3, 1.1), (G[1] + .3, .45), (pl[2], .8), (Q['boot_off'], 1.1), (G[2] - .3, 1.5), (G[2] + .4, .6), (sil - .1, .1), (sil, 0), (D, 0)]
B['crowd'] += bed * np.interp(T, *zip(*lv)); oo = nrm(rd('../ooh_crowd.wav'), .085)
for g in G: put('crowd', cut(oo, 0, min(1.2, len(oo) / S), .01, .5), g + .05)
put('crowd', nrm(cut(rd('boo_stadium_8s.mp3'), 1, 2.6, .15, .7), .05), Q['red_card'] + .1); put('crowd', nrm(rd('cough_single.mp3'), .03), sil + 1.1)
put('crowd', nrm(cut(rd('crickets_silence.mp3'), 0, 4.6, .3, 1.), .011), sil + .3)
e6 = TL['b6'] + LEN['b6']['len']; put('music', brass((45,), .3, -5), e6 + .06, 1.1); put('music', snap(), D - .12, .3)      # a flat raspberry of a horn, one snap: end, and into the loop
# ---- mix
r3 = np.random.default_rng(3); L = int(.5 * S); ir = r3.normal(size=L) * np.exp(-np.arange(L) / S / .12); ir[:900] = 0; ir = filt(ir, 3500); ir /= np.sqrt((ir ** 2).sum()); m = 2 ** int(np.ceil(np.log2(N + L)))
B['com'] += .14 * np.fft.irfft(np.fft.rfft(B['com'], m) * np.fft.rfft(ir, m), m)[:N]
y = B['boot'] + B['com'] + B['fx'] * (1 - .2 * vv) + B['crowd'] * (1 - .3 * vv) + B['music'] * (1 - .4 * vv); f = int(.06 * S); y[-f:] *= np.linspace(1, 0, f)
raw = y.astype(np.float32).tobytes(); I = ['-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-']; CH = 'highpass=f=45,acompressor=threshold=-16dB:ratio=2:attack=12:release=220'
o = subprocess.run(['ffmpeg', '-hide_banner', *I, '-af', CH + ',ebur128', '-f', 'null', '-'], input=raw, capture_output=True).stderr.decode(errors='ignore'); lu = float(o.rsplit('I:', 1)[1].split()[0])
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-af', f'{CH},volume={-14 - lu:.2f}dB,alimiter=limit=.79:level=0:release=80', '-ac', '2', '-ar', str(S), '-c:a', 'pcm_s16le', OUT + '/mix.wav'], input=raw, check=True)
for k, v in B.items(): e = v[np.abs(v) > .003]; print(k, 'level', round(20 * np.log10(np.sqrt((e ** 2).mean())), 1), end='  ')
print('\nLUFS before gain', lu)
