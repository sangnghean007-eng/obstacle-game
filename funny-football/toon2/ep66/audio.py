"""Ep66 "THE 20TH FLOOR" sound. Music: music.py 'trailer' at 120 BPM, D minor: a horror-movie trailer for hell's scariest new tenants.
HOOK "the toll": a deep hell bell + a brass stab that rises one step at each rumour (18 → 20 → SO STRONG → SO FIERCE → DUG 2 FLOORS) and then,
when the door opens, the last stab deflates into a sad trombone. Lift: a whirring descent with floor dings, stuck at 18; dirt shaft: rocks and thuds.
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
T = dict(HOOK=0, NOW=1.8, GOSSIP=3.6, RUMOR=6.6, LIFT=9.8, B18=12.0, DIG=13.0, DOOR=15.4, REVEAL=16.4, RAWR=18.0, PITY=20.0, SIGN=21.7, FACT=23.6, Q=27.6, END=32.0)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=66); r = np.random.default_rng(66666)
# =====================================================================  MUSIC: trailer, D minor, 120 BPM
song = Song('trailer', bpm=120, key='D', minor=True, seed=6619).form([('intro', 2), ('drop', 8), ('break', 4), ('drop', 4), ('outro', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
G = [(0, 1.0), (T['GOSSIP'], .45), (T['RUMOR'], 1.0), (T['LIFT'] - .05, 1.0), (T['LIFT'], .25), (T['B18'], .0), (T['DIG'], .3), (T['DOOR'], .15), (T['REVEAL'] - .05, .15),
     (T['REVEAL'], .0), (T['PITY'], .35), (T['FACT'], .3), (T['Q'], .5), (D - .3, .45), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def bell(t, note=38, g=.22, d=3.0):   # deep tolling bell: inharmonic partials
    k = tt(d); x = sum(a * np.sin(2 * np.pi * mtof(note) * p * k) * np.exp(-k * dk) for p, a, dk in [(1, 1, 1.2), (2.0, .6, 1.8), (2.76, .5, 2.5), (5.4, .3, 4), (8.9, .15, 6)])
    F(x * np.clip(k / .004, 0, 1), t, 0, g, .35)
def stab(t, note, g=.16, d=.7):       # brass stab: saw stack, low-passed
    k = tt(d); x = sum(2 * ((mtof(n) * k) % 1) - 1 for n in (note, note + 3, note + 7, note - 12)) / 4
    F(lp(x, 2400) * ex(d, 4) * np.clip(k / .01, 0, 1), t, 0, g, .25)
def deflate(t, g=.18, d=1.4):        # the last stab sags like a sad trombone
    k = tt(d); f = mtof(50) * (1 - .35 * k / d); x = 2 * ((np.cumsum(f) / SR) % 1) - 1
    F(lp(x, 1500) * (1 + .3 * np.sin(2 * np.pi * 6 * k)) * np.exp(-k * 1.2) * np.clip(k / .01, 0, 1), t, 0, g, .2)
def whir(t, d, g=.08): k = tt(d); F(bp(noise(d), 300, 900) * (.6 + .4 * np.sin(2 * np.pi * 11 * k)) * np.clip(k / .2, 0, 1) * np.clip((d - k) / .2, 0, 1), t, 0, g, .1)
def heartbeat(t, n=3, g=.3):
    for i in range(n): m.thump(t + i * .5, g); m.thump(t + i * .5 + .16, g * .7)
CUES = [
 (0.0, 'HOOK toll: bell', lambda t: bell(t)),
 (0.02, 'hook: sub boom', lambda t: m.sub_boom(t, .3)),
 (0.05, 'HOOK stab 18', lambda t: stab(t, 50)),
 (T['NOW'], 'cross out: scratch', lambda t: m.record_scratch(t, .25)),
 (T['NOW'] + .45, 'HOOK stab 20', lambda t: stab(t, 53)),
 (T['NOW'] + .47, 'stamp: smack', lambda t: m.smack(t, .45)),
 (T['GOSSIP'], 'cut: whoosh', lambda t: m.whoosh(t, .35, .14, True, 0)),
 (T['GOSSIP'] + .2, 'whisper: squeak', lambda t: m.squeak(t, .12)),
 (T['RUMOR'], 'HOOK toll: rumour bell', lambda t: bell(t, 36, .25)),
 (T['RUMOR'] + .1, 'HOOK stab strong', lambda t: stab(t, 55)),
 (T['RUMOR'] + .8, 'HOOK stab fierce', lambda t: stab(t, 58)),
 (T['RUMOR'] + .85, 'roar: timpani', lambda t: m.timpani(t, 70, .35)),
 (T['RUMOR'] + 1.9, 'HOOK stab dug', lambda t: stab(t, 62, .18)),
 (T['RUMOR'] + 1.95, 'scream: boom', lambda t: m.boom(t, .35)),
 (T['LIFT'], 'lift: whir down', lambda t: whir(t, T['B18'] - T['LIFT'])),
 (T['LIFT'] + .6, 'floors: xylo fall', lambda t: m.xylo_fall(t, .1)),
 (T['B18'], 'stuck: clang', lambda t: m.clang(t, .3)),
 (T['B18'] + .05, 'last floor: ding', lambda t: m.ding(t, 1175, .14, 0)),
 (T['DIG'], 'drop: slide whistle', lambda t: m.slide_whistle(t, False, 1.2, .12)),
 (T['DIG'] + .9, 'rocks: thud', lambda t: m.thud(t, .3)),
 (T['DIG'] + 1.5, 'rocks: thud 2', lambda t: m.thud(t, .28)),
 (T['DIG'] + 2.2, 'land: bonk', lambda t: m.smack(t, .4, .3)),
 (T['DOOR'] - .2, 'door: heartbeat', lambda t: heartbeat(t, 2, .32)),
 (T['REVEAL'] - .25, 'door: creak', lambda t: m.spring(t, .15)),
 (T['REVEAL'], 'HOOK stab deflates', lambda t: deflate(t)),
 (T['REVEAL'] + .1, 'reveal: cry', lambda t: m.put(m.vox, m.v('generic_m').cry('sob', 1.4), t, .35, -.2, .08)),
 (T['REVEAL'] + .3, 'reveal 2: cry', lambda t: m.put(m.vox, Voice('generic_m', ep=66, var=5).cry('whimper', 1.2), t, .3, .2, .08)),
 (T['RAWR'], 'rawr: wahwah', lambda t: m.wahwah(t, .18)),
 (T['RAWR'] + 1.2, 'tiny rawr: squeak', lambda t: m.squeak(t, .14)),
 (T['PITY'], 'pity: whoosh', lambda t: m.whoosh(t, .3, .1, False, 0)),
 (T['PITY'] + .4, 'tissue: honk', lambda t: m.fail_horn(t, .12)),
 (T['SIGN'] + .4, 'cross: zip', lambda t: m.zip(t, .15, False)),
 (T['SIGN'] + 1.0, 'handle with care: sparkle', lambda t: m.sparkle(t, .8, .08)),
 (T['SIGN'] + 1.05, 'aww: crowd', lambda t: m.crowd(t, 'gasp', 1.2, .1)),
 (T['FACT'] + .6, 'christmas: sleigh ding', lambda t: m.ding(t, 2093, .1, .2)),
 (T['FACT'] + 1.2, 'HOOK toll: fact bell', lambda t: bell(t, 38, .16, 2.0)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .35, .12, False, 0)),
 (T['Q'] + .8, 'new button: cowbell', lambda t: m.cowbell(t, .12)),
 (T['Q'] + 1.4, 'laugh', lambda t: m.put(m.vox, m.v('generic_m').laugh('giggle', 1.0), t, .3, .3, .06)),
]
VOICE_LINES = [(T['NOW'] + .4, "Now it has twenty!", 'bm_fable', 1.1, T['GOSSIP'] - .02),
               (T['GOSSIP'] + .25, "Did you hear? The Red Devils moved in!", 'am_onyx', 1.0, T['RUMOR'] - .1),
               (T['RUMOR'] + .3, "So strong, they dug two floors deeper!", 'bm_lewis', 1.0, T['LIFT'] - .1),
               (T['RAWR'] + .25, "Go away! We are scary!", 'am_michael', 1.0, T['PITY'] - .3)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(0.15, T['NOW'] + .4, "Hell only had eighteen floors.", 1.05),
        (T['PITY'] + .2, T['SIGN'] + .9, "Even hell feels sorry for them.", 1.0),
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
class Desk66(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk66(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .8
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.room('fx', 'hall', .14)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep66-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
