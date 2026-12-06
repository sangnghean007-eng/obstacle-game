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
# ---------- timeline (copy of `const T` in scene.html, v2)
T = dict(A=0, SH=2.5, rew=3.6, B=4.2, N1=4.5, wind=5.4, DV=7.5, fav=10.0, PB=10.3, TUN=11.6, doors=11.75, poch=12.4,
         G=14.8, g1p=15.3, g1r=16.2, g1s=16.6, R1=17.9, G2=18.9, g2t=19.0, g2c=19.75, g2p=20.05, g2s=20.6, C=21.9, cstat=22.1, cpuff=22.5, sign=22.75,
         G3=24.1, g3s=25.1, BR=26.4, bstat=26.5, bsh=26.9, pigeon=27.4, whistle=28.2, PEN=29.4, boot=29.8, PK=30.6, pen=31.4, SH4=32.5,
         PO=34.1, rec=34.2, pstat=34.5, cough=36.1, TW=37.7, sign2=37.9, d18=38.1, boom=42.6, RUN=42.9, VIP=45.9, N2=46.0, land=47.6,
         LOOP=50.5, question=50.6, CTA=52.3, END=54.7)
GOALT = [T['g1s'] + .45, T['g2s'] + .45, T['g3s'] + .45]; PENG = T['pen'] + .45
MK = [[0, 0.3], [4.2, 0.35], [6.5, 0.9], [10.0, 1.0], [17.0, 1.0], [17.35, 0.72], [21.0, 0.72], [21.3, 0.5], [22.6, 0.5], [23.0, 0.28], [25.5, 0.28], [25.8, 0.15], [26.95, 0.15], [27.15, 0], [31.85, 0], [32.15, 0.6], [32.7, 0], [42.6, 0], [42.8, 1.35], [45.9, 1.35], [46.9, 0.12]]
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
def wind_gust(t, d=1.2, g=.3, pan=0, up=True):  # filtered-noise gust (the BOO-WIND); sweeps up or down
    n = int(d * SR); x = r.standard_normal(n); k = np.arange(n) / n; env = np.sin(np.pi * k) ** 1.5
    x = bp(x, 300, 2400) * env; x = x + .6 * bp(r.standard_normal(n), 900 + (1200 if up else -400) * k.mean(), 4000) * env; F(x / (np.abs(x).max() + 1e-9), t, pan, g, .15)
