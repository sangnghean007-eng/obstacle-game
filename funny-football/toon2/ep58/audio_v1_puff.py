"""Ep58 "PUFF!" sound: a Brazilian-flavoured latin groove (music.py 'latin', 104 BPM, A minor) for Cunha's day.
HOOK: the PUFF, a big breath in (rising balloon squeak) and a WHOOSH out, bigger every time; it ends as a sad balloon raspberry (PBBBT) and a tiny "pff".
Running gags: the puff grows (gloves, then three players), the inflate squeak, the crowd laugh that grows each time."""
import os, sys, numpy as np
from scipy.signal import resample_poly
from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene.html)
T = dict(A=0, rew=1.7, B=2.4, N1=2.6, C1=6.4, pass1=6.6, shot1=7.4, puff1=8.6, gloves=9.0, C2=10.4, pass2=10.9, shot2=11.4, puff2=12.4, C3=14.4, watch=14.8, dal=15.6, shot3=16.2, sorry=17.3, inflate=17.0, float=18.4, poke=20.0, land=21.9, C4=22.4, trip=23.0, pen=24.0, nopuff=24.3, air=24.9, H=26.0, team=26.6, clear=26.8, N2=27.0, question=31.0, CTA=32.8, END=35.2)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=58); r = np.random.default_rng(58358)

