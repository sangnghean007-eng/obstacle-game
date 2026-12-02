"""Ep53 "HAPPY OR SAD?" sound: 8-bit CHIPTUNE game-show score + rain/flood foley + 6 clear spoken lines (Kokoro, offline).
HOOK: the SAD CHIME, three square-wave notes falling down a C-minor triad G5-Eb5-C5 ("sad... sad... sad").
Every sad sticker plays it; the music's lead melody is built from it; the LED board's three L's play it in the bass.
TWIST: Barnes' two HAPPY stickers play it UPSIDE DOWN in C MAJOR (C5-E5-G5) and the whole band flips to major for 2 bars.
  0.0  LED board: low chip drone, THUD slam, flip blips, three L bwomps (the hook in the bass), "3 IN A ROW" hook chord
  5.0  game-show chiptune groove, C minor, 150 BPM (16th = 0.1 s) under the vox pop; stops dead on the Fergie-time buzzer
 24.05 the cloud bursts: the band goes UNDERWATER (low-pass, slowed feel) until 26.8
 26.8  Barnes: major-key flip, bright and silly; 29.0 record scratch, six glares in silence
 30.4  tender music-box hook under NARRATOR 2 -> resolves to C MAJOR on the question (hope), tag under the CTA."""
import os, sys, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst, mtof, lp, hp, bp, adsr
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene.html)
T = dict(
    A=0.0, slam=0.12, N1=0.5, pull=1.0, pullEnd=1.9, row1=1.7, row2=2.1, L1=2.6, L2=2.9, L3=3.2, inarow=3.7, flicker=4.5,
    B=5.0, repIn=5.05, boardUp=5.3, ask=5.5, tallyIn=6.4, cloud0=7.1,
    C=8.0, ronIn=8.0, siuJump=8.65, siuLand=9.05, ronSad=9.45, stick1=10.2, ronOut=10.55,
    D=11.0, brIn=11.0, appeal=11.55, sigh=12.25, stick2=12.7, brOut=13.05,
    E=13.6, fgIn=13.6, watch=14.15, stopw=14.35, fullTime=15.0, gum=15.15, gumPop=15.6, fgSad=15.75, stick3=16.75, fgOut=17.0,
    F=17.6, ecIn=17.6, collarUp=17.95, look=18.35, droop=18.8, tear=19.05, stick4=19.55, ecOut=19.9,
    G=20.4, dbIn=20.4, kick=21.0, stick5=21.9, dbOut=22.2,
    H=22.8, wrIn=22.8, flip=23.3, bkick=23.45, stick6=23.85, burst=24.05, flood=24.1, floodEnd=24.8,
    I=24.9, spider=25.6, zero=26.0,
    J=26.8, dinghy=26.85, hap1=27.6, hap2=27.9, barnes=28.05, turn=29.0, gulp=29.45, paddle=29.7,
    K=30.4, umbrella=30.6, huddle=30.9, N2=30.6, arm=32.0, question=34.3,
    CTA=35.6, END=38.0)
D = T['END']; N = int(D * SR)
m = Mix2(D, ep=53); r = np.random.default_rng(5353); I = Inst(np.random.default_rng(53053))
STICKS = [T['stick1'], T['stick2'], T['stick3'], T['stick4'], T['stick5'], T['stick6']]; HAPS = [T['hap1'], T['hap2']]

# =====================================================================  MUSIC: chiptune, C minor (hook = G Eb C)
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}
TGT = [stems]
def put(k, x, t, g=1.0):
    S_ = TGT[-1]; L = len(S_[k]); i = int(round(t * SR)); x = np.asarray(x, float) * g
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), L - i)
    if n > 0: S_[k][i:i + n] += x[:n]