CUES = [
 # A cold open
 (0.0, 'crickets in an empty stadium + opening hit', lambda t: (el('crickets_silence', t, .7, 0, .2, d=2.6, fade=.4), m.sub_boom(t, .35), m.whoosh(t, .5, .2, True))),
 (0.2, 'fly-in wind whoosh', lambda t: m.whoosh(t, 2.0, .12, False)),
 (2.5, 'HOOK: SHHH echo (Bruno) + flash cut', lambda t: (m.whoosh(t - .05, .2, .12), el('shhh_echo', t + .15, .9, 0, .2))),
 (3.6, 'REWIND: record scratch + tape spin', lambda t: (m.record_scratch(t, .3), rewind(t + .1, .5, .2))),
 # B the boos become a wind
 (4.2, 'stadium boos (BOO-WIND rising)', lambda t: el('boo_stadium_8s', t, .55, 0, .1, d=7.3, fade=1.0)),
 (4.8, 'comment pop', lambda t: m.pop(t, .15, 800)),
 (5.4, 'wind picks up (soft, under the narrator)', lambda t: wind_gust(t, 2.0, .04, -.3)),
 (9.95, 'skidding shoes as the gust grows', lambda t: [m.squeak(t + j * .1, .07) for j in range(3)]),
 (7.5, 'whip cut to Dave', lambda t: m.whoosh(t - .05, .25, .15)),
 (8.5, 'sign up: cardboard flap', lambda t: el('paper_flutter_wind', t, .3, .2, .1, d=.6, fade=.2)),
 (10.0, 'FAVOURITISM: brass stab + meter MAX alarm', lambda t: (m.brass_hit([196, 233, 277], t, .5, .22), m.cowbell(t + .05, .14))),
 (10.3, 'Pochettino blown off his feet: big gust + slide whistle down', lambda t: (wind_gust(t - .05, 1.3, .4, -.5, True), m.slide_whistle(t + .1, False, .8, .16))),
 (11.3, 'THUD into the tunnel', lambda t: (m.thump(t, .4), m.boom(t + .02, .15))),
 (11.6, 'iris cut + tunnel doors BOOM', lambda t: (m.whoosh(t - .05, .3, .12, True), el('tunnel_doors_boom', T['doors'] + .1, .7, 0, .2))),
 (12.2, 'studs on concrete', lambda t: [m.footstep(t + j * .3, .12, .2) for j in range(7)]),
 # G1 8'
 (14.8, 'flash cut + kick-off whistle', lambda t: (m.whoosh(t - .05, .2, .14), whistle(t + .05, .45, .22))),
 (T['g1p'], "Bruno's chip: soft scoop + rising whistle", lambda t: (m.tick(t, True, .25), m.slide_whistle(t + .05, True, .8, .12))),
 (16.2, 'Cunha first touch: tick', lambda t: m.tick(t, False, .22)),
 (T['g1s'], "GOAL 1 (8') strike + roar", lambda t: goal(t + .45)),
 (17.9, 'the roar blows back: gust + Dave yelps', lambda t: (wind_gust(t, 1.0, .35, .2, False), m.honk(t + .25, .14))),
 # G2 10'
 (18.9, 'flash cut', lambda t: m.whoosh(t - .05, .2, .14)),
 (19.0, 'QUICK throw-in: slide whistle up', lambda t: m.slide_whistle(t, True, .35, .18)),
 (20.05, 'Bruno cut-back: tick', lambda t: m.tick(t, True, .25)),
 (T['g2s'], "GOAL 2 (10') fireball + roar", lambda t: goal(t + .45, 1.05)),
 (21.9, 'whip cut', lambda t: m.whoosh(t - .05, .25, .15)),
 (22.1, 'stat card ding', lambda t: m.ding(t + .1, 1480, .12)),
 (22.5, 'PUFF: big breath out', lambda t: (m.whoosh(t, 1.0, .25, False), wind_gust(t + .1, 1.0, .25, -.2))),
 (22.75, 'sign blown away: paper flutter + slide whistle up', lambda t: (el('paper_flutter_wind', t, .5, -.3, .1, d=1.6), m.slide_whistle(t + .1, True, .7, .14))),
 (23.15, 'boos fade to a mutter', lambda t: el('boo_fade_mutter', t, .4, 0, .1, d=1.3, fade=.5)),
 # G3 30'
 (24.1, 'flash cut + dribble ticks', lambda t: (m.whoosh(t - .05, .2, .14), [m.tick(t + .25 + j * .22, j % 2 == 0, .12) for j in range(4)])),
 (T['g3s'], "GOAL 3 (30') blast from no angle + timpani", lambda t: (goal(t + .45, 1.1), m.timpani(t + .5, 55, .3))),
 # BR the SHHH shockwave freezes the stadium
 (26.4, 'whip cut 3', lambda t: m.whoosh(t - .05, .25, .15)),
 (26.5, 'stat card sparkle (Player of the Match)', lambda t: (m.ding(t + .1, 1760, .12), m.sparkle(t + .2, .6, .08))),
 (26.9, 'SHHH shockwave + sub boom + freeze clang', lambda t: (el('shhh_echo', t + .05, .85, 0, .2), m.sub_boom(t, .3), m.clang(t + .15, .1))),
 (27.4, 'pigeon drops: falling whistle + plop', lambda t: (m.slide_whistle(t, False, .6, .12), m.squeak(t + .6, .1), m.thump(t + .6, .2))),
 (28.2, 'Dave whistles innocently', lambda t: tune(t, [76, 79, 81, 79, 76, 72])),
 # PEN 53'
 (29.4, 'flash cut + studs', lambda t: m.whoosh(t - .05, .2, .14)),
 (29.8, 'high boot: SMACK + ref whistle', lambda t: (m.smack(t, .35), whistle(t + .3, .6, .24))),
 (30.6, 'whip cut to the spot', lambda t: m.whoosh(t - .05, .25, .14)),
 (31.4, 'Rudoni pen: thwack', lambda t: m.thwack(t, .35)),
 (31.85, 'pen goes in: fail horn + groan', lambda t: (m.fail_horn(t, .2), m.crowd(t + .1, 'groan', .9, .14, .3))),
 (32.15, 'crowd inhales for a boo', lambda t: m.crowd(t, 'gasp', .5, .2, 0)),
 (32.5, 'SHHH x4: pops + the hook', lambda t: ([m.pop(t + i * .12, .14, 700 + 120 * i) for i in range(4)], el('shhh_echo', t + .4, 1.0, 0, .25))),
 (33.0, 'crickets', lambda t: el('crickets_silence', t + .5, .5, 0, .2, d=1.6, fade=.6)),
 # PO
 (34.2, 'phone REC beep', lambda t: el('phone_rec_beep', t, .5, .2, .05)),
 (34.5, 'FIRST WIN card + awkward kazoo dance', lambda t: (m.ding(t, 1320, .1), m.kazoo(t + .3, ['C4', 'E4', 'G4', 'E4', 'C4', 'E4', 'G4', 'C5', 'B4', 'G4', 'A4'], .25, .12))),
 (36.1, 'single cough in the silence', lambda t: el('cough_single', t, .55, -.4, .2)),
 # TW the twist
 (37.7, 'whip cut 4', lambda t: m.whoosh(t - .05, .25, .15)),
 (37.9, 'new sign: cork pop + spring', lambda t: (m.cork(t, .2), m.spring(t + .1, .15, .5))),
 (39.7, 'tension: reverse beeper (in the pause)', lambda t: m.reverse_beeper(t, t + .7, .08)),
 (42.6, 'BOO EXPLOSION + meter breaks (clang + sub boom)', lambda t: (el('boo_explosion', t, .7, 0, .15, d=2.2, fade=.9), m.sub_boom(t, .4), m.clang(t + .15, .2))),
 (42.9, 'THE STORM: huge wind + flapping', lambda t: (wind_gust(t, 3.0, .5, -.4), wind_gust(t + .8, 2.2, .35, .4, False))),
 (43.1, 'players blown away: yelps', lambda t: [m.honk(t + j * .3, .1) for j in range(5)]),
 (44.1, 'the goal frame flies: clang + cable twang', lambda t: (m.clang(t, .2), m.cable_twang(t + .1, .12))),
 (44.8, 'crowd laughs at the storm', lambda t: m.crowd(t, 'laugh', 1.0, .2, .2)),
 # VIP + loop
 (45.9, 'leak cut', lambda t: m.whoosh(t - .05, .4, .1, False)),
 (47.6, 'old sign lands on the GLAZER seat: paper flop', lambda t: (el('paper_flutter_wind', t - .4, .25, .1, .1, d=.5, fade=.2), m.squeak(t, .06))),
 (49.6, 'empty VIP seats: crickets (after the narrator)', lambda t: el('crickets_silence', t + .6, .18, 0, .2, d=1.4, fade=.6)),
 (50.5, 'LOOP: SHHH (Bruno) once more', lambda t: (m.whoosh(t - .05, .2, .12), el('shhh_echo', t + .15, .9, 0, .2))),
 (50.6, 'question: ding', lambda t: m.ding(t + .3, 1760, .1)),
]
# ElevenLabs lines (generic library voices; files in ep58/el/)
VOICE_LINES = [(T['fav'], "That's favouritism!", 'dave_fav2', 1.15),
               (T['poch'], "Let's give them something.", 'poch', 1.0),
               (T['d18'], "One win. Still eighteenth.", 'dave_18', 1.15)]
