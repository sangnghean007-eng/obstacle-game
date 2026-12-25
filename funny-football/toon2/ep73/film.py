"""Ep73 "ONE BOOT. ONE ASSIST." whole-film sound, stereo, all recorded lines + code-made worlds. python3 film.py [out_dir]
Each chapter sounds like a different film (sprint / stroll / spy film / biblical epic / horror and the run from scene_boot.py / empty stadium), one voice at a time, everything else ducks under words."""
import os, sys, json, subprocess, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/messi-mot-giay/audio/v9'
sys.argv = [sys.argv[0], '/tmp/_scene']; import scene_boot as sb; from scene_boot import filt, pizz, hz, creak, piece, rd, nrm, trim, S, tt
D = 27.; N = int(D * S); T = np.arange(N) / S; R = np.random.default_rng(8); B = {k: np.zeros((2, N)) for k in ('voice', 'fx', 'crowd', 'music')}; LEN = {}
C = {c['id']: c['t'] for c in json.load(open('/mnt/project-files/messi-mot-giay/script.json'))['cues']}; C['slam'], C['scene'] = C['sock_slam'], C['test_scene']      # script v9.1
def put(b, x, t, g=1., pan=0.):
    j = max(0, int(-t * S)); i = max(0, int(t * S)); n = min(len(x) - j, N - i)
    if n > 0:
        for c, s in ((0, -1), (1, 1)): B[b][c, i:i + n] += x[j:j + n] * g * np.cos(np.pi / 4 * (1 - s * pan)) * 1.414
def say(k, t, x=None, pan=0.): x = piece(k) if x is None else x; put('voice', x, t, 1., pan); LEN[k] = {'t': round(t, 3), 'len': round(len(x) / S, 3)}
def boom(t0, f=120, lo=45, dec=.1, g=.6): t = tt(dec * 6); put('fx', np.sin(2 * np.pi * np.cumsum(f * np.exp(-t / .05) + lo) / S) * np.exp(-t / dec), t0, g)
def hiss(t0, d, a, b, g, pan=0.): t = tt(d * 6); put('fx', filt(R.normal(size=len(t)), a, b) * np.exp(-t / d), t0, g, pan)
def saw(m, d, cut, det=.06): t = tt(d); return filt(sum(2 * (hz(m + k) * t % 1) - 1 for k in (-det, det)), cut)
def stamp(n, t0, g=1.):                    # the plan sheet: 1, 2, 3 hits
    for i in range(n): boom(t0 + .12 * i, 90, 110, .03, .35 * g); hiss(t0 + .12 * i, .008, 900, 5000, .4 * g)
def strike(t0): t = tt(.16); put('fx', filt(R.normal(size=len(t)), 1500, 7000) * np.sin(np.pi * t / .16) ** 2 * (1 + .6 * np.sin(2 * np.pi * 70 * t)), t0, .16, .3)            # red pen
ss, bs = rd('ep73/sock_step.wav'), rd('ep73/boot_step.wav'); kn = rd('penalty_kick_net.mp3'); kick, net = kn[:int(.28 * S)], kn[int(.3 * S):int(1.1 * S)] * np.linspace(1, 0, int(1.1 * S) - int(.3 * S))
def sock(t0, g=1.): put('fx', filt(nrm(ss, .2), 1600), t0 - .012, 1.35 * g, -.25); hiss(t0, .022, 250, 1400, .6 * g, -.25)
def stud(t0, g=1.): put('fx', nrm(bs, .2), t0 - .012, g, .25); hiss(t0, .01, 1800, 7000, .5 * g, .25)
def engine(a, b, lift=130, g=.1, st=.16):  # the sprint: strings in sixteenths locked to his feet, climbing
    k = 0
    while a + k * st < b - .08: put('music', saw((38, 50, 45, 50, 41, 53, 48, 53, 43, 55, 50, 55, 45, 57)[k % 14], .15, 900 + lift * k, .05) * np.exp(-tt(.15) / .06) * np.minimum(1, tt(.15) / .006), a + k * st, g * (1 + .07 * k), (-.3, .3)[k % 2]); k += 1
# 0.1 straight in: the sock hits the lens
boom(C['slam'], 150, 40, .16, 1.); sock(C['slam'], 1.3); engine(.16, C['earlier'], 160, .13); stud(.42); sock(.75); stud(1.08); say('c0', .35)
# 1.3 EARLIER, a stroll in the park: somebody whistles, two boots amble, a proud little voice
B['music'][:, int(C['earlier'] * S):] = 0; say('b1', 1.36)
for a, m, d in ((0, 74, .2), (.24, 78, .2), (.48, 81, .4), (.96, 78, .2), (1.2, 76, .4), (1.68, 73, .2), (1.92, 74, .5), (2.4, 74, .2), (2.64, 78, .2), (2.88, 81, .5)): t = tt(d); f = hz(m + 12) * (1 + .008 * np.sin(2 * np.pi * 6 * t)); put('music', np.sin(2 * np.pi * np.cumsum(f) / S) * np.minimum(1, np.minimum(t, d - t) / .03), C['earlier'] + .05 + a, .05, .4)
for i, m in enumerate((50, 57, 54, 57, 49, 57, 50, 57, 54)): put('music', pizz(m, .34), C['earlier'] + .05 + i * .37, .2)
for i in range(6): stud(C['earlier'] + .25 + .52 * i, .4)
# 4.05 the board: PLAN 1 is a spy film on tiptoe, PLAN 2 a biblical epic. Each ends the same way: red cross, distant net, groan
def cross(t0): boom(t0, 130, 60, .05, .6); strike(t0); strike(t0 + .13); put('fx', nrm(net, .1), t0 + .02, 1., .5); n = int(.8 * S); put('crowd', oo[:n] * np.linspace(1, 0, n), t0 + .05)
oo = nrm(rd('../ooh_crowd.wav'), .07); stamp(1, C['board']); say('p1', 4.95)
for i, m in enumerate((38, 41, 45, 44, 43)): put('music', pizz(m, .42) + .3 * np.pad(pizz(m + 12, .3), (0, int(.42 * S) - int(.3 * S))), 4.86 + i * .36, .2); put('fx', bs, 5.04 + i * .36, .1, .3); put('fx', bs, 5.09 + i * .36, .08, -.3)
cross(C['cross1'])
def choir(ns, d):
    t = tt(d); y = 0
    for n in ns:
        for k in range(3): y = y + 2 * (np.cumsum(hz(n + R.normal() * .09) * (1 + .007 * np.sin(2 * np.pi * (5 + R.random()) * t + k))) / S % 1) - 1
    return (filt(y, 550, 950) + .7 * filt(y, 1000, 1500) + .25 * filt(y, 2500, 3200) + .25 * filt(y, 300)) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .02)
