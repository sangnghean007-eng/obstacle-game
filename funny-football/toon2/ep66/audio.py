"""Ep65 v3 "TOP 1… FROM THE BOTTOM" sound. Music: music.py 'chiptune' at 150 BPM, E minor: an arcade climb.
HOOK "the climb": a five-note rising chip arpeggio (E G B D E) on every step up (the look up, the lift, TOP 1!) — and played upside down,
falling, when the tower flips. Brawl: a burst of smacks, bonks and boings in the dust cloud; laughs from the Arsenal pair; the flip: creak + sub boom.
Voices: generic Kokoro voices only. Never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
from vox2 import Voice
# ---------- timeline (copy of `const T` in scene.html)
T = dict(HOOK=0, EARLIER=1.6, LOOK=1.8, TOP=3.4, ASK=5.0, EASY=7.0, LIFT=8.0, PLACE=9.6, CHEER=10.0, SCORE=11.8, LAUGH=13.0,
         BRAWL=15.0, DAZED=17.6, PUSH=19.0, SPIN=19.8, LAND=20.8, BOTTOM=21.2, FACT=23.4, Q=27.0, END=31.4)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=65); r = np.random.default_rng(65365)
# =====================================================================  MUSIC: chiptune, E minor, 150 BPM
song = Song('chiptune', bpm=150, key='E', minor=True, seed=6537).form([('intro', 2), ('drop', 8), ('break', 4), ('drop', 6), ('outro', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
G = [(0, 1.0), (T['EARLIER'], .9), (T['EARLIER'] + .1, .2), (T['LOOK'], .5), (T['ASK'], .35), (T['LIFT'], .6), (T['CHEER'], 1.0), (T['SCORE'] - .05, 1.0), (T['SCORE'], .0),
     (T['LAUGH'], .3), (T['BRAWL'], 1.0), (T['DAZED'] - .05, 1.0), (T['DAZED'], .15), (T['PUSH'], .3), (T['LAND'], .0), (T['BOTTOM'], .45), (T['FACT'], .3), (T['Q'], .55), (D - .3, .5), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def chip(t, note, d=.12, g=.12, pan=0):
    k = tt(d); ph = mtof(note) * k; F((np.sign(np.sin(2 * np.pi * ph)) * .5 + .25 * np.sign(np.sin(4 * np.pi * ph))) * ex(d, 6) * np.clip(k / .003, 0, 1), t, pan, g, .15)
CLIMB = [64, 67, 71, 74, 76]   # E G B D E
def hook(t, g=.12, step=.09, down=False):
    for i, n in enumerate(CLIMB[::-1] if down else CLIMB): chip(t + i * step, n - (12 if down else 0) + (0 if not down else 0), .14, g, -.2 + .1 * i)
def creak(t, d=.8, g=.12): k = tt(d); f = 140 + 60 * np.sin(2 * np.pi * 3 * k); F(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * bp(noise(d), 200, 1800) * .8 * np.sin(np.pi * k / d), t, 0, g, .2)
def boing(t, g=.18): k = tt(.5); f = 220 + 160 * np.sin(2 * np.pi * 7 * k) * ex(.5, 4); F(np.sin(2 * np.pi * np.cumsum(f) / SR) * ex(.5, 5), t, .2, g, .1)
CUES = [
 (0.0, 'HOOK climb: top', lambda t: hook(t, .14, .07)),
 (0.02, 'hook: sub boom', lambda t: m.sub_boom(t, .25)),
 (0.7, 'circle: squeak', lambda t: m.squeak(t, .15)),
 (T['EARLIER'], 'rewind: record scratch', lambda t: m.record_scratch(t, .25)),
 (T['LOOK'] + .4, 'hearts: sparkle', lambda t: m.sparkle(t, .8, .07)),
 (T['LOOK'] + .5, 'tilt up: slide whistle', lambda t: m.slide_whistle(t, True, 1.0, .12)),
 (T['TOP'], 'HOOK climb: number one', lambda t: hook(t, .12, .09)),
 (T['TOP'] + .5, 'vs sting: timpani', lambda t: m.timpani(t, 90, .3)),
 (T['ASK'], 'cut: whoosh', lambda t: m.whoosh(t, .35, .14, True, 0)),
 (T['EASY'], 'easy: ding', lambda t: m.ding(t, 1568, .14, 0)),
 (T['LIFT'] + .2, 'lift: zip up', lambda t: m.zip(t, .2, True)),
 (T['LIFT'] + .3, 'HOOK climb: up you go', lambda t: hook(t, .12, .2)),
 (T['PLACE'], 'set down: thud', lambda t: m.thud(t, .35)),
 (T['CHEER'], 'top 1: cork pop', lambda t: m.cork(t, .3)),
 (T['CHEER'] + .05, 'confetti: sparkle', lambda t: m.sparkle(t, 1.0, .09)),
 (T['SCORE'], 'board: record scratch', lambda t: m.record_scratch(t, .3)),
 (T['LAUGH'], 'laugh', lambda t: m.put(m.vox, m.v('generic_m').laugh('belly', 1.2), t, .45, .3, .06)),
 (T['LAUGH'] + .15, 'laugh 2', lambda t: m.put(m.vox, Voice('generic_m', ep=65, var=7).laugh('giggle', 1.0), t, .4, -.3, .06)),
 (T['LAUGH'] + .5, 'oh: wahwah', lambda t: m.wahwah(t, .2)),
 (T['BRAWL'] + .1, 'sleeves: whip', lambda t: m.whip(t, .3)),
 (T['BRAWL'] + .5, 'cloud: boom', lambda t: m.boom(t, .35)),
 (T['DAZED'], 'dazed: cuckoo xylo', lambda t: m.xylo(t, ['C6', 'G5', 'C6', 'G5'], .12, .12)),
 (T['DAZED'] + .4, 'dust off: whoosh', lambda t: m.whoosh(t, .3, .1, False, .3)),
 (T['PUSH'] + .1, 'push: creak', lambda t: creak(t, .8, .14)),
 (T['SPIN'], 'spin: whoosh', lambda t: m.whoosh(t, 1.0, .2, True, 0)),
 (T['SPIN'] + .05, 'HOOK climb upside down', lambda t: hook(t, .14, .1, True)),
 (T['LAND'], 'land: bonk', lambda t: m.smack(t, .5)),
 (T['LAND'] + .02, 'land: sub boom', lambda t: m.sub_boom(t, .35)),
 (T['BOTTOM'] + .6, 'from the bottom: fail horn', lambda t: m.fail_horn(t, .2)),
 (T['FACT'] + .6, 'christmas: sleigh ding', lambda t: m.ding(t, 2093, .1, .2)),
 (T['FACT'] + 1.6, 'tears: cry', lambda t: m.put(m.vox, m.v('generic_m').cry('whimper', .8), t, .3, .1, .08)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .35, .12, False, 0)),
 (T['Q'] + .6, 'HOOK climb: question', lambda t: hook(t, .1, .12)),
]
CUES += [(T['BRAWL'] + .6 + i * .22, ['brawl: smack', 'brawl: bonk', 'brawl: boing', 'brawl: thud'][i % 4], [lambda t: m.smack(t, .45, .3), lambda t: m.thump(t, .4), lambda t: boing(t, .16), lambda t: m.thud(t, .3)][i % 4]) for i in range(9)]
VOICE_LINES = [(T['ASK'] + .35, "How do we get up there?", 'am_michael', 1.0, T['EASY'] - .1),
               (T['EASY'] + .1, "Easy.", 'bm_lewis', 1.0, T['LIFT'] - .05),
               (T['CHEER'] + .15, "Top one!", 'am_michael', 1.0, T['SCORE'] - .3),
               (T['SCORE'] + .3, "Remember this?", 'bm_lewis', 1.0, T['LAUGH'] - .05)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['LOOK'] + .15, T['ASK'] - .1, "Number twenty looks up at number one.", 1.0),
        (T['BOTTOM'] + .1, T['FACT'] - .05, "Top of the table. From the bottom.", 1.0),
        (T['FACT'] + .1, T['Q'] - .1, "Bottom at Christmas. First time since nineteen thirty-six.", 1.0),
        (T['Q'] + .35, D - 1.0, "Survive, or go down?", 1.0)]
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3) if x > sp]:
        x = say(line, voice, s_); nz_ = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz_[0] - 400): nt[-1] + 900].copy(); x[-900:] *= np.linspace(1, 0, 900)
        if t0 + len(x) / SR <= tmax - .03: break
    assert t0 + len(x) / SR <= tmax, (line, round(len(x) / SR, 2), tmax)
    print(f'{voice} @{t0}: speed {s_}, {len(x) / SR:.2f} s, ends {t0 + len(x) / SR:.2f} (max {tmax})  "{line}"'); return x
NX = []
for t0, tmax, line, sp in NARR:
    NX.append((t0, fit_line(t0, tmax, line, 'bm_george', sp))); CUES.append((t0, 'narrator ' + ' '.join(line.lower().split()[:2]), None))
for t0, line, voice, sp in VOICE_LINES:
    NX.append((t0, fit_line(t0, VOICE_END[t0], line, voice, sp))); CUES.append((t0, 'line: ' + line.lower(), None))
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
VENV = {'music': voice_env(14), 'drums': voice_env(13), 'bass': voice_env(12), 'fx': voice_env(11), 'vox': voice_env(12)}
class Desk65(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk65(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .8
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.room('fx', 'stadium', .1)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep65-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
