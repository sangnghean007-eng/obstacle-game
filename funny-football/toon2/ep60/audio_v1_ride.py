"""Ep60 "THE RIDE" sound. Music: music.py 'latin' at 104 BPM, A minor (congas, rim, shaker, piano montuno, flute lead).
HOOK: the CHAIN-LIFT RATCHET, clack-clack-clack speeding up and rising in pitch, every time Atlético score and the car climbs.
Running gag: every Betis goal is a DROP (rumble + falling whoosh + wind scream + slide whistle down) and each drop is bigger than the last;
the 90+9' drop never ends: the beat dies, a long fall, then the CRASH (boom + clang + debris), dazed stars.
Peak: 81' penalty: SAVED (glove smack, the car slips back with reverse clicks), VAR (tick-tock + beeps), RETAKE (ref whistle), 5-4 (brass + cheer).
Voices: generic Kokoro voices only (a ride attendant, a VAR voice, the narrator). Never an imitation of a real person."""
import os, sys, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(N1=0.35, G1=1.4, G2=3.3, HOLD=4.6, CREST=6.9, B1=7.7, B2=9.0, B3=10.3, B4=11.6, BOT=12.6, A3=15.0, A4=16.6, PEN=18.2, SAVE=19.4,
         VAR=20.2, RETAKE=21.2, G5=21.9, PAR=23.7, TOP=24.9, LAST=26.2, CRASH=27.9, STAT=28.6, N2=29.4, Q=31.7, END=34.0)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=60); r = np.random.default_rng(60656)
