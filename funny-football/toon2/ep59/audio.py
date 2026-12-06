"""Ep59 "WHO'S BIGGER?" sound. Music: music.py 'phonk' at 120 BPM (two steps per beat = the strut at 8 frames/s), F# minor.
HOOK: the SWAGGER COWBELL, a two-note cowbell lick + a chest-puff whoosh every time a bigger number struts in.
Running gag: the DEFLATE, every scorer who meets a bigger number shrinks with a balloon leak + slide whistle down; the stomps get heavier
up the ladder (footsteps → thumps → Raphinha's sub-boom stomps). Then BENCH: record scratch, the beat dies; the legends get a low drone + timpani.
Voices: generic Kokoro voices only (never an imitation of a real person)."""
import os, sys, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(N1=0.55, ZAB=4.4, BUDF=4.95, BUDC=5.35, ZABC=6.0, YAM=8.8, TIE=9.7, PUFF=10.2, BUMP=11.6, MBA=12.9, DEF=13.4, DUOC=13.8, MBAC=14.6,
         RAP=17.3, MBAF=17.95, MBAC2=18.35, RAPC=19.2, STOP=22.4, FL=22.6, SIGN=23.9, RAPF=24.35, BENCH=24.8, SIT=25.15, NOD=25.9,
         LEG=26.7, BAN=27.0, GLARE=28.0, N2=28.7, Q=32.4, END=36.0)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=59); r = np.random.default_rng(59359)
