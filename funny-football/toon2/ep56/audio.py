"""Ep56 "NO ROOM" (Ronaldo's 988th goal) sound: Arabic-pop groove in maqam HIJAZ on D (oud-style plucks + darbuka), 100 BPM.
HOOK: the HIJAZ RISE, four oud notes D-Eb-F#-G ("da-da-da-DAAA"). It plays on the goal, on GOAL ✓, on the trophy lift,
on the idea bulb, and TWIST: when the trophy lands on Rakan's empty shelf it plays in plain D MAJOR (D-E-F#-G) with a bell.
  0.0  stadium hush, darbuka roll builds under the corner; HEADER thwack, net swish, crowd roar, HOOK
  3.1  SIUUU -> the groove starts; 4.0 FREEZE: record scratch, music stops, heartbeat + clock ticks (the VAR fear)
  5.2  GOAL ✓: ding + HOOK, groove back (soft under NARRATOR 1)
 13.0  trophy room: shelf creak, glass crack, SHOVE -> KA-CLANG avalanche (music stops), "No room.", idea DING
 23.2  Rakan's flat: doorbell, door creak, solo oud; trophy on the shelf = MAJOR HOOK
 31.8  stairway: tender oud + strings under NARRATOR 2, step CLUNK, question, CTA tag"""
import os, sys, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst, mtof, lp, hp, bp, adsr
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene.html)
T = dict(
    A=0.0, corner=0.2, leap=0.7, header=1.5, dive=1.55, net=2.0, count=2.3,
    B=3.0, siu=3.1, siuLand=3.6, freeze=4.0, screen=5.2, relief=5.6, N1=5.9,
    C=9.2, present=9.4, presLine=9.6, lift=11.2, flash=11.4,
    D=13.0, walk=13.1, try1=14.0, bend=14.7, try2=15.6, crack=16.3, shove=17.4, burst=18.0, pileEnd=19.6, armUp=19.9, noRoom=20.4, idea=22.0,
    E=23.2, bell=23.5, door=24.2, hand=24.8, forMe=25.2, calm=27.0, give=28.9, place=29.4, glow=29.9, jump=30.5,
    F=31.8, climb=32.0, step=32.7, N2=33.2, question=37.4,
    CTA=39.0, END=41.4)
D = T['END']; N = int(D * SR)
m = Mix2(D, ep=56); r = np.random.default_rng(5656); I = Inst(np.random.default_rng(56056))

# =====================================================================  MUSIC: maqam hijaz on D, 100 BPM
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}
def put(k, x, t, g=1.0):
    L = len(stems[k]); i = int(round(t * SR)); x = np.asarray(x, float) * g
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), L - i)
    if n > 0: stems[k][i:i + n] += x[:n]
def tt(d): return np.arange(max(1, int(d * SR))) / SR
S16 = .15   # 100 BPM
def oud(n, d, g=.5, k='lead', bright=.55):  # pluck + a little twang
    x = mixs((I.pluck(n, max(d, .25), bright), .8), (I.slap(n, max(d, .25)), .25))
    if d > .45:  # oud tremolo on long notes
        for j in range(1, int(d / .075)):
            o = int(j * .075 * SR); y = I.pluck(n, d - j * .075, bright * .7)[:len(x) - o]; x[o:o + len(y)] += y * .25 * (1 - j * .075 / d)
    put(k, x, t_now[0], g)
t_now = [0.0]
def phrase(t0, notes, g=.45, semis=0, k='lead'):
    t = t0
    for n, l in notes:
        if n: t_now[0] = t; oud(n + semis, S16 * l * .95, g, k)
        t += S16 * l
    return t
def mixs(*xs):
    n = max(len(x) for x, _ in xs); o = np.zeros(n)
    for x, g in xs: o[:len(x)] += x * g
    return o
