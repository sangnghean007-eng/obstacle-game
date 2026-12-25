"""Ep72 "THE ENGRAVER" sound for the 30 s moving version (scene4.html + full.js). Music: an ElevenLabs instrumental tango chase; it stops dead for the last-minute save and comes back with the shoot-out,
so its final hit lands on the question. Signature: hammer-on-chisel ticks for every engraved letter and a sander screaming the name away again.
Commentator: the ElevenLabs library voice "British Football Announcer" (a generic voice, not an imitation of anyone)."""
import os, sys, wave, subprocess, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, bp, hp
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene4.html)
T = dict(FACE=0, G23=.6, G36=1.25, DONE=1.9, PEN=3.0, NET80=4.08, CLOCK=5.1, VOL=6.1, ROAR=9.58, RUB=10.55, EXT=11.4, AGAIN=12.3, G118=13.2, NET118=13.84, CELE=14.3, WEEP=15.05, RUN=15.75, KFACE=16.6, SAVE=17.2, KEEP=18.4, PENS=19.15, COS=19.92, THROW=20.95, TCH=21.8, WIDE=22.24, MONT=22.7, NETM=23.42, LIFT=24.1, Q=26.3, END=30)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=72); r = np.random.default_rng(72072)
EL = os.path.join(H, '..', 'sfx', 'el')
def el(name, tempo=1.0):
    af = ['-af', f'atempo={tempo:.3f}'] if abs(tempo - 1) > .005 else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, name), *af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
# ---------- music: tape A until the one-on-one, silence for the save, then the rest of the track timed so the last chord (29.35 s in the file) hits at FINAL
beat = el('ep72/tango_chase_34s.mp3'); stems = {k: np.zeros(N) for k in ('lead', 'drums', 'bass')}
CUT, BACK, FINAL = T['SAVE'], 18.05, T['END'] - 1.0
n1 = int(CUT * SR); stems['lead'][:n1] = beat[:n1]
i0 = int(BACK * SR); src = int(29.35 * SR) - int((FINAL - BACK) * SR); tail = beat[src: src + N - i0].copy(); f_ = int(.05 * SR); tail[:f_] *= np.linspace(0, 1, f_); stems['lead'][i0: i0 + len(tail)] = tail
G = [(0, .85), (CUT - .3, .75), (CUT, 0), (BACK, 0), (BACK + .05, .75), (T['MONT'], .7), (T['MONT'] + .1, .25), (T['NETM'] + .2, .25), (T['NETM'] + .3, .95), (T['Q'], .8), (D, .9)]
stems['lead'] *= np.interp(k_, [g[0] for g in G], [g[1] for g in G])
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def cut(name, a, b, fade=.15): x = el(name)[int(a * SR): int(b * SR)].copy(); n = int(fade * SR); x[-n:] *= np.linspace(1, 0, n); return x
def hammer(t, g=.3):   # steel hammer on a chisel: click + two ringing partials, new pitch every blow
    f = 2300 * r.uniform(.92, 1.1); k = tt(.22); F((bp(noise(.22), 1500, 8000) * np.exp(-k * 160) * .8 + (np.sin(2 * np.pi * f * k) + .6 * np.sin(2 * np.pi * f * 1.51 * k)) * np.exp(-k * 28) * .5), t, .15, g, .08)
BLOWS = (.52, 1.24, 2.0, 2.84)   # seconds in the engraver clip where the hammer lands
def hammers(t0, t1, off, g=.3): [hammer(t0 + (b - off) / 1.6, g) for b in BLOWS if t0 <= t0 + (b - off) / 1.6 < t1]   # same offsets and speed as PLAY.e1 in scene.html
def sander(t, d, g=.3):   # sander: buzzing motor that bends when it bites + grit
    k = tt(d); f = 190 + 60 * np.sin(2 * np.pi * 2.3 * k) + 120 * k / d; ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sign(np.sin(ph)) * .35 + bp(noise(d), 2500, 9000) * .5; F(x * np.minimum(1, k / .06) * np.minimum(1, (d - k) / .1), t, 0, g, .08)
def HAM(t, t1): [hammer(t + x, .26) for x in (.2, .65) if t + x < t1]
def goal(t, big=1.0):
    F(el('penalty_kick_net.mp3'), t - .15, 0, .45, .1); m.sub_boom(t + .02, .35 * big); m.boom(t + .05, .2 * big); F(cut('goal_roar.mp3', 0, 2.2, .8), t + .05, 0, .55 * big, .3); m.crowd(t + .1, 'cheer', 1.2, .08, 0)
