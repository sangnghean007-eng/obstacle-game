"""Ep72 "THE ENGRAVER" sound (World Cup final 2022). Music: an ElevenLabs instrumental tango chase; it stops dead for the last-minute save and comes back with the shoot-out,
so its final hit lands on the question. Signature: hammer-on-chisel ticks for every engraved letter and a sander screaming the name away again.
Commentator: the ElevenLabs library voice "British Football Announcer" (a generic voice, not an imitation of anyone)."""
import os, sys, wave, subprocess, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, bp, hp
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene.html)
T = dict(HOOK=0, G23=0.9, G36=1.42, BACK=1.95, SMUG=2.65, PEN=3.3, G80=5.18, LATER=5.8, VOL=6.75, HIT=7.4, G81=7.85, RUB=9.1, EXT=10.2, G108=10.35, AGAIN=11.15, NO=12.3, G118=12.9, HAT=13.85, RUN=14.75, FRA=15.75, SPREAD=16.45, SAVE=17.35, ROAR=17.75, PENS=18.75, THROW=20.75, BEG=22.05, MONT=23.0, CHAMP=23.8, KISS=25.9, DONE=27.2, Q=28.9, END=32.9)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=72); r = np.random.default_rng(72072)
EL = os.path.join(H, '..', 'sfx', 'el')
def el(name, tempo=1.0):
    af = ['-af', f'atempo={tempo:.3f}'] if abs(tempo - 1) > .005 else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, name), *af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
# ---------- music: tape A until the one-on-one, silence for the save, then the rest of the track timed so the last chord (29.35 s in the file) hits at FINAL
beat = el('ep72/tango_chase_34s.mp3'); stems = {k: np.zeros(N) for k in ('lead', 'drums', 'bass')}
CUT, BACK, FINAL = T['SPREAD'] - .1, T['ROAR'], T['END'] - 1.0
n1 = int(CUT * SR); stems['lead'][:n1] = beat[:n1]
i0 = int(BACK * SR); src = int(29.35 * SR) - int((FINAL - BACK) * SR); tail = beat[src: src + N - i0].copy(); f_ = int(.05 * SR); tail[:f_] *= np.linspace(0, 1, f_); stems['lead'][i0: i0 + len(tail)] = tail
G = [(0, .85), (T['NO'], .8), (T['NO'] + .05, .25), (T['G118'], .25), (T['G118'] + .1, .8), (CUT - .3, .7), (CUT, 0), (BACK, 0), (BACK + .05, .7), (T['BEG'], .7), (T['BEG'] + .1, .3), (T['MONT'] - .05, .3), (T['MONT'] + .1, .95), (T['KISS'], .9), (T['KISS'] + .3, .6), (T['Q'], .8), (D, .9)]
stems['lead'] *= np.interp(k_, [g[0] for g in G], [g[1] for g in G])
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def cut(name, a, b, fade=.15): x = el(name)[int(a * SR): int(b * SR)].copy(); n = int(fade * SR); x[-n:] *= np.linspace(1, 0, n); return x
def hammer(t, g=.3):   # steel hammer on a chisel: click + two ringing partials, new pitch every blow
    f = 2300 * r.uniform(.92, 1.1); k = tt(.22); F((bp(noise(.22), 1500, 8000) * np.exp(-k * 160) * .8 + (np.sin(2 * np.pi * f * k) + .6 * np.sin(2 * np.pi * f * 1.51 * k)) * np.exp(-k * 28) * .5), t, .15, g, .08)
BLOWS = (.45, 1.17, 1.93, 2.77)   # seconds in the engraver clip where the hammer lands
def hammers(t0, t1, off, g=.3): [hammer(t0 + (b - off) / 1.6, g) for b in BLOWS if t0 <= t0 + (b - off) / 1.6 < t1]   # same offsets and speed as PLAY.e1 in scene.html
def sander(t, d, g=.3):   # sander: buzzing motor that bends when it bites + grit
    k = tt(d); f = 190 + 60 * np.sin(2 * np.pi * 2.3 * k) + 120 * k / d; ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sign(np.sin(ph)) * .35 + bp(noise(d), 2500, 9000) * .5; F(x * np.minimum(1, k / .06) * np.minimum(1, (d - k) / .1), t, 0, g, .08)
def goal(t, big=1.0):
    F(el('penalty_kick_net.mp3'), t - .15, 0, .45, .1); m.sub_boom(t + .02, .35 * big); m.boom(t + .05, .2 * big); F(cut('goal_roar.mp3', 0, 2.2, .8), t + .05, 0, .55 * big, .3); m.crowd(t + .1, 'cheer', 1.2, .08, 0)