DOUM = lambda: mixs((I.conga(False), .9), (lp(I.kick(.25, .6, 45), 400), .5))
TEK = lambda: mixs((I.rim(), .7), (I.conga(True), .45))
def darbuka(t0, t1, g=1.0, fills=True):  # maqsum: D T . T D . T .
    bar = 16 * S16; t = t0; b = 0
    while t < t1 - 1e-6:
        for i, kind in ((0, 'D'), (2, 'T'), (6, 'T'), (8, 'D'), (12, 'T'), (14, 't'), (15, 't') if fills and b % 2 else (99, '')):
            ts = t + i * S16
            if ts >= t1 or not kind: continue
            put('drums', DOUM() if kind == 'D' else TEK() * (.55 if kind == 't' else 1), ts, (.8 if kind == 'D' else .5) * g)
        for i in range(1, 16, 2):
            if t + i * S16 < t1: put('drums', I.shaker(), t + i * S16, .25 * g)
        t += bar; b += 1
CH = {'D': (38, (62, 66, 69)), 'Cm': (36, (60, 63, 67)), 'Gm': (43, (62, 67, 70)), 'Bb': (34, (62, 65, 70))}
PROG = ['D', 'Cm', 'D', 'Gm']
def bed(t0, t1, g=1.0, drums=True):
    bar = 16 * S16; t = t0; b = 0
    while t < t1 - 1e-6:
        root, v = CH[PROG[b % 4]]
        for i in (0, 6, 8, 12):
            if t + i * S16 < t1: put('bass', I.sub(root, S16 * (5 if i in (0, 8) else 1.8)), t + i * S16, .55 * g)
        for i in (2, 6, 10, 14):
            if t + i * S16 < t1:
                for q, x in enumerate(v): put('chords', I.pluck(x, .3, .35), t + i * S16 + q * .012, .1 * g)
        t += bar; b += 1
    if drums: darbuka(t0, t1, g)
HOOK = [(62, 2), (63, 2), (66, 2), (67, 6)]; HOOKMAJ = [(62, 2), (64, 2), (66, 2), (67, 6)]
PH1 = [(74, 4), (72, 2), (70, 2), (69, 4), (67, 2), (66, 2), (67, 4), (66, 2), (63, 2), (62, 8)]
PH2 = [(62, 2), (63, 2), (66, 2), (67, 2), (69, 4), (70, 2), (69, 2), (67, 4), (66, 2), (67, 2), (63, 4), (62, 4)]
def hook(t, g=.6, maj=False, semis=12): phrase(t, HOOKMAJ if maj else HOOK, g, semis)
def drone(t, d, g=.1): k = tt(d); put('chords', (np.sin(2 * np.pi * mtof(50) * k) + .5 * np.sin(2 * np.pi * mtof(57) * k)) * np.clip(k / .5, 0, 1) * np.clip((d - k) / .4, 0, 1) * .4, t, g)
# A: hush + drone, darbuka roll builds under the corner
drone(0.0, T['net'], .12)
for j in range(14): put('drums', TEK() * (.4 + j * .04), T['corner'] + j * .09, .35)
hook(T['net'] + .05, .6)
# B: groove from SIUUU, stops dead on the FREEZE, back on GOAL ✓
bed(T['siu'], T['freeze'], 1.0)
bed(T['screen'] + .35, T['C'], .85); phrase(T['screen'] + .35 + 32 * S16 * 0, PH1, .3)
# C: ceremony
bed(T['C'], T['D'], .9); phrase(T['present'], PH2, .32); hook(T['lift'], .55)
# D: trophy room, groove until the burst
bed(T['D'], T['burst'], .9); phrase(T['walk'] + .1, PH1, .3); phrase(T['walk'] + .1 + 32 * S16, PH2, .3, -12)
hook(T['idea'] + .1, .55)
# E: Rakan's flat: solo oud, then the MAJOR hook on the shelf
phrase(T['door'] + .2, [(62, 4), (63, 2), (66, 2), (67, 8), (0, 4), (69, 4), (67, 2), (66, 2), (63, 4), (62, 8)], .3, 0)
for j, ch in enumerate(['D', 'Gm', 'D']):
    root, v = CH[ch]; put('bass', I.sub(root, 1.6), T['door'] + j * 1.8, .3)