def tt(d): return np.arange(max(1, int(d * SR))) / SR
def sq(n, d, duty=.5, vib=0.0, a=.004, rel=.03):   # NES-style pulse wave
    k = tt(d); f = mtof(n) * (1 + vib * np.sin(2 * np.pi * 6 * k) * np.clip(k * 3, 0, 1)); ph = np.cumsum(f) / SR
    return (((ph % 1) < duty) * 2.0 - 1) * adsr(len(k), a, .05, .8, rel) * .35
def tri(n, d):                                      # NES triangle bass
    k = tt(d); ph = np.cumsum(np.full(len(k), mtof(n))) / SR; return (2 * np.abs(2 * (ph % 1) - 1) - 1) * adsr(len(k), .003, .03, .9, .02) * .6
def nz(d, hi=True):                                 # NES noise drum
    k = tt(d); x = r.standard_normal(len(k)); x = hp(x, 5000) if hi else bp(x, 400, 5000); return x * np.exp(-k * (55 if hi else 18)) * .5
def ckick(): k = tt(.16); return np.sin(2 * np.pi * np.cumsum(140 * np.exp(-k * 30) + 45) / SR) * np.exp(-k * 18)
SADN = [79, 75, 72]; HAPN = [72, 76, 79]            # G5 Eb5 C5 / C5 E5 G5
MINOR = {'i': (36, (60, 63, 67)), 'VI': (32, (60, 63, 68)), 'III': (39, (63, 67, 70)), 'VII': (34, (62, 65, 70)), 'iv': (41, (60, 65, 68)), 'V': (43, (62, 67, 71))}
MAJOR = {'I': (36, (60, 64, 67)), 'IV': (41, (60, 65, 69)), 'vi': (33, (60, 64, 69)), 'V': (43, (62, 67, 71))}
S16 = .1
def groove(t0, t1, prog, chords, g=1.0, drums=True, arp=True, bass=True, half=False):
    bar = 16 * S16; t = t0; b = 0
    while t < t1 - 1e-6:
        root, voic = chords[prog[b % len(prog)]]
        for i in range(16):
            ts = t + i * S16
            if ts >= t1: break
            if drums:
                if (i % 8 == 0) or (not half and i % 8 == 6 and b % 2): put('drums', ckick(), ts, .9 * g)
                if i % 8 == 4: put('drums', nz(.14, False), ts, .55 * g)
                if not half and i % 2 == 0: put('drums', nz(.04), ts, .22 * g)
            if bass and i % 2 == 0: put('bass', tri(root + (12 if i % 4 == 2 else 0), S16 * 1.8), ts, .7 * g)
            if arp: put('chords', sq(voic[i % 3] + 12, S16 * .9, .25), ts, .12 * g)
        t += bar; b += 1
def melody(t0, notes, unit=S16, g=.5, k='lead', semis=0, duty=.5, vib=.006):
    t = t0
    for n, l in notes:
        if n: put(k, sq(n + semis, unit * l * .92, duty, vib), t, g)
        t += unit * l
    return t
def chime(t, notes, g=.5, k='lead'):  # the HOOK: 3 notes, 0.09 s apart, echo
    for j, n in enumerate(notes):
        for e, ge in ((0, 1), (.27, .35), (.54, .15)): put(k, sq(n, .16, .5, .01), t + j * .09 + e, g * ge)
