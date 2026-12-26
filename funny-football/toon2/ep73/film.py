"""Ep73 v10 "THE WORLD STOPS", the whole film, 25 s, stereo. python3 film.py [out_dir] -> mix.wav + lens.json
A question; a real move at full speed; the commentator is cut in half when the boot comes off; 6.5 s of one boot, one sock and breath among frozen people; the left foot restarts the world and he finishes his sentence, too late."""
import os, sys, json, subprocess, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/messi-mot-giay/audio/v10'; sys.argv = [sys.argv[0], '/tmp/_waltz']
from waltz import filt, hz; from pieces import piece, rd, nrm, S
tt = lambda d: np.arange(int(d * S)) / S; D, L, Z = 25., 6.5, 8.; HIT = Z + L; N = int(D * S); T = np.arange(N) / S; R = np.random.default_rng(10); B = {k: np.zeros((2, N)) for k in ('voice', 'fx', 'crowd')}; LEN = {}
CUT, FLY, RACE, STAMP, POP = 3., 3.12, 5., 7.02, 7.12; RUN, PLANT = Z + 1.25, HIT - 1.9 * L / 8 - .35; VID, NET, STILL = HIT + 1.45, HIT + 2., 19.; STATUES = [round(RUN + (PLANT - RUN) * f, 2) for f in (.24, .52, .8)]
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
def whoosh(t0, d, a, b, g, p0, p1): t = tt(d); u = t / d; x = filt(R.normal(size=len(t)), a, b) * np.sin(np.pi * u ** 1.6) * g; i = int(t0 * S); pn = p0 + (p1 - p0) * u; [B['fx'][c].__setitem__(slice(i, i + len(x)), B['fx'][c][i:i + len(x)] + x * np.cos(np.pi / 4 * (1 - s * pn)) * 1.414) for c, s in ((0, -1), (1, 1))]
def say(k, x, t0, pan=0.): put('voice', x, t0, 1., pan); LEN[k] = {'t': round(t0, 3), 'len': round(len(x) / S, 3)}
# ---- 0-3 the question: one low hit, a held note, a far-off stadium. The voice is everything
roar = nrm(rd('goal_roar.mp3'), .1); rr = np.concatenate([roar[int(.4 * S):int(2.6 * S)]] * 3); bed = np.concatenate([nrm(crowd, .05)] * 12)[:N]
boom(.0, 120, 42, .3, .9); t = tt(CUT); put('fx', sum(np.sin(2 * np.pi * f * t) * a for f, a in ((hz(38), 1), (hz(45), .5), (hz(50) * 1.003, .4))) * np.interp(t, [0, .1, 2.2, CUT], [0, .5, 1, 1.6]), 0, .035)
say('q1', piece('q1'), .04); whoosh(2.45, .55, 500, 5000, .16, .6, -.6)
# ---- 3-8 real time: the long ball, the race, the stamp. Louder every second
put('fx', nrm(kick, .3), FLY - .02); boom(CUT, 130, 45, .12, .8); whoosh(FLY + .08, 1.45, 500, 3500, .16, .7, -.5); put('fx', nrm(rd('ep73/ball_touch.wav'), .22), 4.7)
e = np.interp(T, [0, CUT - .02, CUT, RACE, 7., Z, Z + .004, D], [.35, .5, 3.6, 3.8, 4.6, 5.4, 0, 0]); B['crowd'][0] += bed * e; B['crowd'][1] += np.roll(bed, 900) * e; n = int((Z - CUT) * S); x = np.concatenate([rr] * 2)[:n]; put('crowd', x * np.linspace(.75, 1.7, n), CUT)
MESSI = [round(5.02 + .22 * i, 3) for i in range(7)]; MARC = [round(5.14 + .22 * i, 3) for i in range(7)]                       # two men, flat out; Marcelo's feet fall .1 s ahead of the next of Messi's
for i, (h, m) in enumerate(zip(MESSI, MARC)): stud(h, .42 + .03 * i); put('fx', filt(nrm(bs, .2), 1500), m - .012, .5 + .03 * i, .55); boom(m, 95, 55, .04, .12)
stud(6.63, .7); boom(6.63, 100, 50, .06, .35)      # the boot is set down, just before the stamp
i = 0
while CUT + .1 + i * .165 < Z - .03: t = tt(.13); put('fx', filt(2 * (hz((38, 50, 45, 50, 41, 53, 48, 53)[i % 8]) * t % 1) - 1, 700 + 45 * i) * np.exp(-t / .055), CUT + .1 + i * .165, .10 + .004 * i, (-.3, .3)[i % 2]); i += 1
boom(STAMP, 130, 50, .1, .9); hiss(STAMP, .03, 200, 3000, .8); put('fx', nrm(rd('ep73/boot_pop.wav')[int(.1 * S):int(.6 * S)], .16), POP)
a = nrm(tk[int(.0 * S):int(1.62 * S)], .24); q = int(.86 * S); say1, say2 = a[:q].copy(), a[q:].copy(); say1[-96:] *= np.linspace(1, 0, 96); say('c_first', say1, Z - q / S)
for k in B: B[k][:, int(Z * S):] = 0        # not a fade: a cut
# ---- the freeze. First nothing (.45 s), then a ring in the ears, then only him
t = tt(L - 1.); p = 2 * np.pi * np.cumsum(2900 * 2 ** (-t * .05)) / S; put('fx', np.sin(p) * np.interp(t, [0, .3, 1.6, t[-1]], [0, 1, .25, .12]), Z + .45, .016)
say('leo', filt(nrm(piece('leo'), .13), 3200), Z + .6, .4)            # a boot hanging in the air, only its eyes can move
g_ = np.cumsum([0] + [(.36 if k % 2 else .27) * (1 - .012 * k) for k in range(11)]); STEPS = [[round(float(RUN + (PLANT - RUN) * x / g_[-1]), 3), 'sock' if k % 2 else 'boot'] for k, x in enumerate(g_)]      # it limps, quickens, and its 12th step is the sock that plants
for k, (t0, f) in enumerate(STEPS[:-1]): (sock if f == 'sock' else stud)(t0, .5 + .025 * k); boom(t0, 80, 44, .05, .14)
i, b0 = 0, RUN - .5
while b0 < PLANT + .5: breath(b0, .3, .13, i % 2); b0 += .46; i += 1
sl = filt(nrm(crowd[int(2 * S):int(2.6 * S)], .1), 200, 2500); st = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-', '-af', 'rubberband=tempo=.3:pitch=.62,highpass=f=120', '-f', 'f32le', '-'], input=np.concatenate([sl, nrm(tk[int(4.85 * S):int(5.4 * S)], .16)]).astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)
def statue(tc, src, g):                      # a shout stuck in someone's throat; it swells and swings past as the camera goes by, and drops in pitch
    d = 1.1; t = tt(d); u = t / d; pos = np.cumsum(1.06 - .14 / (1 + np.exp(-(u - .5) * 14))); x = np.interp(int(src * S) + pos, np.arange(len(st)), st) * np.exp(-((u - .5) / .17) ** 2) * g; pn = np.clip((u - .5) * 3, -1, 1); i = int((tc - d / 2) * S)
    for c, s in ((0, -1), (1, 1)): B['fx'][c, i:i + len(x)] += x * np.cos(np.pi / 4 * (1 - s * pn)) * 1.414
