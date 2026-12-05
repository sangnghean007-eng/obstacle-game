"""Ep56 v2 "COME ON UP" (Road to 1000 · Part 4, block world) sound: surf-rock romp (music.py 'surf', 160 BPM) + slapstick foley.
HOOK: the CLIMB, four xylophone notes going UP (E5-G#5-B5-E6) every time someone tries to climb; every fail plays it going DOWN
(E6-B5-G#5-E5) + a slide whistle. Ronaldo's header plays it UP with a brass hit; his ghost-block slip plays it DOWN one last time.
Running gags: Messi's mate slurp (Ep37/39 take), Ronaldo's scorecards (a dry tick + pop), the block "place" click (Ep39)."""
import os, sys, numpy as np
from scipy.signal import resample_poly
from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene.html)
T = dict(A=0, call=0.6, B=3.0, N1=3.3, C=6.6, how=6.9, jump=8.3, jumpLand=9.6, card1=9.9, tr=11.4, b1=11.8, b2=12.6, b3=13.6, bonk=14.2, trLand=15.0, card3=15.3, gold=16.6, goldUp=17.4, goalsOnly=19.0, poof=20.3, goldFall=20.9, goldLand=21.4, card4=21.6, mate=22.9, launch=23.4, sputter=24.8, mateLand=25.7, sip=26.0, D=26.9, watch=27.1, ball=28.3, header=29.1, blk=29.4, up=29.8, easy=30.6, E=31.9, step989=32.1, drop=32.6, F=33.2, easyQ=33.4, G=34.7, N2=34.9, climbBack=36.2, question=38.7, CTA=40.4, END=42.8)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=56); r = np.random.default_rng(56256)
def snd(name, a=0, b=None):
    sr, x = wavfile.read(os.path.join(H, '..', 'ep39', 'snd', name + '.wav')); x = x.astype(float) / 32768
    x = x.mean(axis=1) if x.ndim > 1 else x; x = x[int(a * SR): int(b * SR) if b else None]; f = np.ones(len(x)); k = min(220, len(f) // 2); f[:k] = np.linspace(0, 1, k); f[-k:] = np.linspace(1, 0, k); return x * f

# =====================================================================  MUSIC: surf romp, E minor, 160 BPM (bar = 1.5 s)
song = Song('surf', key='E', minor=True, seed=5656).form([('intro', 2), ('verse', 3), ('drop', 5), ('break', 2), ('drop', 4), ('build', 2), ('drop', 4), ('break', 3), ('outro', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# music drops out for the big gags (cartoon stop), then comes back
gate = np.ones(N)
for a, b, g in ((T['bonk'], T['bonk'] + .7, .15), (T['goalsOnly'] - .05, T['poof'] + .5, .25), (T['drop'], T['drop'] + .8, .2), (T['watch'], T['ball'] - .2, .35), (T['easy'] - .15, T['easy'] + .9, .3), (T['easyQ'] - .15, T['easyQ'] + .9, .3)):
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
 # A · CU Ronaldo on 987 calls down
 (0.0, 'wind up high + block click', lambda t: (F(lp(noise(2.8), 600) * .25, t, 0, .3, .2), place(t + .1, .35, .3))),
 (0.6, 'hands cupped: little whoosh', lambda t: m.whoosh(t, .25, .12, True, .3)),
 (1.2, 'Messi slurps (far below)', lambda t: slurp(t, .25)),
 # B · WIDE pull-back down the gap
 (3.0, 'pull-back: long falling whoosh', lambda t: m.whoosh(t, 2.2, .22, False)),
 (4.69, 'the gap: bonk-y comedy timpani', lambda t: m.timpani(t, 70, .3)),
 # C · SPLIT: every way up
 (6.6, 'flash cut + click', lambda t: (m.whoosh(t - .05, .25, .15), place(t + .05, .3))),
 (6.9, 'Messi looks up: gulp', lambda t: m.pop(t + .9, .25, 300)),
 (8.3, 'Plan A JUMP: climb HOOK + boing', lambda t: (climb(t - .1), m.boing(t + .4, .35, .5, 160, 480))),
 (9.6, 'jump lands: thud + fail HOOK', lambda t: (m.thud(t, .45), fail(t + .05))),
 (9.9, 'scorecard 3: tick + pop + laugh', lambda t: (board(t), m.crowd(t - .3, 'laugh', 1.2, .14, .3))),
 (11.4, 'Plan B TRAMPOLINE: spring + climb HOOK', lambda t: (m.spring(t, .25, .4), climb(t + .1))),
 (11.8, 'bounce 1: boing', lambda t: m.boing(t, .3, .4, 200, 420)),
 (12.6, 'bounce 2: bigger boing', lambda t: m.boing(t, .35, .5, 180, 520)),
 (13.6, 'bounce 3: huge boing + whoosh up', lambda t: (m.boing(t, .4, .6, 150, 700), m.whoosh(t + .1, .5, .25, True))),
 (14.2, 'head hits the cloud: BONK', lambda t: (m.bonk(t, .6), m.record_scratch(t - .02, .2))),
 (15.0, 'falls back: THUD + fail HOOK + stars', lambda t: (m.thud(t, .55), fail(t + .05), m.sparkle(t + .3, .6, .08))),
 (15.3, 'scorecard 5: tick + pop + laugh', lambda t: (board(t), m.crowd(t - .2, 'laugh', 1.2, .15, .3))),
 (16.6, "Plan C 8 BALLON D'ORS: eight golden clicks", lambda t: [(place(t + j * .11, .4, (j % 2) * .4 - .2), m.ding(t + j * .11, 1568 + 90 * j, .05)) for j in range(8)]),
 (17.4, 'climbing the gold: climb HOOK + steps', lambda t: (climb(t), [m.footstep(t + j * .38, .25, .1) for j in range(4)])),
 (19.0, 'GOALS ONLY: whistle blast', lambda t: (m.tick(t, True, .2), F(np.sin(2 * np.pi * 2800 * tt(.5)) * (1 + .5 * np.sign(np.sin(2 * np.pi * 30 * tt(.5)))) * .25 * ex(.5, 2), t + .9, .4, .2, .05))),
 (20.3, 'gold blocks vanish: poof x8', lambda t: [poof(t + j * .03, .12) for j in range(8)]),
 (20.9, 'hangs in the air... then falls: slide whistle down', lambda t: m.slide_whistle(t - .1, False, .5, .25)),
 (21.4, 'lands: THUD + fail HOOK', lambda t: (m.thud(t, .6), fail(t + .05))),
 (21.6, 'scorecard 0: tick + pop + laugh', lambda t: (board(t), m.crowd(t - .1, 'laugh', 1.3, .17, .3))),
 (22.9, 'Plan D MATE POWER: shake-shake', lambda t: [F(bp(noise(.08), 2000, 7000) * ex(.08, 30), t + j * .1, -.2, .2) for j in range(6)]),
 (23.4, 'liftoff: steam jet + climb HOOK', lambda t: (hiss(t, 1.4, .35), climb(t + .05, .3), m.whoosh(t, .9, .2, True))),
 (24.8, 'out of mate: sputter', lambda t: sputter(t, .35)),
 (25.7, 'crash landing: SMACK + thud + fail HOOK', lambda t: (m.smack(t, .55), m.thud(t, .4), fail(t + .05))),
 (26.0, 'calm slurp (deadpan)', lambda t: slurp(t, .55)),
 # D · Ronaldo: "Watch me." -> header -> 988
 (26.9, 'flash cut', lambda t: m.whoosh(t - .05, .25, .15)),
 (28.3, 'the cross comes in: whoosh', lambda t: m.whoosh(t, .8, .25, True, -.5)),
 (29.1, 'HEADER: THWACK + climb HOOK + brass', lambda t: (m.thwack(t, .55), climb(t + .05, .32), m.brass_hit([330, 415, 494], t + .1, .5, .18))),
 (29.4, 'block 988 pops in: click + cheer', lambda t: (place(t, .7), m.crowd(t + .05, 'cheer', 1.0, .2, 0))),
 (29.8, 'steps up: hop + ding', lambda t: (m.boing(t, .15, .3, 300, 500), m.ding(t + .4, 1975, .15))),
 # E · the ghost block
 (31.9, 'wink: twinkle', lambda t: m.ding(t - .5, 3136, .12, .3)),
 (32.1, 'steps onto ghost 989: tiptoe', lambda t: [m.footstep(t + j * .18, .15, .2) for j in range(2)]),
 (32.6, 'falls through: fail HOOK + scramble', lambda t: (fail(t, .3), m.squeak(t + .3, .2))),
 (33.2, 'leak cut + dangling creak', lambda t: (m.whoosh(t - .3, .25, .08, False), creak(t + 1.0, .5, .15))),
 (33.4, 'Messi: tiny sip', lambda t: slurp(t + 1.2, .3)),
 (34.7, 'leak cut to the wide: soft whoosh', lambda t: m.whoosh(t - .05, .6, .08, False)),
 (36.2, 'climbs back up: grunt-free scramble + click', lambda t: ([m.footstep(t + j * .2, .15, .2) for j in range(4)], place(t + .9, .3))),
 (38.7, 'question: whoosh up + sparkle', lambda t: (m.whoosh(t, .3, .14, True), m.sparkle(t + .2, .6, .08))),
]
from narrate import say
# one generic voice per person (never an imitation of anyone's real voice)
VOICE_LINES = [(T['call'], "Messi! Come on up!", 'am_michael', .95, T['B'] - .05),
               (T['how'], "But how?", 'am_echo', .9, T['jump'] - .2),
               (T['goalsOnly'], "Goals only!", 'am_michael', .95, T['poof']),
               (T['watch'], "Watch me.", 'am_michael', .9, T['ball'] - .1),
               (T['easy'], "Easy.", 'am_michael', .9, T['E'] - .1),
               (T['easyQ'], "Easy, huh?", 'am_echo', .95, T['G'] - .15)]
VOICE_END = {v[0]: v[4] - .05 for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['N1'], T['C'] - .1, "One is nearly at the top. The other... not quite.", 1.0),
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
HITS = [T['jumpLand'], T['bonk'], T['trLand'], T['goldLand'], T['mateLand'], T['header'], T['drop']]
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
