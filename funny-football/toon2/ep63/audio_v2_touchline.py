"""Ep63 v2 "TOUCHLINE" sound. Music: music.py 'latin' at 104 BPM, E minor (conga, rim, shaker, plucked bass): a touchline groove that
drops out on every Real goal (the Emirates goes quiet) and doubles up on Arsenal's goals.
HOOK: THE COUNT, a cash-register "ching" + one xylophone note that climbs every time Mourinho raises another finger
(E5, G5, B5, E6), and comes back as a full four-note run + ching ching on the six fingers at the end.
Arsenal goals: home roar, air horns, the knee slide on wet grass. Real goals: crowd groan, a record scratch, Arteta's frozen squeak.
Second half: a fast-forward tape whir, wind and a tumbleweed, crickets, two DINGs off the woodwork, the full-time whistle.
Voices: generic Kokoro voices only (narrator, two short manager lines each). Never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(G1=1.6, G2=3.1, A1=4.8, G3=7.0, CRAZY=7.6, A2=9.4, G4=11.5, HT=13.3, H2=14.3, POST1=15.4, POST2=16.4, FT=17.6, SHAKE=18.3, SIX=19.9, Q=21.0, END=24.0)
GOALS = [('G1', 0), ('G2', 0), ('A1', 1), ('G3', 0), ('A2', 1), ('G4', 0)]
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=63); r = np.random.default_rng(63263)
# =====================================================================  MUSIC: latin, E minor, 104 BPM
song = Song('latin', bpm=104, key='E', minor=True, seed=6364).form([('intro', 1), ('drop', 4), ('break', 2), ('drop', 4), ('outro', 2)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# groove; it dies for a moment on each Real goal (the Emirates goes quiet), surges on Arsenal goals; thin for the 2nd half; warm for the six
G = [(0, .8)]
for k, home in GOALS:
    t0 = T[k]; G += [(t0 - .03, .8), (t0, .12 if not home else 1.0), (t0 + .9, .12 if not home else 1.0), (t0 + 1.3, .8)]
G += [(T['HT'] - .05, .8), (T['HT'], .25), (T['FT'] - .05, .25), (T['FT'], 0), (T['SIX'] - .05, 0), (T['SIX'], .95), (D - .3, .8), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def bell(t, note, d=.7, g=.2, pan=.4):
    f = mtof(note); F(sum(a * np.sin(2 * np.pi * f * mm * tt(d)) for mm, a in [(1, 1), (3.0, .3), (4.1, .12)]) * ex(d, 5) * np.clip(tt(d) / .003, 0, 1), t, pan, g, .25)
def ching(t, g=.2, pan=.45):  # cash-register: metallic double ring + drawer clack
    for f in (2637, 3520): F(np.sin(2 * np.pi * f * tt(.5)) * ex(.5, 7), t, pan, g * .6, .2)
    F(bp(noise(.06), 1500, 5000) * ex(.06, 50), t, pan, g, .05)
NOTES = [76, 79, 83, 88]
def hook(t, n, g=.24):  # HOOK: THE COUNT, one more finger = one note higher
    ching(t, g * .8); bell(t + .05, NOTES[n - 1], .8, g)
def home_roar(t, g=.2): m.crowd(t, 'cheer', 2.0, g, -.2); m.crowd(t + .15, 'cheer', 1.6, g * .8, .3); m.honk(t + .3, .12); m.honk(t + .5, .12)
def quiet(t, g=.13): m.crowd(t, 'groan', 1.3, g, 0)
def ref_whistle(t, d=.35, g=.18):  # pea whistle: 2.9 kHz with a fast trill
    k = tt(d); F(np.sin(2 * np.pi * np.cumsum(2900 + 140 * np.sign(np.sin(2 * np.pi * 28 * k))) / SR) * np.clip(k / .01, 0, 1) * np.clip((d - k) / .04, 0, 1), t, 0, g, .3)
def ff_whir(t, d=1.0, g=.1):  # fast-forward tape whir
    k = tt(d); F(bp(noise(d), 1500, 6000) * .4 + .5 * np.sin(2 * np.pi * np.cumsum(900 + 1400 * k / d) / SR), t, .2, g, .05)
def wind(t, d=2.6, g=.1): F(lp(bp(noise(d), 200, 1400), 900) * np.sin(np.pi * np.clip(tt(d) / d, 0, 1)), t, -.4, g, .3)
def crickets(t, d=1.2, g=.06):
    for j in range(int(d / .35)): F(np.sin(2 * np.pi * 4500 * tt(.12)) * (np.sin(2 * np.pi * 60 * tt(.12)) > 0) * ex(.12, 8), t + j * .35, .6, g, .2)
def post(t, g=.26): m.clang(t, g, .2); m.ding(t + .01, 1318, g * .7, .2)
CUES = [
 (0.0, 'stadium murmur', lambda t: m.crowd(t, 'cheer', 1.0, .07, 0)),
 (0.05, 'kick-off whistle', lambda t: ref_whistle(t, .45, .16)),
 (0.3, 'arteta clapping', lambda t: [m.clap(t + j * .22, .18) for j in range(5)]),
 (1.65, 'freeze: record scratch', lambda t: m.record_scratch(t, .22)),
 (3.15, 'hair grab: squeak + sweat drip', lambda t: (m.squeak(t, .2, -.3), m.pop(t + .3, .1, 1500, -.3))),
 (4.85, 'knee slide on wet grass', lambda t: (m.whoosh(t, .7, .24, False, .1), F(lp(noise(.9), 1200) * np.clip((.9 - tt(.9)) / .1, 0, 1), t + .05, 0, .15, .05))),
 (5.5, 'scream in his face: slide whistle', lambda t: m.slide_whistle(t, True, .4, .1, .2)),
 (7.05, 'frozen mid-celebration: squeak', lambda t: m.squeak(t, .22, -.2)),
 (7.1, 'dragged back: zip', lambda t: m.zip(t, .14, False)),
 (9.5, 'fist pump: crowd clap rhythm', lambda t: [m.clap(t + j * .3, .14) for j in range(5)]),
 (9.65, 'mourinho checks his watch: tick tock', lambda t: [m.tick(t + j * .35, j % 2 == 0, .12) for j in range(4)]),
 (11.55, 'knees thud on the grass', lambda t: (m.thud(t + .15, .4), m.sub_boom(t + .17, .18))),
 (11.9, 'sad trombone', lambda t: m.fail_horn(t, .13)),
 (13.3, 'half-time whistle', lambda t: (ref_whistle(t, .25, .16), ref_whistle(t + .35, .5, .16))),
 (14.3, 'fast-forward tape whir', lambda t: ff_whir(t, 1.0, .09)),
 (14.4, 'wind + tumbleweed', lambda t: wind(t, 2.6, .1)),
 (14.9, 'crickets', lambda t: crickets(t, 1.0, .06)),
 (15.4, 'woodwork DING one', lambda t: post(t, .26)),
 (15.45, 'home crowd ooh', lambda t: m.crowd(t, 'gasp', .8, .13, 0)),
 (16.4, 'woodwork DING two', lambda t: post(t, .26)),
 (16.45, 'home crowd ooh again', lambda t: m.crowd(t, 'gasp', .8, .13, 0)),
 (15.95, 'back down: bonk', lambda t: m.bonk(t, .18, -.2)),
 (16.85, 'back down again: bonk', lambda t: m.bonk(t, .16, -.2)),
 (17.6, 'full-time whistle', lambda t: (ref_whistle(t, .25, .17), ref_whistle(t + .32, .25, .17), ref_whistle(t + .64, .7, .17))),
 (18.3, 'handshake smack', lambda t: m.smack(t, .3)),
 (18.5, 'away fans laugh', lambda t: m.crowd(t, 'laugh', 1.2, .09, .5)),
 (19.85, 'six reveal: sub boom', lambda t: m.sub_boom(t, .3)),
 (20.0, 'confetti sparkle', lambda t: m.sparkle(t, 1.0, .08)),
]
CUES += [  # the HOOK on Real's four goals (one note higher per finger), the run on the six; crowd per goal
 (T['G1'] + .15, 'HOOK count one', lambda t: hook(t, 1)), (T['G1'] + .02, 'emirates groan', lambda t: quiet(t)),
 (T['G2'] + .15, 'HOOK count two', lambda t: hook(t, 2)), (T['G2'] + .02, 'emirates groan', lambda t: quiet(t)),
 (T['G3'] + .15, 'HOOK count three', lambda t: hook(t, 3)), (T['G3'] + .02, 'emirates groan', lambda t: quiet(t)),
 (T['G4'] + .15, 'HOOK count four', lambda t: hook(t, 4)), (T['G4'] + .02, 'emirates groan', lambda t: quiet(t)),
 (T['A1'], 'home roar + air horns', lambda t: home_roar(t, .22)), (T['A2'], 'home roar + air horns', lambda t: home_roar(t, .2)),
 (T['SIX'], 'HOOK six: full run + ching ching', lambda t: ([bell(t + j * .09, n, .9, .2) for j, n in enumerate(NOTES)], ching(t + .4, .2), ching(t + .55, .2))),
]
VOICE_LINES = [(T['G2'] + .45, "No, no, no!", 'am_michael', 1.1, T['A1'] - .1),
               (T['CRAZY'], "Crazy.", 'bm_lewis', 1.0, T['A2'] - .2),
               (T['A2'] + .35, "Come on!", 'am_michael', 1.0, T['G4'] - .3),
               (T['SHAKE'] - .1, "Congratulations.", 'am_michael', 1.0, T['SIX'] - .1)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(.04, T["G1"] + .15, "Six goals. One half.", 1.0),
        (T['SIX'] + .1, T['Q'] + .2, "Six from six.", 1.0),
        (T['Q'] + .25, D - .9, "Genius, or meltdown?", 1.0)]
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25) if x > sp]:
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
VENV = {'music': voice_env(14), 'drums': voice_env(13), 'bass': voice_env(12), 'fx': voice_env(12), 'vox': voice_env(12)}
class Desk63(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk63(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .8
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.room('fx', 'stadium', .1)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep63-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
