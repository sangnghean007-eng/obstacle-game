"""Ep69 "THE ROAD TO 1,000" sound. Music: an ElevenLabs video-game boss-battle ROCK track (160 BPM, E minor), gated per level.
Signature: an arcade "level-up" coin arpeggio on every goal (+1) and a broken-calculator glitch on the rollback. Commentator: the ElevenLabs library voice
"British Football Announcer" (a generic voice, not an imitation of anyone)."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
from vox2 import Voice
# ---------- timeline (copy of `const T` in scene.html)
T = dict(HOOK=0, L1=2.8, K1=5.3, G1=5.6, L2=7.4, NUT=9.5, K2=10.1, G2=10.6, L3=11.8, HEAD=12.7, G3A=13.0, CLAIM=13.6, K3=15.8, G3=16.1,
         L4=17.0, LIFT=18.0, BIKE=20.0, G4=20.4, L5=22.2, BACK=23.6, RECOUNT=24.9, S1=25.5, S2=25.95, S3=26.4, CLAP=27.0, FIN=27.8, RUNUP=28.5, FRZ=29.6, Q=31.0, END=35.0)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=69); r = np.random.default_rng(69069)
import subprocess
EL = os.path.join(H, '..', 'sfx', 'el')
def el(name, tempo=1.0):   # ElevenLabs mp3 -> mono float at the desk rate (optional pitch-kept speed-up)
    af = ['-af', f'atempo={tempo:.3f}'] if abs(tempo - 1) > .005 else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, name), *af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
beat = el('ep69/rock_beat_34s.mp3'); stems = {k: np.zeros(N) for k in ('lead', 'drums', 'bass')}
L = min(len(beat), N); stems['lead'][:L] = beat[:L] * .9
# gate: full in the hook, a hit-stop under each goal, dips under the bubbles, out for the rollback glitch, heartbeat-only run-up, out at the freeze
G = [(0, .95), (T['L1'] - .05, .95), (T['L1'] + .05, .55), (T['K1'], .55), (T['G1'], .05), (T['G1'] + .25, .9), (T['L2'], .55), (T['NUT'], .55), (T['G2'], .05), (T['G2'] + .25, .9),
     (T['L3'], .55), (T['G3A'], .9), (T['CLAIM'] - .02, .9), (T['CLAIM'] + .05, .1), (T['K3'], .2), (T['G3'] + .1, .95), (T['L4'], .6), (T['LIFT'], .35), (T['BIKE'], .5), (T['G4'] + .1, 1.0),
     (T['L5'], .55), (T['BACK'] - .02, .55), (T['BACK'] + .05, 0), (T['RECOUNT'] + .1, 0), (T['RECOUNT'] + .3, .7), (T['S3'] + .2, 1.0), (T['FIN'] - .05, 1.0), (T['FIN'] + .1, .15),
     (T['FRZ'] - .02, .2), (T['FRZ'] + .02, 0), (T['Q'], 0), (T['Q'] + .15, .7), (D, .7)]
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
CUES = [
 (0.0, 'hook: sub boom', lambda t: m.sub_boom(t, .35)),
 (0.0, 'hook: crowd roar', lambda t: F(el('goal_roar.mp3'), t, 0, .35, .2)),
 (0.2, 'counter spins: beeps', lambda t: [beep(t + i * .05, .06) for i in range(14)]),
 (0.95, 'counter lands: clang', lambda t: m.clang(t, .2)),
 (0.85, 'ronaldo rises: whoosh', lambda t: m.whoosh(t, .35, .12, False, 0)),
 (1.9, 'bosses band: sub boom', lambda t: m.sub_boom(t, .28)),
 (T['L1'], 'level card: coin', lambda t: coin(t, .1)),
 (T['L1'] + .15, 'reporters rush: footsteps', lambda t: [m.squeak(t + i * .09, .06, .3) for i in range(6)]),
 (T['L1'] + .3, 'cameras: shutters', lambda t: [shutter(t + i * .37) for i in range(7)]),
 (T['L1'] + 1.0, 'bubble pop', lambda t: m.pop(t, .18)),
 (T['L1'] + 1.85, 'reporters shout: kazoo', lambda t: m.kazoo(t, ['A4', 'A4', 'A4'], .16, .08)),
 (T['K1'], 'strike: kick', lambda t: m.smack(t, .5)),
 (T['G1'] - .05, 'STRIKE: bowling pins crash', lambda t: (m.smack(t, .7, .3), m.clang(t + .03, .25, .3), m.boom(t, .35))),
 (T['G1'], 'goal +1: coin', lambda t: coin(t)),
 (T['G1'] + .3, 'mics: rattle', lambda t: [m.clang(t + i * .12, .07, .2) for i in range(4)]),
 (T['G1'] + .9, 'reporters dazed: cuckoo', lambda t: m.xylo(t, ['G5', 'E5', 'G5', 'E5'], .12, .1)),
 (T['K1'] + 1.05, 'no comment: pop', lambda t: m.pop(t, .16)),
 (T['L2'], 'level card: coin', lambda t: coin(t, .1)),
 (T['L2'] + .35, 'clipboard: tap tap', lambda t: [m.smack(t + i * .25, .05) for i in range(4)]),
 (T['L2'] + 1.0, 'dribble: taps', lambda t: [m.smack(t + i * .22, .035) for i in range(5)]),
 (T['NUT'], 'NUTMEG: slide whistle', lambda t: m.slide_whistle(t, True, .5, .14)),
 (T['NUT'] + .05, 'coach spins: spring', lambda t: m.spring(t, .25)),
 (T['NUT'] + .8, 'coach sits: thud', lambda t: F(el('bellyflop_grass.mp3'), t, -.2, .55, .05)),
 (T['K2'] - .05, 'shot into the net', lambda t: F(el('penalty_kick_net.mp3'), t, 0, .75, .1)),
 (T['G2'], 'goal +1: coin', lambda t: coin(t)),
 (T['G2'] + .05, 'goal: roar', lambda t: F(el('goal_roar.mp3'), t, .2, .3, .15)),
 (T['L3'], 'level card: coin', lambda t: coin(t, .1)),
 (T['L3'] + .35, 'bruno cross: whoosh', lambda t: m.whoosh(t, .4, .1, True, -.2)),
 (T['HEAD'], 'header misses: zip', lambda t: m.zip(t, .2, True)),
 (T['G3A'], 'goal +1: coin', lambda t: coin(t)),
 (T['G3A'] + .05, 'net: whip', lambda t: m.whip(t, .3)),
 (T['CLAIM'], 'RECORD SCRATCH: credited to Bruno', lambda t: F(el('record_scratch_stop.mp3'), t, 0, .7, .05)),
 (T['CLAIM'] + .35, 'credited stamp: clang', lambda t: m.clang(t, .25)),
 (T['CLAIM'] + .4, 'counter -1: fail horn', lambda t: m.fail_horn(t, .22)),
 (T['CLAIM'] + 1.0, 'crowd laughs at the steal', lambda t: (m.crowd(t, 'laugh', 1.6, .05, .2), F(el('crowd_laugh_jeer.mp3'), t, .1, .4, .15))),
 (T['K3'] - .05, 'own shot into the net', lambda t: F(el('penalty_kick_net.mp3'), t, 0, .8, .1)),
 (T['G3'], 'goal +1: coin', lambda t: coin(t)),
 (T['G3'] + .1, 'bruno: cry', lambda t: m.put(m.vox, Voice('generic_m', ep=69, var=3).cry('whimper', 1.0), t, .22, .3, .08)),
 (T['L4'], 'level card: coin', lambda t: coin(t, .1)),
 (T['L4'] + .1, 'rival walks in: calm footsteps', lambda t: [m.squeak(t + i * .3, .05, .2) for i in range(3)]),
 (T['LIFT'], 'trophy shine: choir ding', lambda t: (m.ding(t, 2093, .15, .8), m.ding(t + .1, 3136, .12, .8), riser(t, 1.0, .1))),
 (T['LIFT'] + .3, 'my eyes: sizzle', lambda t: F(bp(noise(.6), 3000, 8000) * .3, t, 0, .2, .1)),
 (T['BIKE'] - .3, 'bicycle: whoosh', lambda t: m.whoosh(t, .45, .15, False, .2)),
 (T['BIKE'], 'bicycle kick: smack', lambda t: m.smack(t, .6)),
 (T['G4'] - .05, 'net: strike', lambda t: F(el('penalty_kick_net.mp3'), t, 0, .6, .1)),
 (T['G4'], 'goal +1: coin', lambda t: coin(t)),
 (T['G4'] + .05, 'goal: roar + fireworks', lambda t: (F(el('goal_roar.mp3'), t, 0, .35, .15), F(el('fireworks_stadium.mp3'), t + .2, 0, .35, .2))),
 (T['L5'], 'level card: boss gong', lambda t: m.timpani(t, 45, .45, .3)),
 (T['L5'] + .25, 'screen on: power-up', lambda t: m.xylo_rise(t, .1)),
 (T['L5'] + .35, 'calculator: key beeps', lambda t: [beep(t + i * .1) for i in range(5)]),
 (T['BACK'], 'ROLLBACK: calculator glitch', lambda t: glitch(t, .9, .2)),
 (T['BACK'] + .05, 'rollback: xylo fall', lambda t: m.xylo_fall(t, .16)),
 (T['RECOUNT'], 'recount: cash register', lambda t: F(el('cash_money_rain.mp3')[:int(1.0 * SR)], t, .2, .4, .1)),
 (T['S1'] - .02, 'shot 997', lambda t: m.smack(t, .45)),
 (T['S1'] + .3, 'goal +1: coin', lambda t: coin(t)),
 (T['S2'] - .02, 'shot 998', lambda t: m.smack(t, .45)),
 (T['S2'] + .3, 'goal +1: coin', lambda t: coin(t, .14)),
 (T['S3'] - .02, 'shot 999', lambda t: m.smack(t, .5)),
 (T['S3'] + .3, 'goal +1: coin', lambda t: coin(t, .15)),
 (T['S3'] + .32, '999: cork pop', lambda t: m.cork(t, .2)),
 (T['CLAP'], 'fifa boss claps', lambda t: [m.smack(t + i * .14, .06) for i in range(6)]),
 (T['CLAP'] + .1, 'crowd laugh: the boss gives up', lambda t: m.crowd(t, 'laugh', 1.0, .05, -.2)),
 (T['FIN'], 'stand: hush', lambda t: F(el('shhh_echo.mp3'), t, 0, .35, .2)),
 (T['FIN'] + .2, 'heartbeat', lambda t: heartbeat(t, 3, .7)),
 (T['RUNUP'], 'run-up: riser', lambda t: riser(t, 1.2, .14)),
 (T['FRZ'], 'FREEZE: record scratch', lambda t: F(el('record_scratch_stop.mp3'), t, 0, .8, .05)),
 (T['FRZ'] + .05, 'freeze: sub boom', lambda t: m.sub_boom(t, .35)),
 (T['FRZ'] + .55, 'real life tag: pop', lambda t: m.pop(t, .16)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .35, .12, False, 0)),
 (T['Q'] + .1, 'boss pops', lambda t: [m.pop(t + i * .12, .12) for i in range(4)]),
]
VOICE_LINES = []; VOICE_END = {}
NARR = [
        (0.05, 2.95, "Eight goals to one thousand, nothing can stop him!", 1.0),
        (3.0, 4.95, "Level one, the press!", 1.0),
        (5.4, 7.35, "Straight through them!", 1.0),
        (7.4, 9.45, "Level two, the Portugal coach!", 1.0),
        (9.5, 10.55, "Through the legs!", 1.0),
        (10.65, 12.6, "Level three, Bruno crosses,", 1.0),
        (12.62, 14.25, "What a header, it's in!", 1.0),
        (14.3, 16.05, "Wait, Bruno claims it again!", 1.0),
        (16.25, 18.5, "Level four, the world champion,", 1.0),
        (19.7, 20.85, "Bicycle kick!", 1.0),
        (20.95, 23.55, "Final boss, the president of FIFA,", 1.0),
        (23.65, 24.85, "Twenty-three to go?", 1.0),
        (25.0, 27.4, "Three in a row, 999!", 1.0),
        (27.85, 29.5, "One more for 1000,", 1.0),
        (29.65, 30.95, "To be continued,", 1.0),
        (31.05, 32.9, "In real life, it's eight to go,", 1.0),
        (32.95, 34.95, "So, who stops him first?", 1.0)]
# file numbers of the ElevenLabs takes (n10 "He can't even see!" was generated but dropped: no room before the bicycle kick)
ELN = dict(zip([l[2] for l in NARR], [1, 2, 3, 4, 5, 6, '07b', 8, 9, 11, 12, 13, 14, 15, 16, 17, 18]))
def el_line(t0, tmax, line):   # ElevenLabs take, trimmed, sped up (pitch kept, at most 1.3x) to fit before the next beat
    def trim(x):
        nz = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz[0] - 600): nt[-1] + 1200].copy(); x[-1200:] *= np.linspace(1, 0, 1200); return x
    f = (f'ep69/n{ELN[line]:02d}.mp3' if isinstance(ELN[line], int) else f'ep69/n{ELN[line]}.mp3'); x = trim(el(f)); sp = min(1.3, max(1.0, len(x) / SR / (tmax - t0 - .03)))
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
for t0, tmax, line, sp in NARR:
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
VENV = {'music': voice_env(16), 'drums': voice_env(12), 'bass': voice_env(11), 'fx': voice_env(10), 'vox': voice_env(12)}
class Desk69(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk69(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .85; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.room('fx', 'hall', .12)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep69-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
