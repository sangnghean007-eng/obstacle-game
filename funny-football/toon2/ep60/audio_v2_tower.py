"""Ep60 "THE TOWER" sound. Music: music.py 'trap' at 145 BPM, D minor (808s, hats, e-piano, bell lead).
HOOK: the JENGA TOK, a dry two-note woodblock knock (tok-TOK) + an 808 drop every time a block is pulled; it returns on the final question.
Running gag: every Betis pull sounds different (pinch = slow wood scrape, flick = finger snap + whizz, yank = rip, kick = boot thwack + glass crack,
shot = ball thump, pinky = the longest scrape in total silence). Atlético slams = heavy wood thud + brass. The fall: creak, silence, TIMBER, avalanche of wood.
Voices: generic Kokoro voices only (narrator, a commentator, a VAR voice, a lumberjack shout). Never an imitation of a real person."""
import os, sys, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Song, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from narrate import say
# ---------- timeline (copy of `const T` in scene.html)
T = dict(N1=0.3, FREEZE=.6, REW=1.9, SET=2.5, G1=3.1, G2=3.8, B1=6.0, B2=7.0, B3=8.2, B4=9.5, A3=11.4, A4=12.1, PEN=12.9, SAVE=13.6, VAR=14.2,
         RETAKE=15.0, G5=15.6, PAR=17.0, LAST=18.6, FALL=19.6, BURY=20.4, POP=21.3, STAT=21.6, N2=22.0, BONK=22.7, REB=23.4, Q=23.9, END=26.6)
INSERTS = [(T['G2'] + .45, 'smug'), (T['B1'] + .12, 'shock'), (T['B4'] + .25, 'angry'), (T['G5'] + .55, 'laugh'), (T['LAST'] + .25, 'deadpan'), (T['BONK'] + .55, 'cry')]
D = T['END']; N = int(D * SR); k_ = np.arange(N) / SR
m = Mix2(D, ep=60); r = np.random.default_rng(60606)
# =====================================================================  MUSIC: trap, D minor, 145 BPM
song = Song('trap', bpm=145, key='D', minor=True, seed=6061).form([('intro', 1), ('build', 1), ('drop', 4), ('break', 2), ('drop', 4), ('break', 2), ('outro', 2)])
st = song.render(); L = min(len(st['drums']), N); stems = {k: np.zeros(N) for k in st}
for k in st: stems[k][:L] = st[k][:L]
# cold open: music in slow-mo (low), cut on REW, full from SET; drops out for the penalty, back on 5-4; total silence for the last pull, out on the fall
G = [(0, .3), (T['REW'] - .02, .3), (T['REW'], 0), (T['SET'] - .02, 0), (T['SET'], .9), (T['SAVE'] - .02, .9), (T['SAVE'] + .05, .2), (T['G5'] - .05, .2), (T['G5'], 1.0),
     (T['LAST'] - .9, 1.0), (T['LAST'] - .85, 0), (T['STAT'], 0), (T['STAT'] + .6, .3), (T['Q'] - .2, .3), (T['Q'], .85), (D - .3, .85), (D, 0)]
gate = np.interp(k_, [p[0] for p in G], [p[1] for p in G])
for k in stems: stems[k] *= gate
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def noise(d): return r.standard_normal(len(tt(d)))
def ex(d, k): return np.exp(-tt(d) * k)
def tok(t, g=.25, f=900):  # one hollow wooden knock
    d = .12; F((np.sin(2 * np.pi * f * tt(d)) * .7 + np.sin(2 * np.pi * f * 2.7 * tt(d)) * .2 + bp(noise(d), 1500, 5000) * .2) * ex(d, 45), t, 0, g, .08)
def hook(t, g=.26):  # HOOK: tok-TOK + 808 drop
    tok(t, g * .8, 760); tok(t + .14, g, 1020); k = tt(.6); F(np.sin(2 * np.pi * np.cumsum(55 * (1 + 1.5 * np.exp(-k * 18))) / SR) * ex(.6, 4), t + .14, 0, g * 1.3, .02)
def scrape(t, d=.6, g=.2):  # wood sliding on wood
    k = tt(d); F(bp(noise(d), 300, 2200) * (1 + .7 * np.sign(np.sin(2 * np.pi * 38 * k))) * .5 * np.clip(k / .05, 0, 1) * np.clip((d - k) / .08, 0, 1), t, -.2, g, .05)
def slam(t, g=.3):  # a block slammed on top
    m.thump(t, g); tok(t, g * .7, 620); m.brass_hit([294, 349, 440], t + .02, .4, g * .7); m.crowd(t + .05, 'cheer', 1.2, g * .5, -.2)
