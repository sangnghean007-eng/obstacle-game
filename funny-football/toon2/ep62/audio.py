"""Ep62 "SORRY!" sound. Music: music.py 'western' at 92 BPM, A minor (pluck bass, pluck chords, whistle lead): a stand-off groove.
HOOK: the STAND-OFF TWANG, a four-note baritone-guitar lick (A–C–E–D#, the last note bent and left hanging) with a whip of reverb.
It plays at the start (the king waits), on the silent stare, when Ronaldo turns his back, and comes back resolved in A major on the
Siuuu together, so the tension the audience heard all along gets its answer.
The music dies when the kid freezes (only a heartbeat during the stare), creeps back under the apologies with a snare roll that
grows with every SORRY, cuts to silence on the turned back, and returns warm and major for the laugh and the Siuuu.
Voices: generic Kokoro voices only (narrator, the kid's 'Sorry!', the big laugh). Never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp, Inst
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(COLD=0, RESUME=1.5, POKE=1.6, C989=1.75, JOY=1.95, GLITCH=2.35, FREEZE=2.8, TURN=3.05, STARE=3.5, TWITCH=4.0, GULP=4.8,
         SORRY=6.0, BALL=6.05, GIFT=7.5, SCROLL=9.0, STANDS=10.1, TIFO=11.1, FACEPALM=12.0, CLIMB=13.1, WIND=13.9, SHOCK=14.4, GRAB=15.4,
         KNEEL=16.5, AWAY=17.4, HOLD=18.4, TWIST=19.3, LAUGH=20.1, POST=20.5, RELIEF=21.7, RUFFLE=22.7, THUMB=23.6, CROUCH=24.4, JUMP=24.7, LAND=25.4, POINT=26.4,
         NEXT=27.5, LUNGE2=28.4, BLOCK=28.65, STOP=29.3, Q=29.8, END=33.2)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=62); r = np.random.default_rng(62062); I = Inst(r)
# =====================================================================  MUSIC: western, A minor, 92 BPM
song = Song('western', bpm=92, key='A', minor=True, seed=6262).form([('intro', 1), ('drop', 4), ('break', 2), ('drop', 4), ('outro', 2)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# the groove under the slow-mo tap-in; dead at the freeze (heartbeat only); creeping back under the apologies; silence on the turned back; full for the laugh
G = [(0, .25), (T['RESUME'] - .05, .25), (T['RESUME'], .8), (T['FREEZE'] - .05, .8), (T['FREEZE'], 0), (T['SORRY'], 0), (T['SORRY'] + .3, .35), (T['TIFO'], .45),
     (T['TIFO'] + .9, .7), (T['CLIMB'], .5), (T['GRAB'], .55), (T['AWAY'] - .05, .55), (T['AWAY'], .1), (T['LAUGH'] - .05, .1), (T['LAUGH'] + .4, .7), (T['LAND'], .95),
     (T['BLOCK'], .9), (T['STOP'], .9), (T['STOP'] + .05, .12), (T['Q'], .12), (T['Q'] + .3, .6), (D - .3, .6), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def gtr(note, d, bend=0.0, g=.2, pan=0, t=0):  # baritone twang: Karplus-Strong pluck, optional bend up at the tail
    x = I.pluck(note, d, .7) if hasattr(I, 'pluck') else np.sin(2 * np.pi * mtof(note) * tt(d)) * ex(d, 3)
    if bend: k = tt(d); f = mtof(note) * (1 + bend * np.clip((k - d * .35) / (d * .4), 0, 1)); x = x * .5 + .5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * ex(d, 2.2) * (1 + .3 * np.sin(2 * np.pi * 6 * k))
    F(x, t, pan, g, .45)
def hook(t, major=False, g=.22, pan=-.1):  # HOOK: the stand-off twang (A C E, then a bent, unresolved D#) — resolved in A major on the Siuuu
    notes = [45, 48, 52, 51] if not major else [45, 49, 52, 57]
    for i, n in enumerate(notes): gtr(n, .9 if i == 3 else .35, .06 if (i == 3 and not major) else 0, g, pan, t + i * .2)
def heartbeat(t, g=.5): [F(lp(np.sin(2 * np.pi * 55 * tt(.16)) * ex(.16, 18), 200), t + o, 0, g * a, 0) for o, a in ((0, 1), (.2, .7))]
def snare_roll(t, d, g=.12): n = int(d * 22); [F(bp(noise(.04), 1500, 6000) * ex(.04, 60), t + j / 22, -.1, g * (.4 + .6 * j / n), .1) for j in range(n)]
def gulp(t, g=.25): k = tt(.22); F(np.sin(2 * np.pi * np.cumsum(420 - 280 * k / .22) / SR) * np.sin(np.pi * k / .22) ** 2, t, .2, g, .05)
def glitch(t, g=.18): [F(np.sign(np.sin(2 * np.pi * r.uniform(300, 2400) * tt(.035))) * .5, t + j * .04, r.uniform(-.5, .5), g, 0) for j in range(9)]
def paper(t, d=.9, g=.16): F(bp(noise(d), 1500, 7000) * (1 + np.sign(np.sin(2 * np.pi * 30 * tt(d)))) * .4 * np.clip((d - tt(d)) / .2, 0, 1), t, .1, g, .1)
def tears(t, n=8, g=.08): [F(np.sin(2 * np.pi * np.cumsum(1400 + 900 * tt(.06) / .06) / SR) * ex(.06, 30), t + j * .12, r.uniform(-.4, .4), g, .2) for j in range(n)]
def ribbon(t, g=.2): F(bp(noise(.25), 2500, 8000) * ex(.25, 9), t, -.2, g, .05); m.pop(t + .2, .2, 900)
def tick_clock(t, n=8, g=.1): [F(bp(noise(.02), 2000, 6000) * ex(.02, 120), t + j * .3, .3, g, .02) for j in range(n)]
def confetti(t, g=.12): [F(bp(noise(.05), 3000, 9000) * ex(.05, 40), t + r.uniform(0, 1.2), r.uniform(-.8, .8), g, .2) for _ in range(30)]
_SH = {}; SHX = []; SHOUT_GAIN = 4.0
def shout(t, voice, sp=.8, pitch=1.0, g=.3, pan=0, text="See-yoooo!"):  # the Siuuu (generic Kokoro voices, never a real voice)
    key = (voice, sp, text)
    if key not in _SH: _SH[key] = say(text, voice, sp)
    x = _SH[key].copy()
    if pitch != 1.0: x = resample_poly(x, 100, int(round(100 * pitch)))
    SHX.append((t, x, g, pan))
def flips(t, n=22, g=.09): [F(bp(noise(.03), 1200, 5000) * ex(.03, 90), t + j * .035, -.8 + 1.6 * j / n, g, .05) for j in range(n)]
def ratchet(t, d=.9, g=.14): [F(bp(noise(.025), 900, 4000) * ex(.025, 120), t + j * .06, .2, g, .05) for j in range(int(d / .06))]
def rewind(t, d=1.0, g=.12): k = tt(d); F(bp(noise(d), 1500, 6000) * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(8 + 30 * k / d) / SR)) * np.clip(k / .1, 0, 1), t, 0, g, .1)
def whistle(t, g=.16): k = tt(.6); F(np.sin(2 * np.pi * np.cumsum(2800 + 140 * np.sin(2 * np.pi * 32 * k)) / SR) * np.clip(k / .02, 0, 1) * np.clip((.6 - k) / .05, 0, 1), t, .2, g, .2)
def beeps(t, n=4, g=.07): [F(np.sin(2 * np.pi * 1760 * tt(.06)) * ex(.06, 20), t + j * .28, .3, g, .05) for j in range(n)]
def drone(t, d, g=.18): F(lp(np.sin(2 * np.pi * 55 * tt(d)) + .4 * noise(d), 400) * np.sin(np.pi * tt(d) / d) ** .5, t, 0, g, .3)
CUES = [
 (0.0, 'freeze: tape-stop drone (the frozen frame)', lambda t: drone(t, 1.55, .22)),
 (0.02, 'freeze: record scratch hit', lambda t: m.record_scratch(t, .4)),
 (0.1, 'HOOK stand-off twang over the frozen frame', lambda t: hook(t, False, .2)),
 (0.4, '1 cm caliper: tiny zip', lambda t: m.zip(t, .12)),
 (0.65, '989? sting: counter ding', lambda t: F(I.bell(88, .8), t, .3, .1, .3)),
 (1.45, 'resume: reverse whoosh into play', lambda t: m.whoosh(t, .2, .22, True)),
 (1.6, 'poke: thud of the boot on the ball', lambda t: (m.thump(t, .45), m.smack(t + .01, .35, -.1))),
 (1.65, 'net ripple + crowd roar', lambda t: (F(bp(noise(.5), 600, 3000) * ex(.5, 7), t, 0, .2, .2), m.crowd(t + .05, 'cheer', 1.4, .2))),
 (1.75, 'counter ding 989', lambda t: F(I.bell(88, 1.0), t, .4, .15, .4)),
 (1.95, 'kid joy: short yelp', lambda t: m.squeak(t, .14, -.3)),
 (2.35, 'counter glitch back to 988', lambda t: glitch(t)),
 (2.8, 'freeze: record scratch', lambda t: m.record_scratch(t, .45)),
 (2.85, 'low tension drone into the stare', lambda t: drone(t, 3.3, .2)),
 (3.05, 'slow head turn creak', lambda t: F(lp(np.sign(np.sin(2 * np.pi * np.cumsum(60 + 25 * np.sin(2 * np.pi * 2 * tt(.6))) / SR)), 500) * np.sin(np.pi * tt(.6) / .6), t, .3, .1, .2)),
 (3.5, 'HOOK stand-off twang on the stare', lambda t: hook(t, False, .24, .2)),
 (3.55, 'heartbeat under the stare', lambda t: [heartbeat(t + j * .62, .5) for j in range(4)]),
 (4.0, 'eye twitch: boing ticks', lambda t: [m.spring(t + j * .22, .06, .15) for j in range(3)]),
 (4.1, 'vein pops: comic bonk', lambda t: m.pop(t, .22, 260)),
 (4.85, 'gulp', lambda t: gulp(t)),
 (4.95, 'sweat flood: rising water bubbles', lambda t: [F(np.sin(2 * np.pi * np.cumsum(300 + 500 * tt(.08) / .08) / SR) * ex(.08, 25), t + j * .09, r.uniform(-.5, .5), .07, .2) for j in range(12)]),
 (6.05, 'ball offered: bonk bounce', lambda t: (m.pop(t, .2, 300), m.spring(t + .1, .12, .4))),
 (6.05, 'snare roll grows under the apologies', lambda t: snare_roll(t, 10.4, .09)),
 (7.5, 'gift box: ribbon rustle + pop', lambda t: ribbon(t)),
 (7.7, 'Ronaldo: one cowbell of doubt', lambda t: m.cowbell(t, .14)),
 (9.0, 'scroll unrolls across the pitch', lambda t: paper(t, 1.0)),
 (10.1, 'the scroll rides the stand: paper rustle + murmur', lambda t: (paper(t, .95, .14), m.crowd(t, 'laugh', .9, .07))),
 (11.25, 'card stunt: 22 cards flip in a wave', lambda t: flips(t)),
 (11.95, 'crowd roar for the mosaic', lambda t: m.crowd(t, 'cheer', 1.2, .16)),
 (12.0, 'facepalm smack', lambda t: m.smack(t, .3, .2)),
 (13.1, 'climbing: sneaker squeaks on the pole', lambda t: [m.squeak(t + j * .2, .07, .1) for j in range(4)]),
 (13.95, 'the clock hand ratchets backwards', lambda t: ratchet(t + .2, 1.2)),
 (14.1, 'tape rewind', lambda t: rewind(t, 1.1)),
 (14.4, 'Ronaldo shocked: slide whistle down', lambda t: m.slide_whistle(t, False, .6, .16)),
 (15.4, 'grab: whip crack', lambda t: m.whip(t, .25)),
 (15.5, 'kid plucked off the clock: thud', lambda t: m.thump(t + .3, .3)),
 (16.5, 'kneel: thud on the grass', lambda t: m.thump(t, .4)),
 (16.6, 'tears fountain', lambda t: tears(t, 10)),
 (17.4, 'HOOK twang as he turns his back', lambda t: hook(t, False, .26, .3)),
 (17.45, 'crowd gasp', lambda t: m.crowd(t, 'gasp', 1.0, .14)),
 (18.4, 'dead silence: a lone cricket', lambda t: [F(np.sin(2 * np.pi * 4200 * tt(.05)) * (np.sin(2 * np.pi * 40 * tt(.05)) > 0) * ex(.05, 10), t + j * .32, .5, .06, .1) for j in range(3)]),
 (18.45, 'empty-stadium hush: wind and far crowd', lambda t: F(lp(noise(2.0), 700) * np.sin(np.pi * tt(2.0) / 2.0) ** .5, t, 0, .3, .5)),
 (19.0, 'held breath: shaky inhale', lambda t: F(bp(noise(.6), 800, 3000) * np.sin(np.pi * tt(.6) / .6) * (1 + .5 * np.sin(2 * np.pi * 11 * tt(.6))), t, .1, .3, .05)),
 (19.5, 'cheeks puff: held-in snort', lambda t: F(bp(noise(.3), 300, 1500) * ex(.3, 8), t, 0, .14, .05)),
 (19.85, 'second snort, louder', lambda t: F(bp(noise(.35), 250, 1400) * ex(.35, 6), t, 0, .2, .05)),
 (20.1, 'the laugh bursts: sub boom', lambda t: m.sub_boom(t, .3)),
 (20.5, 'post pops up: notification blip', lambda t: (F(np.sin(2 * np.pi * 1320 * tt(.08)) * ex(.08, 30), t, .3, .12, .1), F(np.sin(2 * np.pi * 1760 * tt(.1)) * ex(.1, 25), t + .09, .3, .12, .1))),
 (22.3, 'relief: harp-like rise', lambda t: m.xylo_rise(t, .16)),
 (22.55, 'crowd laugh', lambda t: m.crowd(t, 'laugh', 1.6, .14)),
 (22.7, 'hair ruffle', lambda t: F(bp(noise(.5), 2000, 6000) * (1 + np.sin(2 * np.pi * 9 * tt(.5))) * .5, t, -.2, .1, .05)),
 (23.6, 'thumbs up: sparkle', lambda t: m.sparkle(t, .5, .1)),
 (24.4, 'crouch: boots skid', lambda t: F(lp(noise(.25), 2000) * ex(.25, 8), t, 0, .14, .05)),
 (24.7, 'jump whoosh', lambda t: m.whoosh(t, .35, .22, True)),
 (25.4, 'HOOK resolved in major: the Siuuu together', lambda t: hook(t - .62, True, .26, 0)),
 (25.4, 'landing thud + boom', lambda t: (m.thump(t, .4), m.boom(t + .02, .3))),
 (25.5, 'confetti rain', lambda t: confetti(t)),
 (25.42, 'shout: Ronaldo Siuuu (generic voice)', lambda t: shout(t, 'am_michael', .8, 1.0, .36, .15)),
 (25.52, 'shout: the kid small siuuu (generic voice)', lambda t: shout(t, 'am_puck', .9, 1.22, .24, -.25)),
 (26.4, 'point to the sky: counter ding', lambda t: F(I.bell(84, 1.2), t, .3, .14, .4)),
 (27.5, 'next match: referee whistle', lambda t: whistle(t)),
 (27.6, 'ball rolls in again', lambda t: F(lp(noise(.8), 900) * np.sin(np.pi * tt(.8) / .8) * (1 + .4 * np.sin(2 * np.pi * 9 * tt(.8))), t, -.3, .1, .05)),
 (28.4, 'instinct lunge: whoosh', lambda t: m.whoosh(t, .25, .24, True, -.3)),
 (28.65, 'the palm: big smack on the face', lambda t: (m.smack(t, .7, -.1), m.thump(t, .3))),
 (28.7, 'squish: rubber squeak', lambda t: m.squeak(t + .1, .16, -.2)),
 (29.3, 'freeze: record scratch', lambda t: m.record_scratch(t, .35)),
 (29.35, 'loading beeps', lambda t: beeps(t, 4)),
 (29.8, 'question pops: cork', lambda t: m.cork(t, .2)),
]
VOICE_LINES = [(6.2, "Sorry!", 'am_puck', 1.0, 7.4), (15.55, "Nope.", 'am_michael', 1.0, 16.4), (16.65, "Please!", 'am_puck', 1.0, 17.35), (20.15, "Hey, relax!", 'am_michael', 1.0, 21.2),
               (21.35, "All good, kid.", 'am_michael', 0.92, 22.7), (28.72, "Not again!", 'am_michael', 1.0, 29.75)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(0.05, 1.58, "One centimeter.", 1.0),
        (26.2, 27.98, "Some records can wait.", 1.0),
        (29.9, 31.8, "Should he have left it?", 1.0)]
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
CUES.append((20.1, 'laugh', None))   # the character laugh is the voice line above (post_gate kind)
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    if fn: fn(t0)
m.cta(D - 2.4)
# =====================================================================  DESK
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX:
        a0, a1, b1 = t0 - att, t0, t0 + len(x) / SR; b2 = b1 + rel
        g = np.maximum(g, np.interp(k_, [a0, a1, b1, b2], [0, 1, 1, 0], left=0, right=0))
    for t0, x, g0, _ in SHX:
        a0, a1, b1 = t0 - .04, t0, t0 + len(x) / SR; g = np.maximum(g, np.interp(k_, [a0, a1, b1, b1 + .25], [0, 1, 1, 0], left=0, right=0))
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(14), 'drums': voice_env(13), 'bass': voice_env(12), 'fx': voice_env(10), 'vox': voice_env(12)}
class Desk62(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk62(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.duck('music', [1.6, 16.5, 20.1, 25.4, 28.65], .3, .1, .25)
d.room('fx', 'room', .08)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
for t0, x, g0, pan in SHX: d.add('crowd', x, t0, g0 * SHOUT_GAIN, pan)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep62-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