CUES = [
 (0.0, 'hammer: engraving ARGENTINA', lambda t: hammers(0, T['G23'], .13, .34)),
 (0.0, 'stadium bed', lambda t: F(cut('ep70/crowd_tense.mp3', 0, 6, .5), t, 0, .3, .2)),
 (T['G23'], 'messi 23: net', lambda t: goal(t, .5)),
 (T['G36'], 'di maria 36: smack', lambda t: m.smack(t, .4)),
 (T['BACK'], 'hammer: faster', lambda t: hammers(T['BACK'], T['SMUG'], .95, .2)),
 (T['SMUG'] + .05, 'DONE stamp + coin', lambda t: [m.smack(t, .4), m.xylo_rise(t + .05, .14)]),
 (T['PEN'], 'penalty whistle', lambda t: F(cut('ref_whistle_long.mp3', 0, .7), t, 0, .42, .2)),
 (T['PEN'] + .3, 'record scratch: not done', lambda t: m.record_scratch(t, .16)),
 (T['G80'] - .12, 'penalty strike', lambda t: m.smack(t, .5)),
 (T['G80'], 'GOAL 2-1', lambda t: goal(t, .8)),
 (T['LATER'], '97 seconds: fast clock', lambda t: [F(bp(noise(.03), 2500, 7000) * np.exp(-tt(.03) * 90), t + i * .075, .2 * (-1) ** i, .3, .05) for i in range(12)]),
 (T['VOL'], 'swell into the volley', lambda t: F(cut('ep70/slowmo_swell.mp3', 1.3, 2.05, .05), t, 0, .55, .1)),
 (T['HIT'], 'volley: smack', lambda t: [m.smack(t, .7), m.whoosh(t + .03, .25, .16, True, 0)]),
 (T['G81'], 'GOAL 2-2', lambda t: goal(t, 1.0)),
 (T['RUB'], 'sander', lambda t: sander(t, T['EXT'] - T['RUB'], .32)),
 (T['RUB'] + .1, 'crowd laugh', lambda t: m.crowd(t, 'laugh', 1.0, .06, .2)),
 (T['G108'], 'GOAL 3-2', lambda t: goal(t, .8)),
 (T['AGAIN'], 'hammer: engraving again', lambda t: hammers(t, T['NO'], .2, .22)),
 (T['NO'], 'NOOO: fail horn', lambda t: m.fail_horn(t, .16)),
 (T['NO'] + .02, 'hammer dropped: clang', lambda t: m.clang(t, .22)),
 (T['G118'], 'GOAL 3-3', lambda t: goal(t, 1.0)),
 (T['HAT'], 'hat-trick: trailer boom', lambda t: F(cut('ep70/trailer_boom.mp3', 0, 1.6, .6), t, 0, .4, .15)),
 (T['RUN'], 'one on one: crowd gasp', lambda t: m.crowd(t, 'gasp', .8, .04, 0)),
 (T['RUN'] + .1, 'sprint steps', lambda t: [m.thump(t + i * .16, .16) for i in range(6)]),
 (T['FRA'], 'hammer: FRANCE, just in case', lambda t: hammers(t, T['SPREAD'], .95, .45)),
 (T['SPREAD'] - .1, 'music dies: heartbeat', lambda t: [F(cut('heartbeat_hush.mp3', 0, .6), t + i * .45, 0, .75, .05) for i in range(2)]),
 (T['SPREAD'] - .1, 'held-breath stadium', lambda t: F(cut('ep70/crowd_tense.mp3', 8, 9.3, .1), t, 0, .3, .2)),
 (T['SAVE'], 'save: thud', lambda t: [m.smack(t, .75), m.thump(t, .5)]),
 (T['SAVE'] + .12, 'save: stadium roar', lambda t: F(cut('goal_roar.mp3', 0, 2.0, .8), t, 0, .5, .3)),
 (T['PENS'], 'shoot-out whistle', lambda t: F(cut('ref_whistle_long.mp3', 0, .5), t, 0, .35, .2)),
 (T['PENS'] + 1.05, 'coman saved: glove smack', lambda t: [m.smack(t, .6), m.sub_boom(t, .25)]),
 (T['THROW'] + .1, 'ball thrown away: slide whistle', lambda t: m.slide_whistle(t, True, .5, .13)),
 (T['THROW'] + .75, 'missed: boing', lambda t: m.spring(t, .22)),
 (T['BEG'], 'engraver cries', lambda t: m.crowd(t, 'cry', .8, .07, -.2)),
 (T['BEG'] + .05, 'drum roll', lambda t: m.timpani(t, 90, .3, .75)),
 (T['MONT'], 'MONTIEL: net', lambda t: goal(t, 1.0)),
 (T['CHAMP'], 'trophy up: trailer boom', lambda t: F(cut('ep70/trailer_boom.mp3', 0, 2.2, .8), t, 0, .4, .2)),
 (T['CHAMP'] + .15, 'fireworks', lambda t: F(cut('fireworks_stadium.mp3', 0, 3, .8), t, 0, .35, .3)),
 (T['CHAMP'] + .3, 'crowd chant', lambda t: F(cut('ep70/crowd_chant.mp3', 3, 7.5, 1.2), t, 0, .32, .2)),
 (T['DONE'], 'hammer: finishing the name', lambda t: hammers(t, t + .55, 1.75, .4)),
 (T['DONE'] + .65, 'gold gleam: xylo', lambda t: m.xylo_rise(t, .16)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .3, .12, False, 0)),
 (T['Q'] + .1, 'card A pop', lambda t: m.pop(t, .16)),
 (T['Q'] + .85, 'card B pop', lambda t: m.pop(t, .16)),
]
VOICE_LINES = []
# which file, which pieces of it are kept (seconds), speed (pitch kept, never above 1.3)
ELE_TAKES = {'w01': ('w01', [(0, 1.18), (1.18, 2.5), (2.68, 4.16)], 1.22),
         'w03': ('w03', [(0, 1.36), (1.4, 3.04)], 1.22),
         'w04': ('w04', [(0.18, 1.95), (2.26, 3.7), (3.76, 4.64)], 1.25),
         'w05': ('w05', [(1.0, 2.04)], 1.1),
         'w06': ('w06', [(1.2, 2.1), (3.06, 4.72)], 1.2),
         'w07': ('w07', [(0.1, 0.76), (0.84, 2.76)], 1.18),
         'w08a': ('w08', [(0, 2.84)], 1.2),
         'w08b': ('w08', [(2.86, 4.24)], 1.15),
         'w09': ('w09', [(0, 1.0), (1.05, 2.32), (2.38, 4.16)], 1.25),
         'w10': ('w10', [(0, 1.04), (1.16, 4.72)], 1.25),
         'w11': ('w11', [(0.1, 1.95), (2.42, 3.76)], 1.15),
         'w12': ('w12', [(0, 1.16), (1.22, 4.32)], 1.25)}
