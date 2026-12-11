"""Ep64 "THE LONG WAY ROUND" sound. Music: music.py 'latin' at 124 BPM, E minor (congas, rim, piano montuno, brass): a Spanish cup final.
It drops to a tick-tock under the GPS gag, goes full for the race, ducks to a heartbeat while Bartra looks around, cuts to silence for the poke,
and comes back full on the net. HOOK: THE ROUTE, a GPS chime (two rising notes) + a brass stab, on every route beat: the map, off the pitch,
route found, the net, route complete. Bump: smack + thud; the ball boy and the TV camera duck with pops and a crash; Bartra's "?" boings;
toe-poke tap, ball rolls, net swish, sub boom. Voices: generic Kokoro voices only. Never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(COLD=0, REW=1.3, MAP=1.85, GPS=2.5, RACE=3.4, KNOCK=4.8, BUMP=5.1, OFF=5.55, WALL=5.85, SCENIC=7.5, GRIN=8.85, BACK=9.4, LOST=10.4, TIRED=11.5,
         SHOT=12.7, RUSH=13.0, SPREAD=13.6, POKE=14.55, NET=15.45, CELE=17.1, SCREAM=18.1, REV=19.9, STILL=22.1, LOCK=23.3, Q=25.1, END=28.9)
def _eio(k): k = min(1, max(0, k)); return k * k * (3 - 2 * k)
TPASS = next(T['POKE'] + i * .002 for i in range(2000) if _eio((i * .002) / (T['NET'] - T['POKE'])) >= (-2.8 + 5.0) / (1.85 + 5.0))
NC0, NC1 = T['NET'] - .62, T['NET'] + .85
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=64); r = np.random.default_rng(64464)
# =====================================================================  MUSIC: latin, E minor, 124 BPM
song = Song('latin', bpm=124, key='E', minor=True, seed=6481).form([('intro', 2), ('drop', 8), ('break', 4), ('drop', 8), ('outro', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
G = [(0, .15), (T['REW'], .15), (T['MAP'], .5), (T['GPS'], .35), (T['RACE'] - .05, .4), (T['RACE'], 1.0), (T['BUMP'], .6), (T['OFF'], 1.05), 
     (T['LOST'] - .05, 1.0), (T['LOST'], .3), (T['SHOT'] - .05, .3), (T['SHOT'], .6), (T['SPREAD'], .6), (T['SPREAD'] + .15, .1), (T['POKE'] - .05, .1), (T['POKE'], 0), (T['NET'] - .02, 0), (T['NET'], 1.05),
     (T['CELE'], .9), (T['REV'], .7), (T['STILL'], .5), (T['Q'], .75), (D - .3, .7), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
slow = ((k_ >= T['LOST']) & (k_ < T['SHOT'])).astype(float)
for k in stems:
    stems[k] *= gate
    if k != 'bass': stems[k] = stems[k] * (1 - slow) + lp(stems[k], 700) * slow       # muffled while Bartra looks around
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def bell(t, note, d=.6, g=.2, pan=.3):
    f = mtof(note); F(sum(a * np.sin(2 * np.pi * f * mm * tt(d)) for mm, a in [(1, 1), (2.0, .25), (3.0, .12)]) * ex(d, 6) * np.clip(tt(d) / .003, 0, 1), t, pan, g, .25)
def step(t, g=.12, pan=0): F(lp(noise(.05), 900) * ex(.05, 60) + .6 * np.sin(2 * np.pi * 70 * tt(.05)) * ex(.05, 50), t, pan, g, .05)
def stretch(t, d=1.25, g=.16):  # rubber shirt stretching: rising detuned creak
    k = tt(d); f = 180 + 520 * (k / d) ** 1.6; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + .5 * np.sin(2 * np.pi * 23 * k)); F(bp(x, 150, 2500) * np.clip(k / .05, 0, 1), t, -.2, g, .1)
def turf(t, d=1.0, g=.16): F(bp(noise(d), 300, 3000) * np.clip((d - tt(d)) / .3, 0, 1) * np.clip(tt(d) / .05, 0, 1), t, -.3, g, .1)
def heartbeat(t, n=4, g=.3):
    for j in range(n): m.thump(t + j * .8, g); m.thump(t + j * .8 + .22, g * .7)
def rewind(t, d=.55, g=.1): k = tt(d); F(bp(noise(d), 1200, 6000) * .3 + .5 * np.sin(2 * np.pi * np.cumsum(2400 - 1600 * k / d) / SR), t, .2, g, .05)
def swish(t, g=.22): F(hp(noise(.6), 1800) * ex(.6, 6), t, .4, g, .3)
def ballwhistle(t, d=.45, g=.1): k = tt(d); F(np.sin(2 * np.pi * np.cumsum(1800 - 900 * k / d) / SR) * np.sin(np.pi * k / d), t, .4, g, .1)
def hook(t, g=.22):  # HOOK: THE ROUTE, GPS chime B5 → E6 + brass-ish stab
    bell(t, 83, .4, g); bell(t + .12, 88, .6, g); F(bp(np.sign(np.sin(2 * np.pi * 330 * tt(.25))) * ex(.25, 9), 300, 3000), t + .26, 0, g * .5, .2)
def gps_tick(t, n=6, g=.07): [m.tick(t + j * .25, j % 2 == 0, g) for j in range(n)]
def roll(t, d=.8, g=.08): F(lp(noise(d), 500) * ex(d, 3) * (1 + .4 * np.sin(2 * np.pi * 14 * tt(d))), t, .2, g, .1)
CUES = [
 (0.0, 'pause click', lambda t: m.tick(t, True, .18)),
 (0.06, 'freeze: record scratch', lambda t: m.record_scratch(t, .2)),
 (0.12, 'crowd hush', lambda t: m.crowd(t, 'gasp', 1.0, .07, 0)),
 (T['REW'], 'rewind tape', lambda t: rewind(t)),
 (T['MAP'], 'whoosh to the map', lambda t: m.whoosh(t, .5, .2, True, 0)),
 (T['MAP'] + .35, 'bale on the ball: pop', lambda t: m.pop(t, .14, 800, -.3)),
 (T['WALL'], 'he keeps going: crowd roar', lambda t: m.crowd(t, 'cheer', 1.4, .12, .3)),
 (TPASS, 'shop doorbell: ding', lambda t: m.ding(t, 1568, .2, .2)),
 (TPASS + .18, 'second ding', lambda t: m.ding(t, 1318, .14, .2)),
 (T['GPS'], 'gps recalculating ticks', lambda t: gps_tick(t, 6, .08)),
 (T['GPS'] + .6, 'out of play: buzzer', lambda t: m.fail_horn(t, .1)),
 (T['RACE'], 'crowd rises', lambda t: m.crowd(t, 'cheer', 1.6, .1, .3)),
 (T['KNOCK'], 'knock-on: tap', lambda t: m.smack(t, .2, .3)),
 (T['BUMP'], 'bump: smack + thud', lambda t: (m.smack(t, .4, -.2), m.thud(t + .03, .35))),
 (T['BUMP'] + .05, 'crowd oooh', lambda t: m.crowd(t, 'gasp', 1.2, .1, 0)),
 (T['OFF'], 'off the pitch: slide whistle', lambda t: m.slide_whistle(t, False, .45, .14, -.2)),
 (T['OFF'] + .4, 'what?! record scratch', lambda t: m.record_scratch(t, .12)),
 (T['SCENIC'] - .3, 'bench: whoosh past the dugout', lambda t: m.whoosh(t, .35, .18, True, .3)),
 (T['SCENIC'] - .05, 'subs duck: squeak', lambda t: m.squeak(t, .16, .25)),
 (T['GRIN'], 'grin: sparkle', lambda t: m.sparkle(t, .6, .08)),
 (T['BACK'], 'back on: zip', lambda t: m.zip(t, .18, True)),
 (T['BACK'] + .1, 'crowd roars', lambda t: m.crowd(t, 'cheer', 1.4, .14, .4)),
 (T['LOST'], 'bartra: heartbeat', lambda t: heartbeat(t, 2, .22)),
 (T['LOST'] + .02, 'question boing', lambda t: m.spring(t, .1)),
 (T['TIRED'], 'exhausted: sad trombone', lambda t: m.fail_horn(t, .14)),
 (T['TIRED'] + .1, 'crowd laughs', lambda t: m.crowd(t, 'laugh', 1.2, .13, -.3)),
 (T['SHOT'], 'crowd rising', lambda t: m.crowd(t, 'gasp', 1.0, .09, 0)),
 (T['RUSH'], 'pinto rushes: whoosh', lambda t: m.whoosh(t, .4, .16, False, .3)),
 (T['SPREAD'], 'legs open: boing', lambda t: m.bonk(t, .2, .2)),
 (T['POKE'], 'toe-poke: smack', lambda t: m.smack(t, .5, -.3)),
 (T['POKE'] + .05, 'ball rolls', lambda t: roll(t, T['NET'] - T['POKE'] - .05)),
 (NC0, 'cut to the leg cam: whoosh', lambda t: m.whoosh(t, .16, .16, True, .3)),
 (T['NET'], 'net swish', lambda t: swish(t)),
 (T['NET'], 'goal: sub boom', lambda t: m.sub_boom(t + .01, .4)),
 (T['NET'] + .05, 'real end goes wild', lambda t: (m.crowd(t, 'cheer', 2.4, .2, .4), m.honk(t + .3, .1))),
 (T['NET'] + .1, 'barca end groans', lambda t: m.crowd(t, 'groan', 1.4, .1, -.4)),
 (NC1 - .02, 'cut back: whoosh', lambda t: m.whoosh(t, .18, .14, False, -.3)),
 (NC1 + .05, 'pinto sits: thud', lambda t: m.thud(t, .28)),
 (NC1 + .2, 'dizzy birdies', lambda t: m.xylo(t, ['E6', 'C6', 'E6', 'C6', 'G6'], .1, .1, .3)),
 (T['CELE'], 'knee slide scrape', lambda t: turf(t, .9, .2)),
 (T['SCREAM'], 'scream: sub boom', lambda t: m.sub_boom(t, .25)),
 (T['SCREAM'] + .05, 'crowd chant', lambda t: m.crowd(t, 'cheer', 1.8, .12, .2)),
 (T['REV'], 'trophy: sparkle', lambda t: m.sparkle(t, 1.0, .1)),
 (T['REV'] + .35, 'stamp: clang', lambda t: m.clang(t, .22, 0)),
 (T['STILL'], 'callback: whoosh in', lambda t: m.whoosh(t, .3, .16, True, -.3)),
 (T['STILL'] + .55, 'header memory: thud', lambda t: m.thud(t, .22)),
 (T['STILL'] + 1.8, 'still recalculating ticks', lambda t: gps_tick(t, 4, .07)),
 (T['STILL'] + 1.9, 'sad trombone', lambda t: m.fail_horn(t, .12)),
 (T['SPREAD'] + .15, 'bullet time: heartbeat', lambda t: [m.thump(t + j * .625, .32) for j in range(2)] + [m.thump(t + j * .625 + .2, .22) for j in range(2)]),
 (T['SPREAD'] + .12, 'bullet time: slow whoosh', lambda t: m.whoosh(t, .7, .12, False, 0)),
 (T['SPREAD'] + .5, 'shop open: bell', lambda t: m.ding(t, 1175, .12, .2)),
 (T['Q'], 'route draws: xylo rise', lambda t: m.xylo_rise(t, .12)),
 (T['Q'] + .6, 'question ding', lambda t: m.ding(t, 1318, .16, 0)),
]
# reaction-face panels: a pop as each panel lands + a face-specific accent
CUES += [(T['BUMP'] + .25, 'face: bartra points and laughs pop', lambda t: m.pop(t, .12, 900, .3)),
         (T['OFF'] + .08, 'bartra taunt: kazoo nyah-nyah', lambda t: m.kazoo(t, ['G4', 'E4', 'A4'], .09, .12, -.2)),
         (T['OFF'] + .5, 'face: bartra bye-bye pop', lambda t: m.pop(t, .1, 1100, .3)),
         (T['WALL'] + .55, 'face: bale smug pop', lambda t: m.pop(t, .1, 700, -.3)),
         (T['SCENIC'] - .25, 'face: bartra confused squeak', lambda t: m.squeak(t, .14, .3)),
         (T['GRIN'] + .05, 'face: wink ping', lambda t: m.ding(t, 2093, .08, -.3)),
         (T['BACK'] + .4, 'face: bartra shock spring', lambda t: m.spring(t, .14, .5)),
         (T['SHOT'] + .02, 'face: bale focus pop', lambda t: m.pop(t, .1, 600, -.3)),
         (T['RUSH'] + .2, 'face: pinto nervous gulp-pop', lambda t: m.pop(t, .1, 500, .3)),
         (TPASS - .05, 'face: pinto panic pop', lambda t: m.pop(t, .12, 1000, -.3)),
         (T['REV'] + .9, 'face: pinto facepalm slap', lambda t: m.smack(t, .14, .3)),
         (T['STILL'] + 1.45, 'now: bartra cry wahwah', lambda t: m.wahwah(t, .07)),
         (T['Q'] + .5, 'face: bale laugh pop', lambda t: m.pop(t, .1, 800, .3))]
CUES += [(T['RACE'] + .2 + j * .24, 'footsteps', (lambda t: step(t, .1, .1))) for j in range(int((T['LOST'] - T['RACE'] - .4) / .24))]
CUES += [(T['GPS'] + .2, 'HOOK route: map', lambda t: hook(t, .2)), (T['OFF'] + .5, 'HOOK route: off', lambda t: hook(t, .18)),
         (T['BACK'] + .2, 'HOOK route: found', lambda t: hook(t, .2)), (T['NET'] + .15, 'HOOK route: net', lambda t: hook(t, .24)),
         (T['Q'] + 1.5, 'HOOK route: complete', lambda t: hook(t, .22))]
VOICE_LINES = [(T['LOST'] + .2, "Come back!", 'am_michael', 1.0, T['TIRED'] - .05),
               (T['SCREAM'] + .2, "Yes! Yes!", 'am_fenrir', 1.0, T['REV'] - .4)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(.05, T['REW'] + .25, "Watch where he runs.", 1.0),
        (T['WALL'] + .05, T['SCENIC'] + .05, "Bartra stayed on the pitch.", 1.0),
        (T['SCENIC'] + .15, T['BACK'] + .2, "Gareth Bale took the scenic route.", 1.0),
        (T['REV'] + .3, T['STILL'] - .05, "Nineteenth Copa del Rey.", 1.0),
        (T['STILL'] + .2, T['Q'] - .05, "And he had scored the equaliser.", 1.0),
        (T['Q'] + .35, D - .8, "Best goal in a final? Yes or no.", 1.0)]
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
class Desk64(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk64(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .8
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.room('fx', 'stadium', .1)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep64-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