hook(T['glow'], .65, True); [put('lead', I.bell(n, 1.6), T['glow'] + .02 + j * .3, .3) for j, n in enumerate((74, 78, 81))]
bed(T['jump'], T['F'] - .1, .9)
# F: tender oud + strings under NARRATOR 2, MAJOR resolution at the question, CTA tag
for j, ch in enumerate(['D', 'Gm', 'Cm', 'D', 'D']):
    root, v = CH[ch]; put('bass', I.sub(root, 1.9), T['F'] + j * 1.9, .3); [put('chords', I.strings(x, 1.9), T['F'] + j * 1.9, .05) for x in v]
phrase(T['N2'] - .1, [(74, 6), (72, 2), (70, 4), (69, 4), (67, 8), (66, 4), (63, 4), (62, 12)], .2)
for x in (62, 66, 69, 74): put('chords', I.strings(x, 2.0), T['question'] + .05, .07)
hook(T['question'] + .1, .4, True)
bed(T['CTA'], D - .4, .7); hook(T['CTA'] + .15, .4)

# =====================================================================  FOLEY + FX
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def gl(f0, f1, d, c=1.0): return f0 + (f1 - f0) * np.linspace(0, 1, len(tt(d))) ** c
def fade(n, a=.005, rr=.03): e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(rr * SR))); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def roar(t, d=2.2, g=.35): k = tt(d); F(bp(noise(d), 300, 3500) * np.clip(k / .15, 0, 1) * np.exp(-k * 1.1), t, 0, g, .35)
def creak(t, d=.6, g=.3): k = tt(d); F(bp(np.sign(np.sin(2 * np.pi * np.cumsum(gl(90, 140, d) * (1 + .2 * np.sin(2 * np.pi * 23 * k))) / SR)) * .5, 300, 2000) * fade(len(k), .05, .1), t, -.2, g, .1)
def glass(t, g=.4): F(hp(noise(.25), 3500) * ex(.25, 14), t, .2, g, .2); [m.ding(t + j * .05, 3000 + 700 * j, g * .25, (-.3, .3)[j % 2]) for j in range(3)]
def clangs(t0, n=16, g=.3):
    for j in range(n): m.clang(t0 + j * .07 + r.uniform(0, .04), g * (1 - j / n * .5), r.uniform(-.7, .7))
def heartbeat(t0, t1):
    t = t0
    while t < t1: m.heartbeat(t, .45); t += .55