def snap_(t, g=.25): F(hp(noise(.03), 2500) * ex(.03, 160), t, .3, g, .05)
def creak(t, d=.9, g=.18):
    k = tt(d); f = 140 + 50 * np.sin(2 * np.pi * 1.1 * k); F(bp(np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + .6 * np.sign(np.sin(2 * np.pi * 27 * k))), 250, 2200) * np.clip((d - k) / .2, 0, 1) * np.clip(k / .1, 0, 1), t, .2, g, .25)
def glass(t, g=.22):
    for j in range(7): F(bp(noise(.25), 3000, 9000) * ex(.25, 14), t + j * .018 + r.uniform(0, .01), r.uniform(-.5, .5), g * (1 - j / 9), .15)
def avalanche(t, d=1.6, g=.22):  # dozens of wooden blocks
    for j in range(46): x = r.uniform(0, d) ** 1.4 / d ** .4; tok(t + x, g * r.uniform(.3, 1), r.uniform(500, 1300))
    m.boom(t + .2, g * 1.2)
def ref_whistle(t, g=.2):
    d = .45; k = tt(d); F(np.sin(2 * np.pi * np.cumsum(3000 + 120 * np.sign(np.sin(2 * np.pi * 28 * k))) / SR) * np.clip(k / .02, 0, 1) * np.clip((d - k) / .05, 0, 1), t, .1, g, .2)
def beep(t, f=880, g=.1): F(np.sin(2 * np.pi * f * tt(.12)) * np.clip((.12 - tt(.12)) / .02, 0, 1), t, .3, g, .1)
def rewind(t, d=.6, g=.2):  # tape spinning backwards
    k = tt(d); f = 400 + 2600 * k / d; F(bp(np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + .5 * np.sign(np.sin(2 * np.pi * 40 * k))) + noise(d) * .3, 300, 6000) * np.clip((d - k) / .05, 0, 1), t, 0, g, .1)
