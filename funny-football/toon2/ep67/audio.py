"""Ep67 "16 YEARS FOR ONE CUP" sound. Music: music.py 'orchestral' at 100 BPM, D major: a sports-film score.
HOOK "the call": a horn call that tries to finish its phrase every World Cup and gets cut off one note later each time
(2006: 2 notes then a record scratch, 2010: 2 notes then a fail horn, 2014: 3 notes then a glass clang, 2018: a rocket steals it,
2022: the full 4-note fanfare with timpani). Voices: generic Kokoro voices only, never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
from vox2 import Voice
# ---------- timeline (copy of `const T` in scene.html)
T = dict(HOOK=0, Y06=2.8, GOAL06=3.5, BENCH06=5.0, Y10=7.4, SCORE10=8.9, Y14=10.6, REACH14=11.5, GOTZE=12.6, STARE14=13.3, WALK14=14.7,
         Y18=16.4, ROCKET=17.1, OUT18=18.0, Y22=19.6, SAUDI=19.9, LAST=21.2, FINAL=22.4, PENS=23.8, WIN=25.2, HUG=25.9, LIFT=27.4, Q=29.6, END=34.0)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=67); r = np.random.default_rng(67067)
# =====================================================================  MUSIC: orchestral, D major, 100 BPM
song = Song('orchestral', bpm=100, key='D', minor=False, seed=6707).form([('intro', 2), ('verse', 4), ('break', 4), ('drop', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
G = [(0, .9), (T['BENCH06'], .25), (T['Y10'], .7), (T['SCORE10'], .2), (T['Y14'], .8), (T['GOTZE'], .0), (T['STARE14'], .2), (T['Y18'], .7), (T['OUT18'], .15),
     (T['Y22'], .3), (T['LAST'], .2), (T['FINAL'], .6), (T['PENS'], .15), (T['WIN'] - .05, .15), (T['WIN'], 1.0), (T['Q'], .7), (D - .3, .6), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def horn_note(t, note, d=.32, g=.16):   # french-horn-ish: saw + square, low-passed, soft attack, vibrato
    k = tt(d); f = mtof(note) * (1 + .004 * np.sin(2 * np.pi * 5.5 * k)); ph = np.cumsum(f) / SR
    x = .6 * (2 * (ph % 1) - 1) + .4 * np.sign(np.sin(2 * np.pi * ph)); x = lp(x, 1800)
    F(x * np.clip(k / .04, 0, 1) * np.clip((d - k) / .06, 0, 1), t, 0, g, .3)
CALL = [62, 66, 69, 74]                  # D F# A D: the call
def call(t, n, g=.16, step=.3):
    for i in range(n): horn_note(t + i * step, CALL[i], .45 if i == n - 1 and n == 4 else .3, g)
def heartbeat(t, n=3, g=.3):
    for i in range(n): m.thump(t + i * .55, g); m.thump(t + i * .55 + .16, g * .7)
def rocket_fx(t, d=1.0, g=.2): k = tt(d); F(bp(noise(d), 300, 3000) * np.clip(k / .05, 0, 1) * np.exp(-k * 1.5), t, 0, g, .2)
CUES = [
 (0.0, 'HOOK call: cut', lambda t: call(t, 2)),
 (0.02, 'hook: sub boom', lambda t: m.sub_boom(t, .3)),
 (0.1, 'run: whoosh', lambda t: m.whoosh(t, .3, .12, True, .3)),
 (1.9, 'tease: slide whistle', lambda t: m.slide_whistle(t, True, .4, .12)),
 (T['Y06'] + .05, 'passport stamp: thump', lambda t: [m.thump(t + d, .25) for d in (.2, 1.0 * 0)] ),
 (T['Y06'], 'year: timpani', lambda t: m.timpani(t, 73, .3)),
 (T['Y06'] + .45, 'kick: thwack', lambda t: m.smack(t, .45)),
 (T['GOAL06'], 'goal: crowd cheer', lambda t: m.crowd(t, 'cheer', 1.4, .22)),
 (T['GOAL06'] + .05, 'HOOK call: 2 notes', lambda t: call(t, 2, .15)),
 (T['BENCH06'], 'bench: record scratch', lambda t: m.record_scratch(t, .25)),
 (T['BENCH06'] + .3, 'bench: cry', lambda t: m.put(m.vox, Voice('generic_m', ep=67, var=2).cry('whimper', 1.2), t, .25, -.3, .08)),
 (T['Y10'], 'year 2010: timpani', lambda t: m.timpani(t, 69, .3)),
 (T['Y10'] + .1, 'HOOK call 2010', lambda t: call(t, 2, .15)),
 (T['Y10'] + .5, 'vuvuzela: honk', lambda t: m.honk(t, .14)),
 (T['SCORE10'], 'zero-four: fail horn', lambda t: m.fail_horn(t, .2)),
 (T['SCORE10'] + .2, 'tongue: squeak', lambda t: m.squeak(t, .14)),
 (T['SCORE10'] + .1, 'four goals: whooshes', lambda t: [m.whoosh(t + i * .28, .12, .1, i % 2 == 0, .4) for i in range(4)]),
 (T['OUT18'] + .8, 'close-up: zip', lambda t: m.zip(t, .1, False)),
 (T['HUG'] + .15, 'album: card flips', lambda t: [m.pop(t + i * .18, .12) for i in range(4)]),
 (T['HUG'] + .45, 'album: X marks', lambda t: [m.smack(t + i * .18, .1) for i in range(4)]),
 (T['WIN'] + .1, 'fireworks', lambda t: [m.boom(t + i * .45, .07) for i in range(6)]),
 (T['Y14'], 'year 2014: timpani', lambda t: m.timpani(t, 66, .32, .6)),
 (T['Y14'] + .1, 'HOOK call 2014: 3 notes', lambda t: call(t, 3, .16)),
 (T['REACH14'], 'reach: zip', lambda t: m.zip(t, .15, True)),
 (T['GOTZE'], '113 boom', lambda t: m.boom(t, .35)),
 (T['GOTZE'] + .35, 'glass box: clang', lambda t: m.clang(t, .3)),
 (T['STARE14'], 'stare: heartbeat', lambda t: heartbeat(t, 2, .25)),
 (T['WALK14'] + .2, 'golden ball: ding', lambda t: m.ding(t, 1568, .1, 0)),
 (T['Y18'], 'year 2018: timpani', lambda t: m.timpani(t, 64, .3)),
 (T['Y18'] + .1, 'HOOK call 2018', lambda t: call(t, 2, .15)),
 (T['ROCKET'], 'rocket: launch', lambda t: rocket_fx(t)),
 (T['ROCKET'] + .05, 'rocket: slide whistle up', lambda t: m.slide_whistle(t, True, .9, .12)),
 (T['OUT18'], 'out: thud', lambda t: m.thud(t, .35)),
 (T['OUT18'] + .2, 'out 2018: wahwah', lambda t: m.wahwah(t, .16)),
 (T['SAUDI'], 'saudi: sub boom', lambda t: m.sub_boom(t, .32)),
 (T['SAUDI'] + .25, 'laugh', lambda t: m.put(m.vox, Voice('generic_f', ep=67, var=3).laugh('giggle', 1.2), t, .3, .3, .06)),
 (T['SAUDI'] + .3, 'crowd gasp', lambda t: m.crowd(t, 'gasp', 1.0, .14)),
 (T['LAST'] + .1, 'last chance: timpani roll', lambda t: m.timpani(t, 62, .3, 1.0)),
 (T['FINAL'], 'final: whoosh', lambda t: m.whoosh(t, .35, .14, False, 0)),
 (T['PENS'], 'pens: heartbeat', lambda t: heartbeat(t, 3, .32)),
 (T['PENS'] + .2, 'pens: kick bonks', lambda t: [m.smack(t + i * .17, .22) for i in range(7)]),
 (T['WIN'] - .1, 'win: timpani', lambda t: m.timpani(t, 62, .45)),
 (T['WIN'], 'HOOK call: full fanfare', lambda t: call(t, 4, .2, .26)),
 (T['WIN'] + .02, 'win: crowd cheer', lambda t: m.crowd(t, 'cheer', 3.0, .3)),
 (T['WIN'] + .1, 'win: sparkle', lambda t: m.sparkle(t, 1.0, .1)),
 (T['HUG'], 'hug: cry', lambda t: m.put(m.vox, m.v('generic_m').cry('sob', 1.4), t, .22, -.2, .08)),
 (T['LIFT'], 'lift: xylo rise', lambda t: m.xylo_rise(t, .12)),
 (T['LIFT'] + .05, 'lift: boom', lambda t: m.boom(t, .25)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .35, .12, False, 0)),
 (T['Q'] + .9, 'vote: pop', lambda t: m.pop(t, .2)),
 (T['Q'] + 1.1, 'vote 2: cowbell', lambda t: m.cowbell(t, .1)),
]
# One commentator through the whole video (owner 23 Dec: "voice bình luận cần xuyên suốt"): a line on every beat, generic Kokoro voice.
VOICE_LINES = []; VOICE_END = {}
NARR = [
        (0.15, 2.7, "Sixteen years chasing one cup.", 1.0),
        (2.75, 4.9, "Two thousand six, a goal at eighteen!", 1.0),
        (4.95, 7.25, "Then penalties, and he never came on.", 1.0),
        (7.3, 8.9, "Twenty ten, South Africa.", 1.0),
        (8.95, 10.55, "Zero goals, out!", 1.0),
        (10.6, 12.7, "Brazil, the final, one goal away.", 1.0),
        (12.75, 14.65, "Minute one thirteen, gone.", 1.0),
        (14.7, 16.4, "Golden Ball, no cup.", 1.0),
        (16.45, 18.05, "Russia, the cup flew off.", 1.0),
        (18.1, 19.6, "France, out again.", 1.0),
        (19.55, 21.4, "Qatar, Saudi Arabia win!", 1.0),
        (21.45, 22.35, "Last chance.", 1.0),
        (22.4, 23.7, "Final, three all!", 1.0),
        (23.72, 25.2, "Penalties, last kick.", 1.0),
        (25.25, 26.75, "Champions of the world!", 1.0),
        (26.8, 28.45, "Every heartbreak, paid back.", 1.0),
        (28.5, 29.9, "Finally!", 1.0),
        (29.95, 31.45, "Worth sixteen years?", 1.0),
        (31.5, 33.75, "Or did twenty fourteen hurt more?", 1.0)]
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3) if x > sp]:
        x = say(line, voice, s_); nz_ = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz_[0] - 400): nt[-1] + 900].copy(); x[-900:] *= np.linspace(1, 0, 900)
        if t0 + len(x) / SR <= tmax - .03: break
    assert t0 + len(x) / SR <= tmax, (line, round(len(x) / SR, 2), tmax)
    print(f'{voice} @{t0}: speed {s_}, {len(x) / SR:.2f} s, ends {t0 + len(x) / SR:.2f} (max {tmax})  "{line}"'); return x
NX = []
for t0, tmax, line, sp in NARR:
    NX.append((t0, fit_line(t0, tmax, line, 'bm_george', sp))); CUES.append((t0, 'narrator ' + ' '.join(line.lower().split()[:2]), None))
# narration level for the scene's LIVE pill (30 per second)
_env = np.zeros(int(D * 30) + 1)
for t0, x in NX:
    for j in range(int(len(x) / SR * 30)):
        seg = x[int(j * SR / 30): int((j + 1) * SR / 30)]
        if len(seg): _env[int(t0 * 30) + j] = max(_env[int(t0 * 30) + j], min(1.0, float(np.sqrt(np.mean(seg ** 2))) * 6))
open(os.path.join(H, 'vox_env.js'), 'w').write('window.VOX=[' + ','.join(f'{v:.2f}' for v in _env) + '];\n')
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
class Desk67(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk67(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .8
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.room('fx', 'hall', .14)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep67-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