def doorbell(t, g=.35): m.ding(t, 1319, g, .3); m.ding(t + .45, 1047, g, .3)
def flashpop(t, g=.18): F(hp(noise(.06), 4000) * ex(.06, 50), t, r.uniform(-.6, .6), g, .05); m.pop(t + .02, g * .4, 2400)
CUES = [
 # A · XCU -> WIDE: the corner, the header, the net
 (0.0, 'stadium hush (low crowd murmur)', lambda t: m.crowd(t, 'cheer', 1.6, .05, 0)),
 (0.2, 'Félix corner: THWACK + whoosh up', lambda t: (m.thwack(t, .45, -.6), m.whoosh(t + .05, 1.0, .25, True, -.4))),
 (0.7, 'Ronaldo leaps: boing + whoosh', lambda t: (m.boing(t, .3, .5, 160, 480), m.whoosh(t, .5, .18, True))),
 (1.5, 'HEADER: THUD + smack', lambda t: (m.thud(t, .5), m.smack(t, .45, .2))),
 (1.55, 'Casteels dives: whoosh across', lambda t: m.whoosh(t + .05, .45, .2, False, .5)),
 (2.0, 'NET swish + crowd ROAR', lambda t: (m.net(t, .55, .4), roar(t + .05, 2.4, .4), m.crowd(t + .05, 'cheer', 2.4, .3, 0))),
 (2.3, 'career counter ticks 987 -> 988', lambda t: [m.tick(t + .3 + j * .06, j % 2 == 0, .2) for j in range(8)]),
 (2.95, 'counter lands: DING', lambda t: m.ding(t, 1568, .25, 0)),
 # B · LOW: SIUUU, the FREEZE, GOAL ✓
 (3.1, 'SIUUU jump whoosh', lambda t: m.whoosh(t, .5, .3, True)),
 (3.6, 'SIUUU landing THUD', lambda t: (m.thud(t, .55), m.crash(t, .15))),
 (4.0, 'FREEZE: record scratch, heartbeat + clock ticks', lambda t: (m.record_scratch(t - .03, .35), heartbeat(t + .25, T['screen'] - .1), [m.tick(t + .3 + j * .25, j % 2 == 0, .12) for j in range(4)])),
 (5.2, 'GOAL ✓ on the big screen: DING + crowd', lambda t: (m.ding(t, 1760, .35, 0), m.crowd(t + .05, 'cheer', 1.5, .25, 0))),
 (5.6, 'PHEW: relief breath + slide down', lambda t: (F(bp(noise(.6), 500, 2600) * np.sin(np.pi * tt(.6) / .6) ** 1.5 * .5, t, .1, .25, .05), m.slide_whistle(t + .05, False, .45, .14))),
 # C · CU: Man of the Match
 (9.2, 'flash cut whoosh', lambda t: m.whoosh(t - .05, .25, .18)),
 (9.4, 'trophy handed over: soft clink', lambda t: m.ding(t + .1, 2093, .12, -.2)),
 (11.2, 'trophy LIFT: crowd + sparkle', lambda t: (m.crowd(t, 'cheer', 1.5, .2, 0), m.sparkle(t, .8, .14))),
 (11.4, 'flashbulbs', lambda t: [flashpop(t + d) for d in (0, .35, .7, 1.05)]),
 # D · WIDE: the trophy room
 (13.0, 'whip cut', lambda t: m.whip(t - .05, .3)),
 (13.1, 'footsteps in', lambda t: [m.footstep(t + j * .28, .22, .2) for j in range(3)]),
 (14.0, 'try 1: reach up, clink', lambda t: m.ding(t + .2, 2349, .12, -.1)),
 (14.7, 'top shelf BENDS: creak', lambda t: creak(t, .7, .35)),
 (15.6, 'try 2: squeeze, squeak', lambda t: m.squeak(t, .25)),
 (16.3, 'the glass CRACKS', lambda t: glass(t, .4)),
 (17.4, 'SHOVE: strain + rattle', lambda t: (m.thump(t, .3), [m.tick(t + j * .05, True, .1) for j in range(10)])),
 (18.0, 'CABINET BURSTS: KA-CLANG avalanche', lambda t: (m.boom(t, .45), m.smack(t, .4), clangs(t + .05, 22, .3))),
 (19.6, 'buried: muffled cry', lambda t: m.put(m.vox, m.v('generic_m').cry('whimper', .7), t, .25, .1, .08)),
 (19.9, 'arm pops up: boing + ding', lambda t: (m.boing(t, .25, .35, 300, 600), m.ding(t + .1, 1568, .15))),
 (22.0, 'IDEA bulb: DING', lambda t: m.ding(t, 2093, .3, .2)),
 # E · DUTCH: Rakan's flat
 (23.2, 'leak cut (soft)', lambda t: m.whoosh(t - .05, .3, .1, False)),
 (23.5, 'DOORBELL ding-dong', lambda t: doorbell(t, .35)),
 (24.2, 'door creaks open', lambda t: creak(t, .5, .25)),
 (24.8, 'footstep in', lambda t: [m.footstep(t + j * .28, .18, .3) for j in range(2)]),
 (28.9, 'the trophy changes hands: clink', lambda t: m.ding(t, 2349, .15, 0)),
 (29.4, 'trophy onto the shelf: soft clunk', lambda t: (m.whoosh(t, .4, .12, True), m.thud(t + .45, .25))),
 (29.9, 'the shelf GLOWS: sparkle (MAJOR hook)', lambda t: m.sparkle(t, 1.0, .16)),
 (30.5, 'Rakan jumps: boings + laugh', lambda t: ([m.boing(t + j * .4, .2, .3, 250, 520) for j in range(3)], m.crowd(t + .1, 'laugh', 1.1, .14, 0))),
 # F · HIGH: the stairway to 1000
 (31.8, 'flash cut + twinkle', lambda t: (m.whoosh(t - .05, .25, .12), m.sparkle(t + .1, .8, .08))),
 (32.0, 'climbing steps', lambda t: [m.footstep(t + j * .25, .16, 0) for j in range(3)]),
 (32.7, 'step 988 lights up: CLUNK + ding', lambda t: (m.thud(t, .3), m.ding(t + .05, 1175, .2))),
 (37.4, 'question: whoosh up + sparkle', lambda t: (m.whoosh(t, .3, .14, True), m.sparkle(t + .2, .6, .08))),
]
from narrate import say
# one generic voice per person (never an imitation of anyone's real voice)
VOICE_LINES = [(T['presLine'], "Man of the Match!", 'am_eric', 1.0, T['lift']),
               (T['noRoom'], "No room.", 'am_michael', .9, T['idea']),
               (T['forMe'], "For me?", 'am_puck', .95, T['calm']),
               (T['calm'], "Stay calm. Enjoy it.", 'am_michael', .95, T['give'])]