# =====================================================================  MUSIC: phonk, F# minor, 120 BPM (bar = 2 s)
song = Song('phonk', bpm=120, key='F#', minor=True, seed=5959).form([('intro', 2), ('build', 2), ('drop', 4), ('drop', 4), ('break', 2), ('outro', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# the beat stops dead at BENCH, a low bed returns for the legends, out under the end card
G = [(0, .8), (T['SIGN'] - .02, 1.0), (T['SIGN'] + .03, 0), (T['BAN'], 0), (T['BAN'] + .6, .45), (T['Q'] - .2, .45), (T['Q'], .8), (D - .3, .8), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def swagger(t, g=.3):  # HOOK: two-note cowbell lick (up a fifth) + chest-puff whoosh
    m.cowbell(t, g); m.cowbell(t + .25, g * .8); m.cowbell(t + .5, g * 1.1); m.whoosh(t + .05, .5, g * .5, True)
def deflate(t, g=.3, d=1.0):  # running gag: balloon leak (wobbling squeal falling) + slide whistle down
    k = tt(d); f = 900 * np.exp(-k * 1.6) + 180; F((np.sin(2 * np.pi * np.cumsum(f * (1 + .06 * np.sin(2 * np.pi * 22 * k))) / SR) * .5 + bp(noise(d), 1500, 5000) * .3) * np.clip((d - k) / .2, 0, 1), t, -.2, g, .1)
    m.slide_whistle(t + .1, False, d * .8, g * .6)
def stomp(t, g=.3, heavy=0):  # entrance steps get heavier up the ladder
    if heavy == 0: m.footstep(t, g, .2)
    elif heavy == 1: m.thump(t, g)
    else: m.thump(t, g); m.sub_boom(t, g * .5)
def steps(t0, t1, step=.25, g=.2, heavy=0):
    for j in range(int((t1 - t0) / step)): stomp(t0 + j * step, g * (1 if j % 2 == 0 else .8), heavy)
def drone(t, d=5.0, g=.25):
    k = tt(d); F(sum(np.sin(2 * np.pi * f * k) for f in (46.25, 69.3, 92.5)) / 3 * np.clip(k / 1.0, 0, 1) * np.clip((d - k) / 1.0, 0, 1), t, 0, g, .4)
CUES = [
 # Budimir 9
 (0.0, 'HOOK: swagger cowbell (Budimir) + kick-in', lambda t: (swagger(t + .1, .26), m.sub_boom(t, .25))),
 (0.15, 'number 9 pops in: pop + ding', lambda t: (m.pop(t, .16, 700), m.ding(t + .1, 1320, .1))),
 (1.8, 'caption tick', lambda t: m.tick(t, True, .14)),
 # Zabiri 12 overtakes
 (4.4, 'Zabiri enters: footsteps + swagger', lambda t: (steps(t, t + 1.5, .25, .18, 0), swagger(t + .4, .3))),
 (4.95, 'Budimir flinches: honk', lambda t: m.honk(t, .2)),
 (5.35, 'Budimir DEFLATES', lambda t: deflate(t, .26)),
 (6.0, 'caption tick 12', lambda t: m.tick(t, False, .14)),
 # Yamal 12 = 12
 (8.8, 'Yamal enters: footsteps + swagger', lambda t: (steps(t, t + 1.0, .25, .2, 0), swagger(t + .4, .32))),
 (9.7, 'TIE: record-stop-free brass stab + equals ding', lambda t: (m.brass_hit([185, 220, 277], t, .5, .2), m.ding(t + .1, 1480, .1))),
 (10.2, 'both PUFF UP: rising inflate (spring + whoosh)', lambda t: (m.spring(t, .18, .9), m.whoosh(t, 1.2, .2, True))),
 (11.6, 'CHEST BUMP: smack + clang sparks', lambda t: (m.smack(t, .4), m.clang(t + .02, .18), m.sparkle(t + .05, .5, .08))),
 (12.1, 'crowd laughs at the standoff', lambda t: m.crowd(t, 'laugh', 1.0, .14, .2)),
 # Mbappé 14
 (12.9, 'Mbappé enters: heavier thumps + swagger', lambda t: (steps(t, t + 1.6, .25, .22, 1), swagger(t + .3, .34))),
 (13.4, 'Zabiri + Yamal DEFLATE together (pfff)', lambda t: (deflate(t, .28, 1.1), deflate(t + .08, .2, 1.0))),
 (14.6, 'caption tick 14', lambda t: m.tick(t, True, .14)),
 # Raphinha 21
 (17.3, 'Raphinha STOMPS: sub-boom steps + swagger x2', lambda t: (steps(t, t + 2.0, .25, .26, 2), swagger(t + .3, .38), swagger(t + 1.3, .3))),
 (17.95, 'Mbappé flinches: yelp honk', lambda t: m.honk(t, .22)),
 (18.35, 'Mbappé DEFLATES (longest)', lambda t: deflate(t, .3, 1.3)),
 (19.2, '21 lands: timpani + brass', lambda t: (m.timpani(t, 69, .3), m.brass_hit([185, 233, 277], t + .05, .6, .22))),
 (21.0, 'crowd gasps at 21', lambda t: m.crowd(t, 'gasp', .8, .14, 0)),
 # Flick: BENCH
 (22.6, 'Flick walks in: calm footsteps', lambda t: steps(t, t + 1.2, .3, .16, 0)),
 (23.9, 'BENCH: record scratch kills the beat + clang', lambda t: (m.record_scratch(t, .35), m.clang(t + .05, .16))),
 (24.35, 'Raphinha flinches: wahwah', lambda t: m.wahwah(t, .2)),
 (24.8, 'bench slides in: whoosh + thwack', lambda t: (m.whoosh(t, .35, .2), m.thwack(t + .33, .3))),
 (25.15, 'sits: thud + DEFLATE', lambda t: (m.thump(t, .3), deflate(t + .05, .22, .8))),
 (25.9, 'Flick nods: tick-tock', lambda t: (m.tick(t, True, .14), m.tick(t + .25, False, .12))),
 (26.0, 'crowd laughs at the captain on the bench', lambda t: m.crowd(t, 'laugh', 1.2, .16, -.2)),
 # legends
 (26.7, 'lights flicker: buzz + sub boom', lambda t: (F(bp(noise(.5), 100, 400) * (np.sin(2 * np.pi * 50 * tt(.5)) > 0), t, 0, .12, .1), m.sub_boom(t + .25, .4))),
 (27.0, 'banners unroll: whoosh x2 + drone', lambda t: (m.whoosh(t, .7, .22, False), m.whoosh(t + .1, .7, .2, False), drone(t, 5.2, .2))),
 (27.5, '474 / 311 land: timpani + bell', lambda t: (m.timpani(t, 55, .35), m.ding(t + .05, 880, .1), m.timpani(t + .3, 46, .3))),
 (28.0, 'GLARE: Raphinha shrinks (slide whistle down) + Flick surprise squeak', lambda t: (m.slide_whistle(t, False, .7, .14), m.squeak(t + .3, .14))),
 (28.4, 'xylophone fall (21 felt big)', lambda t: m.xylo_fall(t, .12)),
 (32.4, 'question: ding + swagger cowbell (callback)', lambda t: (m.ding(t, 1760, .1), swagger(t + .2, .22))),
]
VOICE_LINES = [(T['ZABC'], "Twelve.", 'am_eric', .95, T['ZABC'] + 1.6),
               (T['TIE'] + .05, "Also twelve.", 'am_puck', .95, T['PUFF'] + 1.3),
               (T['MBAC'] + .05, "Fourteen.", 'am_liam', .95, T['MBAC'] + 1.8),
               (T['RAPC'] + .15, "Twenty-one.", 'am_fenrir', .9, T['RAPC'] + 2.2),
               (T['SIGN'] + .1, "To the bench.", 'bm_lewis', .9, T['RAPF'] + 1.0)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['N1'], T['BUDF'] - .05, "In La Liga, everyone struts. Until someone bigger shows up.", 1.0),
        (T['N2'], T['Q'] - .05, "Twenty-one goals. And the giants are still watching.", 1.0)]
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1, 1.15, 1.2) if x > sp]:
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
VENV = {'music': voice_env(14), 'drums': voice_env(13), 'bass': voice_env(12), 'fx': voice_env(10), 'vox': voice_env(12)}
class Desk59(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk59(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.duck('music', [T['BUMP'], T['RAP'], T['RAPC'], T['SIGN']], .35, .12, .3)
d.room('fx', 'room', .1)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep59-sound.wav')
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
