"""Ep70 "LA REMONTADA" sound. Music: an ElevenLabs instrumental cinematic anthem (tense clock-ticking build, release at 20 s), gated so each goal lands
on a hit-stop. Signature: a ticking clock under the countdown and a party-horn deflating ("wah-wah") each time Emery's touchline party gets wrecked.
Commentator: the ElevenLabs library voice "British Football Announcer" (a generic voice, not an imitation of anyone)."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
from vox2 import Voice
# ---------- timeline (copy of `const T` in scene.html)
T = dict(HOOK=0, TALLY=4.9, L2=8.2, OG=11.3, MEU=14, MPEN=16.7, CAV=18.8, MASCH=22.7, CLOCK=25.7, FK=28.3, ST1=30, G1=30.6, C1=31.4, E1=33.4, DIVE=36,
         PEN=39, RUN2=39.9, ST2=40.75, G2=41.2, E2=42.7, LAST=45.3, CHIP=46.1, SR=46.7, LUNGE=47.55, G3=48, CELE=49, SLIDE=49.9, MESSI=52.6, FIN=55, LETTER=58.2, Q=65.1, END=70.5)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=70); r = np.random.default_rng(70070)
import subprocess
EL = os.path.join(H, '..', 'sfx', 'el')
def el(name, tempo=1.0):
    af = ['-af', f'atempo={tempo:.3f}'] if abs(tempo - 1) > .005 else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, name), *af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
beat = el('ep70/score_70s.mp3'); stems = {k: np.zeros(N) for k in ('lead', 'drums', 'bass')}
L = min(len(beat), N); stems['lead'][:L] = beat[:L] * 1.05
fin = el('ep70/anthem_35s.mp3')[int(29.5 * SR):]; i0 = int((T['Q'] - .3) * SR); n_ = min(len(fin), N - i0)
stems['lead'][i0:i0 + n_] += fin[:n_] * np.r_[np.linspace(0, 1, int(.4 * SR)), np.ones(max(0, n_ - int(.4 * SR)))][:n_] * .9
G = [(0, .8), (T['L2'], .75), (T['CAV'] + .6, .45), (T['MASCH'], .6), (T['CLOCK'], .65), (T['FK'], .6)]
for g in ('G1', 'G2', 'G3'):
    G += [(T[g] - .25, .5), (T[g] - .2, .06), (T[g] + .02, .06), (T[g] + .1, .7 if g == 'G3' else 1.0), (T[g] + 1.2, .65)]
G += [(T['LAST'], .5), (T['LUNGE'] - .6, .3), (T['FIN'], .9), (T['LETTER'], .7), (T['Q'], .8), (D, .8)]
G.sort()
gate = np.interp(k_, [g[0] for g in G], [g[1] for g in G]); stems['lead'] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def coin(t, g=.13):   # arcade level-up arpeggio: the +1 sound
    for i, n in enumerate([76, 83, 88]):
        k = tt(.09); x = np.sign(np.sin(2 * np.pi * mtof(n) * k)) * np.exp(-k * 18); F(x * .5, t + i * .055, .3, g, .05)
def glitch(t, d=.6, g=.2):   # broken calculator: bit-crushed square chirps
    k = tt(d); steps = r.random(len(k) // 800 + 2); f = 400 + 1600 * steps[(np.arange(len(k)) // 800)]; x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .5; F(x * (k < d), t, 0, g, .05)
def beep(t, g=.12): k = tt(.08); F(np.sin(2 * np.pi * 2400 * k) * np.exp(-k * 30), t, .2, g, .02)
def heartbeat(t, n=3, g=.6): [F(el('heartbeat_hush.mp3')[:int(.9 * SR)], t + i * .62, 0, g, .05) for i in range(n)]
def shutter(t, g=.25): k = tt(.05); x = bp(noise(.05), 2000, 9000) * np.exp(-k * 120); F(x, t, .3, g, .05); F(x * .8, t + .09, -.3, g, .05)
def riser(t, d=1.0, g=.16): k = tt(d); f = np.linspace(300, 2400, len(k)); F(bp(noise(d), 600, 5000) * .3 * (k / d) + .4 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (k / d) ** 2, t, 0, g, .2)
def tick(t, n, g=.1): [F(bp(noise(.03), 2500, 7000) * np.exp(-tt(.03) * 90), t + i * .5, .2 * (-1) ** i, g, .05) for i in range(n)]
def net(t, g=.5): F(el('penalty_kick_net.mp3'), t - .15, 0, g, .1)
def goal(t, big=1.0):
    net(t, .45); m.sub_boom(t + .02, .35 * big); m.boom(t + .05, .2 * big); F(el('goal_roar.mp3'), t + .05, 0, .55 * big, .3); m.crowd(t + .1, 'cheer', 1.6, .08, 0)
def party_wreck(t): m.wahwah(t, .2)
CUES = [
 (0.0, 'paris: thunder', lambda t: F(el('ep70/trailer_boom.mp3')[:int(2.5 * SR)], t, 0, .35, .2)),
 (0.0, 'rain on the parc', lambda t: F(bp(noise(4.8), 1500, 7000) * .25 * np.r_[np.linspace(0, 1, int(.3 * SR)), np.ones(len(tt(4.8)) - int(.6 * SR)), np.linspace(1, 0, int(.3 * SR))], t, 0, .5, .3)),
 (0.25, 'PSG 4-0: smack', lambda t: m.smack(t, .45)),
 (T['TALLY'], 'champagne cork', lambda t: m.cork(t + .05, .25)),
 (T['TALLY'] + .3, 'champagne fizz', lambda t: F(bp(noise(1.8), 3000, 9000) * np.linspace(1, 0, len(tt(1.8))) * .3, t, .2, .3, .1)),
 (T['TALLY'] + .1, 'four first-leg goals: four net thuds', lambda t: [m.thump(t + i * .35, .22) for i in range(4)]),
 (T['TALLY'] + .9, 'party horn', lambda t: m.honk(t, .14)),
 (T['TALLY'] + 1.9, 'no team ever: low boom', lambda t: m.sub_boom(t, .25)),
 (T['L2'], 'camp nou crowd (bed)', lambda t: F(el('ep70/crowd_tense.mp3')[:int(3.0 * SR)], t, 0, .45, .2)),
 (T['L2'] + .9, 'suarez 1-0', lambda t: goal(t, .7)),
 (T['L2'] + 2.0, 'controversial stamp: record scratch', lambda t: m.record_scratch(t, .2)),
 (T['OG'] + .6, 'own goal', lambda t: goal(t, .4)),
 (T['OG'] + .7, 'own goal: fail horn', lambda t: m.fail_horn(t, .14)),
 (T['MEU'] + .2, 'meunier slips: splash', lambda t: F(el('bellyflop_grass.mp3'), t, -.2, .35, .1)),
 (T['MEU'] + .5, 'referee whistle', lambda t: F(el('ref_whistle_long.mp3')[:int(.8 * SR)], t, 0, .4, .2)),
 (T['MEU'] + 1.3, 'controversial stamp: record scratch', lambda t: m.record_scratch(t, .2)),
 (T['MPEN'] + .5, 'messi 3-0', lambda t: goal(t, .8)),
 (T['CAV'] + .6, 'cavani away goal', lambda t: net(t, .45)),
 (T['CAV'] + .7, 'camp nou falls silent: sad trombone', lambda t: m.wahwah(t, .18)),
 (T['CAV'] + 1.6, 'coach party pop', lambda t: m.pop(t, .16)),
 (T['MASCH'] + .3, 'mascherano slide: thud', lambda t: m.thump(t, .4)),
 (T['MASCH'] + 1.0, 'no penalty: whistle silent, crowd boos', lambda t: m.crowd(t, 'boo', 1.2, .03, 0)),
 (T['MASCH'] + 1.5, 'controversial stamp: record scratch', lambda t: m.record_scratch(t, .2)),
 (T['CLOCK'], 'clock: ticking', lambda t: tick(t, 5, .16)),
 (T['CLOCK'] + 1.0, '3 goals 7 minutes: sub boom', lambda t: m.sub_boom(t, .3)),
 (T['DIVE'] + .15, 'suarez falls: splash', lambda t: F(el('bellyflop_grass.mp3'), t, .2, .35, .1)),
 (T['DIVE'] + .3, 'crowd gasps', lambda t: m.crowd(t, 'gasp', .8, .03, 0)),
 (T['DIVE'] + 1.2, 'controversial stamp: record scratch', lambda t: m.record_scratch(t, .2)),
 (T['LETTER'], 'aftermath: typewriter + paper', lambda t: [m.squeak(t + i * .12, .04, .1) for i in range(8)]),
 (T['LETTER'] + 2.0, 'petition counter ticks', lambda t: [beep(t + i * .12, .08) for i in range(20)]),
 (T['Q'] - 1.4, 'result stands: stamp', lambda t: m.smack(t, .45)),
 (T['Q'], 'question: final chord boom', lambda t: F(el('ep70/trailer_boom.mp3')[:int(3 * SR)], t, 0, .35, .2)),
 (T['G1'] - .05, 'goal 1: trailer boom', lambda t: F(el('ep70/trailer_boom.mp3')[:int(3.5 * SR)], t, 0, .55, .1)),
 (T['G1'] + .4, 'crowd chant after 4-1', lambda t: F(el('ep70/crowd_chant.mp3')[:int(4.8 * SR)] * np.r_[np.linspace(0, 1, int(.4 * SR)), np.ones(int(4.0 * SR)), np.linspace(1, 0, int(.4 * SR))], t, 0, .35, .2)),
 (T['PEN'], 'penalty: tense stadium (bed)', lambda t: F(el('ep70/crowd_tense.mp3')[int(5 * SR):int(7.1 * SR)], t, 0, .16, .2)),
 (T['G2'] - .05, 'goal 2: trailer boom', lambda t: F(el('ep70/trailer_boom.mp3')[:int(3.5 * SR)], t, 0, .55, .1)),
 (T['LAST'], 'last kick: tense stadium (bed)', lambda t: F(el('ep70/crowd_tense.mp3')[int(8 * SR):int(10.5 * SR)], t, 0, .55, .2)),
 (T['G3'] - 2.2, 'slow-mo swell into the winner', lambda t: F(el('ep70/slowmo_swell.mp3')[:int(2.15 * SR)], t, 0, .7, .1)),
 (T['G3'] - .05, 'goal 3: trailer boom (big)', lambda t: F(el('ep70/trailer_boom.mp3'), t, 0, .35, .15)),
 (T['CELE'], 'crowd chant through the celebrations', lambda t: F(el('ep70/crowd_chant.mp3')[int(3 * SR):int(12 * SR)] * np.r_[np.linspace(0, 1, int(.5 * SR)), np.ones(int(8 * SR)), np.linspace(1, 0, int(.5 * SR))], t, 0, .4, .2)),
 (T['FIN'] + .4, 'LA REMONTADA band: boom', lambda t: F(el('ep70/trailer_boom.mp3')[:int(3 * SR)], t, 0, .4, .2)),
 (T['FK'], 'whoosh to the free kick', lambda t: m.whoosh(t, .3, .12, False, 0)),
 (T['FK'] + .2, 'crowd hush', lambda t: F(el('shhh_echo.mp3'), t, 0, .3, .2)),
 (T['FK'] + .4, 'heartbeat', lambda t: [F(el('heartbeat_hush.mp3')[:int(.9 * SR)], t + i * .62, 0, .5, .05) for i in range(2)]),
 (T['ST1'], 'strike: smack', lambda t: m.smack(t, .5)),
 (T['ST1'] + .05, 'curl: whistle', lambda t: m.slide_whistle(t, True, .5, .12)),
 (T['G1'], 'GOAL 1', lambda t: goal(t, .9)),
 (T['C1'], 'neymar run: footsteps', lambda t: [m.squeak(t + i * .13, .05, .2 * (-1) ** i) for i in range(10)]),
 (T['C1'] + .6, 'need 2 more: pop', lambda t: m.pop(t, .16)),
 (T['E1'], 'cut to emery: whoosh', lambda t: m.whoosh(t, .3, .1, True, 0)),
 (T['E1'] + .2, 'emery bubble pop', lambda t: m.pop(t, .16)),
 (T['E1'] + .4, 'crowd laughs at the party', lambda t: m.crowd(t, 'laugh', 1.0, .05, .2)),
 (T['E1'] + 1.5, 'candles: smug party horn', lambda t: m.honk(t, .12)),
 (T['PEN'], 'referee whistle: penalty', lambda t: F(el('ref_whistle_long.mp3')[:int(1.0 * SR)], t, 0, .45, .2)),
 (T['RUN2'], 'stutter steps', lambda t: [m.squeak(t + i * .2, .06, .2) for i in range(4)]),
 (T['ST2'], 'penalty strike', lambda t: m.smack(t, .5)),
 (T['G2'] - .2, 'keeper wrong way: slide whistle', lambda t: m.slide_whistle(t, False, .4, .12)),
 (T['G2'], 'GOAL 2', lambda t: goal(t, 1.0)),
 (T['G2'] + .6, '5-5 tag pop', lambda t: m.pop(t, .16)),
 (T['E2'] - .08, 'cork bonks emery + cake splat', lambda t: F(el('ep70/cork_cake.mp3'), t, 0, .7, .05)),
 (T['E2'] + .1, 'bonk sting', lambda t: m.clang(t, .18)),
 (T['E2'] + .15, 'party wrecked: wah-wah', lambda t: party_wreck(t)),
 (T['E2'] + .3, 'crowd laughs', lambda t: m.crowd(t, 'laugh', 1.2, .06, 0)),
 (T['E2'] + 1.0, 'away goal bubble', lambda t: m.pop(t, .14)),
 (T['LAST'], 'clock ticking again', lambda t: tick(t, 5, .16)),
 (T['LAST'] + .1, 'heartbeat', lambda t: [F(el('heartbeat_hush.mp3')[:int(.9 * SR)], t + i * .55, 0, .6, .05) for i in range(3)]),
 (T['CHIP'], 'chip: soft touch', lambda t: m.thump(t, .25)),
 (T['CHIP'] + .05, 'ball floats: riser', lambda t: m.xylo_rise(t, .12)),
 (T['SR'], 'sergi sprint', lambda t: [m.squeak(t + i * .1, .05, .25) for i in range(8)]),
 (T['LUNGE'], 'lunge: whoosh', lambda t: m.whoosh(t, .3, .14, True, 0)),
 (T['G3'], 'GOAL 3', lambda t: goal(t, .55)),
 (T['G3'] + .05, '6-1 stamp', lambda t: m.smack(t, .5)),
 (T['G3'] + .2, 'fireworks', lambda t: F(el('fireworks_stadium.mp3'), t, 0, .35, .3)),
 (T['SLIDE'], 'knee slide', lambda t: F(el('bellyflop_grass.mp3'), t, .2, .3, .1)),
 (T['CELE'] + 2.1, 'neymar cries', lambda t: m.crowd(t, 'cry', .8, .05, -.3)),
 (T['MESSI'], 'messi: crowd roar', lambda t: F(el('goal_roar.mp3'), t, 0, .4, .3)),
 (T['MESSI'] + .1, 'camera shutters', lambda t: [F(bp(noise(.05), 2000, 9000) * np.exp(-tt(.05) * 120), t + i * .3, .3, .2, .05) for i in range(6)]),
 (T['FIN'], 'emery on his knees: tuba', lambda t: [m.tuba(t + i * .35, n, .33, .25) for i, n in enumerate(['C3', 'B2', 'A#2', 'A2'])]),
 (T['FIN'] + .2, 'fireworks', lambda t: F(el('fireworks_stadium.mp3'), t, 0, .3, .3)),
 (T['FIN'] + 1.8, 'party cancelled pop', lambda t: m.pop(t, .14)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .35, .12, False, 0)),
 (T['Q'] + .3, 'cards pop', lambda t: [m.pop(t + i * .2, .14) for i in range(2)]),
]
VOICE_END = {}
VOICE_LINES = []
NARR = [   # (start, latest end, line, file) · e = v3 takes, n = v4 takes (owner: full story from the first leg + the disputed calls)
        (0.15, 4.85, "February, twenty-seventeen. Paris thrash Barcelona... four-nil!", 'n01'),
        (5.3, 8.15, "No team had ever come back from four down.", 'n02'),
        (8.3, 11.25, "Second leg! Suárez, three minutes in!", 'n03'),
        (11.35, 13.95, "Into his own net! Barcelona lead by two!", 'n15'),
        (14.1, 16.65, "Meunier slips... and it's a penalty?!", 'n05'),
        (16.8, 18.75, "Messi! Three-nil!", 'n06'),
        (18.9, 22.65, "But Cavani scores. Now they need three more!", 'n07'),
        (22.75, 25.65, "Mascherano brings down Di María... no penalty!", 'n14'),
        (25.7, 28.38, "Time's almost up, and Barcelona need a miracle!", 'e01'),
        (28.42, 30.1, "Neymar, over the free kick...", 'e02'),
        (30.65, 33.3, "Top corner! What a free kick!", 'e03'),
        (33.4, 35.95, "Paris are still partying!", 'e04'),
        (36.05, 38.95, "Suárez goes down... did he even touch him?", 'n09'),
        (39, 40.8, "Penalty! Neymar again...", 'e05'),
        (41.25, 42.65, "He scores!", 'e06'),
        (42.7, 45.25, "But the away goal still sends Paris through!", 'e07'),
        (45.3, 47.95, "Last kick of the game, everybody forward!", 'e08'),
        (48, 50.5, "Sergi Roberto! Unbelievable!", 'e09'),
        (50.55, 52.55, "They've done it! They've done it!", 'e10'),
        (52.6, 54.95, "Messi is up with the fans!", 'e11'),
        (55, 58.15, "The greatest comeback in Champions League history!", 'e12'),
        (58.3, 63.5, "Paris complained to UEFA. Two hundred thousand people signed for a replay.", 'n10'),
        (63.65, 65.05, "The result stood.", 'n11'),
        (65.2, 69.4, "Greatest comeback... or greatest robbery? You decide!", 'n12')]
ELN = {l[2]: l[3] for l in NARR}
def el_line(t0, tmax, line):   # ElevenLabs take, trimmed, sped up (pitch kept, at most 1.3x) to fit before the next beat
    def trim(x):
        nz = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz[0] - 600): nt[-1] + 1200].copy(); x[-1200:] *= np.linspace(1, 0, 1200); return x
    f = f'ep70/{ELN[line]}.mp3'; x = trim(el(f)); sp = min(1.3, max(1.0, len(x) / SR / (tmax - t0 - .03)))
    if sp > 1.0: x = trim(el(f, sp))
    x = x / (np.abs(x).max() + 1e-9) * .9
    assert t0 + len(x) / SR <= tmax + .02, (line, round(len(x) / SR, 2), tmax)
    print(f'EL commentator @{t0}: speed {sp:.2f}, {len(x) / SR:.2f} s, ends {t0 + len(x) / SR:.2f} (max {tmax})  "{line}"'); return x
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3) if x > sp]:
        x = say(line, voice, s_); nz_ = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz_[0] - 400): nt[-1] + 900].copy(); x[-900:] *= np.linspace(1, 0, 900)
        if t0 + len(x) / SR <= tmax - .03: break
    assert t0 + len(x) / SR <= tmax, (line, round(len(x) / SR, 2), tmax)
    print(f'{voice} @{t0}: speed {s_}, {len(x) / SR:.2f} s, ends {t0 + len(x) / SR:.2f} (max {tmax})  "{line}"'); return x
NX = []
for t0, tmax, line, _f in NARR:
    NX.append((t0, el_line(t0, tmax, line))); CUES.append((t0, 'narrator ' + ' '.join(line.lower().split()[:2]), None))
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
VENV = {'music': voice_env(8), 'drums': voice_env(6), 'bass': voice_env(6), 'fx': voice_env(5), 'vox': voice_env(12)}  # v2 (owner: 'Voice nhạc này kia cũng cần phải hấp dẫn'): music stays present under the commentary
class Desk70(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk70(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .85; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.room('fx', 'hall', .12)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep70-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