# =====================================================================  MUSIC: latin, A minor, 104 BPM (bar = 2.31 s)
song = Song('latin', bpm=104, key='A', minor=True, seed=6060).form([('intro', 2), ('build', 1), ('drop', 4), ('break', 2), ('drop', 3), ('break', 2), ('outro', 2)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# beat drops out for the penalty (SAVE..G5), comes back on 5-4, dies on the last plunge, a low bed under the stat card, back for the question
G = [(0, .8), (T['SAVE'] - .02, .9), (T['SAVE'] + .05, .15), (T['G5'] - .05, .15), (T['G5'], 1.0), (T['LAST'] - .02, 1.0), (T['LAST'] + .05, 0),
     (T['STAT'] + .2, 0), (T['STAT'] + .8, .35), (T['Q'] - .2, .35), (T['Q'], .8), (D - .3, .8), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def clack(t, g=.2, f=1800):  # one tooth of the chain dog: metal tick + low thunk
    F(bp(noise(.04), f, f * 2.2) * ex(.04, 110) + np.sin(2 * np.pi * 140 * tt(.04)) * ex(.04, 60) * .6, t, .25, g, .05)
def ratchet(t0, t1, g=.2):  # HOOK: chain lift, clacks speed up and rise
    t, j = t0, 0
    while t < t1:
        p = (t - t0) / max(.01, t1 - t0); clack(t, g * (.7 + .3 * p), 1500 + 900 * p); t += .16 - .09 * p; j += 1
    F(lp(noise(t1 - t0), 180) * np.clip(tt(t1 - t0) / .3, 0, 1) * .5, t0, 0, g * .5, .05)   # chain rumble under it
def reverse_clicks(t, d=.7, g=.16):  # the car slips back down the lift
    j = 0
    while j * .07 < d: clack(t + j * .07 * (1 + j * .02), g * (1 - j * .07 / d * .5), 2200 - 900 * j * .07 / d); j += 1
def drop(t, size=1.0, g=.28):  # running gag: every Betis goal is a drop, each bigger
    d = .8 + .5 * size
    k = tt(d); w = bp(noise(d), 900, 4000) * (.6 + .4 * k / d) * np.clip(k / .15, 0, 1) * np.clip((d - k) / .25, 0, 1)   # wind rushing past
    F(w, t, 0, g * (.6 + .3 * size), .1)
    F(lp(noise(d), 120) * np.clip(k / .1, 0, 1) * np.clip((d - k) / .3, 0, 1), t, 0, g * 1.2, .05)               # track rumble
    m.whoosh(t, min(1.2, .5 + .3 * size), g * .8, False); m.slide_whistle(t + .05, False, .5 + .25 * size, g * .55)
    if size >= 1.5: m.crowd(t + .1, 'gasp', 1.0, g * .5, .2)
def scream(t, d=1.0, g=.12):  # cartoon wind-scream (a wobbling synth wail, not a voice)
    k = tt(d); f = 900 + 300 * np.sin(2 * np.pi * 7 * k) * .1 + 200 * k / d
    F(bp(np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR), 500, 3500) * np.clip(k / .08, 0, 1) * np.clip((d - k) / .2, 0, 1), t, -.15, g, .15)
def goal_sting(t, g=.24, home=True):
    if home: m.brass_hit([220, 277, 330], t, .5, g); m.crowd(t + .05, 'cheer', 1.6, g * .7, -.2)
    else: m.brass_hit([196, 233, 294], t, .4, g * .8); m.crowd(t + .05, 'groan', 1.2, g * .55, .2)
def ref_whistle(t, g=.22):
    d = .45; k = tt(d); F(np.sin(2 * np.pi * np.cumsum(3000 + 120 * np.sign(np.sin(2 * np.pi * 28 * k))) / SR) * np.clip(k / .02, 0, 1) * np.clip((d - k) / .05, 0, 1), t, .1, g, .2)
def beep(t, f=880, g=.12): F(np.sin(2 * np.pi * f * tt(.12)) * np.clip((.12 - tt(.12)) / .02, 0, 1), t, .3, g, .1)
def creak(t, g=.18):  # the car hangs at the top: a slow metal creak
    d = .9; k = tt(d); f = 180 + 60 * np.sin(2 * np.pi * 1.3 * k); F(bp(np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + .6 * np.sign(np.sin(2 * np.pi * 31 * k))), 300, 2500) * np.clip((d - k) / .2, 0, 1) * np.clip(k / .1, 0, 1), t, .2, g, .2)
def debris(t, g=.18):
    for j in range(9): m.footstep(t + .05 + j * .07 + r.uniform(0, .03), g * (1 - j / 10), r.uniform(-.6, .6))
CUES = [
 (0.0, 'HOOK: chain-lift ratchet (Pubill climb) + kick-in', lambda t: (ratchet(t, T['G1'] - .02, .2), m.sub_boom(t, .2))),
 (1.4, 'goal 1-0: brass + cheer', lambda t: goal_sting(t, .24)),
 (1.7, 'ratchet 2 (Giuliano climb)', lambda t: ratchet(t, T['G2'] - .02, .22)),
 (3.3, 'goal 2-0: brass + cheer', lambda t: goal_sting(t, .26)),
 (4.6, 'hold at the crest: creak', lambda t: creak(t, .16)),
 (5.4, 'ratchet 3 (the long lift to the crest)', lambda t: ratchet(t, T['CREST'] - .05, .2)),
 (6.9, 'over the top: tick-tock silence', lambda t: (m.tick(t, True, .14), m.tick(t + .35, False, .12))),
 (7.7, 'DROP 1 (Isco): rumble + whoosh down', lambda t: (drop(t, 1.0, .26), goal_sting(t + .1, .22, False))),
 (9.0, 'DROP 2 (Abde): bigger + scream', lambda t: (drop(t, 1.3, .28), scream(t + .1, .9, .1), goal_sting(t + .1, .2, False))),
 (10.3, 'DROP 3 (Cucho): bigger + cheek flap brrr', lambda t: (drop(t, 1.6, .3), scream(t + .1, 1.0, .12), F(lp(noise(.6), 300) * np.sign(np.sin(2 * np.pi * 24 * tt(.6))) * ex(.6, 2), t + .3, 0, .12, .05))),
 (11.6, 'DROP 4 (Deossa): biggest + timpani', lambda t: (drop(t, 1.9, .3), scream(t + .1, 1.1, .13), m.timpani(t + .9, 55, .25))),
 (12.6, 'bottom: thump + groan', lambda t: (m.thump(t, .3), m.crowd(t + .1, 'groan', 1.4, .14, -.1))),
 (13.6, 'ratchet 4 (Baena climb)', lambda t: ratchet(t, T['A3'] - .02, .22)),
 (15.0, 'goal 3-4: brass + cheer', lambda t: goal_sting(t, .26)),
 (15.1, 'ratchet 5 (David climb)', lambda t: ratchet(t, T['A4'] - .02, .22)),
 (16.6, 'goal 4-4: brass + cheer + sparkle', lambda t: (goal_sting(t, .28), m.sparkle(t + .1, .6, .08))),
 (18.2, 'penalty: drumroll timpani', lambda t: m.timpani(t, 82, .2, 1.1)),
 (19.4, 'SAVED: glove smack + car slips back', lambda t: (m.smack(t, .35), reverse_clicks(t + .1, .7, .16), m.wahwah(t + .3, .16))),
 (20.2, 'VAR: tick-tock + beeps', lambda t: [(m.tick(t + j * .25, j % 2 == 0, .12), beep(t + j * .25 + .05, 880 if j % 2 == 0 else 660, .07)) for j in range(4)]),
 (21.2, 'RETAKE: ref whistle + record scratch', lambda t: (ref_whistle(t, .2), m.record_scratch(t + .4, .2))),
 (21.9, 'goal 5-4: brass + cheer + sub boom', lambda t: (goal_sting(t, .3), m.sub_boom(t, .3))),
 (23.7, 'DROP 5 (Parrott): drop + gasp', lambda t: (drop(t, 1.6, .3), m.crowd(t + .1, 'gasp', 1.0, .14, .2))),
 (24.9, 'TOP hang: creak + one clack', lambda t: (creak(t, .2), clack(t + .9, .2, 2200))),
 (26.2, 'LAST DROP (90+9): beat dies, longest fall + scream', lambda t: (drop(t, 2.4, .32), scream(t + .1, 1.5, .14), m.slide_whistle(t + .4, False, 1.2, .16))),
 (27.9, 'CRASH: boom + clang + debris', lambda t: (m.boom(t, .5), m.clang(t + .03, .25), debris(t, .2))),
 (28.2, 'dazed stars: sparkle + xylo fall', lambda t: (m.sparkle(t, .9, .08), m.xylo_fall(t + .3, .12))),
 (28.4, 'crowd laughs at the crashed car', lambda t: m.crowd(t, 'laugh', 1.4, .14, .2)),
 (28.6, 'stat card: timpani', lambda t: m.timpani(t, 46, .3)),
 (31.7, 'question: ding + ratchet (callback)', lambda t: (m.ding(t, 1760, .1), ratchet(t + .15, t + .9, .14))),
]
VOICE_LINES = [(T['HOLD'] + .35, "Keep your arms inside the ride.", 'bm_daniel', 1.0, T['CREST'] + .4),
               (T['RETAKE'] + .05, "One more time.", 'am_eric', .95, T['G5'] + .5),
               (T['TOP'] - .2, "Everyone, please stay seated.", 'am_liam', 1.0, T['LAST'] + .5)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['N1'], T['HOLD'] + .3, "Two-nil up at home. What could possibly go wrong?", 1.0),
        (T['N2'], T['Q'] + .4, "Eleven goals. One very long night.", 1.0)]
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
VENV = {'music': voice_env(14), 'drums': voice_env(13), 'bass': voice_env(12), 'fx': voice_env(11), 'vox': voice_env(12)}
class Desk60(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk60(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.duck('music', [T['B1'], T['B4'], T['G5'], T['CRASH']], .35, .12, .3)
d.room('fx', 'room', .1)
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