CUES = [
 (0.0, 'hook: trailer boom', lambda t: F(cut('ep70/trailer_boom.mp3', 0, .9, .4), t, 0, .32, .15)),
 (0.0, 'stadium bed', lambda t: [F(cut('ep70/crowd_tense.mp3', 0, 6, .5), t + a, 0, .28, .2) for a in (0, 5.6, 11.2)]),
 (T['G23'] + .2, 'messi 23: strike', lambda t: [m.smack(t, .5), F(cut('goal_roar.mp3', 0, .9, .4), t + .1, 0, .3, .3)]),
 (T['G36'] + .2, 'di maria 36: strike', lambda t: [m.smack(t, .7), F(cut('goal_roar.mp3', .2, 1.1, .4), t + .1, 0, .3, .3)]),
 (T['DONE'] + .05, 'DONE: coin', lambda t: m.xylo_rise(t, .14)),
 (T['PEN'], 'penalty whistle', lambda t: F(cut('ref_whistle_long.mp3', 0, .6), t, 0, .38, .2)),
 (T['PEN'] + .98, 'penalty strike', lambda t: m.smack(t, .6)),
 (T['NET80'] + .34, 'GOAL 2-1', lambda t: goal(t, .8)),
 (T['CLOCK'], '97 seconds: fast clock', lambda t: [F(bp(noise(.03), 2500, 7000) * np.exp(-tt(.03) * 90), t + i * .075, .2 * (-1) ** i, .3, .05) for i in range(9)]),
 (T['CLOCK'] + .6, 'LATER stamp', lambda t: m.smack(t, .4)),
 (6.39, 'thuram: one touch', lambda t: m.smack(t, .4)),
 (7.0, 'swell into the volley', lambda t: F(cut('ep70/slowmo_swell.mp3', 1.3, 2.05, .05), t, 0, .5, .1)),
 (7.75, 'volley: smack', lambda t: [m.smack(t, .75), m.whoosh(t + .03, .25, .16, True, 0)]),
 (8.72, 'glove touch', lambda t: m.smack(t, .5)),
 (9.06, 'GOAL 2-2', lambda t: goal(t, 1.0)),
 (T['RUB'], 'sander', lambda t: sander(t, T['EXT'] - T['RUB'], .3)),
 (T['EXT'] + .28, '108: poke', lambda t: m.smack(t, .5)),
 (T['EXT'] + .5, 'GOAL 3-2', lambda t: goal(t, .6)),
 (T['AGAIN'], 'hammer: engraving again', lambda t: HAM(t, T['G118'])),
 (T['G118'] + .52, '118 strike', lambda t: [m.smack(t, .85), m.thump(t, .4)]),
 (T['NET118'] + .24, 'GOAL 3-3', lambda t: goal(t, 1.0)),
 (T['WEEP'], 'keeper cries', lambda t: m.crowd(t, 'cry', .65, .08, 0)),
 (T['RUN'], 'one on one: crowd gasp', lambda t: m.crowd(t, 'gasp', .8, .04, 0)),
 (T['RUN'] + .05, 'sprint steps', lambda t: [m.thump(t + i * .16, .16) for i in range(5)]),
 (T['SAVE'], 'music dies: heartbeat', lambda t: [F(cut('heartbeat_hush.mp3', 0, .6), t - .05 + i * .42, 0, .75, .05) for i in range(2)]),
 (T['SAVE'] - .1, 'held-breath stadium', lambda t: F(cut('ep70/crowd_tense.mp3', 8, 9.1, .1), t, 0, .25, .2)),
 (T['SAVE'] + .3, 'kolo muani: strike', lambda t: m.smack(t, .5)),
 (T['SAVE'] + .8, 'save: thud', lambda t: [m.smack(t, .8), m.thump(t, .5), m.sub_boom(t, .3)]),
 (T['SAVE'] + .9, 'save: stadium roar', lambda t: F(cut('goal_roar.mp3', 0, 1.6, .7), t, 0, .5, .3)),
 (T['PENS'], 'shoot-out whistle', lambda t: F(cut('ref_whistle_long.mp3', 0, .45), t, 0, .32, .2)),
 (T['PENS'] + .66, 'coman: strike', lambda t: m.smack(t, .55)),
 (T['COS'] + .33, 'coman saved: gloves', lambda t: [m.smack(t, .65), m.sub_boom(t, .25), F(cut('goal_roar.mp3', 0, .9, .4), t + .04, 0, .35, .3)]),
 (T['THROW'] + .25, 'ball thrown away: slide whistle', lambda t: m.slide_whistle(t, True, .5, .13)),
 (T['TCH'] + .32, 'tchouameni: strike', lambda t: m.smack(t, .55)),
 (T['WIDE'] + .2, 'wide: boing', lambda t: m.spring(t, .2)),
 (T['MONT'], 'drum roll', lambda t: m.timpani(t, 90, .3, .6)),
 (T['MONT'] + .64, 'montiel: strike', lambda t: m.smack(t, .65)),
 (T['NETM'] + .23, 'MONTIEL: net', lambda t: goal(t, 1.0)),
 (T['LIFT'], 'trophy up: trailer boom', lambda t: F(cut('ep70/trailer_boom.mp3', 0, 2.0, .8), t, 0, .35, .2)),
 (T['LIFT'] + .15, 'fireworks', lambda t: F(cut('fireworks_stadium.mp3', 0, 2.6, .8), t, 0, .33, .3)),
 (T['LIFT'] + .3, 'crowd chant', lambda t: F(cut('ep70/crowd_chant.mp3', 3, 6.5, 1.2), t, 0, .3, .2)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .3, .12, False, 0)),
 (T['Q'] + .1, 'card A pop', lambda t: m.pop(t, .16)),
 (T['Q'] + .97, 'card B pop', lambda t: m.pop(t, .16)),
 (T['Q'] + 1.25, 'three goals pop in', lambda t: [m.pop(t + i * .2, .15) for i in range(3)]),
]
VOICE_LINES = []
# which file, which pieces of it are kept (seconds), speed (pitch kept, never above 1.3)
W, RG = 'ep72', 'rig7'
# start, latest end, words heard, take, kept pieces, speed
NARR = [
 (.04, 3.0, "Ten minutes left, Argentina two up... start engraving!", W + '/w01', [(0, 1.18), (1.18, 2.5), (2.68, 4.16)], 1.3),
 (3.05, 4.4, "Penalty to France!", W + '/w03', [(0, 1.36)], 1.22),
 (4.42, 5.74, "Mbappé scores!", W + '/w03', [(1.4, 3.04)], 1.25),
 (5.75, 7.15, "Ninety-seven seconds later...", W + '/w04', [(.18, 1.95)], 1.3),
 (7.18, 8.1, "volley", RG + '/a', [(6.33, 7.40)], 1.2),
 (8.1, 9.0, "strike", RG + '/b', [(.05, 1.02)], 1.15),
 (9.02, 9.9, "hand on it", RG + '/b', [(1.13, 2.23)], 1.3),
 (9.88, 10.75, "two-two", RG + '/b', [(2.37, 3.48)], 1.3),
 (10.76, 11.64, "Rub it out!", W + '/w05', [(1.0, 2.04)], 1.2),
 (11.65, 12.4, "Messi!", W + '/w06', [(1.2, 2.1)], 1.25),
 (12.42, 13.72, "Engrave it again!", W + '/w06', [(3.06, 4.72)], 1.3),
 (13.74, 14.32, "No!", W + '/w07', [(.1, .76)], 1.15),
 (14.34, 15.83, "Mbappé! A hat-trick!", W + '/w07', [(.84, 2.76)], 1.3),
 (15.85, 18.05, "Last minute, France are clean through...", W + '/w08', [(0, 2.84)], 1.3),
 (18.1, 19.33, "What a save!", W + '/w08', [(2.86, 4.24)], 1.15),
 (19.35, 20.18, "Penalties!", W + '/w09', [(0, 1.0)], 1.3),
 (20.2, 21.2, "The keeper saves one,", W + '/w09', [(1.05, 2.32)], 1.3),
 (21.2, 22.62, "then throws the ball away!", W + '/w09', [(2.38, 4.16)], 1.3),
 (22.65, 23.58, "Montiel...", W + '/w10', [(0, 1.04)], 1.2),
 (23.6, 26.38, "scores! Argentina are world champions!", W + '/w10', [(1.16, 4.72)], 1.3),
 (26.4, 29.8, "Messi's cup, or Mbappé's hat-trick? Who owned the final?", W + '/w12', [(0, 1.16), (1.22, 4.32)], 1.3),
]
def el_line(t0, tmax, line, take, parts, sp):   # joins the kept pieces with 8 ms fades, then speeds up
    x = el(take + '.mp3'); f = int(.008 * SR); out = []
    for a_, b_ in parts:
        y = x[int(a_ * SR): int(b_ * SR)].copy(); on = np.where(np.abs(y) > .02 * np.abs(y).max())[0]; y = y[max(0, on[0] - f): on[-1] + 6 * f].copy(); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); out.append(y)
    y = np.concatenate(out); raw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={sp}', '-f', 'f32le', '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).astype(float); y = y / (np.abs(y).max() + 1e-9) * .9; end = t0 + len(y) / SR
    print(f'@{t0:5.2f} -> {end:5.2f} (max {tmax}) x{sp} "{line}"'); LATE.append((line, end, tmax)) if end > tmax + .02 else None; return y
NX, LATE = [], []
for t0, tmax, line, take, parts, sp in NARR:
    NX.append((t0, el_line(t0, tmax, line, take, parts, sp))); CUES.append((t0, 'commentator ' + ' '.join(line.lower().split()[:2]), None))
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    if fn: fn(t0)
m.cta(D - 2.4)
assert not LATE, LATE
# =====================================================================  DESK
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX:
        a0, a1, b1 = t0 - att, t0, t0 + len(x) / SR; b2 = b1 + rel
        g = np.maximum(g, np.interp(k_, [a0, a1, b1, b2], [0, 1, 1, 0], left=0, right=0))
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(9), 'drums': voice_env(6), 'bass': voice_env(6), 'fx': voice_env(5), 'vox': voice_env(12)}  
class Desk72(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk72(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .85; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.room('fx', 'hall', .12)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep72-full-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems-full'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
