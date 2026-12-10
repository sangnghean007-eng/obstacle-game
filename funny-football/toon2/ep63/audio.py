"""Ep63 v3 "THE RUN" sound. Music: music.py 'surf' at 164 BPM, A minor (driving drums, organ, plucked bass, twangy lead): the chase.
It halves into a heartbeat for the slow-mo chop, cuts to silence for the strike, and comes back full on the net.
HOOK: THE BURST, a rising zip + three bright notes (A5, C6, E6) on every big step: the race starts, the shirt snaps, the net, the 78.
Footsteps tick under the race; the shirt stretches like rubber and snaps; Konsa's slide scrapes the turf, a bonk and the away end laughs;
left-foot smack, the ball whistles, net swish, sub boom. Voices: generic Kokoro voices only (narrator + three short lines). Never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(COLD=0, REW=1.25, MAP=1.8, LONG=2.9, RACE=4.4, TUG=6.5, SNAP=7.8, CHOP=9.8, PLANT=10.6, SLIDE=10.9, CUT=11.5, DAZED=12.4,
         SHOT=13.8, KICK=14.65, NET=15.15, CALMA=17.4, REC=20.2, CRAZY=23.0, Q=24.2, END=27.5)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=63); r = np.random.default_rng(63363)
# =====================================================================  MUSIC: surf, A minor, 164 BPM
song = Song('surf', bpm=164, key='A', minor=True, seed=6373).form([('intro', 2), ('drop', 8), ('break', 4), ('drop', 8), ('outro', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# freeze at the start (quiet), map builds, race full, the tug drags it down, snap surges; slow-mo = low; silence on the strike; full on the net
G = [(0, .15), (T['REW'], .15), (T['MAP'], .55), (T['RACE'] - .05, .6), (T['RACE'], 1.0), (T['TUG'], .55), (T['SNAP'] - .02, .55), (T['SNAP'], 1.05),
     (T['CHOP'] - .05, 1.0), (T['CHOP'], .22), (T['SHOT'] - .05, .22), (T['SHOT'], .55), (T['KICK'] - .05, .55), (T['KICK'], 0), (T['NET'] - .02, 0), (T['NET'], 1.05),
     (T['CALMA'], .8), (T['REC'], .7), (T['Q'], .75), (D - .3, .7), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
slow = ((k_ >= T['CHOP']) & (k_ < T['SHOT'])).astype(float)
for k in stems:
    stems[k] *= gate
    if k != 'bass': stems[k] = stems[k] * (1 - slow) + lp(stems[k], 700) * slow       # muffled under the slow-mo
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def bell(t, note, d=.6, g=.2, pan=.3):
    f = mtof(note); F(sum(a * np.sin(2 * np.pi * f * mm * tt(d)) for mm, a in [(1, 1), (2.0, .25), (3.0, .12)]) * ex(d, 6) * np.clip(tt(d) / .003, 0, 1), t, pan, g, .25)
def hook(t, g=.22):  # HOOK: THE BURST, zip up + A5 C6 E6
    m.zip(t, g * .7, True); [bell(t + .08 + j * .08, n, .5, g) for j, n in enumerate((81, 84, 88))]
def step(t, g=.12, pan=0): F(lp(noise(.05), 900) * ex(.05, 60) + .6 * np.sin(2 * np.pi * 70 * tt(.05)) * ex(.05, 50), t, pan, g, .05)
def stretch(t, d=1.25, g=.16):  # rubber shirt stretching: rising detuned creak
    k = tt(d); f = 180 + 520 * (k / d) ** 1.6; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + .5 * np.sin(2 * np.pi * 23 * k)); F(bp(x, 150, 2500) * np.clip(k / .05, 0, 1), t, -.2, g, .1)
def turf(t, d=1.0, g=.16): F(bp(noise(d), 300, 3000) * np.clip((d - tt(d)) / .3, 0, 1) * np.clip(tt(d) / .05, 0, 1), t, -.3, g, .1)
def heartbeat(t, n=4, g=.3):
    for j in range(n): m.thump(t + j * .8, g); m.thump(t + j * .8 + .22, g * .7)
def rewind(t, d=.55, g=.1): k = tt(d); F(bp(noise(d), 1200, 6000) * .3 + .5 * np.sin(2 * np.pi * np.cumsum(2400 - 1600 * k / d) / SR), t, .2, g, .05)
def swish(t, g=.22): F(hp(noise(.6), 1800) * ex(.6, 6), t, .4, g, .3)
def ballwhistle(t, d=.45, g=.1): k = tt(d); F(np.sin(2 * np.pi * np.cumsum(1800 - 900 * k / d) / SR) * np.sin(np.pi * k / d), t, .4, g, .1)
CUES = [
 (0.0, 'pause click', lambda t: m.tick(t, True, .18)),
 (0.06, 'freeze: record scratch', lambda t: m.record_scratch(t, .2)),
 (0.12, 'home crowd hush', lambda t: m.crowd(t, 'gasp', 1.0, .07, 0)),
 (T['REW'], 'rewind tape', lambda t: rewind(t)),
 (T['MAP'], 'whoosh to the map', lambda t: m.whoosh(t, .5, .2, True, 0)),
 (T['MAP'] + .08, 'short corner tap', lambda t: m.pop(t, .12, 900, .5)),
 (T['MAP'] + .45, 'ball won: smack', lambda t: m.smack(t, .22, .3)),
 (T['MAP'] + .5, 'home groan', lambda t: m.crowd(t, 'groan', 1.0, .1, 0)),
 (T['MAP'] + 1.1, 'long ball whoosh', lambda t: m.whoosh(t, .8, .2, True, -.2)),
 (T['MAP'] + 1.85, 'controlled: thud', lambda t: m.thud(t, .3)),
 (T['MAP'] + 2.0, '1 v 1 sub boom', lambda t: m.sub_boom(t, .22)),
 (T['RACE'] + .05, 'away end roars', lambda t: m.crowd(t, 'cheer', 2.0, .12, .5)),
 (T['TUG'], 'shirt stretch', lambda t: stretch(t, T['SNAP'] - T['TUG'])),
 (T['TUG'] + .05, 'grab squeak', lambda t: m.squeak(t, .2, -.3)),
 (T['SNAP'], 'snap: cable twang + whip', lambda t: (m.cable_twang(t, .3), m.whip(t + .02, .3, .2))),
 (T['SNAP'] + .2, 'konsa wobble spring', lambda t: m.spring(t, .22)),
 (T['SNAP'] + 1.1, 'bye: zip', lambda t: m.zip(t, .16, True)),
 (T['CHOP'], 'slow-mo drop', lambda t: m.slide_whistle(t, False, .8, .14, 0)),
 (T['CHOP'] + .1, 'heartbeat', lambda t: heartbeat(t, 5, .28)),
 (T['PLANT'], 'plant: deep thud', lambda t: (m.thud(t, .45), m.sub_boom(t + .02, .15))),
 (T['SLIDE'] - .3, 'turf slide scrape', lambda t: turf(t, 1.1, .18)),
 (T['CUT'], 'the chop whoosh', lambda t: m.whoosh(t, .6, .26, False, .3)),
 (T['CUT'] + .45, 'konsa hits the floor: bonk', lambda t: (m.bonk(t, .3, -.3), m.thud(t + .05, .3))),
 (T['DAZED'], 'dizzy birdies', lambda t: m.xylo(t, ['E6', 'C6', 'E6', 'C6', 'G6'], .1, .12, -.3)),
 (T['DAZED'] + .1, 'away fans laugh', lambda t: m.crowd(t, 'laugh', 1.3, .13, .4)),
 (T['SHOT'], 'crowd rising', lambda t: m.crowd(t, 'gasp', 1.0, .09, 0)),
 (T['KICK'], 'left-foot strike: smack', lambda t: m.smack(t, .55, -.3)),
 (T['KICK'] + .05, 'ball whistles', lambda t: ballwhistle(t, T['NET'] - T['KICK'] - .05)),
 (T['KICK'] + .3, 'raya dive whoosh', lambda t: m.whoosh(t, .4, .16, False, .4)),
 (T['NET'] - .14, 'cut to the net cam: whoosh', lambda t: m.whoosh(t, .16, .16, True, .3)),
 (T['NET'] + .02, 'net strings stretch', lambda t: m.zip(t, .1, False)),
 (T['NET'], 'net swish', lambda t: swish(t)),
 (T['NET'] + .73, 'cut back: whoosh', lambda t: m.whoosh(t, .18, .14, False, -.3)),
 (T['NET'], 'goal: sub boom', lambda t: m.sub_boom(t + .01, .4)),
 (T['NET'] + .05, 'away end goes wild', lambda t: (m.crowd(t, 'cheer', 2.2, .2, .4), m.honk(t + .3, .1))),
 (T['NET'] + .1, 'home end groans', lambda t: m.crowd(t, 'groan', 1.4, .1, -.4)),
 (T['NET'] + .35, 'raya lands: thud', lambda t: m.thud(t, .28)),
 (T['NET'] + 1.3, 'fist on the grass: thump', lambda t: (m.thump(t, .3), m.thump(t + .3, .25))),
 (T['CALMA'], 'calma: sparkle', lambda t: m.sparkle(t, 1.2, .1)),
 (T['CALMA'] + .2, 'away fans chant', lambda t: m.crowd(t, 'cheer', 2.4, .1, .3)),
 (T['REC'] + .15, 'counter ticks', lambda t: [m.tick(t + j * .105, j % 2 == 0, .12) for j in range(8)]),
 (T['REC'] + 1.05, 'stamp: clang', lambda t: m.clang(t, .28, 0)),
 (T['CRAZY'], 'mourinho pops in: pop', lambda t: m.pop(t, .16, 700, .4)),
 (T['Q'], 'path draws: xylo rise', lambda t: m.xylo_rise(t, .12)),
 (T['Q'] + .6, 'question ding', lambda t: m.ding(t, 1318, .16, 0)),
]
CUES += [(T['RACE'] + .2 + j * .23, 'footsteps', (lambda t: step(t, .1, .1))) for j in range(int((T['CHOP'] - T['RACE'] - .4) / .23))]
CUES += [(T['RACE'], 'HOOK burst: race', lambda t: hook(t)), (T['SNAP'] + .05, 'HOOK burst: snap', lambda t: hook(t, .2)),
         (T['NET'] + .15, 'HOOK burst: net', lambda t: hook(t, .24)), (T['REC'] + 1.0, 'HOOK burst: 78', lambda t: hook(t, .22))]
VOICE_LINES = [(T['TUG'] + .15, "Come back here!", 'am_michael', 1.0, T['SNAP'] - .05),
               (T['CALMA'] + .4, "Calm down.", 'am_puck', 1.0, T['CALMA'] + 1.9),
               (T['CRAZY'] + .25, "Crazy.", 'bm_lewis', 1.0, T['Q'] - .3)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(.05, T['REW'] + .25, "Watch the defender.", 1.0),
        (T['REC'] + .2, T['CRAZY'] - .05, "Seventy-eight. Messi had seventy-seven.", 1.0),
        (T['Q'] + .35, D - .8, "Best solo goal this season?", 1.0)]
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
