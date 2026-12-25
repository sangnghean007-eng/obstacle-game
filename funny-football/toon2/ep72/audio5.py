"""Ep72 "THE ENGRAVER" sound for v3 (scene5.html + epic.js): the music is cut dead before the volley, the save and the last penalty; a heartbeat is all that is left; then everything lands at once.
 Signature: hammer-on-chisel ticks for every engraved letter and a sander screaming the name away again.
Commentator: the ElevenLabs library voice "British Football Announcer" (a generic voice, not an imitation of anyone)."""
import os, sys, wave, subprocess, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, bp, hp
from mix import Desk
from fx2 import Mix2
# ---------- timeline: read from tl5.js, the file the picture uses
import json, re
SHORT = os.environ.get('CUT') == 'short'; TLF = 'tl5s.js' if SHORT else 'tl5.js'   # CUT=short: the 50 s cut; shots it leaves out sit at FAR and stay silent
FAR = 1e6
class Shots(dict):
    def __missing__(self, k): return FAR
_tl = json.loads(re.search(r'TL = (\[.*?\]);', open(os.path.join(H, TLF)).read(), re.S).group(1)); T, _t = Shots(), 0
for _k, _d in _tl: T[_k] = round(_t, 3); _t += _d
IN = T['NETM'] + .46   # Montiel's ball hits the net
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=72); r = np.random.default_rng(72072)
EL = os.path.join(H, '..', 'sfx', 'el')
def el(name, tempo=1.0):
    af = ['-af', f'atempo={tempo:.3f}'] if abs(tempo - 1) > .005 else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, name), *af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
NAR = json.loads(re.search(r'NAR = (\[.*?\]);', open(os.path.join(H, TLF)).read(), re.S).group(1)); NARD = json.loads(re.search(r'NARD = (\{.*\});', open(os.path.join(H, 'nar.js')).read()).group(1))
# ---------- music: dark score under the hook, tango for the recap, a false choir for the dream, silence for the leg, the real anthem for the winner
beat, score = el('ep72/tango_chase_34s.mp3'), el('ep70/score_70s.mp3'); stems = {k: np.zeros(N) for k in ('lead', 'drums', 'bass')}
def lay(x, src, t0, t1, g, fi=.02, fo=.12):
    if t0 >= D: return
    n = int((t1 - t0) * SR); y = x[int(src * SR): int(src * SR) + n].copy(); n = len(y); e = np.minimum(1, np.arange(n) / (fi * SR)) * np.minimum(1, (n - np.arange(n)) / (fo * SR)); stems['lead'][int(t0 * SR): int(t0 * SR) + n] += y * e * g
ant = el('ep70/anthem_35s.mp3')
lay(score, 10.0, 0, T['HANG'] + 1.2, .55, .01, .03)
if SHORT: lay(beat, 0, T['G23'], T['CLOCK'], .62); lay(beat, 15.0, T['NET81'] + .1, T['RUN'] + .1, .75, .02, .3)
else:
    lay(beat, 0, T['G23'], T['PEN'] + .1, .62); lay(beat, T['PEN'] - T['G23'], T['PEN'] + .1, T['CLOCK'], .55); lay(beat, T['NOD'] - T['G23'], T['NOD'], T['WIND'], .8, .05, .25)
    lay(beat, 15.0, T['ROAR'], T['WEEP'], .75, .02, .3); lay(beat, 15.0 + T['WEEP'] - T['ROAR'], T['WEEP'], T['RUN'] + .1, .5, .3, .2)