for f, s0, g in zip(STATUES, (.1, 2.05, .6), (2.2, 1.3, 2.4)): statue(f, s0, g)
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
e = np.interp(T, [HIT, HIT + .01, HIT + .5, NET, NET + .02, 18., STILL, STILL + .1, 22.4, D], [0, 4., 3., 4.2, 1.2, .8, .25, .0, .0, .35]); B['crowd'][0] += bed * e; B['crowd'][1] += np.roll(bed, 900) * e
n = int((NET - HIT) * S); put('crowd', rr[:n] * np.interp(np.arange(n) / n, [0, .02, .3, 1], [0, 1.3, .8, 1.5]), HIT)
say('c_rest', say2, HIT + .4)
t = tt(VID - HIT - .5); u = t / t[-1]; put('fx', filt(R.normal(size=len(t)), 700, 5000) * u ** 2, HIT + .5, .3, -.3); put('fx', nrm(kick, .26), VID, 1., .3); hiss(VID, .02, 600, 5000, .5, .3)
v = piece('c_vidal'); g = piece('c_goal'); say('c_vidal', v, VID - .02); say('c_goal', g, NET + .04)
net = kn[int(.3 * S):int(1.1 * S)]; put('fx', nrm(net, .16) * np.linspace(1, 0, len(net)), NET); boom(NET, 110, 45, .12, .8); oo = nrm(rd('../ooh_crowd.wav'), .08); put('crowd', oo[:int(1.2 * S)] * np.linspace(1, 0, min(len(oo), int(1.2 * S))), NET + .1)        # it is an away goal: the home crowd groans
for k, p in ((1, -.7), (2, .7), (3, -.4)): put('voice', filt(g, 2400 - 500 * k), NET + .04 + .23 * k, .22 / k, p)
n = int(2.1 * S); x = rr[:n] * np.interp(np.arange(n) / n, [0, .15, .4, 1], [0, .9, .6, 0]); put('crowd', filt(x, 300, 2600), NET + .3, 1., -.8); put('crowd', nrm(oo, .1)[:int(1.2 * S)], NET + .55, 1., .5)      # one corner of the ground is going mad, the rest groans
G = dict(ball_grass=17.2, vidal_run=[16.95, 17.1, 17.25, 17.4], skid=17.5, turn=17.7, slap_left=17.86, jump=17.92, land=18.36, slap_right=18.7)
for i, h in enumerate(G['vidal_run']): put('fx', nrm(bs, .2), h - .012, .75, -.5 + .15 * i); hiss(h, .02, 400, 3500, .5, -.5 + .15 * i)
boom(17.2, 110, 60, .05, .35); t = tt(.5); put('fx', filt(R.normal(size=len(t)), 200, 900) * (1 + .6 * np.sin(2 * np.pi * 9 * t)) * np.exp(-t / .2), 17.24, .05, .1)      # the ball drops and rolls off
t = tt(.2); put('fx', filt(R.normal(size=len(t)), 500, 4500) * np.interp(t, [0, .015, .1, .2], [0, 1, .6, 0]) * (.7 + .3 * np.sign(np.sin(2 * np.pi * 47 * t))), 17.5, .42, .05)      # studs tearing grass
whoosh(17.7, .15, 700, 5000, .2, -.3, .5); whoosh(17.92, .3, 300, 2200, .1, .1, .2)
boom(18.36, 120, 46, .1, .5); hiss(18.36, .035, 300, 2600, .75, .15); put('fx', nrm(bs, .2), 18.348, .8, .15)
for h, g, pn in ((17.86, 1.05, -.45), (18.7, .85, .1)): hiss(h, .012, 700, 5200, .9 * g, pn); hiss(h, .04, 200, 900, .8 * g, pn); boom(h, 150, 85, .045, .45 * g)      # a glove slapped on the turf
for h, f in ((17.65, 60), (17.92, 67)): t = tt(.35); put('fx', sum(np.sin(2 * np.pi * hz(f + o) * t) * a for o, a in ((0, 1), (12, .4), (19, .2))) * np.exp(-t / .07), h, .09)      # two captions, two notes: one boot, one assist
# ---- 19-25 a hush: the man on the grass, the sad boot, then the question on its own. The held note comes back and runs into second 0
from waltz import creak
put('fx', nrm(creak(.35, 300, 520, 34), .03), STILL + .15); put('crowd', nrm(rd('cough_single.mp3'), .022), STILL + .02, 1., .6); stud(19.47, .45); say('b5', piece('b5'), 19.55)
boom(20.8, 70, 48, .07, .25)      # WRONG BOOT! lands under the word "left": only below the voice
t = tt(.3); put('fx', sum(np.sin(2 * np.pi * np.cumsum(hz(57 + o) * 2 ** (-t * 1.6)) / S) * a for o, a in ((0, 1), (12, .5), (19, .25))) * np.exp(-t / .09), 21.6, .12); boom(21.6, 95, 50, .05, .35)      # the penny drops, once he has finished
t = tt(.5); put('fx', filt(R.normal(size=len(t)), 300, 1300) * np.interp(t, [0, .12, .4, .5], [0, 1, .7, 0]), 21.5, .035)      # a breath of wind, so the pause is a pause and not a fault
for h, f in ((21.74, 300), (21.81, 420)): t = tt(.06); put('fx', np.sin(2 * np.pi * np.cumsum(f * (1 + 6 * t)) / S) * np.sin(np.pi * t / .06) ** 2, h, .11, .3)      # Marcelo gulps
q2 = piece('q2'); say('q2', q2, D - .05 - len(q2) / S); t = tt(D - 21.9); put('fx', sum(np.sin(2 * np.pi * f * t) * a for f, a in ((hz(38), 1), (hz(45), .5), (hz(50) * 1.003, .4))) * np.interp(t, [0, 1.5, t[-1]], [0, .6, 1.3]), 21.9, .03)
# the feet in the picture, under both questions: four hops on the sock; then he jogs off, sock and boot in turn, with the empty boot hopping after him
HOPS = [.64, 1.38, 2.12, 2.86]; JOG = [[round(22.17 + .31 * i, 3), 'boot' if i % 2 else 'sock'] for i in range(9)]; BOOT_HOPS = [round(22.29 + .62 * i, 3) for i in range(5)]
for h in HOPS: sock(h, .6); boom(h, 85, 45, .05, .2)
for h, f in JOG: (sock if f == 'sock' else stud)(h, .32)
t = tt(.09)
for i, h in enumerate(BOOT_HOPS): put('fx', np.sin(2 * np.pi * np.cumsum(520 + 380 * t / .09) / S) * np.exp(-t / .03), h, .07, .5); hiss(h, .008, 900, 4000, .16, .5)      # small, light, hollow
# the small movements of the picture: a grab at the air, a shoulder, a leg winding up, a run-up, a head that sinks
M = dict(marcelo_reach=[.62], stumble=1.38, lunge=1.4, grab_miss=1.67, recoil=19.42, crawl=[19.72, 19.83, 19.94], hand_up=20.2, flop=20.6, shoulder=6.02, windup=[12.98, 13.24, 13.46], vidal_runup=[15.31, 15.42], vidal_plant=15.53, head_sinks=[21.1, 21.42, 21.74])
for h in M['marcelo_reach']: whoosh(h - .1, .28, 500, 3200, .07, .7, .2)
hiss(1.4, .05, 300, 1500, .4, -.1); whoosh(1.4, .27, 400, 3600, .13, .7, -.2); hiss(1.67, .012, 900, 5000, .5, -.2); boom(1.69, 130, 70, .05, .25)      # he dives, and the glove-less hand shuts on air
hiss(19.42, .06, 250, 1600, .3, .3)                                                                                                     # Marcelo starts back
for i, h in enumerate(M['crawl']): hiss(h, .03, 250, 1500, .22, .35 - .08 * i)
whoosh(20.12, .2, 500, 2600, .05, .3, .1); boom(20.6, 105, 52, .07, .22); hiss(20.6, .04, 200, 600, .15, .2)
boom(6.02, 140, 62, .06, .5); hiss(6.02, .03, 250, 1800, .55, .15)
for i, h in enumerate(M['windup']): c = creak(.13, 190 + 60 * i, 260 + 80 * i, 40); put('fx', nrm(c, .03 + .006 * i), h - .02)      # a spring pulled three clicks tighter
for h, g in ((15.31, .4), (15.42, .45), (15.53, .7)): stud(h, g)
boom(15.53, 95, 52, .05, .25)
for h, g in zip(M['head_sinks'], (.1, .1, .22)): boom(h, 85, 50, .05, g); hiss(h, .03, 200, 700, .25 * g)
vv = np.zeros(N)
for l in LEN.values(): vv = np.maximum(vv, np.interp(T, [l['t'] - .1, l['t'], l['t'] + l['len'], l['t'] + l['len'] + .15], [0, 1, 1, 0], left=0, right=0))
y = B['voice'] + B['fx'] * (1 - .35 * vv) + B['crowd'] * (1 - .6 * vv) * np.interp(T, [16.48, 16.56, 17.4, 17.6], [1, .72, .72, 1]); n = int(.012 * S); y[:, -n:] *= np.linspace(1, 0, n)
os.makedirs(OUT, exist_ok=True); json.dump({'dur': D, 'lines': LEN, 'cues': {k: (np.round(v, 3).tolist()) for k, v in dict(cut=CUT, long_ball=FLY, ball_control=4.72, race=RACE, stamp=STAMP, boot_off=POP, freeze=Z, first_step=RUN, statues=STATUES, sock_plant=PLANT, silence=HIT - .2, touch=HIT, vidal=VID, net=NET, still=STILL).items()} | {'steps': STEPS, 'open_hops': HOPS, 'end_jog': JOG, 'boot_hops': BOOT_HOPS, 'race_messi': MESSI, 'race_marcelo': MARC, 'boot_down': 6.63, **G, **M}}, open(OUT + '/lens.json', 'w'), indent=1)
raw = y.T.astype(np.float32).tobytes(); I = ['-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-']
o = subprocess.run(['ffmpeg', '-hide_banner', *I, '-af', 'highpass=f=38,ebur128', '-f', 'null', '-'], input=raw, capture_output=True).stderr.decode(errors='ignore'); lu = float(o.rsplit('I:', 1)[1].split()[0])
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-af', f'highpass=f=38,volume={-13.6 - lu:.2f}dB,alimiter=limit=.84:level=0:release=60', '-ar', str(S), '-c:a', 'pcm_s16le', OUT + '/mix.wav'], input=raw, check=True); print('LUFS before gain', lu)
# the same film without a word, for a post's own sound: no ducking either
raw = (B['fx'] + B['crowd']).T; raw[-n:] *= np.linspace(1, 0, n)[:, None]; raw = raw.astype(np.float32).tobytes(); o = subprocess.run(['ffmpeg', '-hide_banner', *I, '-af', 'highpass=f=38,ebur128', '-f', 'null', '-'], input=raw, capture_output=True).stderr.decode(errors='ignore'); lu = float(o.rsplit('I:', 1)[1].split()[0])
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-af', f'highpass=f=38,volume={-13.6 - lu:.2f}dB,alimiter=limit=.84:level=0:release=60', '-ar', str(S), '-c:a', 'libmp3lame', '-q:a', '2', OUT + '/one-boot-sound.mp3'], input=raw, check=True)