# hook phrase (2 bars): sad call + answer
CALL = [(79, 4), (75, 4), (72, 6), (0, 2), (74, 2), (75, 2), (77, 2), (79, 2), (77, 4), (75, 4), (74, 8)]
CALL2 = [(79, 4), (75, 4), (72, 6), (0, 2), (70, 2), (72, 2), (74, 2), (75, 2), (72, 12), (0, 4)]
# --- A 0-5: LED board: low drone + flips + the three L's (hook in the bass) + 3 IN A ROW chord
put('bass', tri(36, 4.9) * .5, 0.12, .6)
for j, tl in enumerate((T['L1'], T['L2'], T['L3'])): put('bass', tri([55, 51, 48][j] - 12, .35), tl, .9); put('lead', sq([55, 51, 48][j], .3, .25), tl, .35)
chime(T['inarow'], SADN, .6); [put('chords', sq(n, 1.0, .25), T['inarow'] + .3, .1) for n in (60, 63, 67)]
# --- B..E: game-show groove (C minor), lead = hook phrase; stops dead at the FULL TIME buzzer
PR = ['i', 'VI', 'III', 'VII']
groove(T['B'], T['fullTime'], PR, MINOR)
tm = T['B'] + 1.6
for ph in (CALL, CALL2, CALL, CALL2, CALL, CALL2):
    if tm + 3.2 > T['fullTime']: break
    tm = melody(tm, ph, S16, .38)
# 15.0-15.85 silence (buzzer), restart after "Very sad."
groove(T['stick3'] - .2, T['burst'], PR, MINOR, .95)
tm = T['stick3'] - .2
while tm + 3.2 <= T['burst']: tm = melody(tm, CALL if int((tm - T['stick3']) / 3.2) % 2 == 0 else CALL2, S16, .36)
# --- 24.05-26.8: UNDERWATER (render into a side buffer, low-pass, add)
TGT.append({k: np.zeros(N) for k in stems})
groove(T['burst'] + .1, T['J'], PR, MINOR, .8, half=True); melody(T['burst'] + .2, [(79, 8), (75, 8), (72, 12)], S16, .3)
uw = TGT.pop()
for k in stems: stems[k] += lp(uw[k], 450) * 1.4
# --- 26.8-29.0: Barnes: MAJOR flip, fast and silly
groove(T['dinghy'], T['turn'], ['I', 'IV', 'V', 'I'], MAJOR, 1.0)
melody(T['dinghy'] + .4, [(72, 2), (76, 2), (79, 4), (84, 2), (79, 2), (76, 4), (77, 2), (79, 2), (81, 4)], S16, .34)
# --- 30.4-35.4: tender music-box hook under NARRATOR 2 -> resolves to C MAJOR on the question
def mbox(n, d): k = tt(d); return np.sin(2 * np.pi * mtof(n) * k) * np.exp(-k * 3) * .5 + np.sin(2 * np.pi * mtof(n) * 2 * k) * np.exp(-k * 6) * .15
tb = T['umbrella']
for j, (n, l) in enumerate([(79, 1), (75, 1), (72, 2), (74, 1), (75, 1), (77, 2), (79, 1), (75, 1), (72, 2)]):
    put('lead', mbox(n, 1.4), tb, .45); tb += .42 * l
for j, ch in enumerate(('i', 'VI', 'III', 'VII')):
    root, v = MINOR[ch]; [put('chords', mbox(x, 1.0), T['umbrella'] + j * .9 + q * .05, .1) for q, x in enumerate(v)]; put('bass', tri(root, .85), T['umbrella'] + j * .9, .35)
for x in (60, 64, 67, 72): put('chords', mbox(x, 2.0), T['question'] + .05, .2)
put('bass', tri(36, 1.2), T['question'] + .05, .5); chime(T['question'] + .1, HAPN, .35)
# CTA tag: bright 8-bit tag in major
groove(T['CTA'], D - .4, ['I', 'V'], MAJOR, .7); melody(T['CTA'] + .1, [(72, 2), (76, 2), (79, 2), (84, 6)], S16, .3)