def burst(t, g=.18): m.whoosh(t, .25, g, True); m.pop(t + .05, g * .8, 500)  # cutaway close-up in
CUES = [
 (0.0, 'cold open: avalanche in slow motion', lambda t: (avalanche(t, 1.2, .14), creak(t, .6, .14))),
 (0.6, 'freeze: tape stop', lambda t: (m.record_scratch(t, .2), m.timpani(t + .05, 55, .2))),
 (1.9, 'rewind: tape spins back', lambda t: rewind(t, .6, .2)),
 (2.5, 'HOOK: tok-TOK + 808 (the tower stands)', lambda t: hook(t, .26)),
 (3.1, 'slam 1-0', lambda t: slam(t, .3)),
 (3.8, 'slam 2-0', lambda t: slam(t, .32)),
 (5.3, 'pinch: slow scrape + tok', lambda t: (scrape(t, .7, .2), hook(t + .7, .24))),
 (6.4, 'Isco 39 crowd groan', lambda t: m.crowd(t, 'groan', 1.0, .14, .2)),
 (6.65, 'flick: finger snap + whizz', lambda t: (snap_(t + .2, .3), m.whoosh(t + .3, .3, .25, False), hook(t + .35, .24))),
 (7.8, 'yank: rip scrape + spring', lambda t: (scrape(t + .15, .3, .26), m.spring(t + .3, .14, .5), hook(t + .4, .25))),
 (9.15, 'kick: boot thwack + block hits lens + glass crack', lambda t: (m.thwack(t + .3, .4), m.whoosh(t + .32, .2, .2, True), glass(t + .55, .24), hook(t + .35, .26))),
 (10.0, 'tower wobble creak', lambda t: creak(t, .8, .16)),
 (10.6, 'crowd laughs at the crouch', lambda t: m.crowd(t, 'laugh', 1.2, .13, .2)),
 (11.4, 'slam 3-4', lambda t: slam(t, .3)),
 (12.1, 'slam 4-4 + sparkle', lambda t: (slam(t, .32), m.sparkle(t + .1, .6, .08))),
 (12.9, 'penalty: drumroll', lambda t: m.timpani(t, 82, .2, .6)),
 (13.6, 'SAVED: glove smack + wahwah', lambda t: (m.smack(t, .35), m.whoosh(t + .05, .3, .2, False), m.wahwah(t + .25, .16))),
 (14.2, 'VAR: tick-tock + beeps', lambda t: [(m.tick(t + j * .2, j % 2 == 0, .12), beep(t + j * .2 + .04, 880 if j % 2 == 0 else 660, .07)) for j in range(4)]),
 (15.0, 'RETAKE: ref whistle', lambda t: ref_whistle(t, .2)),
 (15.6, 'slam 5-4 + sub boom', lambda t: (slam(t, .34), m.sub_boom(t, .3))),
 (16.75, 'shot: ball thump + block ping', lambda t: (m.thwack(t + .25, .35), hook(t + .3, .25), tok(t + .32, .2, 1400))),
 (17.7, 'silence starts: one cricket', lambda t: [F(np.sin(2 * np.pi * 4200 * tt(.05)) * ex(.05, 40), t + j * .32, .5, .05, .2) for j in range(6)]),
 (17.75, 'pinky: the longest scrape', lambda t: scrape(t + .35, .5, .14)),
 (18.6, 'last block out: tiny tok', lambda t: tok(t, .2, 1300)),
 (18.85, 'deadpan close-up: tower creaks', lambda t: creak(t, .8, .2)),
 (19.6, 'TIMBER: the avalanche', lambda t: (avalanche(t + .1, 1.6, .24), m.crowd(t + .2, 'gasp', 1.2, .16, 0))),
 (20.4, 'buried: dust thud', lambda t: (m.thump(t, .35), m.sub_boom(t + .02, .3))),
 (21.3, 'pop out: cork + dazed xylo', lambda t: (m.cork(t, .3), m.xylo_fall(t + .2, .12), m.sparkle(t + .3, .7, .07))),
 (21.6, 'stat card: timpani', lambda t: m.timpani(t, 46, .3)),
 (22.7, 'BONK: the last block on his head', lambda t: (m.thwack(t, .35), tok(t + .01, .25, 700), m.slide_whistle(t + .15, False, .6, .14))),
 (23.4, 'lights out one by one: clunks + rain + sad trombone', lambda t: ([m.clang(t + j * .3, .12) for j in range(3)], m.rain(t, D - t, .1), m.fail_horn(t + .9, .16))),
 (3.15, 'celebration: high five smack + whistle up', lambda t: (m.smack(t, .25), m.slide_whistle(t, True, .4, .12))),
 (3.85, 'celebration: air horn + big jump', lambda t: (m.honk(t, .2), m.honk(t + .18, .2), m.slide_whistle(t, True, .5, .12))),
 (11.45, 'celebration: knee slide on the grass', lambda t: (m.whoosh(t, .5, .22, False), F(lp(noise(.55), 900) * np.clip((.55 - tt(.55)) / .1, 0, 1), t, 0, .18, .05))),
 (12.15, 'celebration: players toss him up (boing x3)', lambda t: ([m.spring(t + j * .25, .14, .3) for j in range(3)], m.crowd(t, 'cheer', 1.4, .2, 0))),
 (15.6, 'celebration: airborne spin + fireworks', lambda t: (m.slide_whistle(t, True, .35, .14), m.whoosh(t + .2, .35, .2, True), [m.pop(t + .3 + j * .12, .14, 500 + j * 90) for j in range(5)])),
 (6.6, 'panic: heartbeat', lambda t: [m.thump(t + j * .3, .2) for j in range(3)]),
 (7.1, 'panic: running feet', lambda t: [m.footstep(t + j * .09, .2, (-1) ** j * .4) for j in range(10)]),
 (17.05, 'panic: frantic steps + heartbeat', lambda t: ([m.footstep(t + j * .08, .2, (-1) ** j * .5) for j in range(16)], [m.thump(t + j * .25, .18) for j in range(5)])),
 (23.9, 'question: HOOK returns', lambda t: (m.ding(t, 1760, .1), hook(t + .1, .22))),
]
for t0, kind in INSERTS: CUES.append((t0, f'cutaway {kind}: whoosh + pop', lambda t: burst(t, .16)))
VOICE_LINES = [(T['G2'] - .1, "Two-nil. Rock solid.", 'am_liam', 1.0, T['B1'] - .9),
               (T['RETAKE'] + .05, "One more time.", 'am_eric', .95, T['G5'] + .5),
               (T['FALL'] + .15, "Timber!", 'am_fenrir', 1.0, T['BURY'] + .1)]
VOICE_END = {v[0]: v[4] for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['N1'], T['SET'] + .4, "Fifteen years. It never fell.", 1.0),
        (T['N2'], T['Q'] + .8, "Fifteen years to build. One night to fall.", 1.0)]
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1, 1.15, 1.2) if x > sp]:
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
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(14), 'drums': voice_env(13), 'bass': voice_env(12), 'fx': voice_env(11), 'vox': voice_env(12)}
class Desk60(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * VENV[k] if k in VENV else y
d = Desk60(D)
d.add_stems({k: v for k, v in stems.items() if k != 'fx'}); d.b['drums'] *= .8; d.b['bass'] *= .8
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.duck('music', [T['B4'], T['G5'], T['FALL']], .35, .12, .3)
d.room('fx', 'room', .1)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep60-sound.wav')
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