lay(score, 47.2 - (T['DNET'] + .3 - T['PHOTO']), T['PHOTO'], T['GLITCH'] + .1, .75, .5, .02)   # builds under the run and bursts on the goal that never was
lay(score, 2.0, T['LEG'], T['MONT'] if SHORT else T['PENS'], .8, .2, .3)
if not SHORT: lay(beat, 5.0, T['PENS'], T['MONT'], .6, .05, .3)
lay(ant, 20.9, IN, (T['Q'] if SHORT else T['LAST']) + .4, 1.1, .02, .8); lay(score, 58.0, T['Q'], D, .7, .05, .5)
G = [(0, 1), (D, 1)]
stems['lead'] *= np.interp(k_, [g[0] for g in G], [g[1] for g in G])
def F(x, t, pan=0, g=1.0, rev=.1):
    if t < D and len(x): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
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
def lub(t, g=.8):   # lub-dub: low thumps with enough 110-220 Hz to be heard on a phone speaker
    for dt, f0, a_ in ((0, 62, 1.0), (.23, 74, .7)):
        k = tt(.34); f = f0 * (1 + .9 * np.exp(-k * 38)); ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph) + .55 * np.sin(2 * ph + .4) + .3 * np.sin(3 * ph); F(x * np.exp(-k * 13) * np.minimum(1, k / .006), t + dt, 0, .40 * g * a_, .12)
def hb(t0, t1, per, g=.8):   # heartbeat, slowing or not
    t = t0
    while t < t1 - .25: lub(t, g); t += per
def bed(t0, t1, g=.26):
    if t0 < D: F(cut('ep70/crowd_tense.mp3', t0 % 5, t0 % 5 + (t1 - t0), min(.4, (t1 - t0) / 3)), t0, 0, g, .2)
