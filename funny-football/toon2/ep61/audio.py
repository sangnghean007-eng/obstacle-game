"""Ep61 "SIUUU AROUND THE WORLD" sound. Music: music.py 'funk' at 108 BPM, E minor (slap bass, e-piano, brass lead): a strutting groove that
rides the wave round the planet.
HOOK: the SIUUU SWOOP, a brass glide that climbs and lands on a fat stab, with a crowd "siuuu" on top. It plays on every landing (Ronaldo, the
fighter, the statue, grandma, the penguins, the astronaut, the whole Earth) and grows each time; at Messi it comes out as a deflated kazoo "siu".
The music cuts to silence when the wave reaches Messi (only birds and a slurp), a choir and brass swell on the gold cup, a whistle stops it,
and the groove comes back for the final question.
Voices: generic Kokoro voices only (narrator, grandma, astronaut, a deadpan "not bad"). Never an imitation of a real person."""
import os, sys, wave, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp, Inst
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(GOAL=.35, CROUCH=.7, JUMP=.95, SPIN=1.2, BACK=1.42, LAND=1.65, GLOBE=2.5, UFC=3.2, GUARD=4.45, MIME=5.7, SUMO=6.95, SHA=8.2, GRAN=9.45, ROO=10.7,
         PENG=11.95, SPACE=13.2, EARTH=14.45, E_JUMP=15.05, E_LAND=15.65, MESSI=16.35, HIT=16.85, LOWER=17.65, DOWN=18.35, HOP=18.85, TURN=19.15, SIU=19.45,
         REACH=20.25, CUP=20.85, SHOW=21.75, KISS=22.55, WHISTLE=23.15, SIP=23.75, FINAL=24.35, POINT=25.15, Q=24.65, END=28.35)
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=61); r = np.random.default_rng(61061); I = Inst(r)
# =====================================================================  MUSIC: funk, E minor, 108 BPM
song = Song('funk', bpm=108, key='E', minor=True, seed=6161).form([('intro', 1), ('drop', 4), ('break', 1), ('drop', 3), ('outro', 4)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# groove for the trip round the world; dead silence when the wave hits Messi; out again under the whistle; back for the question
G = [(0, .8), (T['HIT'] - .05, .9), (T['HIT'], 0), (T['FINAL'] - .05, 0), (T['FINAL'] + .2, .85), (D - .3, .85), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def wav(name):
    with wave.open(os.path.join(H, '..', 'sfx', name)) as w: x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32767; sr = w.getframerate()
    return resample_poly(x, SR, sr) if sr != SR else x
SIU_CROWD = wav('siu_crowd.wav')
def swoop(t, size=1.0, pitch=1.0, g=.2, pan=0):  # HOOK: brass glide up, then a fat stab
    d = .55 * size ** .3; k = tt(d); f = pitch * (180 + 420 * (k / d) ** 1.6)
    x = sum(a * np.sign(np.sin(2 * np.pi * np.cumsum(f * mm) / SR)) for mm, a in [(1, 1), (1.005, .7), (2, .3)])
    F(lp(x, 2600) * np.clip(k / .04, 0, 1) * .35, t - d, pan, g, .15)
    s = .7 * size ** .5; ks = tt(s); fs = pitch * 600
    F(lp(sum(a * np.sign(np.sin(2 * np.pi * fs * mm * ks)) for mm, a in [(1, 1), (1.5, .6), (2, .4)]), 3200) * ex(s, 3.5) * np.clip(ks / .01, 0, 1) * .35, t, pan, g * size ** .4, .3)
def hook(t, size=1.0, pitch=1.0, g=.2, pan=0, crowd=True):
    swoop(t, size, pitch, g, pan)
    if crowd: F(resample_poly(SIU_CROWD, 100, int(100 * pitch)) * .9, t + .02, pan, g * .9 * size ** .5, .35)
def whistle(t, d=.55, g=.2):  # referee whistle: pea trill
    k = tt(d); F(np.sin(2 * np.pi * 3100 * k + 3 * np.sin(2 * np.pi * 48 * k)) * np.clip(k / .02, 0, 1) * np.clip((d - k) / .05, 0, 1) * (1 + .3 * noise(d) * .2), t, .3, g, .2)
def choir(t, d=2.2, g=.14):  # the gold cup: a held "aah" chord of strings and brass
    for nt in (64, 67, 71, 76): F(I.strings(nt, d) + .5 * I.brass(nt, d), t, 0, g / 3, .5)
def bell_ding(t, g=.16): F(I.bell(88, 1.2), t, .3, g, .4)
def slurp(t, d=.5, g=.16): k = tt(d); h = len(k) // 2; x = np.concatenate([bp(noise(d)[:h], 900, 3000), bp(noise(d)[h:], 1800, 4400)]); F(x * (1 + np.sign(np.sin(2 * np.pi * 22 * k))) * .5 * np.clip((d - k) / .1, 0, 1), t, .2, g, .05)
def birds(t, n=4, g=.06): [F(np.sin(2 * np.pi * np.cumsum(3200 + 900 * np.sin(2 * np.pi * 14 * tt(.18))) / SR) * ex(.18, 8), t + j * .35 + r.uniform(0, .1), r.uniform(-.7, .7), g, .3) for j in range(n)]
def crack(t, g=.24): [F(bp(noise(.08), 1500, 7000) * ex(.08, 40), t + j * .03, 0, g * (1 - j / 6), .1) for j in range(5)]
def flutter(t, g=.12): [F(bp(noise(.05), 300, 1500) * ex(.05, 50), t + j * .045, r.uniform(-.6, .6), g, .05) for j in range(16)]
def zip_bag(t, g=.18): k = tt(.4); F(bp(noise(.4), 2000, 7000) * (1 + np.sign(np.sin(2 * np.pi * 70 * k))) * .5, t, .3, g, .05)
_SH = {}; SHX = []; SHOUT_GAIN = 4.0
def shout(t, voice, sp=.8, pitch=1.0, g=.3, pan=0, kind='plain', text="See-yoooo!"):  # each character's own Siuuu (generic Kokoro voices, never a real voice)
    key = (voice, sp, text)
    if key not in _SH: _SH[key] = say(text, voice, sp)
    x = _SH[key].copy()
    if pitch != 1.0: x = resample_poly(x, 100, int(round(100 * pitch)))
    if kind == 'muffled': x = lp(x, 500) * .7                                      # the mime, inside his invisible box
    if kind == 'metal': x = x + .5 * np.concatenate([np.zeros(int(.012 * SR)), x])[:len(x)] + .3 * np.concatenate([np.zeros(int(.031 * SR)), x])[:len(x)]   # the bronze statue
    if kind == 'radio': x = np.tanh(bp(x, 400, 3000) * 4) * .5                     # the astronaut's helmet radio
    SHX.append((t, x, g, pan))  # mixed like a voice line: clear bus + music ducked under it (owner 8 Dec: "Không có voice siuuu à")
def giant(t, g=.34):  # the whole planet: every voice at once, pitched way down
    for v, pi in [('am_fenrir', .6), ('am_onyx', .55), ('bm_lewis', .65), ('af_bella', .7), ('am_puck', .62)]: shout(t + r.uniform(0, .04), v, .7, pi, g / 3)
CUES = [
 (0.05, 'stadium crowd swell', lambda t: m.crowd(t, 'cheer', 1.6, .12)),
 (0.35, 'goal: net thwack + counter bell', lambda t: (m.thwack(t, .3), bell_ding(t + .1, .14))),
 (0.7, 'crouch: boots skid', lambda t: F(lp(noise(.25), 2000) * ex(.25, 8), t, 0, .14, .05)),
 (0.95, 'jump whoosh up', lambda t: m.whoosh(t, .3, .22, True)),
 (1.2, 'mid-air spin whoosh', lambda t: m.whoosh(t, .3, .18, False)),
 (1.65, 'landing thud + sub boom', lambda t: (m.thump(t, .36), m.sub_boom(t + .02, .22))),
 (2.5, 'whoosh into space', lambda t: m.whoosh(t, .5, .2, True)),
 (2.55, 'the wave flies: sparkle trail', lambda t: m.sparkle(t, .7, .08)),
 (3.2, 'arena crowd roar', lambda t: m.crowd(t, 'cheer', 1.2, .1, .3)),
 (3.9, 'cage landing thud', lambda t: (m.thump(t, .32), F(bp(noise(.4), 200, 900) * ex(.4, 6), t, 0, .1, .1))),
 (4.45, 'parade snare roll', lambda t: [F(bp(noise(.05), 1500, 6000) * ex(.05, 50), t + j * .045, -.2, .09, .1) for j in range(7)]),
 (4.75, 'bearskin hat flies off: whoosh', lambda t: m.whoosh(t, .4, .18, True, .3)),
 (5.15, 'guard boots stomp', lambda t: (m.thump(t, .26), m.thump(t + .05, .2))),
 (5.55, 'hat plops on Messi: furry thud', lambda t: F(lp(noise(.18), 500) * ex(.18, 18), t, .5, .26, .05)),
 (6.14, 'mime hits the invisible ceiling: bonk', lambda t: (m.clang(t, .12, -.2), m.pop(t, .2, 300))),
 (6.4, 'mime lands: silent squeak', lambda t: m.squeak(t, .14, -.2)),
 (6.95, 'taiko drum hits', lambda t: [m.timpani(t + j * .22, 70, .3) for j in range(2)]),
 (7.65, 'sumo lands: boom + ring cracks', lambda t: (m.boom(t, .45), crack(t + .04, .24))),
 (8.25, 'bronze statue creak', lambda t: F(lp(np.sign(np.sin(2 * np.pi * np.cumsum(70 + 30 * np.sin(2 * np.pi * 3 * tt(.6))) / SR)), 600) * np.clip((.6 - tt(.6)) / .1, 0, 1), t, 0, .12, .2)),
 (8.35, 'pigeons fly off', lambda t: flutter(t, .12)),
 (8.9, 'statue lands: clang + crack', lambda t: (m.clang(t, .24), crack(t + .03, .2))),
 (9.75, 'pan flip: boing', lambda t: m.spring(t, .16, .4)),
 (10.1, 'pancake splat on the ceiling', lambda t: m.smack(t, .26, .4)),
 (11.0, 'kangaroo huge spring jump', lambda t: m.spring(t, .2, .6)),
 (11.4, 'kangaroo lands: thud', lambda t: m.thump(t, .3)),
 (12.0, 'icy wind', lambda t: F(bp(noise(1.2), 400, 1800) * np.sin(np.pi * tt(1.2) / 1.2), t, -.3, .08, .3)),
 (12.65, 'penguin squeaks', lambda t: [m.squeak(t + j * .09, .12, -.6 + j * .3) for j in range(5)]),
 (13.25, 'space: astronaut spinning whoosh', lambda t: [m.whoosh(t + j * .3, .28, .12, j % 2 == 0) for j in range(4)]),
 (13.3, 'radio beep', lambda t: (F(np.sin(2 * np.pi * 1400 * tt(.08)), t, .4, .06, .05), F(np.sin(2 * np.pi * 1400 * tt(.08)), t + .12, .4, .06, .05))),
 (14.45, 'planet rumble build', lambda t: F(I.riser(.6) * .8 + lp(noise(.6), 120) * (tt(.6) / .6), t, 0, .2, .2)),
 (15.05, 'Earth jumps: big whoosh', lambda t: m.whoosh(t, .5, .26, True)),
 (15.65, 'Earth lands: boom', lambda t: m.boom(t, .5)),
 (15.8, 'moon rattle', lambda t: [F(bp(noise(.05), 800, 3000) * ex(.05, 60), t + j * .06, .6, .08, .05) for j in range(10)]),
 (19.85, 'Ronaldo runs in: footsteps', lambda t: [m.footstep(t + j * .09, .2, -.5) for j in range(4)]),
 (20.95, 'Ronaldo sees the cup: record scratch', lambda t: m.record_scratch(t, .2)),
 (22.6, 'Ronaldo sulks: sad trombone', lambda t: m.fail_horn(t, .1)),
 (16.35, 'wave approaches: whoosh', lambda t: m.whoosh(t, .5, .22, True, -.6)),
 (16.9, 'wave fizzles: deflate', lambda t: m.wahwah(t, .12)),
 (17.05, 'patio birds (silence)', lambda t: birds(t, 4, .05)),
 (16.95, 'patio breeze bed', lambda t: F(lp(noise(7.4), 700) * np.clip(tt(7.4) / .4, 0, 1) * np.clip((7.4 - tt(7.4)) / .4, 0, 1), t, 0, .05, .3)),
 (18.85, 'lazy hop: tiny squeak', lambda t: m.squeak(t, .1, .2)),
 (19.1, 'yawn half-turn: cloth rustle', lambda t: F(bp(noise(.3), 1500, 6000) * np.sin(np.pi * tt(.3) / .3), t, .2, .06, .05)),
 (18.65, 'more birds', lambda t: birds(t, 3, .05)),
 (18.35, 'gourd set down: clink', lambda t: F(np.sin(2 * np.pi * 2400 * tt(.15)) * ex(.15, 30), t, .2, .08, .1)),
 (19.45, 'lazy siu: tiny kazoo', lambda t: m.kazoo(t, ['G5', 'E5'], .18, .05, .3)),
 (19.65, 'crowd laugh at the lazy siu', lambda t: m.crowd(t, 'laugh', 1.0, .14)),
 (20.25, 'reach behind: zip', lambda t: zip_bag(t, .12)),
 (20.85, 'the cup: choir + brass swell', lambda t: choir(t, 2.25, .14)),
 (20.87, 'the cup: sparkle', lambda t: m.sparkle(t, 1.2, .1)),
 (21.75, 'zoom: crash', lambda t: F(I.crash(1.2), t, 0, .12, .3)),
 (22.55, 'kiss smack', lambda t: m.smack(t, .14, .2)),
 (23.15, 'referee whistle', lambda t: whistle(t, .55, .2)),
 (23.35, 'cup stuffed in the bag: zip', lambda t: zip_bag(t, .2)),
 (23.75, 'sip: slurp', lambda t: slurp(t, .5, .16)),
 (24.35, 'split screen whoosh', lambda t: m.whoosh(t, .35, .2, False)),
 (25.15, 'Ronaldo points up: slide whistle', lambda t: m.slide_whistle(t, True, .4, .12, -.4)),
]
CUES += [  # every character shouts its OWN Siuuu on its landing (owner 8 Dec: "thiếu tiếng siuuu cho từng người")
 (1.67, 'shout: Ronaldo siuuu (generic voice)', lambda t: shout(t, 'am_michael', .95, 1.0, .34)),
 (3.92, 'shout: fighter siuuu, deep', lambda t: shout(t, 'am_fenrir', .8, .85, .32, .1)),
 (5.17, 'shout: guard siuuu, British', lambda t: shout(t, 'bm_lewis', .8, 1.0, .32, -.1)),
 (6.42, 'shout: mime siuuu, muffled by the box', lambda t: shout(t, 'am_puck', .8, 1.05, .3, .1, 'muffled')),
 (7.67, 'shout: sumo siuuu, huge and low', lambda t: shout(t, 'am_onyx', .7, .72, .36)),
 (8.92, 'shout: statue siuuu, metallic', lambda t: shout(t, 'am_eric', .75, .82, .32, 0, 'metal')),
 (10.17, 'shout: grandma siuuu, high', lambda t: shout(t, 'af_bella', .8, 1.18, .32, -.2)),
 (11.42, 'shout: kangaroo siuuu + joey squeak', lambda t: (shout(t, 'am_puck', .8, 1.12, .3, .1), shout(t + .3, 'af_bella', 1.0, 1.9, .16, .2))),
 (12.67, 'shout: penguins siuuu chorus, squeaky', lambda t: [shout(t + j * .09, ['af_bella', 'am_puck', 'af_nicole', 'am_liam', 'af_bella'][j], .9, 1.6 + j * .08, .14, -.6 + j * .3) for j in range(5)]),
 (13.45, 'shout: astronaut siuuu over the radio', lambda t: shout(t, 'am_liam', .8, 1.0, .3, 0, 'radio')),
 (15.67, 'shout: the whole planet siuuu, giant', lambda t: giant(t, .4)),
 (19.47, 'shout: Messi lazy siu, flat and quiet', lambda t: shout(t, 'am_liam', 1.0, .95, .2, .3, 'plain', "See-you.")),
]
CUES += [  # the HOOK on every landing, growing; the astronaut's is pitched up and thin; the Earth's is the biggest
 (1.65, 'HOOK siuuu swoop (Ronaldo)', lambda t: hook(t, 1.0, 1.0, 0.22, 0, True)),
 (2.95, 'HOOK siuuu swoop (globe, small)', lambda t: hook(t, 0.5, 1.12, 0.12, 0.4, False)),
 (3.9, 'HOOK siuuu swoop (fighter)', lambda t: hook(t, 1.05, 0.94, 0.21, 0.2, True)),
 (5.15, 'HOOK siuuu swoop (guard)', lambda t: hook(t, 1.1, 1.0, 0.21, -0.2, True)),
 (6.4, 'HOOK siuuu swoop (mime, muted)', lambda t: hook(t, 0.8, 1.18, 0.14, 0.2, False)),
 (7.65, 'HOOK siuuu swoop (sumo, low)', lambda t: hook(t, 1.3, 0.78, 0.23, 0, True)),
 (8.9, 'HOOK siuuu swoop (statue)', lambda t: hook(t, 1.3, 0.86, 0.23, -0.2, True)),
 (10.15, 'HOOK siuuu swoop (grandma)', lambda t: hook(t, 1.35, 1.08, 0.2, -0.3, False)),
 (11.4, 'HOOK siuuu swoop (kangaroo)', lambda t: hook(t, 1.45, 0.96, 0.24, 0.2, True)),
 (12.65, 'HOOK siuuu swoop (penguins)', lambda t: hook(t, 1.5, 1.26, 0.24, 0.3, True)),
 (13.6, 'HOOK siuuu swoop (space, thin)', lambda t: hook(t, 0.9, 1.5, 0.14, 0, False)),
 (15.65, 'HOOK siuuu swoop (whole Earth)', lambda t: (hook(t, 2.0, .75, .26), m.crowd(t + .05, 'cheer', 1.4, .16))),
]
VOICE_LINES = [(17.6, "Not bad.", 'am_liam', 1.0, 18.35)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(2.5, 3.88, "One goal. One shout.", 1.15),
        (24.3, 25.92, "Which one would you pick?", 1.0)]
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3) if x > sp]:
        x = say(line, voice, s_); nz_ = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz_[0] - 400): nt[-1] + 900].copy(); x[-900:] *= np.linspace(1, 0, 900)
        if t0 + len(x) / SR <= tmax - .03: break
    assert t0 + len(x) / SR <= tmax, (line, round(len(x) / SR, 2), tmax)
    print(f'{voice} @{t0}: speed {s_}, {len(x) / SR:.2f} s, ends {t0 + len(x) / SR:.2f} (max {tmax})  "{line}"'); return x
