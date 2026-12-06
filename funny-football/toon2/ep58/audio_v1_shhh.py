"""Ep58 "SHHH." sound. Music: an ElevenLabs orchestral-comedy track (el/music.mp3, no vocals), cut dead at every SHHH.
HOOK: the SHHH, an echoing stadium hush (EL shhh_echo) that kills the boos: Bruno (cold open), Bruno again, all four, the loop.
Running gag: the BOO-METER, the boos rise and fall (EL boo library) until Dave's new sign makes them explode.
Voices: ElevenLabs library voices (generic, never an imitation of a real person): Narrator 'Nick', Dave 'Connery', Pochettino role 'Jacob L.'."""
import os, sys, subprocess, numpy as np
from scipy.signal import resample_poly
from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, lp, hp, bp
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene.html)
T = dict(A=0, SH=2.5, rew=3.6, B=4.2, N1=4.5, DV=7.5, fav=10.0, TUN=11.6, doors=11.75, poch=12.4, G=14.8, g1p=15.0, g1s=15.6, g2t=16.55, g2p=16.95, g2s=17.35, g3s=18.85,
         D=20.0, dstat=20.3, bottle=21.2, bonk=21.6, dturn=22.2, C=23.2, cstat=23.5, cpuff=24.3, sign=24.55, BR=26.4, bstat=26.6, bsh=27.6, whistle=28.4,
         PEN=30.0, boot=30.35, pen=31.15, SH4=32.2, PO=33.8, rec=33.9, pstat=34.2, cough=35.8, TW=37.4, sign2=37.6, d18=37.8, boom=42.3, RUN=42.6,
         VIP=44.2, N2=44.4, LOOP=48.8, question=48.9, CTA=50.6, END=53.0)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=58); r = np.random.default_rng(58358)