NARR = [(T['N1'], T['fav'], "Eleven games without a win. The fans had notes.", 'n1', 1.4),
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
# ---------- the BOO-WIND bed: band-passed noise whose level follows the BOO-WIND gauge (MK), with slow gusting
wv = np.interp(k_, [p[0] for p in MK], [p[1] for p in MK]); wv[k_ < T['wind']] *= np.clip((k_[k_ < T['wind']] - T['B']) / (T['wind'] - T['B']), 0, 1) * .5
wv[(k_ >= T['bsh'] + .1) & (k_ < T['SH4'] + 2.0)] = 0  # the freeze: dead air
wv[k_ < T['fav']] = 0  # keep the narrator's first line clear (the wind is seen, then heard from the FAVOURITISM gust on)
wb = bp(r.standard_normal(N), 250, 1800) * (0.7 + 0.3 * np.sin(2 * np.pi * .7 * k_) * np.sin(2 * np.pi * .23 * k_))
wb = wb / np.abs(wb).max() * np.clip(wv, 0, 1.4) * .16
m.put(m.fx, wb, 0, 1.0, -.2, .1); CUES.append((T['wind'], 'BOO-WIND bed (follows the gauge)', None))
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
d.duck('music', GOALT + [T['bsh'], T['boom']], .35, .12, .3)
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