VOICE_END = {v[0]: v[4] - .05 for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['N1'], T['C'] - .1, "Another goal. But where does the trophy go?", 1.0),
        (T['N2'], T['question'] - .05, "Twelve to go. But the best assist came after the whistle.", .95)]
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1, 1.15) if x > sp]:
        x = say(line, voice, s_); nz_ = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz_[0] - 400): nt[-1] + 900].copy(); x[-900:] *= np.linspace(1, 0, 900)
        if t0 + len(x) / SR <= tmax - .03: break
    assert t0 + len(x) / SR <= tmax, (line, round(len(x) / SR, 2), tmax)
    print(f'{voice} @{t0}: speed {s_}, {len(x) / SR:.2f} s, ends {t0 + len(x) / SR:.2f} (max {tmax})  "{line}"'); return x
NX = []
for t0, tmax, line, sp in NARR:
    NX.append((t0, fit_line(t0, tmax, line, 'bm_george', sp))); CUES.append((t0, 'narrator ' + ' '.join(line.lower().split()[:2]), None))
for t0, line, voice, sp in VOICE_LINES:
    NX.append((t0, fit_line(t0, VOICE_END[t0], line, voice, sp))); CUES.append((t0, 'line: ' + line.lower(), None))
times = [c[0] for c in CUES]; miss = [k for k, v in T.items() if k not in ('A', 'END', 'CTA') and min(abs(v - x) for x in times) > .15]
if miss: print('uncued T keys:', miss)
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    if fn: fn(t0)
m.cta(D - 2.4)

# =====================================================================  DESK
k_ = np.arange(N) / SR
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX:
        a0, a1, b1 = t0 - att, t0, t0 + len(x) / SR; b2 = b1 + rel
        g = np.maximum(g, np.interp(k_, [a0, a1, b1, b2], [0, 1, 1, 0], left=0, right=0))
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(13), 'drums': voice_env(14), 'bass': voice_env(13), 'fx': voice_env(10.5), 'vox': voice_env(12)}
ENV = [(0, 0), (D - .25, 0), (D, -14)]; MENV = 10 ** (np.interp(k_, [p[0] for p in ENV], [p[1] for p in ENV]) / 20)
class Desk56(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        if k in ('music', 'drums', 'bass'): y = y * MENV
        return y * VENV[k] if k in VENV else y
d = Desk56(D)
d.add_stems(stems); d.b['music'] *= 1.3; d.b['drums'] *= .8; d.b['bass'] *= .9
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
HITS = [T['header'], T['net'], T['freeze'], T['burst'], T['step']]
d.duck('music', HITS, .35, .12, .3)
d.room('fx', 'room', .1); d.room('vox', 'room', .05)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep56-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
import wave
with wave.open(out) as w: st = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
