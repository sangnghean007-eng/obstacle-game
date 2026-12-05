"""Ep56 v3 "LIKE THIS!" (Road to 1000 · Part 4, block world) sound: surf-rock romp (music.py 'surf', 160 BPM) + slapstick foley.
HOOK: the LESSON, four xylophone notes going UP (E5-G#5-B5-E6) each time a corner comes in; every fail plays it DOWN + a slide whistle.
Running gags: the cartoon slap (whip crack + SMACK + "PAP!"), each one bigger; Messi's mate slurp (Ep37/39 take); the block "place" click (Ep39)."""
import os, sys, numpy as np
from scipy.signal import resample_poly
from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene.html)
T = dict(A=0, like=0.4, N1=2.6, c1=6.2, hit1=7.4, slap1=8.8, c2=10.4, ctl2=11.4, slap2=13.2, slap2b=13.55, c3=15.2, hit3=16.4, slap3=18.0, D=19.8, watch=20.0, ball=21.2, header=22.0, blk=22.3, up=22.7, easy=23.5, E=24.8, duck=25.1, whiff=25.4, step989=26.0, drop=26.4, easyQ=27.2, G=28.6, N2=28.8, climbBack=30.2, question=32.7, CTA=34.4, END=36.8)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=56); r = np.random.default_rng(56256)
def snd(name, a=0, b=None):
    sr, x = wavfile.read(os.path.join(H, '..', 'ep39', 'snd', name + '.wav')); x = x.astype(float) / 32768
    x = x.mean(axis=1) if x.ndim > 1 else x; x = x[int(a * SR): int(b * SR) if b else None]; f = np.ones(len(x)); k = min(220, len(f) // 2); f[:k] = np.linspace(0, 1, k); f[-k:] = np.linspace(1, 0, k); return x * f

# =====================================================================  MUSIC: surf romp, E minor, 160 BPM (bar = 1.5 s)
song = Song('surf', key='E', minor=True, seed=5656).form([('intro', 2), ('verse', 2), ('drop', 4), ('break', 2), ('drop', 4), ('build', 2), ('drop', 3), ('break', 2), ('outro', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# music drops out for the big gags (cartoon stop), then comes back
gate = np.ones(N)
for a, b, g in ((T['slap1'], T['slap1'] + .6, .2), (T['slap2'], T['slap2b'] + .6, .2), (T['slap3'], T['slap3'] + 1.0, .1), (T['drop'], T['drop'] + .8, .2), (T['watch'], T['ball'] - .2, .35), (T['easy'] - .15, T['easy'] + .9, .3), (T['easyQ'] - .15, T['easyQ'] + 1.1, .3)):
    gate[int(a * SR):int(b * SR)] = g
gate = np.convolve(gate, np.ones(1200) / 1200, 'same')
for k in stems: stems[k] *= gate
# the HOOK: the CLIMB, four xylophone notes up (and down on every fail)
HOOK_UP = ['E5', 'G#5', 'B5', 'E6']; HOOK_DOWN = HOOK_UP[::-1]
def climb(t, g=.28): m.xylo(t, HOOK_UP, .09, g)
def fail(t, g=.28): m.xylo(t, HOOK_DOWN, .11, g); m.slide_whistle(t + .3, False, .5, .16)

# =====================================================================  FOLEY + FX
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def gl(f0, f1, d): return f0 + (f1 - f0) * np.linspace(0, 1, len(tt(d)))
def place(t, g=.6, pan=0): F(snd('place', 0, .45), t, pan, g, .05)
def slurp(t, g=.6): F(snd('slurp_messi', 0, 1.0), t, -.2, g, .05)
def hiss(t, d, g=.3): k = tt(d); F(bp(noise(d), 1500, 7000) * np.clip(k / .1, 0, 1) * np.clip((d - k) / .2, 0, 1) * (1 + .4 * np.sin(2 * np.pi * 9 * k)), t, 0, g, .1)
def sputter(t, g=.3): [F(bp(noise(.06), 600, 3000) * ex(.06, 40), t + j * .07, 0, g * (1 - j / 6)) for j in range(6)]
def creak(t, d=.6, g=.25): k = tt(d); F(bp(np.sign(np.sin(2 * np.pi * np.cumsum(gl(90, 150, d) * (1 + .2 * np.sin(2 * np.pi * 23 * k))) / SR)) * .5, 300, 2000) * np.clip((d - k) / .1, 0, 1), t, .2, g, .1)
def poof(t, g=.3): F(lp(noise(.4), 2500) * ex(.4, 9), t, 0, g, .2); m.pop(t, g * .6, 500)
def board(t): m.tick(t, False, .25); m.pop(t + .05, .3, 700, .4)
CUES = [
 # A · CU two-shot: Ronaldo mimes a header, Messi sips
 (0.0, 'wind up high + block click', lambda t: (F(lp(noise(2.6), 600) * .25, t, 0, .3, .2), place(t + .1, .35, .3))),
 (0.4, 'header mime: tiny bonks', lambda t: [m.tick(t + .3 + j * .8, False, .15) for j in range(3)]),
 (1.0, 'Messi slurps', lambda t: slurp(t, .35)),
 # B · pull-back to the 1000 flag
 (2.6, 'pull-back: long rising whoosh', lambda t: m.whoosh(t, 1.8, .2, True)),
 (4.2, 'the flag: little fanfare ding', lambda t: m.ding(t, 2093, .12, .25)),
 (4.8, 'swoop back down: falling whoosh', lambda t: m.whoosh(t + .2, 1.0, .18, False)),
 # C · lesson 1: ball in the face
 (6.2, 'corner 1: whip cut + climb HOOK + whistle of the cross', lambda t: (m.whoosh(t - .05, .25, .15), climb(t + .1), m.whoosh(t + .4, .8, .2, True, -.5))),
 (7.4, 'ball hits Messi: BONK + fail HOOK', lambda t: (m.bonk(t, .6), fail(t + .1))),
 (7.9, 'he sits down: thud', lambda t: m.thud(t, .4)),
 (8.4, 'crowd laughs', lambda t: m.crowd(t, 'laugh', 1.2, .15, .3)),
 (8.8, 'SLAP 1: whip crack + SMACK + record scratch', lambda t: (m.whip(t - .08, .3), m.smack(t, .55), m.record_scratch(t + .05, .15))),
 (9.2, 'birdies over Messi', lambda t: m.sparkle(t, .8, .1)),
 # lesson 2: he juggles instead
 (10.4, 'corner 2: whip cut + climb HOOK', lambda t: (m.whoosh(t - .05, .25, .15), climb(t + .1))),
 (11.4, 'juggling: soft keepy-uppy taps', lambda t: [m.tick(t + j * .45, j % 2 == 0, .18) for j in range(4)]),
 (12.4, 'show-off: kazoo flourish', lambda t: m.kazoo(t, ['E5', 'G5', 'B5', 'E6'], .1, .12)),
 (13.2, 'SLAP 2: smack', lambda t: (m.whip(t - .08, .25), m.smack(t, .5))),
 (13.55, 'SLAP 2b: smack again + cowbell', lambda t: (m.smack(t, .55), m.cowbell(t + .05, .18))),
 (14.0, 'ball rolls away: squeak', lambda t: m.squeak(t + .95, .08)),
 # lesson 3: the mate cup
 (15.2, 'corner 3: whip cut + climb HOOK', lambda t: (m.whoosh(t - .05, .25, .15), climb(t + .1))),
 (16.4, 'ball smashes the cup: CLANG + splash + fail HOOK', lambda t: (m.clang(t, .4), F(lp(noise(.5), 3000) * ex(.5, 6), t + .05, .3, .3, .2), fail(t + .15))),
 (16.9, 'mate drips: plinks', lambda t: [m.pop(t + j * .35, .12, 500 + 90 * j) for j in range(4)]),
 (17.4, 'Ronaldo fumes: tuba', lambda t: m.tuba(t, 'E2', .5, .25)),
 (18.0, 'SLAP 3: big THWACK + sub boom + spin whoosh', lambda t: (m.whip(t - .1, .35), m.thwack(t, .6), m.sub_boom(t, .3), m.whoosh(t + .1, 1.0, .2, True))),
 (18.4, 'crowd: big laugh', lambda t: m.crowd(t, 'laugh', 1.4, .18, .3)),
 # D · "Watch me." -> header -> 988
 (19.8, 'flash cut', lambda t: m.whoosh(t - .05, .25, .15)),
 (21.2, 'Félix corner: whoosh', lambda t: m.whoosh(t, .8, .25, True, -.5)),
 (22.0, 'HEADER: THWACK + climb HOOK + brass', lambda t: (m.thwack(t, .55), climb(t + .05, .32), m.brass_hit([330, 415, 494], t + .1, .5, .18))),
 (22.3, 'block 988 pops in: click + cheer', lambda t: (place(t, .7), m.crowd(t + .05, 'cheer', 1.0, .2, 0))),
 (22.7, 'steps up: hop + ding', lambda t: (m.boing(t, .15, .3, 300, 500), m.ding(t + .4, 1975, .15))),
 # E · one more slap: whiff, spin, ghost block
 (24.8, 'wink: twinkle', lambda t: m.ding(t - .5, 3136, .12, .3)),
 (25.1, 'Messi ducks: zip', lambda t: m.zip(t, .2)),
 (25.4, 'WHIFF: whoosh past + spin', lambda t: (m.whoosh(t - .05, .4, .2), m.xylo_fall(t + .1, .2))),
 (26.0, 'steps onto ghost 989: tiptoe', lambda t: [m.footstep(t + j * .15, .15, .2) for j in range(2)]),
 (26.4, 'falls through: fail HOOK + scramble', lambda t: (fail(t, .3), m.squeak(t + .3, .2))),
 (27.2, 'Messi: tiny sip', lambda t: slurp(t + 1.3, .3)),
 (28.6, 'leak cut to the wide: soft whoosh', lambda t: m.whoosh(t - .05, .6, .08, False)),
 (30.2, 'climbs back up: scramble + click', lambda t: ([m.footstep(t + j * .2, .15, .2) for j in range(4)], place(t + .9, .3))),
 (32.7, 'question: whoosh up + sparkle', lambda t: (m.whoosh(t, .3, .14, True), m.sparkle(t + .2, .6, .08))),
]
from narrate import say
# one generic voice per person (never an imitation of anyone's real voice)
VOICE_LINES = [(T['like'], "Messi! Like this!", 'am_michael', .95, T['N1'] - .05),
               (T['slap2b'] + .25, "Head! Not feet!", 'am_michael', .95, T['c3'] - .1),
               (T['watch'], "Watch me.", 'am_michael', .9, T['ball'] - .1),
               (T['easy'], "Easy.", 'am_michael', .9, T['E'] - .1),
               (T['easyQ'], "Easy, huh?", 'am_echo', .95, T['G'] - .15)]
VOICE_END = {v[0]: v[4] - .05 for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['N1'], T['c1'] - .1, "Thirteen to go. So Ronaldo opened a school.", 1.0),
        (T['N2'], T['question'] - .05, "Twelve to go. And every step, one goal at a time.", .95)]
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
HITS = [T['hit1'], T['slap1'], T['slap2'], T['slap2b'], T['hit3'], T['slap3'], T['header'], T['drop']]
d.duck('music', HITS, .35, .12, .3)
d.room('fx', 'room', .1); d.room('vox', 'room', .05)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep56-sound.wav')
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