# =====================================================================  MUSIC: latin, A minor, 104 BPM (bar = 2.31 s)
song = Song('latin', key='A', minor=True, seed=5858).form([('intro', 1), ('build', 1), ('drop', 4), ('break', 1), ('drop', 4), ('break', 1), ('drop', 2), ('outro', 2)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
gate = np.ones(N)
for a, b, g in ((T['A'], T['B'], .5), (T['float'], T['poke'], .35), (T['C4'], T['H'], .55)):
    gate[int(a * SR):int(b * SR)] = g
gate = np.convolve(gate, np.ones(1200) / 1200, 'same')
for k in stems: stems[k] *= gate
from narrate import say
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def breath_in(t, d=.6, g=.25): k = tt(d); F(bp(noise(d), 900, 3500) * np.clip(k / d, 0, 1) ** 1.5 * np.clip((d - k) / .05, 0, 1), t, 0, g, .1)
def puff(t, size=1.0, g=.4):
    d = .5 + .9 * size; k = tt(d); env = np.clip(k / .03, 0, 1) * np.exp(-k * (3.5 / size))
    F(lp(noise(d), 1800 + 1500 * size) * env * 1.3 + np.sin(2 * np.pi * (180 - 60 * k / d) * k) * env * .4, t, .2, g, .25); m.whoosh(t + .05, .4 + .5 * size, .18 * size, False)
def inflate(t, d=1.4, g=.22): k = tt(d); f = 500 + 1400 * (k / d) ** 1.3; F((np.sin(2 * np.pi * np.cumsum(f) / SR) * .5 + bp(noise(d), 1500, 4000) * .2) * (1 + .4 * np.sin(2 * np.pi * 23 * k)) * np.clip(k / .1, 0, 1), t, -.2, g, .1)
def raspberry(t, d=1.8, g=.35):
    k = tt(d); f = 260 - 170 * (k / d) + 40 * np.sin(2 * np.pi * 7 * k); ph = np.cumsum(f) / SR; saw = 2 * (ph % 1) - 1
    F(lp(saw * .7 + noise(d) * .15, 2200) * np.clip(k / .02, 0, 1) * np.clip((d - k) / .15, 0, 1), t, 0, g, .15)
def balloon_pop(t, g=.5): F(hp(noise(.25), 800) * ex(.25, 30) * 2, t, 0, g, .3); m.sub_boom(t, g * .5)
def whistle(t, d=.5, g=.22): F(np.sin(2 * np.pi * 2800 * tt(d)) * (1 + .5 * np.sign(np.sin(2 * np.pi * 30 * tt(d)))) * .25 * ex(d, 2), t, .3, g, .05)
def goal(t, g=1.0): m.thwack(t, .5 * g); m.crowd(t + .05, 'cheer', 2.0, .3 * g, 0); m.brass_hit([220, 277, 330], t + .1, .6, .22 * g); m.sub_boom(t, .3 * g)
def rewind(t, d=.7, g=.22): k = tt(d); f = 2400 - 1800 * k / d; F(np.sin(2 * np.pi * np.cumsum(f) / SR) * .3 * (1 + np.sign(np.sin(2 * np.pi * 40 * k))) * .5, t, 0, g, .05)
CUES = [
 # A cold open: the balloon over Old Trafford
 (0.0, 'balloon rubber squeak + wind', lambda t: (inflate(t, .8, .14), m.whoosh(t + .3, 1.2, .08, False))),
 (0.9, 'crowd laugh at the balloon', lambda t: m.crowd(t, 'laugh', 1.2, .16, 0)),
 (1.7, 'REWIND: record scratch + tape spin', lambda t: (m.record_scratch(t, .3), rewind(t + .15, .55, .2))),
 # B kick-off
 (2.4, 'flash cut + kick-off whistle', lambda t: (m.whoosh(t - .05, .25, .15), whistle(t + .1, .45, .22))),
 (4.4, 'footsteps on the grass', lambda t: [m.footstep(t + j * .22, .14, .2) for j in range(5)]),
 # g1 8'
 (6.4, 'whip cut', lambda t: m.whoosh(t - .05, .25, .15)),
 (6.6, 'Bruno pass: tick', lambda t: m.tick(t, True, .25)),
 (7.4, 'GOAL 1 Cunha', lambda t: goal(t + .45)),
 (8.6, 'PUFF 1: breath in + puff', lambda t: (breath_in(t - .35, .4, .2), puff(t + .1, .9, .4))),
 (9.0, 'gloves fly off: two pops + slide whistle up', lambda t: (m.pop(t, .2, 700), m.pop(t + .08, .2, 900), m.slide_whistle(t + .1, True, .8, .18))),
 (9.4, 'crowd laughs', lambda t: m.crowd(t, 'laugh', 1.0, .2, .2)),
 # g2 10'
 (10.4, 'whip cut + cuckoo-ish xylo (two minutes later)', lambda t: (m.whoosh(t - .05, .25, .15), m.xylo(t + .1, ['A5', 'E5'], .15, .18))),
 (10.9, 'Bruno cut-back: tick', lambda t: m.tick(t, True, .25)),
 (11.4, 'GOAL 2 Cunha', lambda t: goal(t + .45, 1.1)),
 (12.4, 'PUFF 2: bigger breath + big puff', lambda t: (breath_in(t - .45, .5, .25), puff(t + .1, 1.6, .55))),
 (12.8, 'three players blown away: thuds + bonk + cowbell', lambda t: ([m.thud(t + j * .2, .25) for j in range(3)], m.bonk(t + .7, .25), m.cowbell(t + .9, .15))),
 (13.3, 'crowd laughs louder', lambda t: m.crowd(t, 'laugh', 1.2, .26, -.2)),
 # g3 30'
 (14.4, 'iris cut', lambda t: m.whoosh(t - .05, .3, .12, True)),
 (15.0, 'the LONG breath in', lambda t: breath_in(t, 1.8, .26)),
 (15.6, 'Dalot pass: tick', lambda t: m.tick(t, True, .25)),
 (16.2, 'GOAL 3 Bruno: thwack + cheer', lambda t: goal(t + .45)),
 (17.0, 'INFLATE: balloon squeak rising', lambda t: inflate(t, 1.5, .26)),
 (18.4, 'float: whoosh up + spring', lambda t: (m.whoosh(t, 1.0, .12, True), m.spring(t + .3, .15, .4))),
 (19.2, 'crowd: oooh (gasp)', lambda t: m.crowd(t, 'gasp', .9, .18, 0)),
 (20.0, 'POP!', lambda t: (balloon_pop(t, .5), m.smack(t, .2))),
 (20.15, 'PBBBBBT: the balloon raspberry', lambda t: raspberry(t, 1.7, .38)),
 (21.9, 'land: thud + clang', lambda t: (m.thud(t, .4), m.clang(t + .05, .12))),
 (22.0, 'crowd howls with laughter', lambda t: m.crowd(t, 'laugh', 1.4, .3, 0)),
 # pen 53'
 (22.4, 'whip cut + wheeze', lambda t: (m.whoosh(t - .05, .25, .15), breath_in(t + .3, .5, .12))),
 (23.0, 'TRIP: thwack + whistle', lambda t: (m.thwack(t, .3), whistle(t + .25, .6, .24))),
 (23.6, 'crowd groan', lambda t: m.crowd(t, 'groan', 1.0, .18, .3)),
 (24.0, 'Rudoni pen kick: smack', lambda t: m.smack(t, .3)),
 (24.3, 'tiny pff', lambda t: puff(t, .25, .15)),
 (24.45, 'pen goes in: kazoo fail', lambda t: m.kazoo(t, ['A4', 'G4', 'E4'], .18, .16)),
 # H full time
 (26.0, 'leak cut + full-time whistle', lambda t: (m.whoosh(t - .05, .4, .1, False), whistle(t + .05, .9, .26))),
 (26.6, 'TEAM PUFF: the biggest puff', lambda t: (breath_in(t - .3, .3, .2), puff(t + .05, 2.0, .5))),
 (26.8, 'the cloud blows away: big whoosh + timpani', lambda t: (m.whoosh(t, 1.6, .2, False), m.timpani(t + .5, 69, .3))),
 (28.0, 'sun out: sparkle + cheer', lambda t: (m.sparkle(t, .8, .1), m.crowd(t, 'cheer', 1.6, .22, 0))),
 (29.6, 'confetti pops', lambda t: [m.pop(t + j * .12, .1, 900 + 80 * j) for j in range(5)]),
 (31.0, 'question: whoosh up + ding', lambda t: (m.whoosh(t, .3, .14, True), m.ding(t + .2, 1760, .1))),
]
# one generic voice per person (never an imitation of anyone's real voice)
VOICE_LINES = [(T['pass1'] - .5, "Cunha!", 'am_puck', .95, T['shot1'] - .05),
               (T['watch'], "Watch this!", 'am_eric', .95, T['dal'] + .15),
               (T['sorry'], "Sorry!", 'am_puck', .95, T['float'] - .1),
               (T['air'], "I'm out of air!", 'am_eric', .95, T['H'] - .05)]
VOICE_END = {v[0]: v[4] - .05 for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['N1'], T['C1'] - .1, "Eleven without a win. Then Cunha found his breath.", 1.0),
        (T['N2'], T['question'] - .05, "Eleven grey games. And today, they blew the clouds away.", .95)]
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1, 1.15) if x > sp]:
        x = say(line, voice, s_); nz_ = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz_[0] - 400): nt[-1] + 900].copy(); x[-900:] *= np.linspace(1, 0, 900)
        if t0 + len(x) / SR <= tmax - .03: break
    assert t0 + len(x) / SR <= tmax, (line, round(len(x) / SR, 2), tmax)
    print(f'{voice} @{t0}: speed {s_}, {len(x) / SR:.2f} s, ends {t0 + len(x) / SR:.2f} (max {tmax})  "{line}"'); return x