# =====================================================================  FOLEY + FX
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def noise(d): return r.standard_normal(len(tt(d)))
def fade(n, a=.005, rr=.03): e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(rr * SR))); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def sine(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def gl(f0, f1, d, c=1.0): return f0 + (f1 - f0) * np.linspace(0, 1, len(tt(d))) ** c
def ex(d, k): return np.exp(-tt(d) * k)
def sadchime(t, g=.5): chime(t, SADN, g, 'lead')
def hapchime(t, g=.55): chime(t, HAPN, g, 'lead'); m.sparkle(t, .5, .1)
def slap(t, g=.6): m.smack(t, g, .4); F(bp(noise(.05), 900, 4000) * ex(.05, 60), t, .4, g * .5)
def steps(t0, t1, step=.24, g=.16, wet=True, pan=0):
    t = t0
    while t < t1: m.footstep(t, g, pan); (F(lp(noise(.12), 1800) * ex(.12, 25) * .6, t + .01, pan, g * .7) if wet else None); t += step
def splosh(t, g=.6, d=.7): F(lp(noise(d), 2500) * ex(d, 6) + .4 * bp(noise(d), 300, 1200) * ex(d, 10), t, 0, g, .15); [m.pop(t + .1 + j * .07, g * .2, 600 + 150 * j, (-.5, 0, .5)[j % 3]) for j in range(5)]
def thunder(t, d=2.0, g=.5): k = tt(d); F(lp(noise(d), 260) * (np.exp(-k * 1.5) + .6 * np.exp(-((k - .3) * 6) ** 2)) * 2.0, t, 0, g, .3)
def buzzer(t, d=.65, g=.4): k = tt(d); F(np.sign(np.sin(2 * np.pi * 110 * k)) * .5 + np.sign(np.sin(2 * np.pi * 116 * k)) * .3, t, 0, g * 0.7, .05)
def ticks(t0, t1, step=.08, g=.12):
    t = t0; j = 0
    while t < t1: m.tick(t, j % 2 == 0, g); t += step; j += 1
def bubble_stretch(t, d=.45, g=.18): F(np.sin(2 * np.pi * np.cumsum(gl(300, 900, d)) / SR) * fade(len(tt(d)), .05, .05) * .4, t, -.2, g, .05)
def gulp_fx(t, g=.3): d = .14; k = tt(d); F(np.sin(2 * np.pi * np.cumsum(gl(420, 140, d)) / SR) * np.exp(-k * 18), t, 0, g, .05); m.pop(t + .1, g * .5, 300)
def paddles(t0, t1, step=.2, g=.25):
    t = t0
    while t < t1: F(bp(noise(.18), 400, 3000) * ex(.18, 14), t, .4, g, .1); t += step
def rubber_squeak(t, g=.2): d = .25; F(np.sin(2 * np.pi * np.cumsum(gl(900, 1300, d) * (1 + .1 * np.sin(2 * np.pi * 30 * tt(d)))) / SR) * fade(len(tt(d)), .02, .05) * .4, t, .4, g)
def water_rush(t, d=1.2, g=.4): k = tt(d); F(lp(noise(d), 1200) * np.clip(k * 3, 0, 1) * np.exp(-k * 1.0), t, 0, g, .2)
def umb_open(t, g=.4): d = .25; F(bp(noise(d), 300, 2500) * ex(d, 10), t, 0, g); m.whoosh(t, .25, g * .4, True)
CUES = [
 # B1 · XCU LED board
 (0.12, 'THUD: 2-1 slams onto the LED board', lambda t: (m.boom(t, .5), m.smack(t, .6), m.sub_boom(t, .35))),
 (1.0, 'pull-back whoosh', lambda t: m.whoosh(t, .6, .25, False)),
 (1.7, 'LED row flip blips (Liverpool 4-0)', lambda t: [put('lead', sq(84 + 2 * j, .04, .125), t + j * .035, .18) for j in range(5)]),
 (1.9, 'pull settles', lambda t: m.thud(t, .15)),
 (2.1, 'LED row flip blips (Brentford 0-4)', lambda t: [put('lead', sq(86 + 2 * j, .04, .125), t + j * .035, .18) for j in range(5)]),
 (2.6, 'L stamp 1 (bwomp)', lambda t: m.thud(t, .3)),
 (2.9, 'L stamp 2 (bwomp)', lambda t: m.thud(t, .32)),
 (3.2, 'L stamp 3 (BWOMP)', lambda t: (m.thud(t, .4), m.smack(t, .3))),
 (3.7, '3 IN A ROW: HOOK chime + sub boom', lambda t: m.sub_boom(t, .45)),
 (4.5, 'LED flicker buzz', lambda t: F(np.sign(np.sin(2 * np.pi * 60 * tt(.4))) * .2 * (r.random(len(tt(.4))) > .5), t, .3, .1)),
 # B2 · WIDE street
 (5.0, 'cut whip + rain on the street', lambda t: (m.whip(t - .05, .3), m.rain(t, T['C'] - t, .06))),
 (5.05, 'reporter footsteps (wet)', lambda t: steps(t, t + .5, .16, .14, True, -.4)),
 (5.3, 'board pops up: wood thunk + boing', lambda t: (m.thud(t, .3, .4), m.boing(t + .05, .15, .35, 220, 500, .4))),
 (6.4, 'tally pops in: chip blip', lambda t: [put('lead', sq(n, .06, .25), t + j * .06, .2) for j, n in enumerate((84, 88, 91))]),
 (7.1, 'tiny raincloud appears: plip + far rumble', lambda t: (m.pop(t, .2, 1400, .5), thunder(t + .1, 1.0, .12))),
 # B3 · LOW Ronaldo
 (8.0, 'Ronaldo sprints in (wet steps)', lambda t: (m.whip(t - .05, .25), steps(t, T['siuJump'], .11, .2, True, .5))),
 (8.65, 'SIUUU jump whoosh up', lambda t: m.whoosh(t, .4, .35, True)),
 (9.05, 'lands in the puddle: SPLOSH', lambda t: (splosh(t, .7), m.thud(t, .35))),
 (9.6, 'drip drip', lambda t: [m.pop(t + j * .25, .08, 1800 - 200 * j, .2) for j in range(3)]),
 (10.05, 'cry', lambda t: m.put(m.vox, m.v('generic_m').cry('whimper', .6), t, .28, .1, .08)),
 (10.2, 'SAD sticker 1: SLAP + HOOK chime', lambda t: (slap(t), sadchime(t + .03))),
 (10.55, 'squelchy exit steps', lambda t: steps(t, t + .45, .15, .12, True, -.3)),
 # B4 · CU Bruno
 (11.0, 'whip + Bruno walks in', lambda t: (m.whip(t - .05, .25), steps(t, t + .5, .17, .14, True, .5))),
 (11.55, 'the appeal: double boing + kazoo "huh?"', lambda t: (m.boing(t, .25, .45, 300, 700, .2), m.kazoo(t + .1, ['C5', 'F5'], .15, .14, .2))),
 (12.25, 'long sigh (breath) + deflate', lambda t: (F(bp(noise(.8), 500, 3000) * np.sin(np.pi * tt(.8) / .8) ** 1.5 * .5, t, .1, .25, .05), m.slide_whistle(t + .1, False, .5, .12))),
 (12.7, 'SAD sticker 2: SLAP + HOOK chime', lambda t: (slap(t), sadchime(t + .03))),
 (13.05, 'exit steps', lambda t: steps(t, t + .45, .17, .1, True, -.3)),
 # B5 · DUTCH Sir Alex
 (13.6, 'iris + slow heavy steps', lambda t: (m.whoosh(t - .08, .25, .15), steps(t, t + .55, .27, .2, True, .5))),
 (14.15, 'watch tap-tap', lambda t: (m.tick(t, True, .25), m.tick(t + .12, True, .25))),
 (14.35, 'Fergie-time stopwatch: fast ticking', lambda t: ticks(t, T['fullTime'], .07, .14)),
 (15.0, 'FULL TIME buzzer (music stops dead)', lambda t: (buzzer(t, .65, .45), m.record_scratch(t - .03, .12))),
 (15.15, 'gum bubble stretches', lambda t: bubble_stretch(t, .45, .2)),
 (15.6, 'gum POP', lambda t: (m.pop(t, .45, 700), m.cork(t + .02, .15))),
 (16.75, 'SAD sticker 3: SLAP + HOOK chime', lambda t: (slap(t), sadchime(t + .03))),
 (17.0, 'slow exit steps', lambda t: steps(t, t + .55, .27, .14, True, -.3)),
 # B6 · XCU Cantona
 (17.6, 'whip + calm steps', lambda t: (m.whip(t - .05, .25), steps(t, t + .4, .2, .12, True, .4))),
 (17.95, 'COLLAR FLIP: fwip + cool power chord', lambda t: (F(bp(noise(.11), 1500, 7000) * np.sin(np.pi * tt(.11) / .11), t, 0, .35), [put('lead', sq(n, .5, .25), t + .05, .16) for n in (48, 55, 60)])),
 (18.35, 'look: glint ting', lambda t: m.ding(t, 3136, .12, .3)),
 (18.8, 'collar wilts: slide whistle down + sad trombone', lambda t: (m.slide_whistle(t, False, .55, .25), m.wahwah(t + .2, .18))),
 (19.05, 'one tear plink + seagull lands on the board', lambda t: (m.pop(t + .3, .2, 2200), m.seagull(t + .1, .16, .6))),
 (19.55, 'SAD sticker 4: SLAP + HOOK chime', lambda t: (slap(t), sadchime(t + .03))),
 (19.9, 'exit steps', lambda t: steps(t, t + .4, .2, .1, True, -.3)),
 # B7 · WIDE Beckham
 (20.4, 'flash cut + Beckham steps up', lambda t: (m.whoosh(t - .05, .25, .15), steps(t, t + .5, .2, .12, True, -.7))),
 (21.0, 'free kick THWACK + curling whoosh', lambda t: (m.thwack(t, .6, -.6), m.whoosh(t + .05, .85, .3, True, .2))),
 (21.9, 'SAD sticker 5: ball THUMP + SLAP + HOOK chime', lambda t: (m.thud(t, .4, .5), slap(t), sadchime(t + .03))),
 (22.2, 'crowd ooh (distant)', lambda t: m.crowd(t, 'gasp', .9, .12, 0)),
 # B8 · LOW Rooney -> burst -> flood
 (22.8, 'whip + Rooney runs in', lambda t: (m.whip(t - .05, .3), steps(t, T['flip'], .1, .2, True, .5))),
 (23.3, 'overhead: whoosh flip', lambda t: m.whoosh(t, .3, .35, True)),
 (23.45, 'OVERHEAD KICK THWACK', lambda t: (m.thwack(t, .7), m.smack(t, .5))),
 (23.85, 'SAD sticker 6: SLAP + board CRACK + HOOK', lambda t: (slap(t, .7), m.clang(t + .03, .25, .4), F(bp(noise(.2), 1500, 6000) * ex(.2, 20), t + .02, .4, .35), sadchime(t + .05, .55))),
 (24.05, 'THE CLOUD BURSTS: thunder + deluge', lambda t: (thunder(t, 2.4, .7), m.boom(t, .4), m.rain(t, T['K'] - t + .4, .22))),
 (24.1, 'flood rushes in + reporter floats away', lambda t: (water_rush(t, 1.4, .45), m.slide_whistle(t + .3, True, .6, .14))),
 (24.8, 'flood settles: bubbles', lambda t: [m.pop(t + j * .13, .1, 500 + 90 * j, (-.4, .3, 0)[j % 3]) for j in range(6)]),
 # B9 · HIGH the sad six
 (24.9, 'flash cut (underwater music)', lambda t: m.whoosh(t - .05, .3, .12)),
 (25.6, 'spider drops: tiny boing', lambda t: (m.spring(t, .12, .5), m.boing(t + .3, .1, .3, 600, 400))),
 (26.0, 'HAPPY: 0 -> sad trombone fail horn', lambda t: m.fail_horn(t, .32)),
 (26.45, 'laugh', lambda t: m.crowd(t, 'laugh', 1.0, .14, 0)),
 # B10 · DUTCH Barnes
 (26.85, 'rubber dinghy squeak + paddles', lambda t: (rubber_squeak(t, .25), paddles(t, t + .7, .2, .2))),
 (27.6, 'HAPPY sticker 1: SLAP + HOOK UPSIDE DOWN (major)', lambda t: (slap(t, .55), hapchime(t + .03))),
 (27.9, 'HAPPY sticker 2: SLAP + HOOK UPSIDE DOWN (major)', lambda t: (slap(t, .6), hapchime(t + .03, .6))),
 (29.0, 'record scratch: six slow turns', lambda t: (m.record_scratch(t - .03, .35), [m.whoosh(t + .05 * j, .2, .05, False) for j in range(3)])),
 (29.45, 'GULP', lambda t: gulp_fx(t, .4)),
 (29.7, 'frantic paddling away + squeak', lambda t: (paddles(t, t + .65, .09, .25), rubber_squeak(t + .3, .15))),
 # B11 · WIDE the huddle (NARRATOR 2 window: soft only)
 (30.4, 'iris cut (soft)', lambda t: m.whoosh(t - .05, .3, .08, False)),
 (30.6, 'umbrella WHOOMP open', lambda t: umb_open(t, .35)),
 (30.9, 'six shuffle in: soft wet steps', lambda t: steps(t, t + .5, .09, .06, True, 0)),
 (32.0, 'arm round the shoulder: soft cloth', lambda t: F(bp(noise(.3), 800, 4000) * np.sin(np.pi * tt(.3) / .3) * .3, t, -.1, .1)),
 (34.3, 'question: soft whoosh up + HAPPY chime', lambda t: m.whoosh(t, .3, .14, True)),
]
from narrate import say
VOICE_LINES = [(5.5, "Happy... or sad?", 'af_sarah', 1.0),
               (9.45, "Sad.", 'am_michael', .95),
               (15.75, "Very sad.", 'bm_daniel', .9),
               (28.05, "Happy! Twice.", 'bm_lewis', 1.0)]
VOICE_END = {5.5: 7.05, 9.45: 10.15, 15.75: 16.72, 28.05: 28.98}
NARR = [(T['N1'], 3.65, "Three league defeats in a row. One question.", 1.05),
        (T['N2'], 34.25, "Sad tonight. But once you're United, you never stop caring.", .95)]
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
k_ = np.arange(N) / SR
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX:
        a0, a1, b1 = t0 - att, t0, t0 + len(x) / SR; b2 = b1 + rel
        g = np.maximum(g, np.interp(k_, [a0, a1, b1, b2], [0, 1, 1, 0], left=0, right=0))
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(13), 'drums': voice_env(14), 'bass': voice_env(13), 'fx': voice_env(10.5), 'vox': voice_env(12)}
ENV = [(0, 0), (D - .25, 0), (D, -14)]; MENV = 10 ** (np.interp(k_, [p[0] for p in ENV], [p[1] for p in ENV]) / 20)
class Desk53(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        if k in ('music', 'drums', 'bass'): y = y * MENV
        return y * VENV[k] if k in VENV else y
d = Desk53(D)
d.add_stems(stems); d.b['music'] *= 1.3; d.b['drums'] *= .8; d.b['bass'] *= .9
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
HITS = [T['slam'], T['siuLand'], T['fullTime'], T['kick'], T['bkick'], T['burst'], T['zero']] + STICKS + HAPS
d.duck('music', HITS, .35, .12, .3)
d.room('fx', 'room', .1); d.room('vox', 'room', .05)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep53-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
import wave
with wave.open(out) as w: st = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
