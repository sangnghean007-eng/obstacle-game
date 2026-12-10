"""Ep63 "DNA TEST" sound. Music: music.py 'latin' at 104 BPM, E minor (conga, rim, shaker, plucked bass): a sneaky lab groove.
HOOK: the LAB RIFF, a creeping four-note pizzicato figure (E–F–E–D#, chromatic, the mad-scientist tiptoe) answered by two snips of the
scissors. It opens the cold open (the magnifier), returns under each patch-up, slows and bends when the scissors bend, and comes back
resolved in E major when the file goes in the drawer and the counter turns 0 → 1.
Goals hit with a crowd roar + sub boom; Arsenal's goals are a tape RRRIP and a squeaky cannon. Second half: the glove, two DINGs, the bend.
Voices: generic Kokoro voices only (narrator, the coach's short lines, the cannon). Never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp, Inst
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(COLD=0, SNIP1=2.0, CUT1=2.6, G1=2.9, BALL1=3.15, SNIP2=4.5, CUT2=4.75, G2=4.95, BALL2=5.15,
         PATCH1=6.4, TAPE1=7.1, SLALOM=8.8, SHOT3=11.3, BALL3=11.55, CELEB=11.9, CRAZY=12.8, PATCH2=14.2, TAPE2=14.9,
         HEAD=16.0, CORNER=16.15, BUTT=16.7, HT=18.0, H2=20.2, SHOT5=20.6, SAVE=20.85, HANDS=21.2, POST1=21.7, POST2=22.2, BEND=22.6, SHRUG=22.8,
         FILE=24.0, DROP=25.2, COUNT=25.8, STAMP=26.1, WIN=27.2, Q=29.4, END=33.0)
SL = [9.3, 9.75, 10.2, 10.65]
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=63); r = np.random.default_rng(63063); I = Inst(r)
# =====================================================================  MUSIC: latin, E minor, 104 BPM
song = Song('latin', bpm=104, key='E', minor=True, seed=6363).form([('intro', 1), ('drop', 4), ('break', 2), ('drop', 4), ('outro', 2)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# sneaky under the magnifier; full for the goals; dips on CRAZY and at half-time; tense for the second half; warm for the file and the 6/6
G = [(0, .3), (T['SNIP1'], .35), (T['G1'], .85), (T['CRAZY'] - .05, .85), (T['CRAZY'], .35), (T['PATCH2'], .8), (T['HT'] - .05, .9), (T['HT'], .3), (T['H2'], .45),
     (T['BEND'] - .05, .5), (T['BEND'], .08), (T['FILE'], .08), (T['FILE'] + .3, .4), (T['COUNT'], .55), (T['WIN'], .9), (T['Q'], .85), (T['Q'] + .2, .6), (D - .3, .6), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def pz(note, d=.22, g=.2, pan=0, t=0, bend=0.0):  # pizzicato: Karplus-Strong pluck (or a decaying sine), optional bend down
    x = I.pluck(note, d, .5) if hasattr(I, 'pluck') else np.sin(2 * np.pi * mtof(note) * tt(d)) * ex(d, 9)
    if bend: k = tt(d); f = mtof(note) * (1 - bend * np.clip(k / d, 0, 1)); x = .4 * x + .6 * np.sin(2 * np.pi * np.cumsum(f) / SR) * ex(d, 3)
    F(x, t, pan, g, .25)
def snip(t, g=.3, pan=.1):  # scissors: two metal blades closing — a bright ring + a crisp shear click
    k = tt(.12); F(bp(noise(.12), 3000, 9000) * ex(.12, 40) + .5 * np.sin(2 * np.pi * 4200 * k) * ex(.12, 30), t, pan, g, .1)
    F(bp(noise(.03), 1500, 6000) * ex(.03, 120), t + .05, pan, g * 1.2, .05)
def hook(t, major=False, g=.2, pan=-.1, slow=1.0, bent=False):  # HOOK: the lab riff E F E D# … snip snip (resolved E G# B E in major)
    notes = [64, 65, 64, 63] if not major else [64, 68, 71, 76]
    for i, n in enumerate(notes): pz(n, .3 * slow, g, pan, t + i * .19 * slow, bend=(.12 if (bent and i == 3) else 0))
    if not major and not bent: snip(t + 4 * .19 * slow + .05, g * .9); snip(t + 4 * .19 * slow + .22, g * .9)
def rip(t, g=.22): k = tt(.45); F(bp(noise(.45), 800, 5000) * (1 + np.sign(np.sin(2 * np.pi * (40 + 60 * k) * k))) * .5 * np.clip((.45 - k) / .1, 0, 1), t, -.1, g, .05)
def squeaky_wheels(t, d=.7, g=.1): k = tt(d); F(np.sin(2 * np.pi * np.cumsum(900 + 300 * np.sin(2 * np.pi * 7 * k)) / SR) * (np.sin(2 * np.pi * 7 * k) > .3) * .5, t, -.5, g, .05)
def ding(t, g=.3, pan=0): k = tt(1.2); F((np.sin(2 * np.pi * 1180 * k) + .6 * np.sin(2 * np.pi * 2950 * k) + .3 * np.sin(2 * np.pi * 4410 * k)) * ex(1.2, 3.5), t, pan, g, .3)
def bubbles(t, d=1.8, g=.06): [F(np.sin(2 * np.pi * np.cumsum(300 + 900 * tt(.06) / .06) / SR) * ex(.06, 30), t + j * d / 14, r.uniform(-.6, .6), g, .2) for j in range(14)]
def poppop(t, g=.16, pan=0): m.pop(t, g, 600 + r.uniform(-80, 80))
def bend_metal(t, g=.22): k = tt(.7); F(np.sin(2 * np.pi * np.cumsum(500 - 340 * k / .7 + 40 * np.sin(2 * np.pi * 9 * k)) / SR) * np.sin(np.pi * k / .7) * .6 + bp(noise(.7), 600, 2500) * .2 * ex(.7, 3), t, .2, g, .15)
def drawer(t, g=.2): k = tt(.5); F(lp(noise(.5), 1200) * (1 + .6 * np.sin(2 * np.pi * 30 * k)) * np.sin(np.pi * k / .5), t, .3, g, .1)
def stamp(t, g=.4): m.thump(t, g); F(bp(noise(.06), 800, 4000) * ex(.06, 60), t, 0, g * .8, .05)
def chalk(t, g=.07): F(bp(noise(.4), 3000, 8000) * (1 + np.sign(np.sin(2 * np.pi * 12 * tt(.4)))) * .5, t, -.4, g, .05)
def tears(t, n=8, g=.07): [F(np.sin(2 * np.pi * np.cumsum(1400 + 900 * tt(.06) / .06) / SR) * ex(.06, 30), t + j * .14, r.uniform(-.4, .4), g, .2) for j in range(n)]
def sob(t, g=.1): [F(bp(noise(.18), 400, 1800) * np.sin(np.pi * tt(.18) / .18) * (1 + .5 * np.sin(2 * np.pi * 14 * tt(.18))), t + j * .3, -.2, g, .1) for j in range(4)]
def footsteps(t, d, g=.1): [F(lp(noise(.05), 1500) * ex(.05, 50), t + j * .11, r.uniform(-.2, .2), g, .05) for j in range(int(d / .11))]
CUES = [
 (0.0, 'HOOK lab riff over the magnifier (snip snip)', lambda t: hook(t + .1, False, .22)),
 (0.0, 'lab ambience: bubbling flasks', lambda t: bubbles(t, 2.0)),
 (0.45, 'lens glint: sparkle', lambda t: m.sparkle(t, .5, .1)),
 (0.75, 'win counter pops: 0', lambda t: m.cork(t, .18)),
 (2.0, 'scissors open: metal scrape', lambda t: F(bp(noise(.3), 2500, 8000) * np.sin(np.pi * tt(.3) / .3), t, .1, .1, .1)),
 (2.6, 'SNIP 1', lambda t: snip(t, .45)),
 (2.88, 'whip cut to the pitch', lambda t: m.whoosh(t, .2, .24, True)),
 (3.0, 'the shot: boot thud', lambda t: m.thump(t, .45)),
 (3.15, 'goal 1: net + crowd roar + sub boom', lambda t: (F(bp(noise(.5), 600, 3000) * ex(.5, 7), t, 0, .2, .2), m.crowd(t + .03, 'cheer', 1.4, .2), m.sub_boom(t, .35))),
 (4.75, 'SNIP 2', lambda t: snip(t, .45, -.1)),
 (5.0, 'ball rocket whoosh', lambda t: m.whoosh(t, .2, .22, True, -.3)),
 (5.15, 'goal 2: net + roar', lambda t: (F(bp(noise(.5), 600, 3000) * ex(.5, 7), t, -.2, .2, .2), m.crowd(t + .03, 'cheer', 1.2, .18), m.boom(t, .25))),
 (6.4, 'the cannon rolls in: squeaky wheels', lambda t: squeaky_wheels(t, .7)),
 (6.6, 'HOOK riff, nervous (patch-up)', lambda t: hook(t, False, .14, .3)),
 (6.95, 'tape RRRIP', lambda t: rip(t, .2)),
 (8.1, 'Arsenal goal: far home cheer', lambda t: m.crowd(t, 'cheer', .8, .08)),
 (8.6, 'magnifier squint: cowbell of doubt', lambda t: m.cowbell(t, .12)),
 (8.8, 'slalom: running feet', lambda t: footsteps(t, 2.45, .1)),
 (9.3, 'slalom pop 1', lambda t: poppop(t, .2, -.3)), (9.75, 'slalom pop 2', lambda t: poppop(t, .2, -.1)),
 (10.2, 'slalom pop 3', lambda t: poppop(t, .2, .1)), (10.65, 'slalom pop 4', lambda t: poppop(t, .22, .3)),
 (9.0, 'crowd rising with the run', lambda t: m.crowd(t, 'cheer', 2.4, .1)),
 (11.3, 'the shot: smack', lambda t: m.smack(t, .45, .1)),
 (11.55, 'goal 3: roar + boom', lambda t: (m.crowd(t, 'cheer', 1.6, .22), m.boom(t, .35))),
 (11.9, 'arms folded: cool zip', lambda t: m.zip(t, .14)),
 (12.8, 'CRAZY: record scratch into the close-up', lambda t: m.record_scratch(t, .35)),
 (13.0, 'arms fling: slide whistle up', lambda t: m.slide_whistle(t, True, .5, .14)),
 (14.2, 'the cannon again: squeaky wheels', lambda t: squeaky_wheels(t, .6, .12)),
 (14.9, 'tape RRRIP frenzy', lambda t: [rip(t + j * .1, .14) for j in range(7)]),
 (15.0, 'Arsenal goal 2: home cheer', lambda t: m.crowd(t, 'cheer', 1.0, .12)),
 (16.15, 'corner flag springs up: boing', lambda t: m.spring(t, .2, .5)),
 (16.35, 'header incoming whoosh', lambda t: m.whoosh(t, .3, .2, True, .3)),
 (16.7, 'BONK: the headbutt', lambda t: (m.smack(t, .7, .1), m.pop(t, .3, 260), m.sub_boom(t + .02, .3))),
 (17.05, 'the helix collapses: spring boing', lambda t: m.spring(t, .26, .9)),
 (17.2, 'goal 4: crowd + cheer', lambda t: m.crowd(t, 'cheer', 1.2, .14)),
 (18.0, 'half-time whistle', lambda t: [F(np.sin(2 * np.pi * np.cumsum(2800 + 140 * np.sin(2 * np.pi * 32 * tt(.35))) / SR) * np.clip(tt(.35) / .02, 0, 1) * np.clip((.35 - tt(.35)) / .05, 0, 1), t + o, .2, .14, .2) for o in (0, .45)]),
 (18.75, '1963 photo: camera shutter', lambda t: (F(bp(noise(.04), 2000, 8000) * ex(.04, 80), t, .3, .2, .05), F(bp(noise(.05), 1500, 6000) * ex(.05, 70), t + .07, .3, .16, .05))),
 (19.2, 'cannon cries: sobs', lambda t: sob(t)),
 (20.25, 'HOOK riff, one more snip', lambda t: hook(t, False, .16, -.2)),
 (20.6, 'shot 5: boot thud', lambda t: m.thump(t, .4)),
 (20.85, 'SAVE: big glove smack', lambda t: (m.smack(t, .6, -.2), m.crowd(t, 'gasp', 1.0, .14))),
 (21.7, 'DING: the post', lambda t: ding(t, .28, -.5)),
 (22.2, 'DING: the other post', lambda t: ding(t, .28, .5)),
 (22.6, 'the scissors bend', lambda t: bend_metal(t)),
 (22.62, 'HOOK riff slowed and bent', lambda t: hook(t, False, .14, 0, 1.5, True)),
 (23.0, 'fail horn: second half 0-0', lambda t: m.fail_horn(t, .14)),
 (24.2, 'the drawer slides out', lambda t: drawer(t)),
 (24.7, 'dusty file: cough of dust', lambda t: F(bp(noise(.3), 500, 3000) * ex(.3, 8), t, .3, .1, .1)),
 (25.2, 'new file drops in: thud', lambda t: m.thump(t, .3)),
 (25.8, 'counter flips 0 to 1', lambda t: (m.zip(t, .14), F(I.bell(88, 1.0), t + .2, .3, .14, .4))),
 (26.1, 'FIRST EVER stamp', lambda t: stamp(t + .05)),
 (26.2, 'HOOK resolved in major', lambda t: hook(t, True, .22, 0)),
 (27.2, '6/6 board: xylophone rise', lambda t: m.xylo_rise(t, .14)),
 (27.4, 'Mbappé jumps: crowd cheer', lambda t: m.crowd(t, 'cheer', 1.6, .1)),
 (27.6, 'the cannon sobs: tears', lambda t: tears(t, 8)),
 (29.4, 'question pops: cork', lambda t: m.cork(t, .2)),
 (30.6, 'magnifier again: sparkle (loop)', lambda t: m.sparkle(t, .5, .09)),
]
VOICE_LINES = [(2.18, "Snip.", 'bm_lewis', 1.0, 2.66), (7.4, "Get the tape!", 'am_puck', 1.0, 8.7), (13.0, "Crazy!", 'bm_lewis', 1.0, 14.1),
               (15.0, "More tape!", 'am_puck', 1.0, 16.0), (22.9, "Oh well.", 'bm_lewis', 1.0, 23.95), (25.1, "Filed away.", 'bm_lewis', 1.0, 26.0)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(0.05, 1.98, "He cracked their DNA.", 1.0),
        (27.3, 29.35, "Six games. Six wins.", 1.0),
        (29.6, 31.6, "Genius, or meltdown?", 1.0)]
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
    x = fit_line(t0, VOICE_END[t0], line, voice, sp)
    if voice == 'am_puck': x = resample_poly(x, 100, 118)   # the cannon: a little higher and squeakier
    NX.append((t0, x)); CUES.append((t0, 'line: ' + line.lower(), None))
CUES.append((19.2, 'cry', None))   # the cannon's sobs (post_gate kind)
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
class Desk63(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk63(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.duck('music', [3.15, 11.55, 16.7, 20.85, 26.1], .3, .1, .25)
d.room('fx', 'room', .08)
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
