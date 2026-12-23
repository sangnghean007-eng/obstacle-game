"""Ep68 "THE REAL GANGSTA ARRIVES" sound. Music: music.py 'trap' at 140 BPM, F minor: a rap-video parody.
HOOK "the flex": a 4-note bell riff the green crew struts to; the record scratch kills it when the real one walks in (9.4 s),
it comes back on brass-bright bells after the 2-1 and goes full at the trophy. Voices: generic Kokoro voices only, never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
from vox2 import Voice
# ---------- timeline (copy of `const T` in scene.html)
T = dict(HOOK=0, REW=2.6, CREW=3.0, G9=3.0, G9CUT=3.8, G9GOAL=3.95, TON=5.0, TONKICK=5.9, TONCUT=6.15, TONGOAL=6.3, POINT=7.4, SCRATCH=9.4, WALK=9.6, RUN=13.4, FOUL=14.8,
         PEN=16.5, EYES=17.4, KEEPCU=18.1, RUNUP=18.6, KICK=19.35, GOAL=19.6, CALM=21.0, SHRINK=22.0,
         MANE=23.6, MANEKICK=24.15, MANECUT=24.4, MANEGOAL=24.55, WIN=25.6, SIU=26.5, LIFT=27.9, REV=28.8, SELFIE=29.9, Q=30.8, END=34.8)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=68); r = np.random.default_rng(68068)
# =====================================================================  MUSIC: trap, F minor, 140 BPM
import subprocess
EL = os.path.join(H, '..', 'sfx', 'el')
def el(name, tempo=1.0):   # ElevenLabs mp3 -> mono float at the desk rate (optional pitch-kept speed-up)
    af = ['-af', f'atempo={tempo:.3f}'] if abs(tempo - 1) > .005 else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, name), *af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)
# v2 (owner 23 Dec: "nâng cấp giọng và hiệu ứng bằng ElevenLabs"): the score is an ElevenLabs trap track (140 BPM, F minor), gated to the story.
beat = el('ep68/trap_beat_34s.mp3'); stems = {k: np.zeros(N) for k in ('lead', 'drums', 'bass')}
L = min(len(beat), N); stems['lead'][:L] = beat[:L] * .9
G = [(0, .95), (T['REW'], .95), (T['REW'] + .05, .15), (T['G9'], .55), (T['G9GOAL'] + .05, .8), (T['TON'], .45), (T['TONKICK'], .2), (T['TONGOAL'] + .05, 1.0), (T['POINT'], 1.0), (T['SCRATCH'] - .02, 1.0), (T['SCRATCH'] + .05, 0), (T['WALK'] + .5, .0), (T['WALK'] + .6, .35), (T['RUN'], .8), (T['FOUL'] + .7, .15),
     (T['PEN'], .2), (T['EYES'], .05), (T['RUNUP'], .35), (T['KICK'], .0), (T['GOAL'] + .25, .0), (T['GOAL'] + .3, 1.0), (T['CALM'], .6), (T['SHRINK'], .4), (T['MANE'], .8), (T['WIN'] - .05, .2), (T['WIN'], 1.0),
     (T['Q'], .7), (D - .3, .6), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def mtof(n): return 440 * 2 ** ((n - 69) / 12)
def bell(t, note, d=.35, g=.14):   # FM bell for the hook
    k = tt(d); f = mtof(note); x = np.sin(2 * np.pi * f * k + 2.2 * np.exp(-k * 9) * np.sin(2 * np.pi * f * 3.5 * k)) * np.exp(-k * 7); F(x, t, .1, g, .25)
FLEX = [65, 68, 72, 75]                 # F Ab C Eb: the flex
def flex(t, n=4, g=.14, step=60 / 140 / 2):
    for i in range(n): bell(t + i * step, FLEX[i], .4 if i == n - 1 else .3, g)
def ref_whistle(t, g=.22): k = tt(.55); x = np.sin(2 * np.pi * (3100 + 120 * np.sin(2 * np.pi * 28 * k)) * k) * np.clip(k / .02, 0, 1) * np.clip((.55 - k) / .08, 0, 1); F(x + .2 * bp(noise(.55), 2500, 4000), t, 0, g, .2)
def kaching(t, g=.18): m.ding(t, 2093, g, .2); m.ding(t + .07, 2637, g * .8, .2)
def heartbeat(t, n=3, g=.3):
    for i in range(n): m.thump(t + i * .55, g); m.thump(t + i * .55 + .16, g * .7)
def shutter(t, g=.25): k = tt(.05); x = bp(noise(.05), 2000, 9000) * np.exp(-k * 120); F(x, t, .2, g, .05); F(x * .8, t + .09, .2, g, .05)
def riser(t, d=1.0, g=.16): k = tt(d); f = np.linspace(300, 2400, len(k)); F(bp(noise(d), 600, 5000) * .3 * (k / d) + .4 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (k / d) ** 2, t, 0, g, .2)
CUES = [
 (0.0, 'HOOK flex riff', lambda t: flex(t)),
 (0.02, 'hook: sub boom', lambda t: m.sub_boom(t, .3)),
 (0.9, 'tag pop', lambda t: m.pop(t, .16)),
 (1.5, 'eyes: glint ding', lambda t: m.ding(t, 3136, .1, .6)),
 (T['REW'], 'rewind: tape spin-back', lambda t: (F(el('record_scratch_stop.mp3')[::-1][:int(.45 * SR)], t, 0, .5, .05), m.whoosh(t, .35, .1, False, 0))),
 (T['G9'] + .05, 'al-ghamdi: run whoosh', lambda t: m.whoosh(t, .3, .08, True, -.2)),
 (T['G9'] + .45, 'al-ghamdi: shot into the net', lambda t: F(el('penalty_kick_net.mp3'), t, 0, .7, .1)),
 (T['G9GOAL'] + .05, 'goal 1: yellow end roars', lambda t: F(el('goal_roar.mp3'), t, .2, .3, .15)),
 (T['G9GOAL'] + .15, 'goal stamp: clang', lambda t: m.clang(t, .15)),
 (T['TON'] + .02, 'toney: referee whistle', lambda t: F(el('ref_whistle_long.mp3')[:int(.6 * SR)], t, 0, .4, .15)),
 (T['TONKICK'] - .05, 'toney: penalty strike', lambda t: F(el('penalty_kick_net.mp3'), t, 0, .75, .1)),
 (T['TONCUT'] + .45, 'purple keeper: face-plant thud', lambda t: F(el('bellyflop_grass.mp3'), t, -.2, .6, .05)),
 (T['TONGOAL'] + .05, 'goal 2: green end roars', lambda t: (F(el('goal_roar.mp3'), t, -.2, .3, .15), m.crowd(t + .3, 'cheer', 2.0, .12, -.3))),
 (T['TONGOAL'] + .3, 'HOOK flex 2', lambda t: flex(t, 4, .12)),
 (T['POINT'] + .05, 'money: ka-ching', lambda t: F(el('cash_money_rain.mp3'), t, .2, .5, .1)),
 (T['POINT'] + .5, 'bubble pop', lambda t: m.pop(t, .2)),
 (T['POINT'] + .7, 'crew laugh', lambda t: m.put(m.vox, Voice('generic_m', ep=68, var=4).laugh('belly', 1.4), t, .3, .3, .06)),
 (T['POINT'], 'point: zip', lambda t: m.zip(t, .15, True)),
 (T['POINT'] + .4, 'boots: tunnel footsteps', lambda t: F(el('tunnel_footsteps_boom.mp3')[:int(2.0 * SR)], t, .1, .45, .2)),
 (T['SCRATCH'] - .35, 'RECORD SCRATCH', lambda t: F(el('record_scratch_stop.mp3'), t, 0, .8, .05)),
 (T['WALK'] + .1, 'entrance: sub boom', lambda t: m.sub_boom(t, .4)),
 (T['WALK'] + .15, 'entrance: tunnel doors + footsteps', lambda t: (F(el('tunnel_doors_boom.mp3'), t, 0, .5, .2), F(el('tunnel_footsteps_boom.mp3'), t + .6, -.1, .55, .25))),
 (T['WALK'] + .3, 'entrance: riser', lambda t: riser(t, 2.6, .12)),
 (T['WALK'] + 2.2, 'crew gulp: squeak', lambda t: m.squeak(t, .14)),
 (T['RUN'] - .1, 'run: whoosh', lambda t: m.whoosh(t, .3, .07, False, 0)),
 (T['RUN'] + .1, 'dribble taps', lambda t: [m.smack(t + i * .4, .035) for i in range(4)]),
 (T['FOUL'], 'foul: smack', lambda t: m.smack(t, .45)),
 (T['FOUL'] + .05, 'dive: slide whistle', lambda t: m.slide_whistle(t, False, .7, .12)),
 (T['FOUL'] + .62, 'landing: thud belly-flop', lambda t: F(el('bellyflop_grass.mp3'), t, .2, .8, .05)),
 (T['FOUL'] + .9, 'referee whistle', lambda t: F(el('ref_whistle_long.mp3'), t, 0, .55, .15)),
 (T['FOUL'] + .95, 'PENALTY stamp: clang', lambda t: m.clang(t, .25)),
 (T['PEN'], 'stand-off: heartbeat', lambda t: (F(el('heartbeat_hush.mp3'), t, 0, .7, .05), F(el('heartbeat_hush.mp3')[:int(.9 * SR)], t + 2.0, 0, .6, .05))),
 (T['PEN'] + .4, 'crew taunts: kazoo', lambda t: m.kazoo(t, ['G4', 'E4', 'G4', 'E4'], .18, .06)),
 (T['EYES'], 'the eyes: deep sub boom', lambda t: m.sub_boom(t, .3)),
 (T['KEEPCU'], 'keeper: wobble kazoo', lambda t: m.kazoo(t, ['E4', 'D#4', 'E4', 'D#4'], .12, .08)),
 (T['RUNUP'], 'run-up: riser', lambda t: riser(t, .75, .14)),
 (T['KICK'] - .05, 'kick: strike into the net', lambda t: F(el('penalty_kick_net.mp3'), t, 0, .9, .1)),
 (T['GOAL'] + .28, 'net: whip', lambda t: m.whip(t, .3)),
 (T['GOAL'] + .3, 'goal: crowd roar', lambda t: F(el('goal_roar.mp3'), t, 0, .35, .15)),
 (T['GOAL'] + .3, 'HOOK flex returns', lambda t: flex(t, 4, .16)),
 (T['CALM'] + .4, 'calm: bubble pop', lambda t: m.pop(t, .18)),
 (T['SHRINK'], 'shrink: xylo fall', lambda t: m.xylo_fall(t, .16)),
 (T['SHRINK'] + .05, 'chain: snap and links', lambda t: F(el('chain_snap_links.mp3'), t, .3, .7, .1)),
 (T['SHRINK'] + .3, 'shrink: wahwah', lambda t: m.wahwah(t, .16)),
 (T['SHRINK'] + .5, 'crowd laughs at the mini gangsta', lambda t: (m.crowd(t, 'laugh', 1.6, .05, .2), F(el('crowd_laugh_jeer.mp3'), t, .1, .45, .15))),
 (T['SHRINK'] + .6, 'mini crew: cry', lambda t: m.put(m.vox, Voice('generic_m', ep=68, var=5).cry('whimper', 1.2), t, .22, .3, .08)),
 (T['MANE'], 'mane: whoosh', lambda t: m.whoosh(t, .3, .12, True, .3)),
 (T['MANEKICK'] - .05, 'mane: strike into the net', lambda t: F(el('penalty_kick_net.mp3'), t, 0, .7, .1)),
 (T['MANEGOAL'] + .05, 'goal 4: roar', lambda t: F(el('goal_roar.mp3'), t, .1, .32, .15)),
 (T['MANEGOAL'] + .15, 'three-one: cork pop', lambda t: m.cork(t, .2)),
 (T['MANEGOAL'] + .25, 'knee slide: grass swoosh', lambda t: m.whoosh(t, .45, .1, False, -.3)),
 (T['MANECUT'] + .8, 'keeper: sob', lambda t: m.put(m.vox, m.v('generic_m').cry('sob', 1.2), t, .2, .2, .08)),
 (T['WIN'] - .1, 'win: timpani', lambda t: m.timpani(t, 53, .4)),
 (T['WIN'], 'win: crowd roar', lambda t: (F(el('goal_roar.mp3'), t, 0, .4, .15), m.crowd(t + 2, 'cheer', 2.5, .15))),
 (T['WIN'] + .1, 'fireworks', lambda t: F(el('fireworks_stadium.mp3'), t, 0, .5, .2)),
 (T['SIU'], 'siu: sub boom', lambda t: m.sub_boom(t, .35)),
 (T['LIFT'], 'lift: xylo rise', lambda t: m.xylo_rise(t, .12)),
 (T['LIFT'] + .05, 'HOOK flex full', lambda t: flex(t, 4, .18)),
 (T['LIFT'] + .4, 'counter: cowbell', lambda t: [m.cowbell(t + i * .4, .08) for i in range(2)]),
 (T['REV'] + .35, 'revenge stamp: clang', lambda t: m.clang(t, .22)),
 (T['SELFIE'], 'mini gangsta: tiny footsteps', lambda t: [m.squeak(t + i * .1, .06) for i in range(3)]),
 (T['SELFIE'] + .5, 'selfie: camera shutter', lambda t: shutter(t)),
 (T['Q'], 'question: whoosh', lambda t: m.whoosh(t, .35, .12, False, 0)),
 (T['Q'] + .6, 'tag pops', lambda t: [m.pop(t + i * .2, .14) for i in range(2)]),
]
# One commentator through the whole video (≈1 line per 1.6 s, commas not full stops), generic Kokoro voice.
VOICE_LINES = []; VOICE_END = {}
NARR = [
        (0.15, 2.95, "It's level, everyone's a gangster,", 1.0),
        (3.0, 4.95, "The yellows score first,", 1.0),
        (5.0, 7.38, "Then Toney levels from the spot,", 1.0),
        (7.4, 9.35, "Big talk, big chains,", 1.0),
        (9.65, 11.6, "Until the real one walks in,", 1.0),
        (11.65, 13.35, "No hurry, no worries,", 1.0),
        (13.45, 14.75, "He takes them on,", 1.0),
        (14.8, 16.45, "He goes down, it's a penalty!", 1.0),
        (16.5, 17.95, "Him against the keeper,", 1.0),
        (19.65, 21.0, "It's in the net!", 1.0),
        (21.05, 23.55, "Calm down,", 1.0),
        (23.9, 25.58, "A third goal, game over!", 1.0),
        (25.65, 27.85, "Ronaldo lifts the trophy!", 1.0),
        (27.9, 29.4, "His first one in Saudi,", 1.0),
        (29.45, 30.75, "Revenge!", 1.0),
        (30.85, 32.75, "So, who's the real gangster?", 1.0),
        (32.8, 34.75, "The crew, or the man in yellow?", 1.0)]
ELN = {"It's level, everyone's a gangster,": 1, "The yellows score first,": '02c', "Then Toney levels from the spot,": '03b', "Big talk, big chains,": 4,
       "Until the real one walks in,": 5, "No hurry, no worries,": 6, "He takes them on,": 7, "He goes down, it's a penalty!": 8, "Him against the keeper,": 9,
       "It's in the net!": 10, "Calm down,": 11, "A third goal, game over!": 13, "Ronaldo lifts the trophy!": 14, "His first one in Saudi,": 15,
       "Revenge!": 16, "So, who's the real gangster?": 17, "The crew, or the man in yellow?": 18}
def el_line(t0, tmax, line):   # ElevenLabs take, trimmed, sped up (pitch kept, at most 1.3x) to fit before the next beat
    def trim(x):
        nz = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz[0] - 600): nt[-1] + 1200].copy(); x[-1200:] *= np.linspace(1, 0, 1200); return x
    f = f'ep68/n{ELN[line]:02d}.mp3' if isinstance(ELN[line], int) else f'ep68/n{ELN[line]}.mp3'; x = trim(el(f)); sp = min(1.3, max(1.0, len(x) / SR / (tmax - t0 - .03)))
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
class Desk68(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk68(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .85; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.room('fx', 'hall', .12)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep68-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