# start, latest end, the words heard, take
NARR = [
        (0.05, 3.3, "Ten minutes left, Argentina two up... start engraving!", 'w01'),
        (3.33, 5.8, "Penalty to France! Mbappé scores!", 'w03'),
        (5.85, 9.15, "Ninety-seven seconds later... Mbappé again! Two-two!", 'w04'),
        (9.2, 10.2, "Rub it out!", 'w05'),
        (10.25, 12.4, "Messi! Engrave it again!", 'w06'),
        (12.45, 14.7, "No! Mbappé! A hat-trick!", 'w07'),
        (14.75, 17.2, "Last minute, France are clean through...", 'w08a'),
        (17.5, 18.7, "What a save!", 'w08b'),
        (18.8, 22.1, "Penalties! The keeper saves one, then throws the ball away!", 'w09'),
        (22.2, 25.95, "Montiel... scores! Argentina are world champions!", 'w10'),
        (26.05, 28.85, "After thirty-six years... you can engrave it now.", 'w11'),
        (28.95, 32.4, "Messi's cup, or Mbappé's hat-trick? Who owned the final?", 'w12'),
        ]
def el_line(t0, tmax, line, key):   # joins the kept pieces with 8 ms fades, then speeds up
    take, parts, sp = ELE_TAKES[key]; x = el(f'ep72/{take}.mp3'); f = int(.008 * SR); out = []
    for a_, b_ in parts:
        y = x[int(a_ * SR): int(b_ * SR)].copy(); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); out.append(y)
    y = np.concatenate(out); raw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={sp}', '-f', 'f32le', '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).astype(float); y = y / (np.abs(y).max() + 1e-9) * .9; end = t0 + len(y) / SR
    print(f'@{t0:5.2f} -> {end:5.2f} (max {tmax}) x{sp} "{line}"'); assert end <= tmax + .02, (line, end, tmax); return y
NX = []
for t0, tmax, line, key in NARR:
    NX.append((t0, el_line(t0, tmax, line, key))); CUES.append((t0, 'commentator ' + ' '.join(line.lower().split()[:2]), None))
_env = np.zeros(int(D * 30) + 1)
for t0, x in NX:
    for j in range(int(len(x) / SR * 30)):
        seg = x[int(j * SR / 30): int((j + 1) * SR / 30)]
        if len(seg): _env[int(t0 * 30) + j] = max(_env[int(t0 * 30) + j], min(1.0, float(np.sqrt(np.mean(seg ** 2))) * 6))
open(os.path.join(H, 'vox_env.js'), 'w').write('window.VOX=[' + ','.join(f'{v:.2f}' for v in _env) + '];\n')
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
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep72-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