NX = []
for t0, tmax, line, sp in NARR:
    NX.append((t0, fit_line(t0, tmax, line, 'bm_george', sp))); CUES.append((t0, 'narrator ' + ' '.join(line.lower().split()[:2]), None))
for t0, line, voice, sp in VOICE_LINES:
    NX.append((t0, fit_line(t0, VOICE_END[t0], line, voice, sp))); CUES.append((t0, 'line: ' + line.lower(), None))
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    if fn: fn(t0)
m.cta(D - 2.4)
# =====================================================================  DESK
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX:
        a0, a1, b1 = t0 - att, t0, t0 + len(x) / SR; b2 = b1 + rel
        g = np.maximum(g, np.interp(k_, [a0, a1, b1, b2], [0, 1, 1, 0], left=0, right=0))
    for t0, x, g0, _ in SHX:  # every character's shout punches through the mix too
        a0, a1, b1 = t0 - .04, t0, t0 + len(x) / SR; g = np.maximum(g, np.interp(k_, [a0, a1, b1, b1 + .25], [0, 1, 1, 0], left=0, right=0))
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(14), 'drums': voice_env(13), 'bass': voice_env(12), 'fx': voice_env(11), 'vox': voice_env(12)}
class Desk61(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk61(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .85
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.duck('music', [1.65, 3.9, 5.15, 7.65, 8.9, 10.15, 11.4, 12.65, 15.65], .3, .1, .25)
d.room('fx', 'room', .08)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
for t0, x, g0, pan in SHX: d.add('crowd', x, t0, g0 * SHOUT_GAIN, pan)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep61-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
with wave.open(out) as w: st2 = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st2[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st2 *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st2, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st2).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