stamp(2, 7.0); say('p2', 7.14); P2 = 7.2
for a, ns, d in ((0, (50, 57, 62, 65, 69), .95), (.95, (46, 58, 62, 65, 70), .6), (1.55, (45, 57, 61, 64, 69, 73), C['cross2'] - P2 - 1.6)): put('music', choir(ns, d), P2 + a, .06)
for a, g in ((0, 1), (.47, .6), (.95, 1), (1.25, .6), (1.55, 1), (1.75, .7), (1.95, .95)): boom(P2 + a, 100, 58, .13, .45 * g)
put('fx', nrm(trim(rd('ref_whistle_long.mp3'))[:int(.3 * S)], .1), C['cross2'] - .02, 1., .2); cross(C['cross2'])
# 8.9 PLAN 3 and the assist: the 10.6 s scene as it is, its own times win
stamp(3, C['scene'] - .1, .7); i = int(C['scene'] * S); n = int((C['silence'] - C['scene']) * S); n = min(n, sb.y.shape[1]); B['voice'][:, i:i + n] += sb.y[:, :n]
for k, l in sb.LEN.items(): LEN[k] = {'t': round(C['scene'] + l['t'], 3), 'len': l['len']}
# nobody makes a sound: toes in a wet sock
for k in range(4): t = tt(.13); put('fx', filt(R.normal(size=len(t)), 1200, 3800) * np.sin(np.pi * t / .13) ** 2 * (1 + .7 * np.sin(2 * np.pi * 45 * t)), C['silence'] + .05 + .17 * k, .12, -.2)
put('fx', nrm(creak(.4, 300, 520, 34), .035), C['reveal'] - .3); say('b5', C['reveal'] + .1); boom(23.37, 110, 55, .06, .4); stamp(1, 23.37, .7); say('b6', 23.5); say('l1', 25.5)
stamp(1, C['plan4'], .3); t = tt(.3); put('music', np.sin(2 * np.pi * np.cumsum(hz(69) * 2 ** (t / .5 * .5)) / S) * np.exp(-t / .16), C['plan4'] + .02, .03)      # PLAN 4: a stamp with a question mark
sock(D - .06, .5)                           # the sock steps over the lens, into the loop
# ---- crowd: a home ground, fading out under every word
c = rd('ep70/crowd_tense.mp3'); bed = np.concatenate([nrm(c, .05)] * 12)[:N]; e = np.interp(T, *zip(*[(0, 1.2), (1.25, 1.4), (1.35, .3), (4.8, .3), (6.75, .3), (6.85, .8), (7.1, .3), (9.55, .8), (9.75, .5), (10., 0), (D, 0)])); B['crowd'][0] += bed * e; B['crowd'][1] += np.roll(bed, 900) * e
# ---- order, ducking, loudness
o = sorted(LEN.items(), key=lambda v: v[1]['t'])
for (a, p), (b, q) in zip(o, o[1:]):
    if p['t'] + p['len'] > q['t'] + .06: print('OVERLAP', a, b, round(p['t'] + p['len'] - q['t'], 2))
vv = np.zeros(N)
for l in LEN.values(): vv = np.maximum(vv, np.interp(T, [l['t'] - .12, l['t'], l['t'] + l['len'], l['t'] + l['len'] + .2], [0, 1, 1, 0], left=0, right=0))
y = B['voice'] + B['fx'] * (1 - .5 * vv) + B['crowd'] * (1 - .75 * vv) + B['music'] * (1 - .62 * vv); os.makedirs(OUT, exist_ok=True); json.dump({'lines': LEN, 'cues': C}, open(OUT + '/lens.json', 'w'), indent=1)
raw = y.T.astype(np.float32).tobytes(); I = ['-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-']
o = subprocess.run(['ffmpeg', '-hide_banner', *I, '-af', 'highpass=f=38,ebur128', '-f', 'null', '-'], input=raw, capture_output=True).stderr.decode(errors='ignore'); lu = float(o.rsplit('I:', 1)[1].split()[0])
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-af', f'highpass=f=38,volume={-14 - lu:.2f}dB,alimiter=limit=.84:level=0:release=60', '-ar', str(S), '-c:a', 'pcm_s16le', OUT + '/mix.wav'], input=raw, check=True); print('LUFS before gain', lu)