def fire(t, d, g=.35): F(cut('fire_ball_whoosh.mp3', .45, .45 + d, d * .4), t, 0, g, .15)
def blast(t, big=1.0): m.sub_boom(t, .5 * big); m.boom(t + .01, .35 * big); F(cut('ep70/trailer_boom.mp3', 0, 1.8, .9), t, 0, .42 * big, .25); F(cut('goal_roar.mp3', 0, 3.0, 1.2), t + .05, 0, .62 * big, .3); F(cut('fireworks_stadium.mp3', 0, 1.6, .7), t + .1, 0, .25 * big, .3)
CUES = [
 (0.0, 'hook: hit', lambda t: [m.sub_boom(t, .4), F(cut('ep70/trailer_boom.mp3', 0, 1.6, .8), t, 0, .35, .2), bed(0, T['HANG'] + 1.2, .22)]),
 (min(T['OVER'], T['HANG']) if not SHORT else T['RUNH'] + .3, 'hook: heartbeat', lambda t: hb(t, T['HANG'] + 1.0, .8, .75)),
 (T['HANG'] + .14, 'hook: strike', lambda t: m.smack(t, .5)),
 (T['HANG'] + 1.2, 'shutter click: the frame', lambda t: [m.smack(t, .5), F(bp(noise(.05), 2000, 9000) * np.exp(-tt(.05) * 60), t, 0, .5, .1), F(bp(noise(.05), 1500, 7000) * np.exp(-tt(.05) * 70), t + .09, 0, .4, .1), m.sub_boom(t, .3)]),
 (T['REW'], 'rewind: scratch', lambda t: [F(cut('record_scratch_stop.mp3', 0, .8, .1), t, 0, .45, .05), m.whoosh(t + .1, .6, .25, True, 0)]),
 (T['G23'], 'stadium bed', lambda t: [bed(T['G23'], T['DONE']), bed(T['NOD'], T['WIND'])]),
 (T['G23'] + .35, 'messi 23: strike', lambda t: [m.smack(t, .55), F(cut('goal_roar.mp3', 0, 1.3, .5), t + .1, 0, .34, .3)]),
 (T['G36'] + .3, 'di maria 36: strike', lambda t: [m.smack(t, .7), F(cut('goal_roar.mp3', .2, 1.5, .5), t + .1, 0, .34, .3)]),
 (T['DONE'], 'hammer: engraving', lambda t: HAM(t, min(T['PEN'], T['NET80']) - .1)),
 (T['PEN'], 'penalty whistle', lambda t: F(cut('ref_whistle_long.mp3', 0, .7), t, 0, .35, .3)),
 (T['PEN'] + .98, 'penalty strike', lambda t: m.smack(t, .65)),
 (T['NET80'] + .34, 'GOAL 2-1', lambda t: goal(t, .85)),
 (T['CLOCK'] + .1, 'nobody breathes: crickets', lambda t: (lambda x: F(x / (np.abs(x).max() + 1e-9), t, 0, .1, .1))(cut('crickets_silence.mp3', .5, 2.2, .3))),
 (T['CLOCK'] + .25, '97 seconds: fast clock', lambda t: [F(bp(noise(.03), 2500, 7000) * np.exp(-tt(.03) * 90), t + i * .083, .2 * (-1) ** i, .3, .05) for i in range(13)]),
 (T['CLOCK'] + 1.2, 'LATER stamp', lambda t: m.smack(t, .4)),
 (T['NOD'] + .4, 'header', lambda t: m.thump(t, .4)),
 (T['NOD'] + 1.07, 'thuram: one touch', lambda t: m.smack(t, .45)),
 (T['WIND'], 'volley: heartbeat only', lambda t: hb(t + .02, T['FLY'], .62, .9)),
 (T['FLY'] - .85, 'swell into the volley', lambda t: F(cut('ep70/slowmo_swell.mp3', 1.2, 2.15, .02), t - .1, 0, 1.5, .1)),
 (T['FLY'] + .02, 'VOLLEY: blast', lambda t: [m.smack(t, .95), m.sub_boom(t, .45), m.boom(t, .3), fire(t + .02, 1.1, .5)]),
 (T['GLOVE'] + .57, 'glove touch', lambda t: m.smack(t, .55)),
 (T['NET81'] + .05, 'GOAL 2-2: blast', lambda t: blast(t, 1.0)),
 (T['ROAR'], 'pyro', lambda t: fire(t, 1.5, .4)),
 (T['CROWD'], 'stadium shakes', lambda t: [F(cut('ep70/crowd_chant.mp3', .5, 2.4, .7), t, 0, .45, .25), fire(t + .15, 1.0, .35)]),
 (T['RUB'], 'sander', lambda t: sander(t, T['EXT'] - T['RUB'], .3)),
 (T['EXT'] + .42, '108: poke', lambda t: m.smack(t, .5)),
 (T['EXT'] + .8, 'GOAL 3-2', lambda t: goal(t, .8)),
 (T['AGAIN'], 'hammer: engraving again', lambda t: HAM(t, T['G118'])),
 (T['G118'] + .64, '118 strike', lambda t: [m.smack(t, .85), m.thump(t, .4)]),
 (T['NET118'] + .24, 'GOAL 3-3', lambda t: goal(t, 1.0)),
 (T['CELE'], 'pyro 3-3', lambda t: fire(t, 1.1, .3)),
 (T['WEEP'], 'keeper cries', lambda t: m.crowd(t, 'cry', 1.2, .08, 0)),
 (T['HEADS'] + .3, 'crowd gasp', lambda t: m.crowd(t, 'gasp', .9, .04, 0)),
 (T['RUN'] + .05, 'sprint steps', lambda t: [m.thump(t + i * .2, .18) for i in range(5)]),
 (T['PHOTO'], 'the photo lands', lambda t: [m.smack(t + .02, .4), m.whoosh(t + 1.2, .7, .16, True, 0)]),
 (T['KFACE'], 'the run: heartbeat', lambda t: hb(t, T['BOOT'] + .9, .7, .6)),
 (T['BOOT'] + 1.0, 'he hits it', lambda t: [m.smack(t, .95), m.boom(t, .3), fire(t, .8, .4)]),
 (T['DNET'] + .3, 'DREAM GOAL', lambda t: blast(t, 1.0)),
 (T['DCROWD'], 'dream: France sings', lambda t: F(cut('ep70/crowd_chant.mp3', 3, 5.9, .1), t, 0, .4, .3)),
 (T['DENG'], 'dream: hammer', lambda t: HAM(t, T['GLITCH'] - .15)),
 (T['GLITCH'] + .1, 'the dream tears', lambda t: [F(cut('record_scratch_stop.mp3', 0, .9, .1), t, 0, .6, .05), F(noise(.5) * np.sign(np.sin(2 * np.pi * 23 * tt(.5))) * np.linspace(1, 0, len(tt(.5))), t + .05, 0, .07, .05), m.sub_boom(t, .4)]),
 (T['GLITCH'] + 1.2, 'letters fall off', lambda t: [hammer(t + i * .12, .14) for i in range(6)]),
 (T['BREATH'], 'the world stops', lambda t: [lub(t + x, 1.0 - .1 * i) for i, x in enumerate((.1, .85))]),
 (T['SMASH'], 'SAVE: blast', lambda t: [m.smack(t, 1.0), m.thump(t, .7), blast(t + .01, 1.0)]),
 (T['KEEP'] + .05, 'keeper pyro', lambda t: [fire(t, 1.3, .35), F(cut('ep70/crowd_chant.mp3', 0, 2.0, .8), t - .3, 0, .4, .2), F(cut('goal_roar.mp3', .3, 1.9, .9), t, 0, .45, .3)]),
 (T['PENS'], 'shoot-out whistle', lambda t: F(cut('ref_whistle_long.mp3', 0, .45), t, 0, .32, .2)),
 (T['COS'] - .15, 'coman: strike', lambda t: m.smack(t, .55)),
 (T['COS'] + .33, 'coman saved: gloves', lambda t: [m.smack(t, .7), m.sub_boom(t, .3), F(cut('goal_roar.mp3', 0, 1.2, .5), t + .04, 0, .4, .3)]),
 (T['THROW'] + .6, 'ball thrown away: slide whistle', lambda t: m.slide_whistle(t, True, .6, .14)),
 (T['MONT'], 'montiel: shhh, then only his heart', lambda t: [F(cut('shhh_echo.mp3', 0, 1.1, .5), t, 0, .3, .2), hb(t + .2, T['NETM'] - .35, .72, .95)]),
 (T['NETM'] - .2, 'montiel: strike', lambda t: m.smack(t, .9)),
 (IN, 'MONTIEL: blast', lambda t: [F(el('penalty_kick_net.mp3'), t - .15, 0, .5, .1), blast(t, 1.15)]),
 (T['SHIRT'], 'crowd chant', lambda t: F(cut('ep70/crowd_chant.mp3', 3, 7.2, 1.8), t, 0, .32, .2)),
 (T['LIFT'], 'trophy up: trailer boom', lambda t: F(cut('ep70/trailer_boom.mp3', 0, 2.0, .8), t + .3, 0, .35, .2)),
 (T['LIFT'] + .15, 'fireworks', lambda t: F(cut('fireworks_stadium.mp3', 0, 2.4, .8), t, 0, .33, .3)),
 (T['CUT'], 'hammer: the last letters', lambda t: HAM(t, T['LAST'] - .4)),
 (T['CUT'] + .95, 'coin', lambda t: m.xylo_rise(t, .14)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .3, .12, False, 0)),
 (T['Q'] + .1, 'card A pop', lambda t: m.pop(t, .16)),
 (T['Q'] + .97, 'card B pop', lambda t: m.pop(t, .16)),
 (T['Q'] + 1.25, 'three goals pop in', lambda t: [m.pop(t + i * .2, .15) for i in range(3)]),
]
VOICE_LINES = []
# which file, which pieces of it are kept (seconds), speed (pitch kept, never above 1.3)
W, RG = 'ep72', 'rig7'
# start, latest end, words heard, take, kept pieces, speed
def at(k, d=0): return round(T[k] + d, 3)
NARR = [
 (at('PEN', .05), at('NET80', .1), "Penalty to France!", W + '/w03', [(0, 1.37)], 1.0),
 (at('NET80', .3), at('CLOCK', .27), "Mbappé scores!", W + '/w03', [(1.4, 3.04)], 1.3),
 (at('NOD', .14), at('NOD', 1.1), "Mbappé nods it on", RG + '/a', [(4.0, 5.23)], 1.3),
 (at('NOD', 1.12), at('WIND', .1), "Thuram", RG + '/a', [(5.45, 6.1)], 1.0),
 (at('FLY', .1), at('GLOVE', .3), "Volley!", RG + '/b', [(.05, 1.02)], 1.1),
 (at('GLOVE', .2), at('NET81', .1), "He gets a hand to it!", RG + '/b', [(1.12, 2.23)], 1.25),
 (at('NET81', .12), at('ROAR', .2), "Goal!", RG + '/b', [(2.37, 3.48)], 1.0),
 (at('ROAR', .25), at('RUB', .1), "Mbappé has broken Argentina!", RG + '/b', [(6.3, 8.45)], 1.3),
 (at('RUB', .12), at('EXT', .05), "Rub it out!", W + '/w05', [(1.0, 2.06)], 1.1),
 (at('NET118', .16 if SHORT else -.12), at('NET118', .82 if SHORT else .6), "No!", W + '/w07', [(.05, .8)], 1.0),
 (at('NET118', .6) if not SHORT else FAR, at('WEEP', .3), "Mbappé! A hat-trick!", W + '/w07', [(.84, 2.76)], 1.15),
 (at('WEEP', .15), at('RUN', .03), "Somebody get that keeper a towel!", RG + '/b', [(8.55, 11.05)], 1.25),
 (at('SAVE', .3), at('LEG', .1), "What a save!", W + '/w08', [(2.75, 4.24)], 1.0),
 (at('COS', .1), at('THROW', .15), "The keeper saves one,", W + '/w09', [(1.02, 2.34)], 1.15),
 (at('THROW', .18), at('MONT', .1), "then throws the ball away!", W + '/w09', [(2.36, 4.18)], 1.25),
 (at('MONT', .3) if not SHORT else FAR, at('MONT', 1.6), "Montiel...", W + '/w10', [(0, 1.04)], 1.0),
 (at('NETM', .55), at('SHIRT', .28), "scores!", W + '/w10', [(1.03, 2.0)], 1.0),
 (at('SHIRT', .28), at('LIFT', 1.62), "Argentina are world champions!", W + '/w10', [(2.1, 4.6)], 1.0),
 (at('KISS', .25), at('CUT', .05), "After thirty-six years...", W + '/w11', [(.05, 2.05)], 1.0),
 (at('CUT', .06), at('LAST', .1), "you can engrave it now.", W + '/w11', [(2.4, 3.75)], 1.0),
]
def el_line(t0, tmax, line, take, parts, sp):   # joins the kept pieces with 8 ms fades, then speeds up
    x = el(take + '.mp3'); f = int(.008 * SR); out = []
    for a_, b_ in parts:
        y = x[int(a_ * SR): int(b_ * SR)].copy(); on = np.where(np.abs(y) > .02 * np.abs(y).max())[0]; y = y[max(0, on[0] - f): on[-1] + 6 * f].copy(); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); out.append(y)
    y = np.concatenate(out); raw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={sp}', '-f', 'f32le', '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).astype(float); y = y / (np.abs(y).max() + 1e-9) * .9; end = t0 + len(y) / SR
    print(f'@{t0:5.2f} -> {end:5.2f} (max {tmax}) x{sp} "{line}"'); LATE.append((line, end, tmax)) if end > tmax + .02 else None; return y
NX, LATE = [], []
NARX = []   # the narrator: low, close and calm against the shouting commentator
for n_, k0, d0 in NAR:
    x = el(f'ep72/nar/{n_}.mp3'); x = hp(x, 70) if 'hp' in globals() else x; NARX.append((T[k0] + d0, x / np.abs(x).max() * .9)); CUES.append((T[k0] + d0, 'narrator ' + n_, None))
for t0, tmax, line, take, parts, sp in NARR:
    if t0 >= D: continue
    NX.append((t0, el_line(t0, tmax, line, take, parts, sp))); CUES.append((t0, 'commentator ' + ' '.join(line.lower().split()[:2]), None))
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    if fn and t0 < D: fn(t0)
m.cta(D - 2.4)
assert not LATE, LATE
# =====================================================================  DESK
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX + NARX:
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
for t0, x in NX: d.add('crowd', x, t0, 1.05, 0)
for t0, x in NARX: d.add('crowd', x, t0, 1.45, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep72-v3-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems-full'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