NX = []
for t0, tmax, line, sp in NARR:
    NX.append((t0, fit_line(t0, tmax, line, 'bm_george', sp))); CUES.append((t0, 'narrator ' + ' '.join(line.lower().split()[:2]), None))
for t0, line, voice, sp in VOICE_LINES:
    NX.append((t0, fit_line(t0, VOICE_END[t0], line, voice, sp))); CUES.append((t0, 'line: ' + line.lower(), None))
times = [c[0] for c in CUES]; miss = [k for k, v in T.items() if k not in ('A', 'END', 'CTA') and min(abs(v - x) for x in times) > .15]
if miss: print('uncued T keys:', miss)
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    if fn: fn(t0)
m.cta(D - 2.4)

# =====================================================================  DESK
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX:
        a0, a1, b1 = t0 - att, t0, t0 + len(x) / SR; b2 = b1 + rel
        g = np.maximum(g, np.interp(k_, [a0, a1, b1, b2], [0, 1, 1, 0], left=0, right=0))
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(14), 'drums': voice_env(15), 'bass': voice_env(13), 'fx': voice_env(10.5), 'vox': voice_env(12)}
ENV = [(0, 0), (D - .25, 0), (D, -14)]; MENV = 10 ** (np.interp(k_, [p[0] for p in ENV], [p[1] for p in ENV]) / 20)
class Desk56(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        if k in ('music', 'drums', 'bass'): y = y * MENV
        return y * VENV[k] if k in VENV else y
d = Desk56(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['music'] *= 1.0; d.b['drums'] *= .75; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
HITS = [T['shot1'] + .45, T['puff1'], T['shot2'] + .45, T['puff2'], T['shot3'] + .45, T['poke'], T['team']]
d.duck('music', HITS, .35, .12, .3)
d.room('fx', 'room', .1); d.room('vox', 'room', .05)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep58-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
import wave
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
