"""Ep60 "WATCH PARTY" sound. Music: music.py 'dancehall' at 100 BPM, G minor (organ skank, sub bass, vox lead): a living-room party groove.
HOOK: the TV GOAL STING, a three-note broadcast chime (ding-ding-DAAANG) on every goal: rising for Atlético, falling for Betis, so the ear
follows the score with the eyes closed. It plays 11 times and once more when the TV resets to 0-0 (the loop).
Everything else is the room: popcorn, the cushion, the shaken TV, the sofa springs, the falling glass, the remote cracking the screen, the
body hitting the rug, the window sliding up, confetti poppers, and the two neighbours laughing behind the glass.
Voices: generic Kokoro voices only (a TV commentator as narrator, a referee voice, a shout). Never an imitation of a real person."""
import os, sys, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(G1=.55, G2=1.95, B1=3.4, B2=4.85, B3=6.3, B4=7.75, A3=9.2, A4=10.65, PEN=12.1, SAVE=12.7, VAR=13.3, G5=14.05, PAR=15.75,
         CLOCK=17.0, LAST=17.8, CRACK=18.12, DOWN=18.5, OPEN=18.8, N2=19.0, RESET=21.3, END=23.7)
GOALS = [('G1', 1), ('G2', 1), ('B1', 0), ('B2', 0), ('B3', 0), ('B4', 0), ('A3', 1), ('A4', 1), ('G5', 1), ('PAR', 0), ('LAST', 0)]
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=60); r = np.random.default_rng(60060)
# =====================================================================  MUSIC: dancehall, G minor, 100 BPM
song = Song('dancehall', bpm=100, key='G', minor=True, seed=6062).form([('intro', 1), ('drop', 4), ('break', 1), ('drop', 3), ('outro', 1)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# full groove; dips under the penalty, out for the 90+9' clock (heartbeat only), out on the fall, back on the reset
G = [(0, .85), (T['PEN'] - .05, .85), (T['PEN'], .35), (T['G5'] - .05, .35), (T['G5'], 1.0), (T['CLOCK'] - .05, 1.0), (T['CLOCK'], 0), (T['RESET'], 0),
     (T['RESET'] + .3, .85), (D - .3, .85), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def chime(t, f, d=.5, g=.2):  # one bright broadcast bell
    F(sum(a * np.sin(2 * np.pi * f * mm * tt(d)) for mm, a in [(1, 1), (2, .45), (3.01, .2), (4.2, .1)]) * ex(d, 6) * np.clip(tt(d) / .004, 0, 1), t, .25, g, .3)
def hook(t, up=True, g=.24):  # HOOK: the TV goal sting, rising for Atlético, falling for Betis
    notes = [784, 988, 1175] if up else [1175, 932, 698]
    chime(t, notes[0], .25, g * .8); chime(t + .12, notes[1], .25, g * .8); chime(t + .24, notes[2], .8, g)
def tv_crowd(t, up=True, g=.16): m.crowd(t + .05, 'cheer' if up else 'groan', 1.1, g, .55)          # the crowd on the TV (panned to the TV)
def popcorn_burst(t, n=14, g=.12): [m.pop(t + r.uniform(0, .35), g * r.uniform(.5, 1), r.uniform(700, 1500), r.uniform(-.6, .4)) for _ in range(n)]
def rattle(t, d=1.2, g=.16):  # the TV shaken on its stand
    for j in range(int(d / .07)): F(bp(noise(.05), 600, 3000) * ex(.05, 60), t + j * .07, .5, g * r.uniform(.6, 1), .05)
def glass_break(t, g=.24):
    for j in range(8): F(bp(noise(.3), 3000, 9500) * ex(.3, 12), t + j * .016 + r.uniform(0, .01), r.uniform(-.2, .6), g * (1 - j / 10), .15)
def screen_crack(t, g=.28): glass_break(t, g * .8); F(lp(noise(.12), 900) * ex(.12, 30), t, .5, g, .05); F(np.sin(2 * np.pi * 60 * tt(1.0)) * .4 * (1 + np.sign(np.sin(2 * np.pi * 120 * tt(1.0)))) * ex(1.0, 2.5), t + .05, .5, g * .35, .05)
def scream_muffled(t, d=.9, g=.22): k = tt(d); F(lp(np.sin(2 * np.pi * np.cumsum(260 + 60 * np.sin(2 * np.pi * 7 * k)) / SR) * (1 + .4 * noise(d)), 700) * np.clip(k / .05, 0, 1) * np.clip((d - k) / .15, 0, 1), t, -.3, g, .05)
def window_slide(t, g=.2): k = tt(.35); F(bp(noise(.35), 400, 2500) * (1 + .6 * np.sign(np.sin(2 * np.pi * 30 * k))) * np.clip((.35 - k) / .05, 0, 1), t, -.5, g, .1)
def clock_tick(t0, t1, g=.12): [m.tick(t0 + j * .25, j % 2 == 0, g) for j in range(int((t1 - t0) / .25))]
def static(t, d=.3, g=.14): F(hp(noise(d), 1500) * np.clip((d - tt(d)) / .05, 0, 1), t, .5, g, .02)
CUES = [
 (0.0, 'TV crowd murmur', lambda t: m.crowd(t, 'cheer', .5, .06, .55)),
 (0.1, 'popcorn munch', lambda t: [F(bp(noise(.06), 1500, 5000) * ex(.06, 40), t + j * .14, -.4, .08, .02) for j in range(3)]),
 (0.4, 'phone camera beep (REC)', lambda t: (chime(t, 2093, .12, .06), chime(t + .1, 2637, .12, .06))),
 (0.6, 'jump: whoosh + table thud', lambda t: (m.whoosh(t, .3, .2, True), m.thump(t + .32, .3))),
 (2.05, 'popcorn thrown: pops', lambda t: popcorn_burst(t, 16, .12)),
 (3.42, 'freeze: record scratch', lambda t: m.record_scratch(t, .26)),
 (3.55, 'duo high five smack', lambda t: m.smack(t, .3, -.5)),
 (3.75, 'duo laugh', lambda t: m.crowd(t, 'laugh', 1.0, .14, -.5)),
 (4.9, 'cushion kick thwack + whoosh', lambda t: (m.thwack(t, .32), m.whoosh(t + .05, .35, .2, False, -.6))),
 (5.1, 'faces squeak on the glass', lambda t: (m.squeak(t, .2, -.5), m.squeak(t + .18, .18, -.4))),
 (6.4, 'TV rattle (shaken)', lambda t: rattle(t, 1.2, .16)),
 (6.6, 'duo dance whistle', lambda t: m.slide_whistle(t, True, .4, .1, -.5)),
 (7.85, 'scream into the cushion', lambda t: scream_muffled(t, .9, .24)),
 (8.05, 'duo pound the glass, laughing', lambda t: ([m.thump(t + j * .16, .14) for j in range(4)], m.crowd(t, 'laugh', 1.2, .15, -.5))),
 (9.25, 'knee slide on the rug', lambda t: (m.whoosh(t, .6, .22, False), F(lp(noise(.8), 900) * np.clip((.8 - tt(.8)) / .1, 0, 1), t, 0, .16, .05))),
 (9.4, 'duo worried heartbeat', lambda t: [m.thump(t + j * .32, .14) for j in range(3)]),
 (10.7, 'leap: slide whistle up + air horn', lambda t: (m.slide_whistle(t, True, .45, .14), m.honk(t + .3, .16), m.honk(t + .48, .16))),
 (12.1, 'penalty: drum roll', lambda t: m.timpani(t, 82, .18, .55)),
 (12.2, 'duo turn around: shuffle', lambda t: [m.footstep(t + j * .1, .12, -.5) for j in range(4)]),
 (12.7, 'SAVED: glove smack + wahwah', lambda t: (m.smack(t, .34), m.wahwah(t + .2, .14))),
 (12.9, 'duo laugh at the save', lambda t: m.crowd(t, 'laugh', .6, .12, -.5)),
 (13.25, 'VAR beeps', lambda t: [(m.tick(t + j * .18, j % 2 == 0, .1)) for j in range(3)]),
 (14.35, 'sofa springs boing x3', lambda t: [m.spring(t + j * .42, .15, .35) for j in range(3)]),
 (14.1, 'party horn', lambda t: (m.honk(t, .14), m.honk(t + .16, .14))),
 (15.77, '5-5 freeze: scratch', lambda t: m.record_scratch(t, .22)),
 (16.13, 'the glass falls and smashes', lambda t: glass_break(t, .22)),
 (15.95, 'duo evil laugh (low)', lambda t: m.crowd(t, 'laugh', .9, .1, -.5)),
 (17.0, '90+ clock: tick + heartbeat', lambda t: (clock_tick(t, T['LAST'] - .05, .12), [m.thump(t + j * .4, .2) for j in range(2)])),
 (17.9, 'remote thrown: whoosh', lambda t: m.whoosh(t, .25, .24, True, .5)),
 (18.12, 'screen CRACK + buzz', lambda t: screen_crack(t, .3)),
 (18.53, 'face down: body thud on the rug', lambda t: (m.thump(t, .38), m.sub_boom(t + .02, .22))),
 (18.95, 'sad trombone', lambda t: m.fail_horn(t, .15)),
 (18.8, 'window slides up', lambda t: window_slide(t, .2)),
 (19.0, 'confetti poppers + duo big laugh', lambda t: (m.cork(t, .22), m.cork(t + .15, .2), m.sparkle(t + .2, .9, .07), m.crowd(t + .1, 'laugh', 1.8, .17, -.5))),
 (21.28, 'TV static', lambda t: static(t, .28, .14)),
 (21.35, 'pop back on the sofa: cork + spring', lambda t: (m.cork(t, .24), m.spring(t + .1, .12, .4))),
 (21.6, 'HOOK on the reset: kick-off sting', lambda t: hook(t, True, .2)),
]
CUES += [  # the HOOK on all 11 goals (rising = Atlético, falling = Betis) + the TV crowd
 (0.55, 'HOOK goal sting up', lambda t: hook(t, True, .24)), (0.57, 'TV crowd cheer', lambda t: tv_crowd(t, True)),
 (1.95, 'HOOK goal sting up', lambda t: hook(t, True, .24)), (1.97, 'TV crowd cheer', lambda t: tv_crowd(t, True)),
 (3.4, 'HOOK goal sting down', lambda t: hook(t, False, .24)), (3.42, 'TV crowd groan', lambda t: tv_crowd(t, False)),
 (4.85, 'HOOK goal sting down', lambda t: hook(t, False, .24)), (4.87, 'TV crowd groan', lambda t: tv_crowd(t, False)),
 (6.3, 'HOOK goal sting down', lambda t: hook(t, False, .24)), (6.32, 'TV crowd groan', lambda t: tv_crowd(t, False)),
 (7.75, 'HOOK goal sting down', lambda t: hook(t, False, .24)), (7.77, 'TV crowd groan', lambda t: tv_crowd(t, False)),
 (9.2, 'HOOK goal sting up', lambda t: hook(t, True, .24)), (9.22, 'TV crowd cheer', lambda t: tv_crowd(t, True)),
 (10.65, 'HOOK goal sting up', lambda t: hook(t, True, .24)), (10.67, 'TV crowd cheer', lambda t: tv_crowd(t, True)),
 (14.05, 'HOOK goal sting up', lambda t: hook(t, True, .24)), (14.07, 'TV crowd cheer', lambda t: tv_crowd(t, True)),
 (15.75, 'HOOK goal sting down', lambda t: hook(t, False, .24)), (15.77, 'TV crowd groan', lambda t: tv_crowd(t, False)),
 (17.8, 'HOOK goal sting down', lambda t: hook(t, False, .24)), (17.82, 'TV crowd groan', lambda t: tv_crowd(t, False)),
]
VOICE_LINES = [(T['SAVE'] + .02, "Saved!", 'am_eric', 1.05, T['VAR'] + .15),
               (T['VAR'] + .18, "Second chance!", 'am_liam', 1.1, T['G5'] + .5),
               (T['PAR'] + .45, "Not again!", 'am_fenrir', 1.0, T['CLOCK'] - .05)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['G2'] + .15, T['B1'] - .02, "Cruising. Easy night.", 1.05),
        (T['N2'], T['RESET'] + .2, "Eleven goals. One very long night.", 1.0)]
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
VENV = {'music': voice_env(14), 'drums': voice_env(13), 'bass': voice_env(12), 'fx': voice_env(11), 'vox': voice_env(12)}
class Desk60(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk60(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .8
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.duck('music', [T[k] for k, _ in GOALS], .3, .1, .25)
d.room('fx', 'room', .08)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep60-sound.wav')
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
