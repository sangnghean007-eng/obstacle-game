"""Ep57 "95 MINUTES LATE" sound: epic trailer score (music.py 'trailer', 120 BPM, D minor) that builds through the 95-minute siege and EXPLODES at the goals.
HOOK: the SIEGE DRUM, a war-drum + chant "GLAZERS OUT" on the beat (the fans), answered by the bus's sad two-note honk (the team). At the goals the drum turns into the stadium's goal brass.
Running gags: the late clock (a tick that gets faster at +30/+60/+75/+95), the honk, the chant that never stops (still there after full time)."""
import os, sys, numpy as np
from scipy.signal import resample_poly
from scipy.io import wavfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene.html)
T = dict(A=0, late=0.6, B=3.2, N1=3.4, C1=7.4, door=7.6, talk=8.3, wave=9.6, clk1=10.6, C2=11.6, honk=12.0, rev=12.8, clk2=14.4, C3=15.2, where=16.0, clk3=17.4, C4=18.2, squeeze=18.8, popout=20.6, clk4=21.0, D=21.8, ko=23.0, g1=23.8, g2=25.0, g3=26.8, pen=28.4, ft=29.8, win=30.3, E=31.4, idea=31.8, G=33.8, N2=34.0, question=38.2, CTA=40.0, END=42.4)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=57); r = np.random.default_rng(57257)
def snd(name, a=0, b=None):
    sr, x = wavfile.read(os.path.join(H, '..', 'ep39', 'snd', name + '.wav')); x = x.astype(float) / 32768
    x = x.mean(axis=1) if x.ndim > 1 else x; x = x[int(a * SR): int(b * SR) if b else None]; f = np.ones(len(x)); k = min(220, len(f) // 2); f[:k] = np.linspace(0, 1, k); f[-k:] = np.linspace(1, 0, k); return x * f

# =====================================================================  MUSIC: trailer, D minor, 120 BPM (bar = 2 s)
song = Song('trailer', key='D', minor=True, seed=5757).form([('intro', 2), ('build', 2), ('drop', 4), ('break', 2), ('build', 2), ('drop', 6), ('break', 2), ('outro', 2)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
gate = np.ones(N)
for a, b, g in ((T['late'] - .1, T['B'] - .3, .45), (T['talk'] - .1, T['wave'], .3), (T['C3'], T['C4'], .35), (T['where'] - .1, T['clk3'], .25), (T['E'], T['G'], .3)):
    gate[int(a * SR):int(b * SR)] = g
gate = np.convolve(gate, np.ones(1200) / 1200, 'same')
for k in stems: stems[k] *= gate
from narrate import say
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def drum(t, g=.5): F(lp(noise(.35), 180) * ex(.35, 9) * 2 + np.sin(2 * np.pi * 55 * tt(.35)) * ex(.35, 7), t, 0, g, .2)
VO_CHANT = ['am_adam', 'am_eric', 'am_liam', 'bm_lewis', 'am_fenrir', 'bm_daniel']
_CH = {}
def chant(t, g=.35, n=6, line="Glazers out!"):
    for i, v in enumerate(VO_CHANT[:n]):
        key = (v, line)
        if key not in _CH: _CH[key] = say(line, v, 1.0 + .03 * i)
        x = _CH[key]; F(x * .8, t + .025 * i + r.uniform(0, .03), (i / (n - 1) - .5) * 1.2, g / n * 2.2, .3)
    drum(t, g * 1.2); drum(t + .5, g * .9)
def honk(t, g=.35): F((np.sign(np.sin(2 * np.pi * 330 * tt(.25))) * .4 + np.sin(2 * np.pi * 415 * tt(.25))) * ex(.25, 3), t, .2, g, .1); F((np.sign(np.sin(2 * np.pi * 247 * tt(.45))) * .4 + np.sin(2 * np.pi * 311 * tt(.45))) * ex(.45, 3), t + .28, .2, g, .1)
def clock(t, n, step, g=.22): [m.tick(t + j * step, j % 2 == 0, g) for j in range(n)]
def siren(t, d=1.6, g=.18): k = tt(d); F(np.sin(2 * np.pi * np.cumsum(700 + 250 * np.sin(2 * np.pi * 1.6 * k)) / SR) * np.clip(k / .2, 0, 1) * np.clip((d - k) / .3, 0, 1), t, -.3, g, .2)
def whistle(t, d=.5, g=.22): F(np.sin(2 * np.pi * 2800 * tt(d)) * (1 + .5 * np.sign(np.sin(2 * np.pi * 30 * tt(d)))) * .25 * ex(d, 2), t, .3, g, .05)
def goal(t): m.thwack(t, .5); m.crowd(t + .05, 'cheer', 2.2, .3, 0); m.brass_hit([294, 370, 440], t + .1, .6, .22); m.sub_boom(t, .35)
CUES = [
 # A · XCU Bruno on the windscreen, the wall outside
 (0.0, 'siege drum + chant from outside', lambda t: (drum(t, .5), drum(t + .5, .4), chant(t + .1, .18, 4))),
 (1.2, 'Bruno thumps the glass: thud', lambda t: m.thud(t, .3)),
 (3.2, 'pull back: big whoosh + timpani', lambda t: (m.whoosh(t, 1.6, .22, False), m.timpani(t + .4, 73, .35))),
 (5.0, 'the drum keeps going (under the narrator)', lambda t: [drum(t + j * .5, .22) for j in range(4)]),
 # C1 · Pochettino goes out
 (7.4, 'whip cut', lambda t: m.whoosh(t - .05, .25, .15)),
 (7.6, 'bus door hiss', lambda t: F(bp(noise(.5), 1500, 6000) * ex(.5, 5), t, .3, .25, .1)),
 (8.0, 'footsteps on the road', lambda t: [m.footstep(t + j * .25, .2, .3) for j in range(3)]),
 (9.6, 'CHANT WAVE: full chant + crowd boo + whoosh', lambda t: (chant(t, .5), m.crowd(t + .1, 'boo', 1.4, .2, .3), m.whoosh(t + .1, .9, .25, False, .4))),
 (10.2, 'Pochettino slides back: skid squeak', lambda t: m.squeak(t, .2)),
 (10.6, 'late clock +30: fast ticks + ding', lambda t: (clock(t, 6, .1), m.ding(t + .6, 1760, .15))),
 # C2 · honk + reverse
 (11.6, 'whip cut', lambda t: m.whoosh(t - .05, .25, .15)),
 (12.0, 'the SAD HONK', lambda t: honk(t, .4)),
 (12.8, 'reverse beeper', lambda t: m.reverse_beeper(t, t + 1.2, .2)),
 (13.4, 'the wall follows: chant again + stomps', lambda t: (chant(t, .4), [m.thud(t + j * .5, .2) for j in range(3)])),
 (14.4, 'late clock +60: ticks + fail horn', lambda t: (clock(t, 8, .08), m.fail_horn(t + .7, .15))),
 # C3 · MEANWHILE Coventry
 (15.2, 'iris cut: lounge music sting (xylo)', lambda t: m.xylo(t, ['D5', 'F5', 'A5'], .12, .2)),
 (15.5, 'Coventry snores', lambda t: [F(lp(noise(.6), 400) * np.sin(np.pi * np.linspace(0, 1, len(tt(.6)))) * .6, t + j * 1.1, -.3, .2, .1) for j in range(2)]),
 (17.0, 'cards shuffle', lambda t: [m.tick(t + j * .04, True, .12) for j in range(8)]),
 (17.4, 'late clock +75', lambda t: clock(t, 6, .07)),
 # C4 · police escort, the squeeze
 (18.2, 'whip cut + sirens', lambda t: (m.whoosh(t - .05, .25, .15), siren(t + .1, 2.2, .14))),
 (18.8, 'SQUEEZE: metal creak + squeak', lambda t: (m.cable_twang(t, .2), m.squeak(t + .4, .2), m.squeak(t + .9, .15))),
 (19.6, 'chant behind the walls', lambda t: chant(t, .22, 4)),
 (20.6, 'POP out of the lane: cork pop + spring', lambda t: (m.cork(t, .4), m.spring(t + .05, .25, .35))),
 (21.0, 'late clock +95: ticks + gong-ish timpani', lambda t: (clock(t, 10, .05), m.timpani(t + .6, 62, .4))),
 # D · Old Trafford
 (21.8, 'flash cut + sprint whoosh', lambda t: (m.whoosh(t - .05, .3, .2), m.whoosh(t + .3, .8, .2, True))),
 (22.3, 'boots on the tunnel: running steps', lambda t: [m.footstep(t + j * .14, .2, (j % 2) * .4 - .2) for j in range(5)]),
 (23.0, 'kick-off whistle', lambda t: whistle(t, .5, .25)),
 (23.8, 'GOAL 1 Cunha: thwack + cheer + brass + boom', lambda t: goal(t + .45)),
 (25.0, 'GOAL 2 Cunha: same, bigger', lambda t: (goal(t + .45), m.crowd(t + .6, 'cheer', 1.2, .2, -.4))),
 (26.8, 'GOAL 3 Bruno: + climb HOOK', lambda t: (goal(t + .45), m.xylo(t + .6, ['D5', 'F5', 'A5', 'D6'], .09, .25))),
 (27.6, 'outside: the chant again (even at 3-0)', lambda t: chant(t, .12, 4)),
 (28.4, 'Rudoni penalty: groan + thud', lambda t: (m.thud(t + .45, .35), m.crowd(t + .5, 'groan', 1.0, .18, .3))),
 (29.8, 'FULL TIME: long whistle + roar + confetti pops', lambda t: (whistle(t, 1.0, .28), m.crowd(t + .2, 'cheer', 1.8, .28, 0), [m.pop(t + .3 + j * .1, .12, 900 + 70 * j) for j in range(6)])),
 (30.3, 'first win in 12: laugh of relief', lambda t: m.crowd(t, 'laugh', 1.0, .14, .2)),
 # E · dressing room
 (31.4, 'leak cut + muffled chant through the window', lambda t: (m.whoosh(t - .05, .4, .1, False), chant(t + .2, .08, 3))),
 (31.8, 'the bus keys: jingle', lambda t: [m.ding(t + .1 + j * .07, 2600 + 300 * j, .06) for j in range(4)]),
 (32.8, 'Bruno: gulp', lambda t: m.pop(t, .2, 300)),
 # G · outside
 (33.8, 'leak cut + chant + drum, distant', lambda t: (m.whoosh(t - .05, .5, .08, False), chant(t + .3, .1, 4))),
 (36.0, 'drum under the narrator', lambda t: [drum(t + j * .5, .12) for j in range(4)]),
 (38.2, 'question: whoosh up + sparkle', lambda t: (m.whoosh(t, .3, .14, True), m.sparkle(t + .2, .6, .08))),
]
# one generic voice per person (never an imitation of anyone's real voice)
VOICE_LINES = [(T['late'], "We're gonna be late!", 'am_puck', .95, T['B'] - .05),
               (T['talk'], "Guys, please!", 'bm_daniel', .95, T['wave'] - .05),
               (T['where'], "Where are they?", 'bm_lewis', .95, T['clk3'] - .05),
               (T['idea'], "Same time next week?", 'bm_daniel', .95, T['G'] - .1)]
VOICE_END = {v[0]: v[4] - .05 for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['N1'], T['C1'] - .1, "Eleven without a win. Today, they could not even get out.", 1.0),
        (T['N2'], T['question'] - .05, "Ninety-five minutes late. And still, the first win in twelve.", .95)]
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
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX:
        a0, a1, b1 = t0 - att, t0, t0 + len(x) / SR; b2 = b1 + rel
        g = np.maximum(g, np.interp(k_, [a0, a1, b1, b2], [0, 1, 1, 0], left=0, right=0))
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(14), 'drums': voice_env(15), 'bass': voice_env(13), 'fx': voice_env(10.5), 'vox': voice_env(12)}
ENV = [(0, 0), (D - .25, 0), (D, -14)]; MENV = 10 ** (np.interp(k_, [p[0] for p in ENV], [p[1] for p in ENV]) / 20)
class Desk56(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        if k in ('music', 'drums', 'bass'): y = y * MENV
        return y * VENV[k] if k in VENV else y
d = Desk56(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['music'] *= 1.0; d.b['drums'] *= .75; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
HITS = [T['wave'], T['honk'], T['popout'], T['g1'] + .45, T['g2'] + .45, T['g3'] + .45, T['ft']]
d.duck('music', HITS, .35, .12, .3)
d.room('fx', 'room', .1); d.room('vox', 'room', .05)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep57-sound.wav')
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