EL = os.path.join(H, '..', 'sfx', 'el'); ELE = os.path.join(H, 'el')
def load(p):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def el(name, t, g=.5, pan=0, rev=.05, d=None, fade=.3):
    x = load(os.path.join(EL, name + '.mp3'))
    if d: x = x[:int(d * SR)].copy(); f = int(fade * SR); x[-f:] *= np.linspace(1, 0, f)
    F(x, t, pan, g, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def whistle(t, d=.5, g=.22): F(np.sin(2 * np.pi * 2800 * tt(d)) * (1 + .5 * np.sign(np.sin(2 * np.pi * 30 * tt(d)))) * .25 * np.exp(-tt(d) * 2), t, .3, g, .05)
def tune(t, notes, step=.26, g=.13):  # Dave's innocent whistling (pure tone, slight vibrato)
    for i, n in enumerate(notes):
        f = 440 * 2 ** ((n - 69) / 12); x = tt(step * .9); F(np.sin(2 * np.pi * f * x + .4 * np.sin(2 * np.pi * 6 * x)) * np.clip(x / .03, 0, 1) * np.clip((step * .9 - x) / .05, 0, 1), t + i * step, .35, g, .15)
def rewind(t, d=.6, g=.2): k = tt(d); f = 2400 - 1800 * k / d; F(np.sin(2 * np.pi * np.cumsum(f) / SR) * .3 * (1 + np.sign(np.sin(2 * np.pi * 40 * k))) * .5, t, 0, g, .05)
def goal(t, g=1.0): el('fire_ball_whoosh', t - .45, .45 * g, .3, d=.6, fade=.1); m.thwack(t, .5 * g); el('goal_roar', t + .05, .55 * g, 0, .1, d=1.6, fade=.6); m.brass_hit([262, 330, 392], t + .1, .6, .2 * g)
CUES = [
 # A cold open: 3D fly-in over a silent Old Trafford
 (0.0, 'crickets in an empty stadium + opening hit', lambda t: (el('crickets_silence', t, .7, 0, .2, d=2.6, fade=.4), m.sub_boom(t, .35), m.whoosh(t, .5, .2, True))),
 (0.2, 'fly-in wind whoosh', lambda t: m.whoosh(t, 2.0, .12, False)),
 (2.5, 'HOOK: SHHH echo (Bruno) + flash cut', lambda t: (m.whoosh(t - .05, .2, .12), el('shhh_echo', t + .15, .9, 0, .2))),
 (3.6, 'REWIND: record scratch + tape spin', lambda t: (m.record_scratch(t, .3), rewind(t + .1, .5, .2))),
 # B the booing stadium
 (4.2, 'stadium boos (BOO-METER rising)', lambda t: el('boo_stadium_8s', t, .55, 0, .1, d=7.3, fade=1.0)),
 (5.0, 'comment pop', lambda t: m.pop(t, .15, 800)),
 (6.0, 'comment pop 2', lambda t: m.pop(t, .15, 1000)),
 (7.5, 'whip cut to Dave', lambda t: m.whoosh(t - .05, .25, .15)),
 (10.0, 'FAVOURITISM: brass stab + meter MAX alarm', lambda t: (m.brass_hit([196, 233, 277], t, .5, .22), m.cowbell(t + .05, .14))),
 (11.6, 'iris cut + tunnel doors BOOM', lambda t: (m.whoosh(t - .05, .3, .12, True), el('tunnel_doors_boom', t + .1, .7, 0, .2))),
 (12.0, 'studs on concrete', lambda t: [m.footstep(t + j * .3, .12, .2) for j in range(7)]),
 # G three goals
 (14.8, 'flash cut + kick-off whistle', lambda t: (m.whoosh(t - .05, .2, .14), whistle(t + .05, .45, .22))),
 (15.0, 'Bruno pass: tick', lambda t: m.tick(t, True, .25)),
 (15.6, "GOAL 1 (8') fireball + roar", lambda t: goal(t + .45)),
 (16.55, 'QUICK throw-in: slide whistle up', lambda t: m.slide_whistle(t - .15, True, .35, .18)),
 (16.95, 'Bruno pass 2: tick', lambda t: m.tick(t, True, .25)),
 (17.35, "GOAL 2 (10') fireball + roar", lambda t: goal(t + .45, 1.05)),
 (18.85, "GOAL 3 (30') fireball + roar + timpani", lambda t: (goal(t + .45, 1.1), m.timpani(t + .5, 55, .3))),
 # D Dalot
 (20.0, 'leak cut, the boos come back (smaller)', lambda t: (m.whoosh(t - .05, .3, .1, False), el('boo_stadium_8s', t + .1, .32, 0, .1, d=3.0, fade=.8))),
 (20.3, 'stat card ding', lambda t: m.ding(t + .1, 1320, .12)),
 (21.2, 'bottle thrown: whoosh', lambda t: m.whoosh(t, .35, .12, True)),
 (21.6, 'BONK: bottle bounces off Dalot', lambda t: (el('bottle_bounce', t - .05, .7, .2), m.bonk(t, .3))),
 (22.2, 'deadpan: one cricket', lambda t: el('crickets_silence', t, .25, .3, .1, d=.9, fade=.3)),
 # C Cunha
 (23.2, 'whip cut', lambda t: m.whoosh(t - .05, .25, .15)),
 (23.5, 'stat card ding 2', lambda t: m.ding(t + .1, 1480, .12)),
 (24.3, 'PUFF: big breath out', lambda t: m.whoosh(t, 1.0, .25, False)),
 (24.55, 'sign blown away: paper flutter + slide whistle up', lambda t: (el('paper_flutter_wind', t, .5, -.3, .1, d=1.6), m.slide_whistle(t + .1, True, .7, .14))),
 (24.9, 'boos fade to a mutter', lambda t: el('boo_fade_mutter', t, .4, 0, .1, d=1.5, fade=.5)),
 # BR Bruno
 (26.4, 'whip cut 3', lambda t: m.whoosh(t - .05, .25, .15)),
 (26.6, 'stat card sparkle (Player of the Match)', lambda t: (m.ding(t + .1, 1760, .12), m.sparkle(t + .2, .6, .08))),
 (27.6, 'SHHH 2 (Bruno) + sub boom', lambda t: (el('shhh_echo', t + .05, .85, 0, .2), m.sub_boom(t, .25))),
 (28.4, "Dave whistles innocently", lambda t: tune(t, [76, 79, 81, 79, 76, 72])),
 # PEN 53'
 (30.0, 'flash cut + studs', lambda t: m.whoosh(t - .05, .2, .14)),
 (30.35, "high boot: SMACK + ref whistle", lambda t: (m.smack(t, .35), whistle(t + .3, .6, .24))),
 (31.15, 'Rudoni pen: thwack', lambda t: m.thwack(t, .35)),
 (31.6, 'pen goes in: fail horn + keeper cry', lambda t: (m.fail_horn(t, .2), m.crowd(t + .1, 'groan', .9, .14, .3))),
 (31.8, 'crowd inhales for a boo', lambda t: m.crowd(t, 'gasp', .5, .2, 0)),
 (32.2, 'SHHH x4: pops + the hook', lambda t: ([m.pop(t + i * .12, .14, 700 + 120 * i) for i in range(4)], el('shhh_echo', t + .4, 1.0, 0, .25))),
 (32.7, 'crickets', lambda t: el('crickets_silence', t + .5, .5, 0, .2, d=4.6, fade=.6)),
 # PO Pochettino, filmed
 (33.9, 'phone REC beep', lambda t: el('phone_rec_beep', t, .5, .2, .05)),
 (34.2, 'FIRST WIN card + awkward kazoo dance', lambda t: (m.ding(t, 1320, .1), m.kazoo(t + .3, ['C4', 'E4', 'G4', 'E4', 'C4', 'E4', 'G4', 'C5', 'B4', 'G4', 'A4'], .25, .12))),
 (35.8, 'single cough in the silence', lambda t: el('cough_single', t, .55, -.4, .2)),
 # TW the twist
 (37.4, 'whip cut 4', lambda t: m.whoosh(t - .05, .25, .15)),
 (37.6, 'new sign: cork pop + spring', lambda t: (m.cork(t, .2), m.spring(t + .1, .15, .5))),
 (39.3, 'tension: reverse beeper (in the pause)', lambda t: m.reverse_beeper(t, t + .7, .08)),
 (42.3, 'BOO EXPLOSION + meter breaks (clang + sub boom)', lambda t: (el('boo_explosion', t, .7, 0, .15, d=2.2, fade=.9), m.sub_boom(t, .4), m.clang(t + .15, .2))),
 (42.6, 'run to the tunnel: footsteps + whoosh', lambda t: ([m.footstep(t + j * .14, .14, .25) for j in range(10)], m.whoosh(t, .8, .15, False))),
 (43.2, 'crowd laughs at the sprint', lambda t: m.crowd(t, 'laugh', 1.0, .2, .2)),
 # VIP + loop
 (44.2, 'leak cut', lambda t: m.whoosh(t - .05, .4, .1, False)),
 (47.3, 'empty VIP seats: crickets (after the narrator)', lambda t: el('crickets_silence', t, .18, 0, .2, d=1.6, fade=.6)),
 (48.8, 'LOOP: SHHH (Bruno) once more', lambda t: (m.whoosh(t - .05, .2, .12), el('shhh_echo', t + .15, .9, 0, .2))),
 (48.9, 'question: ding', lambda t: m.ding(t + .3, 1760, .1)),
]
# ElevenLabs lines (generic library voices; files in ep58/el/)
VOICE_LINES = [(T['fav'], "That's favouritism!", 'dave_fav2', 1.15),
               (T['poch'], "Let's give them something.", 'poch', 1.0),
               (T['d18'], "One win. Still eighteenth.", 'dave_18', 1.15)]
NARR = [(T['N1'], T['fav'], "Eleven games without a win. The fans had notes.", 'n1', 1.05),
        (T['N2'], T['LOOP'], "One good night. A long way still to climb.", 'n2', 1.05)]
NX = []
for t0, line, f, g in VOICE_LINES: x = load(os.path.join(ELE, f + '.mp3')) * g; NX.append((t0, x)); CUES.append((t0, 'line: ' + line.lower(), None))
from narrate import say  # offline fallback if an ElevenLabs file is missing
def narr(f, line): p = os.path.join(ELE, f + '.mp3'); return load(p) if os.path.exists(p) else say(line, 'bm_george', 1.0)
for t0, tmax, line, f, g in NARR:
    x = narr(f, line) * g; assert t0 + len(x) / SR <= tmax + .12, (line, t0 + len(x) / SR, tmax); NX.append((t0, x)); CUES.append((t0, 'narrator ' + ' '.join(line.lower().split()[:2]), None))
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    if fn: fn(t0)
m.cta(D - 2.4)
# ---------- music bed: EL track from T.B, cut at every SHHH
mus = np.zeros(N); x = load(os.path.join(ELE, 'music.mp3')); a = int(T['B'] * SR); L = min(len(x), N - a); mus[a:a + L] = x[:L]
G = [(0, 0), (T['B'], 0), (T['B'] + .3, .8), (T['bsh'] - .05, .8), (T['bsh'] + .05, .05), (T['PEN'] - .2, .05), (T['PEN'], .75), (T['SH4'] + .3, .75), (T['SH4'] + .4, 0),
     (T['TW'], 0), (T['TW'] + .5, .3), (T['boom'] - .05, .3), (T['boom'] + .1, .95), (T['VIP'] - .1, .95), (T['VIP'] + .3, .7), (T['LOOP'] - .1, .55), (T['LOOP'], 0), (D, 0)]
mus *= np.interp(k_, [p[0] for p in G], [p[1] for p in G])
# =====================================================================  DESK
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX:
        a0, a1, b1 = t0 - att, t0, t0 + len(x) / SR; b2 = b1 + rel
        g = np.maximum(g, np.interp(k_, [a0, a1, b1, b2], [0, 1, 1, 0], left=0, right=0))
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(16), 'fx': voice_env(17), 'vox': voice_env(14)}
class Desk58(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk58(D)
d.add('music', mus, 0, .9); d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.duck('music', [g + 0 for g in [T['g1s'] + .45, T['g2s'] + .45, T['g3s'] + .45, T['bonk'], T['boom']]], .35, .12, .3)
d.room('fx', 'room', .1)
for t0, x in NX: d.add('crowd', x, t0, 1.25, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.0), 5000, 9000, 2)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep58-sound.wav')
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
