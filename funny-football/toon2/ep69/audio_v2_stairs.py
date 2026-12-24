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
T = dict(HOOK=0, REV=1.7, S1=3.0, J1=5.5, L1=6.1, S2=7.1, FREE=9.2, L2=10.0, S3=11.0, GRAB=11.3, CLAIM=12.1, OVER=15.0, L3=15.8,
         S4=17.0, LIFT=17.6, SLIP=19.0, CRAWL=20.0, HOP4=21.7, L4=22.2, S5=23.1, ESC=23.6, DOWN=23.8, BOTTOM=25.0, RUN=26.3, R1=26.9, R2=27.4, R3=27.9,
         FIN=29.0, JUMP=30.2, FRZ=30.65, Q=32.0, END=35.0)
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
G = [(0, .95), (T['REV'], .95), (T['REV'] + .3, .7), (T['S1'], .55), (T['J1'], .55), (T['L1'], .05), (T['L1'] + .25, .9), (T['S2'], .55), (T['FREE'], .55), (T['L2'], .05), (T['L2'] + .25, .9),
     (T['S3'], .55), (T['CLAIM'] - .02, .55), (T['CLAIM'] + .05, .1), (T['OVER'] - .1, .2), (T['L3'], .05), (T['L3'] + .25, .95), (T['S4'], .6), (T['LIFT'], .35), (T['SLIP'] - .02, .35), (T['SLIP'] + .05, 0),
     (T['CRAWL'] + .3, 0), (T['CRAWL'] + .6, .4), (T['L4'], .05), (T['L4'] + .25, .9), (T['S5'], .55), (T['ESC'] - .02, .55), (T['ESC'] + .05, 0), (T['RUN'] - .05, 0), (T['RUN'] + .1, 1.0),
     (T['R3'] + .3, 1.0), (T['FIN'] - .05, 1.0), (T['FIN'] + .1, .15), (T['FRZ'] - .02, .2), (T['FRZ'] + .02, 0), (T['Q'], 0), (T['Q'] + .15, .7), (D, .7)]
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
def step_thud(t, g=.35): m.smack(t, g * .8); m.sub_boom(t, g * .5)
CUES = [
 (0.0, 'hook: sub boom', lambda t: m.sub_boom(t, .35)),
 (0.0, 'hook: crowd far below', lambda t: F(el('goal_roar.mp3'), t, 0, .25, .3)),
 (0.05, 'running up: footsteps', lambda t: [m.squeak(t + i * .11, .05, .2 * (-1) ** i) for i in range(15)]),
 (0.1, 'steps flick past: beeps', lambda t: [beep(t + i * .1, .05) for i in range(16)]),
 (T['REV'], 'stops at 992: clang', lambda t: m.clang(t, .22)),
 (T['REV'] + .3, 'reveal: whoosh', lambda t: m.whoosh(t, .35, .12, False, 0)),
 (T['REV'] + .5, 'reveal: riser', lambda t: riser(t, .8, .12)),
 (T['REV'] + .6, 'boss tags pop', lambda t: [m.pop(t + i * .1, .12) for i in range(5)]),
 (T['S1'] + .1, 'cameras: shutters', lambda t: [shutter(t + i * .37) for i in range(6)]),
 (T['S1'] + .3, 'bubble pop', lambda t: m.pop(t, .18)),
 (T['S1'] + .6, 'push: strain grunt horn', lambda t: m.kazoo(t, ['C4', 'C4'], .3, .08)),
 (T['S1'] + 1.3, 'reporters shout: kazoo', lambda t: m.kazoo(t, ['A4', 'A4', 'A4'], .16, .08)),
 (T['J1'], 'jump: boing', lambda t: m.slide_whistle(t, True, .35, .18)),
 (T['J1'] + .2, 'reporters tumble: clatter', lambda t: [m.clang(t + i * .1, .08, .2) for i in range(5)]),
 (T['L1'], 'land 993: thud', lambda t: step_thud(t)),
 (T['L1'] + .02, 'step +1: coin', lambda t: coin(t)),
 (T['L1'] + .5, 'reporters dazed: cuckoo', lambda t: m.xylo(t, ['G5', 'E5', 'G5', 'E5'], .12, .1)),
 (T['L1'] + .3, 'crowd laughs at the reporters', lambda t: m.crowd(t, 'laugh', .9, .05, -.2)),
 (T['S2'] + .2, 'coach bubble pop', lambda t: m.pop(t, .16)),
 (T['S2'] + .5, 'clipboard taps', lambda t: [m.smack(t + i * .3, .05) for i in range(4)]),
 (T['S2'] + 1.3, 'later coach pop', lambda t: m.pop(t, .14)),
 (T['FREE'], 'jump over coach: whoosh', lambda t: m.whoosh(t, .35, .12, True, 0)),
 (T['FREE'] + .2, 'coach spins: slide whistle', lambda t: m.slide_whistle(t, False, .5, .16)),
 (T['FREE'] + .55, 'coach sits: bonk', lambda t: m.clang(t, .18)),
 (T['L2'], 'land 994: thud', lambda t: step_thud(t)),
 (T['L2'] + .02, 'step +1: coin', lambda t: coin(t)),
 (T['S3'] + .05, 'bruno sneaks: tiptoe pizzicato', lambda t: m.xylo(t, ['C5', 'E5', 'G5'], .09, .08)),
 (T['GRAB'], 'shirt grab: stretch', lambda t: m.kazoo(t, ['E3', 'G3'], .25, .1)),
 (T['CLAIM'], 'bruno claims: record scratch', lambda t: F(el('record_scratch_stop.mp3'), t, 0, .5, .05)),
 (T['CLAIM'] + .3, 'credited stamp: smack', lambda t: m.smack(t, .5)),
 (T['CLAIM'] + .35, 'crowd laughs at the steal', lambda t: m.crowd(t, 'laugh', 1.1, .05, .2)),
 (T['CLAIM'] + 1.0, 'qatar tag pop', lambda t: m.pop(t, .14)),
 (T['OVER'], 'leap over bruno: whoosh', lambda t: m.whoosh(t, .35, .14, True, 0)),
 (T['OVER'] + .3, 'bruno: cry', lambda t: m.crowd(t, 'cry', .8, .05, -.3)),
 (T['OVER'] + .35, 'bruno tumbles: thumps', lambda t: [m.smack(t + i * .14, .12) for i in range(5)]),
 (T['L3'], 'land 995: thud', lambda t: step_thud(t)),
 (T['L3'] + .02, 'step +1: coin', lambda t: coin(t)),
 (T['L3'] + .1, 'crowd cheers', lambda t: m.crowd(t, 'cheer', 1.0, .06, 0)),
 (T['LIFT'], 'trophy shine: choir', lambda t: riser(t, .8, .1)),
 (T['LIFT'] + .05, 'glare: sparkle', lambda t: m.xylo(t, ['C6', 'G6', 'C7'], .07, .07)),
 (T['SLIP'], 'slip: fail horn', lambda t: m.fail_horn(t, .22)),
 (T['SLIP'] + .45, 'fall: thud', lambda t: m.boom(t, .3)),
 (T['CRAWL'], 'crawl: heartbeat', lambda t: heartbeat(t, 3, .5)),
 (T['HOP4'], 'hop: whoosh', lambda t: m.whoosh(t, .3, .1, True, 0)),
 (T['L4'], 'land 996: thud', lambda t: step_thud(t)),
 (T['L4'] + .02, 'step +1: coin', lambda t: coin(t)),
 (T['L4'] + .2, 'messi shrug: laugh', lambda t: m.crowd(t, 'laugh', .7, .04, .3)),
 (T['S5'] + .2, 'fifa bubble pop', lambda t: m.pop(t, .16)),
 (T['ESC'], 'button: beep', lambda t: [beep(t + i * .08, .12) for i in range(3)]),
 (T['ESC'] + .05, 'escalator: glitch', lambda t: glitch(t, .8, .2)),
 (T['DOWN'], 'escalator: motor rumble', lambda t: F(bp(noise(1.2), 60, 300) * .5, t, 0, .35, .1)),
 (T['DOWN'] + .1, 'counter rolls back: beeps', lambda t: [beep(t + i * .06, .06) for i in range(18)]),
 (T['BOTTOM'], 'bottom: thud', lambda t: m.boom(t, .35)),
 (T['BOTTOM'] + .1, 'wait what: kazoo', lambda t: m.kazoo(t, ['E4', 'C4'], .2, .1)),
 (T['RUN'], 'run: riser', lambda t: riser(t, .6, .14)),
 (T['RUN'] + .05, 'run: fast footsteps', lambda t: [m.squeak(t + i * .06, .05, .2 * (-1) ** i) for i in range(10)]),
 (T['R1'], 'step 997: thud', lambda t: step_thud(t, .3)),
 (T['R1'] + .02, 'step +1: coin', lambda t: coin(t, .13)),
 (T['R2'], 'step 998: thud', lambda t: step_thud(t, .32)),
 (T['R2'] + .02, 'step +1: coin', lambda t: coin(t, .14)),
 (T['R3'], 'step 999: thud', lambda t: step_thud(t, .35)),
 (T['R3'] + .02, 'step +1: coin', lambda t: coin(t, .15)),
 (T['R3'] + .05, '999: cork pop', lambda t: m.cork(t, .2)),
 (T['R3'] + .3, 'calculator error: glitch', lambda t: glitch(t, .4, .15)),
 (T['R3'] + .6, 'fifa claps', lambda t: [m.smack(t + i * .14, .06) for i in range(6)]),
 (T['FIN'], 'hush: shhh', lambda t: F(el('shhh_echo.mp3'), t, 0, .35, .2)),
 (T['FIN'] + .2, 'heartbeat', lambda t: heartbeat(t, 2, .7)),
 (T['JUMP'] - .5, 'jump: riser', lambda t: riser(t, .9, .14)),
 (T['FRZ'], 'FREEZE: record scratch', lambda t: F(el('record_scratch_stop.mp3'), t, 0, .8, .05)),
 (T['FRZ'] + .05, 'freeze: sub boom', lambda t: m.sub_boom(t, .35)),
 (T['FRZ'] + .5, 'real life tag: pop', lambda t: m.pop(t, .16)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .35, .12, False, 0)),
 (T['Q'] + .1, 'boss pops', lambda t: [m.pop(t + i * .12, .12) for i in range(4)]),
]
VOICE_LINES = []; VOICE_END = {}
NARR = [
        (0.05, 2.95, "992 steps climbed, eight to go!", 1.0),
        (3.0, 5.4, "Step 993, the press!", 1.0),
        (5.45, 7.05, "He jumps right over them!", 1.0),
        (7.1, 9.05, "Now the coach blocks the way!", 1.0),
        (9.1, 10.85, "And he breaks free!", 1.0),
        (10.9, 12.65, "Bruno jumps in first!", 1.0),
        (12.7, 15.0, "He's claiming the step again!", 1.0),
        (15.05, 16.95, "Straight over the top of him!", 1.0),
        (17.0, 18.85, "Now the World Cup shine!", 1.0),
        (18.9, 20.4, "Oh no, he slips!", 1.0),
        (20.45, 23.05, "He crawls back up, 996!", 1.0),
        (23.1, 25.0, "FIFA turns the stairs around!", 1.0),
        (25.05, 26.3, "Twenty-three to go?", 1.0),
        (26.35, 28.95, "He runs up anyway, 999!", 1.0),
        (29.0, 30.6, "One more for 1000,", 1.0),
        (30.7, 31.95, "To be continued,", 1.0),
        (32.05, 34.2, "So, who stops him first?", 1.0)]
# file names of the ElevenLabs takes (v2 staircase lines c01-c13; n13/n15/n16/n18 reused from v1)
ELN = dict(zip([l[2] for l in NARR], ['c01', 'c02', 'c03', 'c04b', 'c05', 'c06', 'c07', 'c08', 'c09', 'c10', 'c11', 'c12', 13, 'c13', 15, 16, 18]))
def el_line(t0, tmax, line):   # ElevenLabs take, trimmed, sped up (pitch kept, at most 1.3x) to fit before the next beat
    def trim(x):
        nz = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz[0] - 600): nt[-1] + 1200].copy(); x[-1200:] *= np.linspace(1, 0, 1200); return x
    f = (f'ep69/n{ELN[line]:02d}.mp3' if isinstance(ELN[line], int) else f'ep69/{ELN[line]}.mp3'); x = trim(el(f)); sp = min(1.3, max(1.0, len(x) / SR / (tmax - t0 - .03)))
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
