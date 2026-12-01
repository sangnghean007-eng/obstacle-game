"""Ep51 "Same Shoulders" (a Manchester United fan growing up, 1999 -> 2026) sound: fully synthesized, timed to the LOCKED `const T` in script_team.md.
HOOK: our own LO-FI HIP-HOP arrangement of "Auld Lang Syne" (traditional, public domain), the nostalgia theme, one melody in many costumes:
a vinyl-crackle MUSIC BOX alone from frame 0 ("Should auld acquaintance..." complete by 2 s) -> the bright, triumphant FULL band for 1999
(boom-bap + brass + e-piano + strings, crash on each goal) -> rainy, tense F MINOR strings + ticking clock in Moscow, major brass on 6-5 ->
a slow emotional flugelhorn/e-piano farewell for 2013 that stops on a held note -> a kazoo air-show march that speeds up and goes WOBBLY/DETUNED
as the managers pile up, then wheezes to a tape-stop -> a cheeky BACKWARDS-TAPE version under the reversing bus (forward again on "D") ->
an ELEVATOR-MUZAK bossa that climbs a semitone per floor, cuts dead, and slides down like a dying record when the cable breaks ->
the B1 music box again, sad, sparse and out of tune for today, stopping on the question -> the music box back IN TUNE (squashed by the yawn) ->
a warm resolution ("...and auld lang syne") into the full band + the CTA tag.
Callback samples: the B1 heartbeat (0.0) = B8 (36.2); Fergie's gruff mumble (4.3) = Grandpa's (38.2), same syllables, older and slower;
the two B7 "BWOMP"s are the identical waveform. Per-character vox2 voices (fan_kid -> fan_teen -> fan, dad -> grandpa, kid2, fergie,
pochettino), wordless; all words are on screen."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst, mtof, lp, hp, bp, adsr
from mix import Desk, reverb_ir
from fx2 import Mix2
from vox2 import crowd as crowd_mix, Voice
from scipy.signal import fftconvolve, lfilter
# ---------- the LOCKED timeline (copy of `const T` in script_team.md; the animation and the sound share this clock)
T = dict(A=0.0, eyes=0.0, pull=0.4, sad=0.8, g1=1.4, hop1=1.6, g2=2.4, hop2=2.6, launch=2.8, troph=[3.3, 3.6, 3.9], fergie=4.3, land=4.9, flip1=5.3,
         B=5.6, rain=5.7, run1=6.0, slip=6.4, post=6.7, gasp=6.9, run2=7.4, save=7.8, win=8.1, splash=8.3, flip2=8.9, green=9.1, red2=9.7,
         C=10.0, seat=10.1, wave=10.4, cup20=10.7, speech=11.2, sob=11.8, fountain=12.0, hug=12.5, flip3=12.9, plane=13.2, banner=13.5, boo=14.0, thumbs=14.2, flee=14.6,
         D=15.0, sky=15.1, p1=15.4, drop1=15.8, p2=16.2, drop2=16.6, p3=17.0, p4=17.4, p5=17.8, drop3=18.2, drop4=18.5, jam=18.9, atc=19.3, catch=19.8, age4=[15.4, 16.6, 17.8, 19.0],
         E=20.6, bus=20.7, ole=20.9, rev=21.2, rivals=21.6, plate2=22.1, plate3=22.6, bilbao=23.0, pothole=23.4, fifteen=23.8, plate4=24.2, plate5=24.5, fwd=24.7, stop=25.0,
         F=25.4, lift=25.5, up=25.7, ding3=26.3, confetti=26.5, cheer=26.7, flip6=27.3, snap=27.5, fall=27.6, sack=28.0, stop18=28.4, brace=28.6, doors=29.0, poch=29.2, smile=29.6,
         G=30.0, mirror=30.1, board1=30.4, board2=31.0, echo=31.3, poch2=31.6, chant=32.2, table=32.8, run10=33.3, gramps=33.8, tug=34.3, ask=34.6, freeze=35.2, droop=35.6, gulp=35.9,
         H=36.2, gulp2=36.3, pupils=36.6, lift2=37.1, fingers=37.4, meh=37.8, gramps2=38.2, scarf=38.7, cowlick=39.1, wink=39.3,
         CTA=39.6, END=42.0)
D = T['END']
N = int(D * SR); m = Mix2(D, ep=51); r = np.random.default_rng(5151)
CR = np.zeros((N, 2))                                   # crowd bus (era roars, boos, chants) in its own stadium room
CUTS = [T['flip6'], T['ask'], T['meh'] + .35]           # hard music cuts: reverb tails are chopped here so the cut really is a cut

def tt(dur): return np.arange(max(1, int(dur * SR))) / SR
def fade(n, a=.005, rr=.03): e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(rr * SR))); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def saw(f): ph = np.cumsum(f) / SR; return 2 * (ph % 1) - 1
def sine(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def sqr(f): return np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR))
def gl(f0, f1, d, c=1.0): return f0 + (f1 - f0) * np.linspace(0, 1, len(tt(d))) ** c
def noise(dur): return r.standard_normal(len(tt(dur)))
def resamp(x, rate): return x if rate == 1 else np.interp(np.arange(0, len(x) - 1, rate), np.arange(len(x)), x)
def resonator(x, f, q=30): w = 2 * np.pi * f / SR; rr = np.exp(-w / (2 * q)); return lfilter([1 - rr], [1, -2 * rr * np.cos(w), rr * rr], x)

# ================= THE HOOK: "Auld Lang Syne" (traditional, public domain), our own lo-fi hip-hop arrangement, F major =================
I = Inst(np.random.default_rng(5151))
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}   # drums stem also carries the lo-fi vinyl crackle
def put(k, x, t, g=1.0):
    i = int(t * SR); x = np.asarray(x) * g
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if i < N and n > 0: stems[k][i:i + n] += x[:n]
# the tune in EIGHTHS (pickup C): C | F. F F A | G. F G A | F. F A C' | D'--- D' | C'. A A F | G. F G A | F. D D C | F--- (8 bars, loops)
ALS = [(60, 2), (65, 3), (65, 1), (65, 2), (69, 2), (67, 3), (65, 1), (67, 2), (69, 2), (65, 3), (65, 1), (69, 2), (72, 2), (74, 6), (74, 2),
       (72, 3), (69, 1), (69, 2), (65, 2), (67, 3), (65, 1), (67, 2), (69, 2), (65, 3), (62, 1), (62, 2), (60, 2), (65, 6)]
ALS_E = np.cumsum([0] + [u for _, u in ALS])            # eighth offset of each note in the 64-eighth loop
MINOR = {69: 68, 74: 73, 62: 61}                         # A -> Ab, D -> Db: the same tune in F MINOR (Moscow rain)
# lo-fi rootless voicings per half-bar (4 eighths, counted from the downbeat after the pickup): F | C7 | F | Bb | F | C7 | Bb C7 | F
VO = {'F': (41, (57, 60, 64, 67)), 'C7': (36, (58, 62, 64, 67)), 'Bb': (46, (57, 60, 62, 65)),
      'Fm': (41, (56, 60, 63, 67)), 'C7m': (36, (58, 61, 64, 67)), 'Bbm': (46, (56, 60, 61, 65))}
PROG = ['F', 'F', 'C7', 'C7', 'F', 'F', 'Bb', 'Bb', 'F', 'F', 'C7', 'C7', 'Bb', 'C7', 'F', 'F']
def chord_at(e, minor=False):
    c = PROG[((e - 2) // 4) % 16]; return VO[{'F': 'Fm', 'C7': 'C7m', 'Bb': 'Bbm'}[c]] if minor else VO[c]
# --- lo-fi instruments (all synthesized)
def mbox(n, d=.7, det=0.0):
    k = tt(max(d, .6)); f = mtof(n) * 2 ** (det / 12); return (np.sin(2 * np.pi * f * k) + .35 * np.sin(2 * np.pi * f * 4.02 * k) * np.exp(-k * 6) + .12 * np.sin(2 * np.pi * f * 2 * k)) * np.exp(-k * 3.5) * fade(len(k), .002, .05) * .55
def epi(n, d): return I.epiano(n, d) * 1.1
def brass(n, d):
    k = tt(d); f = mtof(n) * (1 + .006 * np.sin(2 * np.pi * 5.5 * k) * np.minimum(1, k * 3)); x = saw(f) + saw(f * 1.004) + .5 * saw(f * .5)
    return lp(x, 2600) * adsr(len(k), .03, .1, .8, .08) * .3
def flugel(n, d):
    k = tt(d); f = mtof(n) * (1 + .007 * np.sin(2 * np.pi * 5 * k) * np.minimum(1, k * 2)); x = saw(f) + .6 * np.sin(2 * np.pi * np.cumsum(f) / SR)
    return lp(x, 1300) * adsr(len(k), .06, .12, .85, .12) * .5
def strings(n, d, bright=1.0): return I.strings(n, d, bright) * 1.4
def kazoo(n, d, wob=0.0):
    k = tt(d); f = mtof(n) * (1 + (.015 + wob) * np.sin(2 * np.pi * 7 * k)); x = saw(f); x = bp(x, 400, 3500) * (1 + .25 * r.standard_normal(len(k)) * .3)
    return x * adsr(len(k), .02, .05, .85, .05) * .6
def vibes(n, d):
    k = tt(max(d, .7)); f = mtof(n); return (np.sin(2 * np.pi * f * k) + .25 * np.sin(2 * np.pi * f * 4 * k) * np.exp(-k * 8)) * np.exp(-k * 2.5) * (1 + .35 * np.sin(2 * np.pi * 5.5 * k)) * fade(len(k), .002, .06) * .5
def tuba(n, d): k = tt(d); return lp(saw(np.full(len(k), mtof(n))), 500) * adsr(len(k), .02, .05, .8, .05) * .8
def choir(notes, d):
    k = tt(d); x = sum(saw(np.full(len(k), mtof(n)) * (1 + .003 * np.sin(2 * np.pi * (5 + j) * k))) for j, n in enumerate(notes))
    return (bp(x, 500, 900) * .8 + bp(x, 1000, 1400) * .5 + bp(x, 2400, 3000) * .2) * adsr(len(k), .3, .1, .9, .4) * .45
INST = {'mbox': mbox, 'epi': epi, 'brass': brass, 'flugel': flugel, 'strings': strings, 'kazoo': kazoo, 'vibes': vibes, 'tuba': tuba}
def melody(t0, t1, s8, inst='mbox', g=.5, k='lead', tr=0, oct=0, i0=0, minor=False, legato=.95, det=None, trf=None, wob=None):
    """s8 = seconds per eighth (number or callable of t: accelerando); det(t) = detune in semitones (out-of-tune); trf(t) = transpose by time"""
    t, i = t0, i0
    while t < t1 - 1e-6:
        n, u = ALS[i % len(ALS)]; n = (MINOR.get(n, n) if minor else n) + tr + 12 * oct + (trf(t) if trf else 0); s = s8(t) if callable(s8) else s8
        d = min(u * s, t1 - t) * legato
        if inst == 'mbox': x = mbox(n, max(.6, d * 1.6), det(t) if det else 0)
        elif inst == 'kazoo': x = kazoo(n, d, wob(t) if wob else 0)
        else: x = INST[inst](n + (det(t) if det else 0), d)
        put(k, x, t, g); t += u * s; i += 1
    return i
def idx_at(t0, t, s8, i0=0):  # which note of the tune is sounding at time t (melody started at t0 with note i0)
    i, tq = i0, t0
    while tq + ALS[i % len(ALS)][1] * s8 <= t + 1e-6: tq += ALS[i % len(ALS)][1] * s8; i += 1
    return i
def harmony(t0, t1, s8, style='epi', g=.3, i0=0, minor=False, tr=0, bass=True):
    """chords follow the tune: e0 = eighth position of note i0. style: epi (lo-fi e-piano hits) | pad (strings) | organ | muzak (bossa comp) | choir"""
    e, t = int(ALS_E[i0 % len(ALS)]), t0; first = True
    while t < t1 - 1e-6:
        if first or (e - 2) % 4 == 0:
            span = 4 - ((e - 2) % 4); d = min(span * s8, t1 - t); root, vo = chord_at(e, minor)
            if style == 'epi':
                for o in (0, 1.5):
                    if o * s8 < d: [put('chords', epi(n + tr, d - o * s8 + .15), t + o * s8 + j * .012, g * .45 * (1 if o == 0 else .6)) for j, n in enumerate(vo)]
            if style == 'pad': [put('chords', strings(n + tr, d + .25), t, g * .45) for n in vo]
            if style == 'choir': put('chords', choir([n + tr + 12 for n in vo[1:]], d + .3), t, g)
            if style == 'muzak':
                for o in (0, 1.5, 3):
                    if o * s8 < d: [put('chords', epi(n + tr, s8 * 1.2), t + o * s8, g * .35) for n in vo]
            if bass:
                put('bass', I.sub(root + 12 + tr, d * .9), t, g * .9)
                if style in ('epi', 'muzak') and d > 2 * s8: put('bass', I.sub(root + 19 + tr, s8 * .9), t + 2.5 * s8, g * .5)
            first = False
        t += s8; e += 1
def beat(t0, t1, s16, style='lofi', g=.5, swing=.18):
    P = {'lofi': {'kick': 'K......K..K.....', 'snare': '....S.......S...', 'hat': 'h.h.h.h.h.h.h.hh'},
         'big': {'kick': 'K.....KK..K...K.', 'snare': '....S.......S..S', 'hat': 'hhhhhhhhhhhhhhho'},
         'soft': {'kick': 'K.........K.....', 'rim': '....r.......r...', 'hat': '..h...h...h...h.'},
         'march': {'kick': 'K...K...K...K...', 'snare': '..s...s.s.s...ss', 'hat': '........'},
         'bossa': {'kick': 'K..K....K..K....', 'rim': '..r..r....r..r..', 'shaker': 'ssssssssssssssss'},
         'sad': {'kick': 'K...........K...', 'rim': '........r.......'}}[style]
    tb = t0; bar = 0
    while tb < t1 - 1e-6:
        for part, pat in P.items():
            for i, c in enumerate(pat):
                t = tb + i * s16 + (swing * s16 if i % 2 else 0)
                if c == '.' or t >= t1: continue
                v = .85 + r.uniform(-.1, .1)
                if part == 'kick': put('drums', lp(I.kick(.4, 1.0, 48), 3000), t, g * v)
                elif part == 'snare': put('drums', lp(I.snare(.2, .8), 5000) if c == 'S' else I.snare(.1, .7) * .5, t, g * v * .7)
                elif part == 'hat': put('drums', lp(I.hat(c == 'o'), 9000), t, g * v * .5)
                elif part == 'rim': put('drums', I.rim(), t, g * v * .45)
                elif part == 'shaker': put('drums', I.shaker(), t, g * v * .6)
        tb += 16 * s16; bar += 1
def crackle(t0, t1, g=.05, dens=25):  # vinyl crackle + hiss: the lo-fi signature
    d = t1 - t0; n = len(tt(d)); x = np.zeros(n); idx = r.integers(0, n, int(d * dens)); x[idx] = r.uniform(-1, 1, len(idx)) * r.uniform(.3, 1, len(idx))
    x = hp(x, 900) * 2 + hp(r.standard_normal(n), 5000) * .04 + .03 * np.sin(2 * np.pi * 50 * tt(d)); put('drums', x * fade(n, .05, .05), t0, g)
def crash(t, g=.4): put('drums', I.crash(1.8), t, g)
def stab(t, ch='F', g=.5, d=.5):
    root, vo = VO[ch]; [put('chords', brass(n + 12, d) + strings(n, d), t, g * .35) for n in vo]; put('bass', I.sub(root + 12, d), t, g); put('drums', lp(I.kick(.4), 3000), t, g)
def window_fx(t0, t1, fn, keys=('drums', 'bass', 'chords', 'lead'), xf=.03):  # process a window of the stems with crossfades
    i0, i1 = int(t0 * SR), min(N, int(t1 * SR))
    for k in keys:
        x = stems[k]; seg = fn(x[i0:i1].copy()); w = np.clip(np.minimum(np.arange(i1 - i0) / (xf * SR), (i1 - i0 - np.arange(i1 - i0)) / (xf * SR)), 0, 1)
        x[i0:i1] = seg * w + x[i0:i1] * (1 - w)
def tape_stop(t0, d, t_end, keys=('drums', 'bass', 'chords', 'lead'), curve=1.4):  # the dying record: playback rate 1 -> 0 over d, then nothing until t_end
    i0, n, i2 = int(t0 * SR), int(d * SR), int(t_end * SR); rate = (1 - np.linspace(0, 1, n)) ** curve; pos = i0 + np.cumsum(rate)
    for k in keys:
        x = stems[k]; y = np.interp(pos, np.arange(len(x)), x) * fade(n, .002, .04); x[i0:i0 + n] = y; x[i0 + n:i2] = 0
def wow(t0, t1, depth, rate=1.3, keys=('chords', 'lead', 'bass')):  # wobbly tape: time-varying delay; depth(k01) in seconds
    i0, i1 = int(t0 * SR), int(t1 * SR); k = np.arange(i1 - i0); u = k / max(1, len(k) - 1)
    for kk in keys:
        x = stems[kk]; dly = depth(u) * SR * (1 + np.sin(2 * np.pi * rate * k / SR * (1 + 2 * u))); src = np.clip(i0 + k - dly, 0, len(x) - 1)
        x[i0:i1] = np.interp(src, np.arange(len(x)), x)

# ---- B1 0-5.6 (1999): the MUSIC BOX alone from frame 0 (motif clear by 2 s) -> bright, triumphant FULL band from goal 1 (bigger on goal 2)
S1 = .24                                                                           # downbeats at .48, 2.40 (= goal 2), 4.32
crackle(0, T['B'], .06)
melody(0, T['B'], S1, 'mbox', 1.0)
put('chords', epi(57, 1.3) * .5 + epi(60, 1.3) * .4, .48, .35)                     # one soft chord under the box
melody(T['g1'] + .04, T['B'], S1, 'brass', .55, i0=3); melody(T['g1'] + .04, T['B'], S1, 'strings', .3, 'chords', oct=-1, i0=3)
harmony(T['g1'] + .04, T['B'], S1, 'epi', .55, i0=3); harmony(T['g2'], T['B'], S1, 'pad', .4, i0=6, bass=False)
beat(T['g1'] + .04, T['g2'], S1 / 2, 'lofi', .45); beat(T['g2'], T['land'] + .3, S1 / 2, 'big', .6); beat(T['land'] + .3, T['B'], S1 / 2, 'lofi', .4)
crash(T['g1'], .35); crash(T['g2'], .55); stab(T['g2'], 'F', .5)
for j, h in enumerate(T['troph']): put('lead', mbox(84 + (0, 4, 7)[j], .8), h, .5)  # the box glints with each trophy (a rising triad)
# ---- B2 5.6-10.0 (Moscow 2008): F MINOR, rainy and tense: low strings tremolo ostinato + slow minor tune; major brass back on 6-5
S2 = .3
melody(T['B'], T['win'], S2, 'strings', .6, i0=1, minor=True, oct=-1)
for j in range(int((T['win'] - T['B']) / .15)):
    tq = T['B'] + j * .15; n = (53, 56, 60, 56)[j % 4]; put('chords', strings(n, .14, .6) * 1.2, tq, .25 + .15 * (j % 4 == 0))
for j in range(int((T['win'] - T['B']) / .6)): put('drums', lp(I.kick(.4, .8, 42), 900), T['B'] + j * .6, .5)   # muffled heartbeat kick in the rain
put('bass', I.sub(29, T['win'] - T['B']) * .8, T['B'], .6); put('chords', strings(41, T['win'] - T['B'], .5), T['B'], .3)
melody(T['win'], T['C'], .22, 'brass', .65, i0=9); harmony(T['win'], T['C'], .22, 'epi', .5, i0=9); beat(T['win'], T['C'], .11, 'big', .55); crash(T['win'], .5)
# ---- B3 10.0-15.0 (2013): slow, emotional farewell: flugelhorn + e-piano + brushed lo-fi kit; stops on a held note at 12.9; dark pad under the plane
S3 = .36
melody(T['C'] + .05, T['flip3'], S3, 'flugel', .7); harmony(T['C'] + .05, T['flip3'], S3, 'epi', .45); beat(T['C'] + .05 + 2 * S3, T['flip3'], S3 / 2, 'soft', .4)
harmony(T['fountain'], T['flip3'], S3, 'pad', .35, i0=4, bass=False)
put('lead', flugel(69, 1.6) * np.linspace(1, .3, len(tt(1.6))), T['flip3'], .6); put('chords', sum(strings(n, 1.8) for n in (57, 60, 65)) * .5, T['flip3'], .35)   # the held note
put('chords', sum(strings(n, 1.8, .5) for n in (53, 56, 61)) * .5, T['banner'], .25); put('bass', I.sub(37, 1.8), T['banner'], .4)                             # uneasy Bbm/Db pad under the plane
# ---- B4 15.0-20.6 (planes): kazoo air-show march, accelerating, wobblier and more detuned with each plane; wheezes to a tape-stop at 19.8
acc = lambda t: float(np.interp(t, [15.0, 17.0, 18.9, 19.8], [.2, .18, .15, .13]))
wobf = lambda t: float(np.interp(t, [15.0, 17.0, 18.9, 19.8], [0, .01, .04, .06]))
melody(T['D'], 20.4, acc, 'kazoo', .6, wob=wobf); melody(T['D'] + .02, 20.4, acc, 'kazoo', .25, 'chords', oct=-1, wob=wobf, det=lambda t: float(np.interp(t, [17, 19.8], [0, .45])))
tq, j = T['D'], 0
while tq < 20.4:
    sp = acc(tq); put('bass', tuba((41, 36)[(j // 2) % 2] + (0 if j % 2 == 0 else 7), sp * 1.6), tq, .6); put('drums', I.snare(.09, .9) * .6, tq + sp, .35)
    if j % 2 == 0: put('drums', lp(I.kick(.35), 2500), tq, .45)
    if tq > T['jam']: put('drums', I.snare(.07, 1.1) * .5, tq + sp * .5, .3)
    tq += 2 * sp; j += 1
crash(T['D'], .3)
wow(T['p3'], 19.8, lambda u: .0004 + .003 * u ** 1.5, 1.1)
tape_stop(T['catch'], .55, T['E'])
# ---- B5 20.6-25.4 (the bus): the BACKWARDS-TAPE version (melody + chords rendered forward, then reversed) over a forward lo-fi kit; FORWARD on "D"
S5 = .28
melody(T['E'], T['fwd'], S5, 'epi', .8, i0=0); melody(T['E'], T['fwd'], S5, 'mbox', .5, i0=0, oct=1); harmony(T['E'], T['fwd'], S5, 'epi', .5)
i0_, i1_ = int(T['E'] * SR), int(T['fwd'] * SR)
for k_ in ('lead', 'chords', 'bass'): stems[k_][i0_:i1_] = stems[k_][i0_:i1_][::-1] * fade(i1_ - i0_, .08, .02)
stems['lead'][i1_:int(T['F'] * SR)] = 0; stems['chords'][i1_:int(T['F'] * SR)] = 0; stems['bass'][i1_:int(T['F'] * SR)] = 0
beat(T['bus'], T['fwd'], S5 / 2, 'lofi', .5)
melody(T['fwd'], T['F'], .14, 'brass', .7, i0=9); put('chords', sum(strings(n, .7) * np.linspace(.2, 1.2, len(tt(.7))) for n in (65, 69, 72, 77)), T['fwd'], .4)   # hopeful rising swell
put('bass', I.sub(29, .7), T['fwd'], .7); crash(T['stop'], .35)
# ---- B6 25.4-30.0 (the hope lift): ELEVATOR MUZAK bossa (vibes + e-piano comp + rim/shaker), up a semitone per floor; CUT DEAD at 27.3;
#      the dying-record slide 27.6-28.4; a limp detuned muzak restart for Pochettino
S6 = .2; lift_tr = lambda t: int(np.clip((t - T['up']) / .15, 0, 4))
melody(T['F'] + .05, 28.4, S6, 'vibes', .8, trf=lift_tr); melody(T['F'] + .05, 28.4, S6, 'flugel', .25, 'chords', oct=-1, trf=lift_tr)
for a, b, trv in ((T['F'] + .05, T['up'], 0), (T['up'], T['ding3'], 2), (T['ding3'], 28.4, 4)): harmony(a, b, S6, 'muzak', .5, i0=idx_at(T['F'] + .05, a, S6), tr=trv)
beat(T['F'] + .05, 28.4, S6 / 2, 'bossa', .4, .1)
put('chords', sum(strings(n + 4, 1.0) for n in (60, 64, 67, 72)) * .6, T['ding3'], .45); crash(T['ding3'], .3)   # "3 · CHAMPIONS LEAGUE": bright chord
for k_ in stems: stems[k_][int(T['flip6'] * SR):int(T['fall'] * SR)] = 0                                         # muzak CUT DEAD (0.3 s)
tape_stop(T['fall'], .8, T['poch'])                                                                                # sliding down like a dying record
melody(T['poch'], T['G'], .22, 'vibes', .45, tr=-1, det=lambda t: .35 * np.sin(t * 9)); put('bass', I.sub(40, .8), T['poch'], .4)
# ---- B7 30.0-34.6 (today): the B1 MUSIC BOX returns, slow, sparse and OUT OF TUNE, over a sad lo-fi kit + rain; stops dead on the question
S7 = .42; qq = np.random.default_rng(77)
crackle(T['G'], T['ask'], .07, 35)
melody(T['G'] + .05, T['ask'], S7, 'mbox', .9, det=lambda t: float(qq.uniform(-.45, .45)))
harmony(T['G'] + .05, T['ask'], S7, 'epi', .3, minor=True)
beat(T['G'] + .05 + 2 * S7, T['ask'], S7 / 2, 'sad', .45, .2)
wow(T['G'], T['ask'], lambda u: .0015 + 0 * u, .6)
# ---- B8 36.2-42.0: the music box IN TUNE again (36.6), squashed by the yawn (tape-stop 37.8); warm resolution "...and auld lang syne" from 38.7;
#      full band at the CTA (39.6), a button chord on the final F (41.1) under the CTA tag
crackle(T['pupils'], D, .05)
melody(T['pupils'], 38.4, .26, 'mbox', 1.0); harmony(T['pupils'], 38.4, .26, 'pad', .35, bass=False)
tape_stop(T['meh'], .35, T['scarf'])
S8 = .3; i_end = 23                                                                                                   # "F. D D C | F---": the last phrase
harmony(T['scarf'], T['CTA'], S8, 'choir', .5, i0=i_end); melody(T['scarf'], T['CTA'], S8, 'flugel', .55, i0=i_end); melody(T['scarf'], T['CTA'], S8, 'mbox', .5, i0=i_end, oct=1)
harmony(T['scarf'], T['CTA'], S8, 'epi', .35, i0=i_end)
i_cta = i_end + 2                                                                                                    # 39.6 = 3 eighths into the phrase (the 2nd D)
melody(T['CTA'], 41.1, S8, 'brass', .75, i0=i_cta); melody(T['CTA'], 41.1, S8, 'mbox', .6, i0=i_cta, oct=1); harmony(T['CTA'], 41.1, S8, 'epi', .6, i0=i_cta)
harmony(T['CTA'], 41.1, S8, 'pad', .35, i0=i_cta, bass=False); beat(T['CTA'], 41.1, S8 / 2, 'lofi', .55); crash(T['CTA'], .4)
for n in (53, 57, 60, 64, 67, 72): put('chords', brass(n + 12, .9) * .6, 41.1, .3); put('chords', strings(n, 1.0), 41.1, .3)                  # the button chord (Fmaj9)
put('lead', mbox(77, 1.0), 41.1, .7); put('bass', I.sub(41, .85), 41.1, .8); crash(41.1, .45); put('drums', lp(I.kick(.45), 3000), 41.1, .6)

# ---------- music dynamics: the contrast plan (dB, applied AFTER the bus compressors so it survives). -80 = gate (hard cut)
ENV = [(0, -1), (1.35, -1), (1.45, 0), (2.35, 0), (2.42, 2.5), (4.8, 2), (5.0, 0), (5.55, 0), (5.6, -2), (8.05, -1), (8.1, 1), (9.9, 0), (10.0, -2), (12.85, -1),
       (12.9, -3), (13.5, -7), (14.9, -7), (15.0, -3), (18.85, -2), (18.9, 0), (19.75, 0), (19.8, -2), (20.5, -6), (20.6, -6), (21.15, -6), (21.2, -4), (24.65, -3),
       (24.7, 0), (25.35, 0), (25.4, -8), (26.25, -8), (26.3, -4), (27.28, -4), (27.3, -80), (27.58, -80), (27.6, -4), (28.4, -4), (28.42, -80), (29.18, -80), (29.2, -13),
       (29.95, -13), (30.0, -4), (34.55, -4), (34.6, -80), (36.58, -80), (36.6, -7), (37.75, -1), (37.8, -4), (38.15, -6), (38.2, -80), (38.68, -80), (38.7, -6),
       (39.55, -5), (39.6, 1), (41.0, 1), (41.1, 2.5), (D - .25, 0), (D - .02, -20), (D, -80)]
def env_curve(pts):
    k = np.arange(int((D + .5) * SR) + 10) / SR; db = np.interp(k, [p[0] for p in pts], [p[1] for p in pts]); return np.where(db <= -79, 0, 10 ** (db / 20))
MENV = env_curve(ENV)
class Desk51(Desk):  # Desk + post-compressor music envelope + reverb chopped at the hard cuts (so the cuts are real cuts)
    def _bus_chain(self, k, x):
        kind, wet = self.sends[k]; self.sends[k] = ('none', 0); y = super()._bus_chain(k, x); self.sends[k] = (kind, wet)
        ir = reverb_ir(kind)
        if ir is not None and wet > 0:
            src = y.mean(axis=0); w = np.zeros_like(y); edges = [0] + sorted(int(c * SR) for c in CUTS) + [self.n]
            for a, b in zip(edges[:-1], edges[1:]):
                if b > a: seg = np.stack([fftconvolve(src[a:b], ir[c])[:b - a] for c in range(2)]); w[:, a:b] += seg
            y = y + w * wet
        if k in ('music', 'drums', 'bass'): y = y * MENV[:y.shape[1]]
        return y
    def master(self, path, stems_dir=None, target_rms_db=-16.3):  # as Desk.master + the SECTION LOUDNESS envelope on the whole mix (real dynamic range)
        from mix import comp, _write
        proc = {k: self._bus_chain(k, v) for k, v in self.b.items()}; mixd = sum(proc.values()); mixd = comp(mixd, -10, 2, .01, .2, 0)
        mixd = mixd * GENV[:mixd.shape[1]]
        rms = np.sqrt((mixd ** 2).mean()) + 1e-9; sc = 10 ** (target_rms_db / 20) / rms; mixd *= sc
        mixd = np.tanh(mixd * 1.1) / 1.1; pk = np.abs(mixd).max(); mixd *= min(1, .89 / pk) if pk > .89 else 1
        _write(path, mixd)
        if stems_dir:
            os.makedirs(stems_dir, exist_ok=True)
            for k, v in proc.items():
                if np.abs(v).max() > 1e-4: _write(os.path.join(stems_dir, f'{k}.wav'), v / max(1, np.abs(v).max() / .89))
        return {'peak': float(np.abs(mixd).max()), 'rms_db': float(20 * np.log10(np.sqrt((mixd ** 2).mean()) + 1e-9))}
# whole-mix section loudness (dB): intimate hook, loud goals, hushed Moscow tension, the boo, the jam, the quiet muzak, the crash,
# the hush around the kid's question, then the biggest moment last (CTA)
GLOB = [(0, -6), (1.35, -6), (1.42, 1), (5.5, 0), (5.6, -3), (8.05, -3), (8.1, 0), (9.95, 0), (10.0, -3), (11.75, -3), (11.8, -1), (12.85, -1), (13.0, -4),
        (13.95, -4), (14.0, 1), (14.6, 0), (15.0, -2), (18.85, -2), (18.9, 1), (19.75, 1), (19.8, -4), (20.55, -4), (20.6, -1), (24.65, -1), (24.7, 0), (25.35, 0),
        (25.4, -5), (27.25, -5), (27.3, -8), (27.48, -8), (27.5, -1), (28.38, -1), (28.4, 2), (28.9, 0), (29.0, -4), (29.95, -4), (30.0, -4), (32.15, -4), (32.2, -2),
        (33.75, -3), (33.8, -6), (34.55, -6), (34.6, -9), (36.15, -9), (36.2, -6), (37.75, -5), (37.8, -5), (38.65, -5), (38.7, -4), (39.55, -2), (39.6, 1.5), (41.6, 1.5), (D + .5, -6)]
GENV = env_curve(GLOB)
desk = Desk51(D)
desk.add_stems(stems); desk.b['music'] *= 2.3; desk.b['drums'] *= .6; desk.b['bass'] *= .65   # melody up front: the tune must read on a phone speaker
def filt(bus, t0, t1, fn):  # apply a filter to a music bus inside a window (40 ms crossfades)
    x = desk.b[bus]; y = fn(x); k = np.arange(x.shape[1]) / SR
    msk = np.clip(np.minimum((k - t0) / .04, (t1 - k) / .04), 0, 1); desk.b[bus] = x * (1 - msk) + y * msk
for b_ in ('music', 'drums'): filt(b_, T['B'], T['win'], lambda x: lp(x, 1400))                 # Moscow: rain-muffled
for b_ in ('music', 'drums', 'bass'): filt(b_, T['F'], T['flip6'], lambda x: bp(x, 250, 4500))  # lift speaker
for b_ in ('music', 'drums'): filt(b_, T['G'], T['ask'], lambda x: lp(x, 3200))                  # grey drizzle
for b_ in ('music',): filt(b_, T['pupils'], T['meh'], lambda x: lp(x, 5000) * 1.1)

# ================= SFX =================
def F(x, t, pan=0, g=1.0): m.put(m.fx, x, t, g, pan)
def put_crowd(x, t, g=.3, pan=0, lpf=None):
    if lpf: x = lp(x, lpf)
    m.put(CR, x, t, g, pan)
def crowd_voices(t, d, vowel='o', p0=.95, p1=1.25, n=18, g=.3, seed=0, pan=0, lpf=None, gate=None):
    q = np.random.default_rng(seed); out = np.zeros(int((d + .5) * SR))
    for j in range(n):
        v = Voice(['generic_m', 'generic_f', 'big', 'generic_m'][j % 4], ep=51, var=seed * 50 + j); o = int(q.uniform(0, .12) * SR)
        x = v.syl(vowel, d * q.uniform(.75, 1.0), p0 * q.uniform(.95, 1.05), p1 * q.uniform(.95, 1.05), 1.0, breath=.25); mm = min(len(x), len(out) - o); out[o:o + mm] += x[:mm] * q.uniform(.4, .8)
    out += lp(bp(q.standard_normal(len(out)), 200, 2500), 1500) * .3 * fade(len(out), .2, .4)
    if gate is not None: out *= gate(np.arange(len(out)) / SR)
    put_crowd(out / (np.abs(out).max() + 1e-9), t, g, pan, lpf)
def roar(t, g=.5, d=2.0, seed=0, lpf=None): put_crowd(crowd_mix('cheer', d, n=26, seed=seed), t, g, 0, lpf); put_crowd(lp(bp(noise(d), 300, 3000), 2500) * fade(len(tt(d)), .05, d * .6) * .6, t, g * .6, 0, lpf)
def murmur(t, d, g=.08, lpf=1800, seed=0):  # stadium room tone (keeps the bed alive under every "silence")
    k = tt(d); x = lp(bp(noise(d), 150, 2500), lpf) * (1 + .25 * np.sin(2 * np.pi * .4 * k + seed)); put_crowd(x * fade(len(k), .2, .3), t, g, 0)
def plink(t, f=2093, g=.25, pan=.3): k = tt(.5); F((np.sin(2 * np.pi * f * k) + .3 * np.sin(2 * np.pi * f * 4.02 * k)) * np.exp(-k * 7) * g, t, pan)
def beep(t, f=1000, d=.07, g=.12, pan=0, sq=True): k = tt(d); x = np.sign(np.sin(2 * np.pi * f * k)) if sq else np.sin(2 * np.pi * f * k); F(x * fade(len(k), .003, .01) * g, t, pan)
def hiss(t, d=.4, g=.2, lo=3500, pan=0): k = tt(d); F(hp(noise(d), lo) * fade(len(k), .01, d * .6) * g, t, pan)
def squeak_rubber(t, d=.25, f0=700, f1=900, g=.3, pan=0):
    k = tt(d); x = np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, len(k)) * (1 + .04 * np.sin(2 * np.pi * 37 * k))) / SR) * (1 + .5 * np.sign(np.sin(2 * np.pi * 45 * k)))
    F(bp(x, 400, 5000) * fade(len(k), .01, .05) * g, t, pan)
def ref_whistle(t, d=.38, g=.3, pan=.4):
    k = tt(d); F(np.sin(2 * np.pi * 2900 * k + 2 * np.sin(2 * np.pi * 28 * k)) * (.65 + .35 * np.sin(2 * np.pi * 28 * k)) * fade(len(k), .01, .05) * g, t, pan)
def flip_card(t, g=.25, pan=.6): [F(bp(noise(.03), 1200, 5000) * np.exp(-tt(.03) * 90) * g, t + j * .045, pan) for j in range(3)]; m.whoosh(t, .14, g * .6, True, pan)
def footsteps(t, n, step, g=.15, pan=0, wet=False):
    for j in range(n):
        m.footstep(t + j * step, g, pan + (j % 2 - .5) * .2)
        if wet: F(lp(noise(.12), 2500) * (1 + np.sin(2 * np.pi * 40 * tt(.12))) * np.exp(-tt(.12) * 25) * g * .8, t + j * step + .01, pan)
def echo(x, taps=((.13, .5), (.27, .35), (.42, .22), (.6, .12))):  # stadium PA slap-back
    out = np.zeros(len(x) + int(.8 * SR)); out[:len(x)] += x
    for d_, a in taps: i = int(d_ * SR); out[i:i + len(x)] += lp(x, 2500) * a
    return out
def fwump(t, g=.3, f=180, pan=0): k = tt(.2); F((lp(noise(.2), 600) * np.exp(-k * 14) + .6 * sine(gl(f, f * .6, .2)) * np.exp(-k * 12)) * g, t, pan)
def static(t, d=.3, g=.15, pan=-.6): k = tt(d); F(bp(noise(d), 1500, 6000) * (r.random(len(k)) > .6) * fade(len(k), .01, .08) * g, t, pan)
def flutter(t, d=.35, g=.15, pan=-.5, rate=18): k = tt(d); F(bp(noise(d), 1500, 5000) * (np.sin(2 * np.pi * rate * k) > .3) * fade(len(k), .02, .1) * g, t, pan)
def hum(t, d, g=.04, f=100): k = tt(d); F((np.sin(2 * np.pi * f * k) + .4 * np.sin(2 * np.pi * 2 * f * k) + .3 * hp(noise(d), 6000)) * fade(len(k), .1, .1) * g, t, 0)
def sly_ting(t, g=.25, pan=0): m.ding(t, 3520, g, pan); F(hp(noise(.2), 5000) * np.exp(-tt(.2) * 14) * g * .4, t, pan)
def rain_bed(t, d, g=.12, heavy=True, pan=0):  # rain: hiss + random drops (+ low roar when heavy)
    n = len(tt(d)); x = hp(noise(d), 2500) * .5; drops = np.zeros(n); idx = r.integers(0, n, int(d * (120 if heavy else 45))); drops[idx] = r.uniform(.3, 1, len(idx))
    x = x + lp(drops, 4500) * 2.2 + (lp(noise(d), 600) * .5 if heavy else 0); F(x * fade(n, .15, .3), t, pan, g)
# --- era / stadium
def net_swish(t, g=.5, pan=.2): m.net(t, g, pan); m.whoosh(t - .1, .18, g * .6, True, pan)
def airhorn(t, g=.3, pan=-.3):
    for o in (0, .45):
        d = .38; k = tt(d); x = sum(saw(np.full(len(k), f) * (1 - .015 * k / d)) for f in (466, 587, 698)); F(bp(x, 300, 3500) * fade(len(k), .01, .05) * g, t + o, pan)
def fizz(t, d=1.2, g=.12, pan=.5): k = tt(d); F(hp(noise(d), 3000) * (r.random(len(k)) > .4) * (.6 + .4 * np.sin(2 * np.pi * 3 * k)) * fade(len(k), .05, .4) * g, t, pan)
def calendar(t, g=.3, pan=-.6):  # tear-off calendar "frrrrrp": accelerating paper flicks + whoosh
    tq = t
    for j in range(12): F(bp(noise(.025), 1500, 6500) * np.exp(-tt(.025) * 100) * g * (.6 + .4 * (j % 2)), tq, pan + .02 * j); tq += .04 - .002 * j
    m.whoosh(t + .05, .3, g * .5, True, pan)
def chew(t, n=3, g=.2, pan=.4):
    for j in range(n): k = tt(.11); F(lp(noise(.11), 900) * (1 + np.sin(2 * np.pi * 30 * k)) * np.sin(np.pi * k / .11) * g, t + j * .14, pan)
# --- callback samples (fixed waveforms reused)
def make_hb():
    x = np.zeros(int(.55 * SR))
    for o, a in ((0, 1.0), (.22, .7)): k = tt(.25); y = np.sin(2 * np.pi * np.cumsum(gl(70, 40, .25)) / SR) * np.exp(-k * 14) * a; i = int(o * SR); x[i:i + len(y)] += y
    return x
HB = make_hb()
def heartbeat(t, g=.5, n=2, gap=.75): [F(HB * g, t + j * gap, 0) for j in range(n)]
def make_bwomp():  # the B7 deadpan sting: two dull low brass notes, IDENTICAL both times
    out = np.zeros(int(.85 * SR))
    for o, f, d in ((0, 98, .22), (.24, 73.4, .6)):
        k = tt(d); x = bp(saw(np.full(len(k), f)) + saw(np.full(len(k), f * 1.006)), 60, 900) * fade(len(k), .02, .15) * (1 - .3 * (k / d)); i = int(o * SR); out[i:i + len(x)] += x
    return out / np.abs(out).max()
BWOMP = make_bwomp()
# --- B2 Moscow
def donk(t, g=.6, pan=.4):  # the post: a deep DONK + a long tuning-fork "wooooommm" with beating
    k = tt(1.8); click = np.zeros(len(k)); click[0] = 1
    body = resonator(click, 180, 15) * 1.0; body /= np.abs(body).max() + 1e-9
    fork = (np.sin(2 * np.pi * 440 * k) + .8 * np.sin(2 * np.pi * 443.5 * k) + .4 * np.sin(2 * np.pi * 1210 * k) * np.exp(-k * 3)) * np.exp(-k * 1.6)
    F((body * np.exp(-k * 9) * 1.2 + fork * .45 + sine(gl(130, 70, 1.8)) * np.exp(-k * 8)) * g, t, pan)
def accordion(t, d=.35, g=.3, pan=.5):  # the arm extends: a reedy accordion "wheeze" (bellows open) rising
    k = tt(d); f = gl(220, 330, d); x = sum(saw(f * m_) for m_ in (1, 1.26, 1.5)) / 3 * (1 + .5 * np.sin(2 * np.pi * 9 * k)); x = bp(x, 300, 3500) + .3 * bp(noise(d), 800, 3000)
    F(x * np.sin(np.pi * k / d) ** .5 * g, t, pan)
def thwap(t, g=.5, pan=.5): m.smack(t, g, pan); m.thump(t, g * .5); F(bp(noise(.06), 800, 4000) * np.exp(-tt(.06) * 50) * g * .5, t, pan)
def sploosh(t, g=.6, pan=-.2):
    k = tt(.7); F(lp(noise(.7), 1200) * np.exp(-k * 6) * g, t, pan); F(hp(noise(.5), 3000) * np.exp(-tt(.5) * 5) * g * .4, t + .03, pan + .3)
    q = np.random.default_rng(8)
    for j in range(7): kk = tt(.06); F(sine(gl(500, 1600, .06) * q.uniform(.8, 1.3)) * np.exp(-kk * 30) * g * .25, t + .1 + j * q.uniform(.04, .08), pan + q.uniform(-.4, .4))
def tick_clock(t0, t1, g=.12): [m.tick(t0 + j * .5, j % 2 == 0, g) for j in range(int((t1 - t0) / .5))]
# --- B3 Old Trafford 2013
def clack(t, g=.35, pan=0): click = np.zeros(len(tt(.2))); click[0] = 1; x = resonator(click, 900, 20) + .5 * resonator(click, 2300, 25); F(x / np.abs(x).max() * np.exp(-tt(.2) * 30) * g, t, pan); m.thud(t + .01, g * .5, pan)
def applause(t, d, g=.15, dens=60):
    n = len(tt(d)); x = np.zeros(n); idx = r.integers(0, n, int(d * dens * 10)); x[idx] = r.uniform(.3, 1, len(idx)); x = bp(x, 800, 6000) * 3 + bp(noise(d), 1000, 5000) * .15
    put_crowd(x * fade(n, .3, .5), t, g, 0)
def spray(t, d=1.3, g=.35):  # two hose-like tear jets "SPRRRSHHH", hard L and R
    for p in (-.75, .75):
        k = tt(d); x = bp(noise(d), 1800, 7000) * (1 + .4 * np.sin(2 * np.pi * 13 * k + p)) + .3 * lp(noise(d), 800)
        F(x * fade(len(k), .03, .35) * g, t + (0 if p < 0 else .03), p)
def plane_engine_cough(t, g=.35, pan=.6):  # "putt-putt-pff"
    for j, o in enumerate((0, .17, .34)):
        k = tt(.12); F((lp(noise(.12), 700) * 1.2 + .5 * sine(np.full(len(k), 70.0))) * np.exp(-k * 25) * g * (1 - .2 * j), t + o, pan + .1 * j)
    k = tt(.5); F(bp(noise(.5), 300, 2500) * fade(len(k), .01, .4) * np.exp(-k * 4) * g * .7, t + .55, pan + .3)
def thumbs(t, g=.2): q = np.random.default_rng(9); [F(bp(noise(.05), 1500, 5000) * fade(len(tt(.05)), .01, .03) * g * q.uniform(.4, 1), t + q.uniform(0, .25), q.uniform(-.8, .8)) for _ in range(28)]
# --- B4 planes
def parachute(t, g=.3, pan=0): k = tt(.3); F(lp(noise(.3), 1400) * np.sin(np.pi * (k / .3) ** .5) ** 2 * g, t, pan); m.ding(t + .3, 1568 * 1.06 ** r.integers(0, 4), g * .9, pan)
def radio_squawk(t, g=.25, pan=-.6): static(t, .22, g, pan); [beep(t + .25 + j * .12, 1760, .07, g * .6, pan) for j in range(3)]
def toks(t, n=5, step=.11, g=.25):  # juggling: woodblock tok-tok-tok-tok-tok
    for j in range(n):
        click = np.zeros(len(tt(.12))); click[0] = 1; x = resonator(click, 1100 + 120 * (j % 3), 25); F(x / np.abs(x).max() * np.exp(-tt(.12) * 40) * g, t + j * step, -.4 + .2 * j)
# --- B5 the bus
def engine_idle(t, d, g=.08, f0=32, f1=32):
    k = tt(d); f = np.linspace(f0, f1, len(k)); x = lp(saw(f) * (1 + .5 * np.sin(2 * np.pi * np.cumsum(f / 2) / SR)), 300) + .3 * lp(noise(d), 400); F(x * fade(len(k), .2, .2) * g, t, -.2)
def air_brake(t, g=.25): k = tt(.45); F(hp(noise(.45), 2500) * np.exp(-k * 5) * g, t, -.3)
def gearbox(t, g=.45):  # "KRRUNCH": gear grind + clunk
    k = tt(.35); x = bp(noise(.35), 300, 3000) * (np.sin(2 * np.pi * 60 * k) > 0) + .4 * saw(gl(90, 60, .35)); F(x * fade(len(k), .005, .1) * g, t, -.2); m.thud(t + .3, g * .8, -.2); m.clang(t + .3, g * .12, -.2)
def bonng(t, g=.5, pan=.2): m.clang(t, g * .8, pan); m.bonk(t, g * .6, pan); m.smack(t, g * .5, pan)
def tyre(t, g=.35): squeak_rubber(t, .45, 2100, 1700, g, .5); m.whoosh(t + .2, .4, g * .8, False, .8)
# --- B6 the lift
def lift_ding(t, g=.4, pan=0): m.ding(t, 1318, g, pan); m.ding(t + .25, 1046, g * .9, pan)
def motor(t, d, g=.1): k = tt(d); x = saw(gl(70, 140, d)) * .4 + bp(noise(d), 400, 1500) * .5; F(lp(x, 1200) * fade(len(k), .1, .1) * g, t, 0)
def foomp(t, g=.5): k = tt(.4); F((lp(noise(.4), 500) * 1.2 + sine(gl(140, 60, .4))) * np.exp(-k * 9) * g, t, 0); m.sparkle(t + .1, .6, .07); [m.pop(t + .05 + j * .04, g * .25, 1200 + 300 * j, -.6 + .3 * j) for j in range(5)]
def fall_whistle(t, d=.8, g=.25): k = tt(d); F(sine(gl(1900, 350, d, .8)) * fade(len(k), .03, .1) * g * .7, t, .1); F(bp(noise(d), 300, 2500) * (k / d) * g * .8, t, 0)
def kerrash(t, g=.8):  # KER-RASH: boom + metal + glass debris
    m.boom(t, g); m.clang(t + .01, g * .4, -.3); m.clang(t + .05, g * .3, .4)
    q = np.random.default_rng(12)
    for j in range(16): m.tick(t + .05 + q.uniform(0, .5), j % 2 == 0, g * .25 * q.uniform(.3, 1)); plink(t + .05 + q.uniform(0, .5), q.uniform(2500, 5000), g * .08, q.uniform(-.8, .8))
def bobble(t, g=.35): m.spring(t, g, .8); m.boing(t + .05, g * .6, .5, 260, 420)
def brace_click(t, g=.35): m.pop(t, g, 800); m.tick(t + .06, True, g * .8); F(bp(noise(.04), 2000, 6000) * np.exp(-tt(.04) * 90) * g * .6, t + .07, 0)
def doors(t, g=.3): k = tt(.45); F(bp(noise(.45), 1200, 5000) * np.sin(np.pi * k / .45) * g, t, -.3); F(bp(noise(.45), 1200, 5000) * np.sin(np.pi * k / .45) * g, t, .3)
# --- B7 / B8 today
def glug(t, d=.9, g=.25, pan=.5):  # tea from a flask: bubbly glugs rising in pitch as the cup fills
    k = tt(d); f = gl(320, 700, d); x = sine(f * (1 + .2 * np.sin(2 * np.pi * 9 * k))) * (np.sin(2 * np.pi * 7.5 * k) > .2) * .5 + bp(noise(d), 500, 2500) * .3
    F(lp(x, 2500) * fade(len(k), .03, .1) * g, t, pan)
def chant_gate(k): return np.clip(np.sign(np.sin(2 * np.pi * 1.25 * k)) * .5 + .6, 0, 1) * (.75 + .25 * np.sin(2 * np.pi * 2.5 * k))
def descend(t, d=1.1, g=.25): k = tt(d); F(lp(saw(gl(523, 110, d, .7)) + .5 * sqr(gl(523, 110, d, .7)), 1600) * fade(len(k), .02, .2) * g * .5, t, 0)
def ear_bell(t, g=.3, pan=-.1): m.ding(t, 1760, g, pan); m.ding(t + .17, 1760, g * .9, pan)
def scarf_fwish(t, g=.3): m.whoosh(t, .45, g, True, -.2); F(bp(noise(.5), 2000, 7000) * np.sin(np.pi * tt(.5) / .5) * g * .3, t + .1, .2)

# ---------- per-character voices (vox2 formant voices; wordless)
def vx(who, t, parts, gaps=None, g=.8, pan=0, lpf=None, post=None, rate=1.0):
    v = m.v(who); xs = [p(v) if callable(p) else v.syl(p[0], p[1], p[2], p[3], p[4] if len(p) > 4 else 1.0, **(p[5] if len(p) > 5 else {})) for p in parts]
    x = v._seq(xs, gaps if gaps is not None else [.02] * len(xs))
    if lpf: x = lp(x, lpf)
    if post: x = post(x)
    x = resamp(x, rate); m.put(m.vox, x, t, g, pan); return x
def mumble_parts(n, step, p=1.0, seed=0, rise=0.0):
    q = np.random.default_rng(seed); return [(q.choice(['a', 'e', 'o', 'i', 'uh']), step * q.uniform(.7, 1.1), p * q.uniform(.9, 1.2) * (1 + rise * j / n), p * q.uniform(.85, 1.15) * (1 + rise * j / n), 1.0, {}) for j in range(n)]
def mumble(who, t, n, step=.085, p=1.0, g=.6, pan=0, lpf=2600, seed=0, rise=0.0, post=None, rate=1.0):
    return vx(who, t, mumble_parts(n, step, p, seed, rise), [step * .25] * n, g, pan, lpf, post, rate)
def hup(who, t, p=1.4, g=.6, pan=0): vx(who, t, [('u', .12, p, p * 1.15, 1.0, {'h': .04})], g=g, pan=pan)
def sniffle(who, t, g=.4, pan=0): vx(who, t, [lambda v: bp(v.rng.standard_normal(int(.12 * SR)), 900, 4000) * .35, lambda v: bp(v.rng.standard_normal(int(.08 * SR)), 900, 4000) * .25], [.06, 0], g, pan, post=lambda x: bp(x, 1500, 5000))
V = lambda who, what, *a: (lambda t, g=.7, pan=0: m.vo(who, what, t, g, pan, *a))
FERGIE_SEED = 1999

# ---------- THE CUE SHEET: one row (or more) per T key; every on-screen action has its own sound. 'kind: what' (kind = family)
CUES = [
 # B1 · XCU → pull: Camp Nou 1999, age 5 on Dad's shoulders
 (0.0, 'heartbeat: the XCU thump (callback sample)', lambda t: heartbeat(t + .02, .32, 2, .7)),
 (0.0, 'amb: Camp Nou injury-time hush', lambda t: (murmur(t, T['g1'] - t + .2, .07, 1500, 1), fizz(t + .1, 1.2, .02, .6))),
 (0.4, 'whoosh: pull-back', lambda t: m.whoosh(t, .4, .25, False)),
 (0.8, 'cry: boy whimper + dad chews his cap', lambda t: (V('fan_kid', 'cry', 'whimper', .5)(t, .45, -.1), chew(t + .1, 3, .18, .3))),
 (1.4, 'crowd: GOAL 1 swish + 1999 roar + kid squeal', lambda t: (net_swish(t, .5), roar(t + .03, .55, 1.3, 1), V('fan_kid', 'yay')(t + .1, .55, -.1), V('dad', 'yay')(t + .12, .45, .2))),
 (1.6, 'cartoon: hop 1 boing', lambda t: (m.boing(t, .3, .3, 240, 480), m.thud(t + .2, .2))),
 (2.4, 'crowd: GOAL 2 swish + roar x2 + air-horns + flares', lambda t: (net_swish(t, .7), roar(t + .02, .8, 2.6, 2), roar(t + .5, .45, 1.8, 3), airhorn(t + .15, .3), fizz(t + .1, 1.8, .14, .5))),
 (2.6, 'cartoon: hop 2 BIG boing', lambda t: (m.boing(t, .4, .4, 200, 560), m.thud(t + .18, .3))),
 (2.8, 'cartoon: LAUNCH slide whistle up + dad HUP + kid wheee', lambda t: (m.slide_whistle(t, True, .55, .35), hup('dad', t, 1.0, .6, .2), vx('fan_kid', t + .1, [('i', .5, 1.4, 2.2, 1.0, {'v2': 'e'})], g=.55))),
 *[(h, f'chime: trophy {j + 1} DING (rising)', (lambda j_: lambda t: (m.ding(t, 1318 * 2 ** ((0, 4, 7)[j_] / 12), .35, -.2 + .2 * j_), m.sparkle(t + .03, .25, .06)))(j)) for j, h in enumerate(T['troph'])],
 (4.3, 'voice: FERGIE gruff mumble + gum chew squish', lambda t: (mumble('fergie', t, 5, .095, .95, .7, .5, 2200, FERGIE_SEED), chew(t + .6, 2, .2, .5))),
 (4.9, 'impact: land thump + cowlick boing', lambda t: (m.thump(t, .45), m.boing(t + .03, .35, .45, 300, 650, -.1))),
 (5.3, 'foley: calendar frrrrp 1999→2008', lambda t: calendar(t, .32)),
 # B2 · LOW: Moscow rain 2008, age 14
 (5.6, 'amb: heavy rain + ticking clock', lambda t: (rain_bed(t, T['C'] - t, .1, True), tick_clock(t, T['win'], .13), murmur(t, T['C'] - t, .06, 1000, 2))),
 (5.7, 'cartoon: hair flattens SPLAT + cowlick sproing', lambda t: (F(lp(noise(.12), 1500) * np.exp(-tt(.12) * 30) * .3, t, -.4), m.spring(t + .08, .3, .5))),
 (6.0, 'foley: Chelsea run-up (wet steps)', lambda t: footsteps(t, 3, .13, .18, .3, True)),
 (6.4, 'cartoon: SLIP skreeee + slide whistle down + teen gasp', lambda t: (squeak_rubber(t, .35, 1500, 2300, .3, .3), m.slide_whistle(t + .1, False, .4, .25, .3))),
 (6.7, 'impact: the post DONK + wooooommm', lambda t: donk(t, .65, .4)),
 (6.9, 'crowd: gasp + fan (14) gasp', lambda t: (m.crowd(t, 'gasp', 1.0, .3), V('fan_teen', 'gasp')(t + .02, .6, -.3))),
 (7.4, 'foley: second run-up', lambda t: footsteps(t, 3, .11, .16, .3, True)),
 (7.8, 'cartoon: accordion arm wheeze + glove THWAP (SAVE)', lambda t: (accordion(t - .2, .3, .3, .5), thwap(t + .1, .55, .6))),
 (8.1, 'crowd: whistle + 6-5 roar + teen voice-crack cheer', lambda t: (ref_whistle(t, .35, .25, .4), roar(t + .05, .7, 1.6, 4), V('fan_teen', 'crack')(t + .12, .6, -.3), V('dad', 'yay')(t + .15, .45, 0))),
 (8.3, 'impact: puddle SPLOOSH on the lens', lambda t: sploosh(t, .7, -.2)),
 (8.9, 'foley: calendar frrp 2008→2010 + stretch squeak', lambda t: (calendar(t, .28), squeak_rubber(t + .05, .1, 500, 900, .12, -.3))),
 (9.1, 'crowd: green-and-gold "whoa-oh" swell', lambda t: (crowd_voices(t, .7, 'o', 1.0, 1.3, 16, .32, 91), crowd_voices(t + .55, .35, 'o', 1.25, 1.05, 16, .25, 92))),
 (9.7, 'foley: scarf card-flip fwip', lambda t: flip_card(t, .3, -.3)),
 # B3 · CU: Old Trafford May 2013, age 19
 (10.0, 'amb: stadium applause bed', lambda t: (applause(t, 2.9, .18), murmur(t, 5.0, .07, 1600, 3))),
 (10.1, 'foley: seat flips down CLACK', lambda t: clack(t, .4, -.1)),
 (10.4, 'whoosh: Fergie inset wave + applause swell', lambda t: (m.whoosh(t, .2, .15, True, .6), applause(t + .1, 1.0, .12))),
 (10.7, 'impact: fireworks for the 20th', lambda t: (m.firework(t, .3, -.3), m.firework(t + .25, .25, .4))),
 (11.2, 'voice: Fergie speech through the PA (echo)', lambda t: mumble('fergie', t, 7, .1, .9, .55, .6, 2000, FERGIE_SEED + 1, post=lambda x: echo(bp(x, 300, 3000)))),
 (11.8, 'cry: chin tremble sniff', lambda t: sniffle('fan', t, .45, 0)),
 (12.0, 'cry: TEAR FOUNTAINS SPRRRSHHH + blubber + umbrellas fwump', lambda t: (spray(t, 1.1, .3), V('fan', 'cry', 'blubber', 1.0)(t + .02, .55, 0), [fwump(t + .05 + j * .08, .22, 220 + 30 * j, -.5 + .5 * j) for j in range(3)])),
 (12.5, 'crowd: warm "awww" + dad sniff', lambda t: (crowd_voices(t, .8, 'aw', 1.15, .85, 12, .25, 125), sniffle('dad', t + .3, .35, .5))),
 (12.9, 'foley: calendar frrp 2013→2014', lambda t: calendar(t, .28)),
 (13.2, 'machine: Moyes Out plane nyeeeow + sputter', lambda t: m.prop_plane(t, 1.9, 0, .32, -.9, .7, True)),
 (13.5, 'foley: banner unfurls + flaps', lambda t: (m.whoosh(t, .2, .2, True, -.2), flutter(t + .15, .7, .14, 0, 14))),
 (14.0, 'crowd: HUGE BOOOO + the fan boos too', lambda t: (m.crowd(t, 'boo', 1.4, .55), crowd_voices(t, 1.1, 'u', 1.0, .82, 20, .45, 140), V('fan', 'boo', 1.0)(t + .05, .55, -.1))),
 (14.2, 'foley: 1000 thumbs down fwip', lambda t: thumbs(t, .18)),
 (14.6, 'machine: plane engine coughs putt-putt-pff, slinks off', lambda t: (plane_engine_cough(t, .38, .5), m.slide_whistle(t + .2, False, .5, .12, .7))),
 # B4 · WIDE: the sky fills with manager planes; fan 20 → 27
 (15.0, 'amb: open sky wind + cut whoosh', lambda t: (m.whoosh(t - .08, .16, .2), F(bp(noise(5.6), 200, 1200) * fade(len(tt(5.6)), .3, .5) * .05, t, 0), murmur(t, 5.6, .05, 1200, 4))),
 (15.1, 'cartoon: one lonely bird tweet', lambda t: m.tweet(t, 2, .08, .4)),
 *[(h, f'machine: plane {j + 1} nyeeow (+{j} semitone)', (lambda j_: lambda t: m.prop_plane(t - .2, 1.4 - .1 * j_, j_, .26, (-.9, .9)[j_ % 2], (.9, -.9)[j_ % 2], j_ == 3))(j))
   for j, h in enumerate((T['p1'], T['p2'], T['p3'], T['p4'], T['p5']))],
 *[(h, f'chime: parcel {j + 1} parachute fwup + ding', (lambda j_: lambda t: parachute(t - .2, .3, -.3 + .2 * j_))(j)) for j, h in enumerate((T['drop1'], T['drop2'], T['drop3'], T['drop4']))],
 (16.75, 'impact: second parcel bonks his head', lambda t: (m.bonk(t, .3, .1), parachute(t - .2, .25, .2))),
 (17.05, 'cartoon: single confetti flake "pip"', lambda t: plink(t + .2, 3520, .12, .2)),
 *[(h, f'foley: age tag tick {a}', (lambda a_: lambda t: (m.tick(t, True, .14), plink(t + .02, 1760 + 120 * a_, .07, .7)))(j)) for j, (h, a) in enumerate(zip(T['age4'], (0, 1, 2, 3)))],
 (18.9, 'vehicle: THE JAM honk-honk + engine cacophony + angry pilot', lambda t: ([m.honk(t + o, .28) for o in (0, .18, .5, .62, .85)], [m.prop_plane(t + o, 1.1, s, .14, p, -p) for o, s, p in ((0, 1, -.7), (.1, 4, .7), (.25, 6, -.3))],
                                                                     mumble('generic_m', t + .35, 4, .08, 1.15, .45, .7, 2200, 189))),
 (19.3, 'radio: ATC squawk kssht + panic beep-beep-beep + sweaty controller', lambda t: (radio_squawk(t, .25, -.6), mumble('generic_m', t + .12, 5, .06, 1.35, .4, -.6, 2000, 193, .5, post=lambda x: bp(x, 600, 3000)))),
 (19.8, 'foley: deadpan juggling tok x5 + fan "hm."', lambda t: (toks(t + .05, 5, .11, .28), vx('fan', t + .62, [('u', .25, .95, .9, .7, {'breath': .2})], g=.45))),
 # B5 · DUTCH: "___'S AT THE WHEEL" bus reverses
 (20.6, 'vehicle: bus engine idle (whole beat)', lambda t: engine_idle(t, T['fwd'] - t, .09)),
 (20.7, 'vehicle: bus pulls in, air brake pssht', lambda t: air_brake(t, .25)),
 (20.9, 'foley: nameplate OLE\'S flip + fan hopeful "hm!"', lambda t: (flip_card(t, .25, -.2), vx('fan', t + .15, [('u', .1, 1.1, 1.3, .8), ('u', .12, 1.3, 1.45, .8)], [.03, 0], .5))),
 (21.2, 'machine: gearbox KRRUNCH + reverse beeper + face into seat', lambda t: (gearbox(t, .45), m.reverse_beeper(t + .25, T['fwd'], .17), m.smack(t + .18, .4, .1), V('fan', 'oof')(t + .2, .45, .1))),
 (21.6, 'laugh: rivals la-la-la (louder each plate) + point-laugh', lambda t: (mumble('generic_m', t, 6, .14, .95, .35, -.6, 2600, 216, .15), mumble('generic_f', t + .02, 6, .14, .95, .25, -.5, 2600, 217, .15),
                                                                    V('generic_m', 'laugh', 'point')(t + .9, .35, -.6))),
 (22.1, 'foley: plate flip TEN HAG\'S + rivals louder', lambda t: (flip_card(t, .25, -.2), mumble('generic_m', t + .1, 5, .12, 1.05, .45, -.6, 2600, 221), mumble('big', t + .1, 5, .12, 1.0, .35, -.5, 2600, 222))),
 (22.6, 'foley: plate flip AMORIM\'S + rivals louder', lambda t: (flip_card(t, .28, -.2), mumble('generic_m', t + .05, 4, .1, 1.1, .55, -.6, 2600, 226), mumble('generic_f', t + .05, 4, .1, 1.1, .45, -.4, 2600, 227))),
 (23.0, 'impact: BILBAO road sign BONNNG in the face + ow', lambda t: (m.whoosh(t - .15, .15, .25, True, .5), bonng(t, .5, .1), V('fan', 'ow')(t + .08, .5, .1))),
 (23.4, 'cartoon: pothole suspension boing-boing-boing', lambda t: (m.thud(t, .4), [m.boing(t + .05 + j * .14, .3 - .05 * j, .2, 260 + 40 * j, 520 + 40 * j) for j in range(3)])),
 (23.8, 'whoosh: 15TH milestone whizzes past', lambda t: (m.whoosh(t - .1, .25, .3, False, -.6), m.tick(t + .05, False, .2), V('generic_m', 'laugh', 'snicker', .6)(t + .2, .25, -.6))),
 (24.2, 'foley: plate flip FLETCHER\'S', lambda t: flip_card(t, .25, -.2)),
 (24.5, 'foley: plate flip CARRICK\'S', lambda t: (flip_card(t, .3, -.2), m.ding(t + .1, 2093, .15, -.2))),
 (24.7, 'vehicle: beeper STOPS; forward clunk + engine roar + fan gasp', lambda t: (m.thud(t, .5, -.2), m.clang(t, .12, -.2), engine_idle(t + .05, .5, .2, 40, 80), V('fan', 'gasp')(t + .05, .5, 0))),
 (25.0, 'vehicle: tyre squeal + whoosh out', lambda t: tyre(t, .35)),
 # B6 · CU: the hope elevator
 (25.4, 'amb: lift cabin hum', lambda t: (hum(t, T['flip6'] - t, .03, 120), murmur(t, 2.0, .04, 900, 5))),
 (25.5, 'foley: Carrick presses UP (boop)', lambda t: (m.tick(t, True, .2), beep(t + .02, 1320, .08, .1, .3, False))),
 (25.7, 'machine: lift motor whirr rising + floor ticks', lambda t: (motor(t, .6, .12), [m.tick(t + j * .15, True, .1) for j in range(4)])),
 (26.3, 'chime: lift DING! 3rd + roar through the doors', lambda t: (lift_ding(t, .45), roar(t + .1, .5, 1.2, 263, 2500))),
 (26.5, 'impact: confetti cannon FOOMP', lambda t: foomp(t, .5)),
 (26.7, 'voice: fan cheers YAY + hug squeak', lambda t: (V('fan', 'yay')(t, .6, 0), squeak_rubber(t + .45, .1, 520, 440, .1, .3))),
 (27.3, 'foley: calendar MAY→NOV, muzak dies', lambda t: (calendar(t, .26), hum(t, .3, .025, 120))),
 (27.5, 'impact: cable SNAP TWANNNG + sparks', lambda t: (m.cable_twang(t, .55), [beep(t + .03 + j * .05, 3000 + 500 * j, .02, .06, .3) for j in range(4)])),
 (27.6, 'cartoon: falling whistle + wind + fan yelp (zero-g)', lambda t: (fall_whistle(t, .8, .28), V('fan', 'yelp')(t + .05, .5, 0))),
 (28.0, 'foley: pink slip paper flutter', lambda t: flutter(t, .4, .16, .5, 22)),
 (28.4, 'impact: KER-RASH at 18', lambda t: kerrash(t, .85)),
 (28.5, 'cartoon: bobblehead boing-oing-oing', lambda t: bobble(t, .35)),
 (28.6, 'foley: neck brace pop-click', lambda t: (brace_click(t, .4), V('fan', 'oof')(t + .12, .4, 0))),
 (29.0, 'machine: lift doors shhhk', lambda t: (doors(t, .3), hum(t, 1.0, .02, 110))),
 (29.2, 'voice: cheerful ding + Pochettino "hm-hm!"', lambda t: (m.ding(t, 2093, .25, .4), vx('pochettino', t + .15, [('u', .1, 1.0, 1.15, .8), ('u', .16, 1.2, 1.0, .8)], [.06, 0], .6, .4))),
 (29.6, 'foley: button boop + fan turns whole body (creak)', lambda t: (beep(t, 1500, .07, .1, .4, False), squeak_rubber(t + .1, .3, 300, 260, .12, -.1))),
 # B7 · LOW: Old Trafford today, mirror of B1
 (30.0, 'amb: drizzle + grey November murmur', lambda t: (rain_bed(t, T['CTA'] - t + 1.0, .045, False), murmur(t, T['H'] - t, .06, 1300, 6))),
 (30.1, 'whoosh: soft mirror-pose swish', lambda t: m.whoosh(t, .25, .1, False)),
 (30.4, 'impact: BWOMP (4-0) + crowd groan', lambda t: (F(BWOMP * .55, t, 0), m.crowd(t + .1, 'groan', 1.0, .28))),
 (31.0, 'impact: the SAME BWOMP (0-4) + crowd groan', lambda t: (F(BWOMP * .55, t, 0), m.crowd(t + .1, 'groan', 1.0, .3))),
 (31.3, 'voice: kid looks over, unimpressed "hmph"', lambda t: (m.whoosh(t, .12, .08, True, -.2), V('kid2', 'hmph')(t + .15, .45, -.1))),
 (31.6, 'cartoon: Pochettino shrinks pwip, pwip', lambda t: [F(sine(gl(1400 - 300 * j, 600 - 150 * j, .12)) * np.exp(-tt(.12) * 15) * .25, t + j * .2, -.6) for j in range(2)]),
 (32.2, 'crowd: low angry wordless chant', lambda t: crowd_voices(t, .58 * 1.0 + 1.4, 'o', .82, .78, 20, .42, 322, 0, 1600, chant_gate)),
 (32.8, 'foley: scoreboard click to the table', lambda t: (m.tick(t, False, .25), m.tick(t + .04, True, .2), beep(t + .06, 880, .05, .06, 0))),
 (33.3, 'cartoon: 10 without a win: long descending dooooo + sad trombone', lambda t: (descend(t, 1.1, .2), m.fail_horn(t + .1, .2))),
 (33.8, 'foley: Grandpa pours tea glug-glug', lambda t: glug(t, .5, .25, .55)),
 (34.3, 'chime: ear tug bell ding-ding', lambda t: ear_bell(t, .3, -.1)),
 (34.6, 'voice: kid "Dad, were we ever good?" (small mumble, rising)', lambda t: mumble('kid2', t, 6, .07, 1.0, .65, -.1, 3200, 346, .3)),
 (35.2, 'cartoon: everything freezes (tiny tape halt + held breath)', lambda t: (F(sine(gl(500, 120, .25)) * fade(len(tt(.25)), .01, .1) * .08, t, 0), hiss(t + .05, .25, .03, 4000))),
 (35.6, 'cartoon: cowlick DROOPS: sad slide whistle down', lambda t: m.slide_whistle(t, False, .55, .3, -.1)),
 (35.9, 'voice: big cartoon GULP', lambda t: (V('fan', 'gulp')(t, .7, 0), m.pop(t + .12, .15, 300))),
 # B8 · XCU → CU: the answer
 (36.2, 'heartbeat: XCU thump (same sample as 0.0)', lambda t: (heartbeat(t + .02, .45, 2, .7), murmur(t, 3.4, .045, 1100, 7))),
 (36.3, 'voice: second gulp + sweat bead plip', lambda t: (V('fan', 'gulp')(t + .02, .45, 0), plink(t + .3, 1400, .12, .1))),
 (36.6, 'crowd: far-away 1999 roar in his pupils + gold sparkle', lambda t: (roar(t, .3, 1.1, 1999, 1500), m.sparkle(t + .05, .5, .07))),
 (37.1, 'cartoon: fan HUP + short slide whistle up', lambda t: (hup('fan', t, 1.05, .55, 0), m.slide_whistle(t + .05, True, .3, .2))),
 (37.4, 'voice: fan earnest mumble "two goals, injury time, 1999" + twinkle', lambda t: (mumble('fan', t, 6, .085, 1.0, .65, -.2, 2800, 374), m.ding(t, 2637, .12, -.3))),
 (37.8, 'voice: kid HUGE yawn hwaaaah (squashes the music box)', lambda t: (V('kid2', 'yawn', 1.0)(t, .65, .1), m.thud(t + .3, .15))),
 (38.2, 'voice: tea SLURP + Grandpa gruff mumble (Fergie\'s syllables, older, slower)', lambda t: (m.slurp(t - .1, .35, .3, .55),
                                                                                                 mumble('grandpa', t + .25, 5, .095, .95, .7, .55, 2000, FERGIE_SEED, rate=.85))),
 (38.7, 'foley: scarf fwish onto the kid', lambda t: scarf_fwish(t, .3)),
 (39.1, 'cartoon: two cowlick BOINGs (kid high, dad low)', lambda t: (m.boing(t, .4, .45, 420, 900, .15), m.boing(t + .12, .4, .5, 170, 380, -.15))),
 (39.3, 'laugh: wink TING + kid gap-tooth giggle', lambda t: (sly_ting(t, .3, .2), V('kid2', 'laugh', 'giggle', .5)(t + .1, .35, .2))),
 (39.6, 'crowd: full band + stadium cheer under the CTA', lambda t: (roar(t, .35, 1.6, 396), murmur(t + 1.0, 1.4, .05, 1500, 8))),
]
# coverage check: every T action key has a cue at its time (±0.12 s)
keys = [(k, v) for k, v in T.items() if not isinstance(v, list)] + [(k, h) for k, v in T.items() if isinstance(v, list) for h in v]
times = sorted(c[0] for c in CUES); miss = [k for k, v in keys if k not in ('END',) and min(abs(v - x) for x in times) > .12]
if miss: print('uncued T keys:', miss)
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]): fn(t0)
m.cta(D - 2.4)
desk.add('fx', (m.fx + m.music).T, 0, .8); desk.add('vox', m.vox.T, 0, 1.35); desk.add('crowd', CR.T, 0, 1.0)
desk.duck('music', [T['g1'], T['g2'], T['fergie'], T['post'], T['win'], T['speech'], T['fountain'], T['boo'], T['jam'], T['rev'], T['bilbao'], T['ding3'], T['snap'],
                    T['board1'], T['board2'], T['fingers'], T['wink']], .35, .15, .4)
desk.room('fx', 'room', .12); desk.room('crowd', 'stadium', .22); desk.room('vox', 'room', .06)
kinds = sorted(set(c[1].split(':')[0] for c in CUES))
print(desk.master(sys.argv[1], os.path.join(H, 'release', 'stems')), f'{len(CUES)} cues / {len(kinds)} kinds: {", ".join(kinds)}')
