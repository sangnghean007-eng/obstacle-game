"""Ep65 "EVEN THE GHOSTS LEFT" sound. Music: music.py 'orchestral' at 100 BPM, A minor (strings, brass, timpani): a haunted Christmas night.
HOOK: a music-box "Jingle Bells" phrase (public domain) in a minor-key setting, on the room, each table drop, the lonely bed and the question.
Ghost: wailing whoosh, chain clanks; tables: glow shimmer + crest thuds; the chain: six link clanks (a ding for the win), a crunch on the bite;
1936: an old gramophone crackle; terror: scream + record scratch; flight: whoosh + wall crash + dust; clock: deep dongs.
Voices: generic Kokoro voices only. Never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(HOOK=0, SCREAM=.9, ROOM=2.0, PL=3.0, DROP1=3.6, UCL=5.2, DROP2=5.8, REACT=7.2, CHAIN=8.2, BITE=11.6, CAL=13.0,
         TURN=16.2, PALE=16.9, TERROR=17.8, FLEE=18.7, WALLHIT=19.2, ALONE=20.0, CLOCK=23.6, Q=24.6, END=28.6)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=65); r = np.random.default_rng(65065)
# =====================================================================  MUSIC: noir jazz (1930s cartoon reel), A minor, 100 BPM, through a gramophone
song = Song('noirjazz', bpm=100, key='A', minor=True, seed=6536).form([('intro', 2), ('drop', 6), ('break', 4), ('drop', 4), ('outro', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
G = [(0, .9), (T['SCREAM'], 1.0), (T['ROOM'], .45), (T['PL'], .7), (T['REACT'], .4), (T['CHAIN'], .8), (T['CAL'] - .05, .8), (T['CAL'], .35),
     (T['TURN'], .3), (T['PALE'], .15), (T['TERROR'], 1.0), (T['ALONE'] - .05, 1.0), (T['ALONE'], .0), (T['CLOCK'] - .05, 0), (T['CLOCK'], .3), (T['Q'], .55), (D - .3, .5), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
old = ((k_ >= T['CAL']) & (k_ < T['TURN'])).astype(float)
for k in stems:
    stems[k] *= gate
    stems[k] = bp(stems[k], 180, 5200) * (1 - old) + bp(stems[k], 400, 2800) * old      # the whole reel is an old print; 1936 is narrower still
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def mbox(t, note, d=.7, g=.16, pan=.2):   # music-box tine
    f = mtof(note); F(sum(a * np.sin(2 * np.pi * f * mm * tt(d)) for mm, a in [(1, 1), (4.2, .3), (9.5, .08)]) * ex(d, 5) * np.clip(tt(d) / .002, 0, 1), t, pan, g, .35)
JINGLE = [(0, 76), (1, 76), (2, 76), (4, 76), (5, 76), (6, 76), (8, 76), (9, 79), (10, 72), (11, 74), (12, 76)]   # E E E · E E E · E G C D E
def hook(t, g=.16, step=.12, n=11, sad=0):
    for i, (b, note) in enumerate(JINGLE[:n]): mbox(t + b * step * (1 + sad * i * .04), note - (1 if sad and note == 76 and i > 7 else 0), .8, g)
def wail(t, d=.9, g=.14, up=True):   # ghost wail: wobbling sine glide + breath
    k = tt(d); f = (300 + 500 * (k / d)) if up else (800 - 450 * (k / d)); f = f * (1 + .03 * np.sin(2 * np.pi * 6 * k))
    F((np.sin(2 * np.pi * np.cumsum(f) / SR) * .7 + .3 * bp(noise(d), 500, 3000)) * np.sin(np.pi * k / d), t, -.2, g, .45)
def clank(t, g=.16, pan=0, f=900):
    x = sum(np.sin(2 * np.pi * f * mm * tt(.4)) * a for mm, a in [(1, 1), (2.76, .6), (5.4, .3)]) * ex(.4, 14) + .4 * hp(noise(.4), 3000) * ex(.4, 40); F(x, t, pan, g, .2)
def chain_rattle(t, n=6, g=.1): [clank(t + j * .07 + .02 * r.random(), g * (.6 + .4 * r.random()), .3 * np.sin(j), 700 + 400 * r.random()) for j in range(n)]
def crunch(t, g=.35): F(bp(noise(.35), 800, 6000) * ex(.35, 9) * (1 + np.sign(np.sin(2 * np.pi * 37 * tt(.35)))) * .5, t, 0, g, .1)
def dong(t, g=.32):   # grandfather clock
    f = 110; x = sum(np.sin(2 * np.pi * f * mm * tt(2.2)) * a for mm, a in [(1, 1), (2.0, .5), (2.4, .35), (3.0, .2), (4.2, .1)]) * ex(2.2, 1.6) * np.clip(tt(2.2) / .004, 0, 1); F(x, t, -.3, g, .5)
def crackle(t, d, g=.05): x = np.zeros(len(tt(d))); idx = r.integers(0, len(x), int(d * 90)); x[idx] = r.standard_normal(len(idx)); F(hp(x, 1500) + .15 * lp(noise(d), 300), t, 0, g, .05)
def shimmer(t, d=.6, g=.08): k = tt(d); F(sum(np.sin(2 * np.pi * f * k) for f in (1760, 2217, 2637)) * np.sin(np.pi * k / d) * (1 + np.sin(2 * np.pi * 9 * k)) * .3, t, .3, g, .5)
def wallcrash(t, g=.4): F(lp(noise(.9), 1800) * ex(.9, 4), t, .5, g, .2); m.thud(t, .35)
def tick_tock(t, n, g=.07): [m.tick(t + j * .5, j % 2 == 0, g) for j in range(n)]
CUES = [
 (0.0, 'ghost lunge: wail', lambda t: wail(t, .85, .16, True)),
 (0.02, 'hook: sub boom', lambda t: m.sub_boom(t, .3)),
 (0.05, 'chain rattle', lambda t: chain_rattle(t, 6, .09)),
 (T['SCREAM'], 'scream sting: record scratch', lambda t: m.record_scratch(t, .2)),
 (T['SCREAM'] + .02, 'bed jolt: thud', lambda t: m.thud(t, .3)),
 (T['ROOM'], 'whoosh to the room', lambda t: m.whoosh(t, .4, .16, True, 0)),
 (T['ROOM'] + .1, 'HOOK jingle: room', lambda t: hook(t, .15, .1, 7)),
 (T['ROOM'] + .4, 'clock tick-tock', lambda t: tick_tock(t, 2, .07)),
 (T['PL'], 'table glows: shimmer', lambda t: shimmer(t, .7, .09)),
 (T['DROP1'] - .45, 'crest falls: slide whistle', lambda t: m.slide_whistle(t, False, .45, .12, .3)),
 (T['DROP1'], 'crest lands: thud + clang', lambda t: (m.thud(t, .4), m.clang(t + .02, .18, .3))),
 (T['DROP1'] + .15, 'HOOK jingle: 20th', lambda t: hook(t, .14, .1, 7)),
 (T['UCL'], 'whoosh: second table', lambda t: m.whoosh(t, .3, .14, False, -.2)),
 (T['UCL'] + .05, 'second shimmer', lambda t: shimmer(t, .6, .08)),
 (T['DROP2'] - .45, 'crest falls again: slide whistle', lambda t: m.slide_whistle(t, False, .45, .12, -.3)),
 (T['DROP2'], 'crest lands: thud + clang', lambda t: (m.thud(t, .42), m.clang(t + .02, .2, -.3))),
 (T['DROP2'] + .12, 'ghost laughs: kazoo', lambda t: m.kazoo(t, ['A4', 'G4', 'A4', 'G4'], .09, .1, .3)),
 (T['DROP2'] + .6, 'HOOK jingle: and 20th', lambda t: hook(t, .14, .1, 7)),
 (T['REACT'], 'look up: spring', lambda t: m.spring(t, .12)),
 (T['REACT'] + .35, 'glow rings: shimmer', lambda t: shimmer(t, .8, .06)),
 (T['CHAIN'], 'chain rattle', lambda t: chain_rattle(t, 8, .1)),
 (T['BITE'], 'bite: crunch', lambda t: crunch(t, .35)),
 (T['BITE'] + .2, 'win gone: fail horn', lambda t: m.fail_horn(t, .13)),
 (T['BITE'] + .4, 'facepalm: smack', lambda t: m.smack(t, .2, -.3)),
 (T['CAL'], 'into 1936: crackle', lambda t: crackle(t, T['TURN'] - T['CAL'], .05)),
 (T['CAL'] + .05, 'calendar pops: cork', lambda t: m.cork(t, .16)),
 (T['CAL'] + .9, 'circle the 25th: squeak', lambda t: m.squeak(t, .1, .2)),
 (T['CAL'] + 1.6, 'tear: wahwah', lambda t: m.wahwah(t, .08)),
 (T['TURN'], 'ghost turns: whoosh', lambda t: m.whoosh(t, .3, .12, False, .2)),
 (T['TURN'] + .15, 'hmm: timpani', lambda t: m.timpani(t, 80, .3)),
 (T['PALE'], 'ghost pales: xylo fall', lambda t: m.xylo_fall(t, .12)),
 (T['TERROR'], 'terror: wail down', lambda t: wail(t, .8, .2, False)),
 (T['TERROR'] + .02, 'terror: record scratch', lambda t: m.record_scratch(t, .16)),
 (T['FLEE'], 'flight: whoosh', lambda t: m.whoosh(t, .45, .2, True, .4)),
 (T['FLEE'] + .1, 'flight: chain rattle', lambda t: chain_rattle(t, 5, .07)),
 (T['WALLHIT'], 'wall crash', lambda t: wallcrash(t, .38)),
 (T['WALLHIT'] + .25, 'plaster: pops', lambda t: [m.pop(t + j * .09, .06, 500 + 200 * j, .4) for j in range(4)]),
 (T['ALONE'] + .3, 'HOOK jingle: alone, slower', lambda t: hook(t, .16, .17, 11, 1)),
 (T['ALONE'] + 2.6, 'lonely tick-tock', lambda t: tick_tock(t, 2, .06)),
 (T['CLOCK'], 'clock: dong', lambda t: dong(t, .32)),
 (T['CLOCK'] + .45, 'clock: dong 2', lambda t: dong(t, .26)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .3, .14, False, 0)),
 (T['Q'] + .2, 'question ding', lambda t: m.ding(t, 1318, .14, 0)),
 (T['Q'] + .5, 'HOOK jingle: question', lambda t: hook(t, .15, .11, 11)),
 (T['Q'] + 1.7, 'eyes in the hole: sparkle', lambda t: m.sparkle(t, .5, .06)),
]
CUES += [(T['CHAIN'] + .35 + i * .45, 'link pops: ' + ('ding (the win)' if i == 3 else 'clank'), (lambda t: m.ding(t, 1568, .14, 0)) if i == 3 else (lambda t: clank(t, .14, 0, 820)))
         for i in range(6)]
CUES += [(0.0, 'film crackle', lambda t: crackle(t, D, .035)), (0.0, 'projector whirr', lambda t: F(bp(noise(D), 600, 2400) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 18 * tt(D)))) * .25, t, 0, .03, 0))]
CUES += [(T['DROP1'] + 1.15, 'laugh', lambda t: m.put(m.vox, m.v('generic_m').laugh('snicker', .7), t, .35, .3, .06)), (T['ROOM'] + .3, 'ghost float wail', lambda t: wail(t, .7, .07, True)), (T['FLEE'] + .55, 'face: grimace pop', lambda t: m.pop(t, .1, 700, -.3))]
VOICE_LINES = [(0.05, "Twenty!", 'am_onyx', 1.0, T['SCREAM'] - .02),
               (T['DROP1'] + .2, "Twentieth!", 'am_onyx', 1.0, T['UCL'] - .1),
               (T['DROP2'] + .05, "Twentieth. Again!", 'am_onyx', 1.0, T['REACT'] + .05),
               (T['PALE'] + .1, "Oh no.", 'am_onyx', 1.0, T['TERROR'] - .05)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['ROOM'] + .05, T['DROP1'] + .15, "December the twentieth.", 1.0),
        (T['CHAIN'] + .1, T['BITE'] - .4, "Five defeats in six.", 1.0),
        (T['CAL'] + .1, T['TURN'] - .05, "Bottom at Christmas. First time since nineteen thirty-six.", 1.0),
        (T['ALONE'] + .5, T['CLOCK'] - .4, "Even the ghosts left.", .95),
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
d.room('fx', 'room', .12)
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
