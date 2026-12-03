"""Ep53 v2 "HAPPY OR SAD?" (families ask at home) sound: soft 8-bit living-room score + indoor rain foley + 6 clear spoken lines (Kokoro, offline).
HOOK: the SAD CHIME, three square-wave notes falling down a C-minor triad G5-Eb5-C5 ("sad... sad... sad").
Every SAD paddle plays it; the lead melody is built from it; the LED board's three L's play it in the bass.
TWIST: Barnes' two HAPPY paddles play it UPSIDE DOWN in C MAJOR (C5-E5-G5) and the band flips to major.
  0.0  LED board: drone, THUD slam, flip blips, three L bwomps, "3 IN A ROW" hook chord
  6.2  half-time chiptune groove, C minor, 120 BPM (16th = 0.125 s); stops dead on the Fergie-time buzzer (20.2), back at 22.4
 35.9  the cloud bursts: the band goes UNDERWATER until 37.8
 37.8  the Barnes house: major-key flip, sunshine, confetti
 42.0  tender music-box hook under NARRATOR 2 -> C MAJOR when the rain stops (45.2), tag under the CTA."""
import os, sys, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst, mtof, lp, hp, bp, adsr
from mix import Desk
from fx2 import Mix2
# ---------- timeline (copy of `const T` in scene.html)
T = dict(
    B=0.0, N1=0.15, row1=0.1, row2=0.35, row3=0.6, L1=0.9, L2=1.2, L3=1.5, inarow=1.85, pull=2.2, pullEnd=3.0, gAsk=2.6, tvLook=4.9, ronPoint=5.6, ronSad=6.2, ronCry=7.0, cloud1=7.5,
    C=8.9, anaAsk=9.2, appeal=11.3, sigh=12.3, pick2=13.1, brSad=13.4, cloud2=14.2, D=15.4,
    darAsk=15.7, watch=17.6, stopw=17.8, fullTime=18.8, gum=19.1, gumPop=19.6, fgSad=20.0, cloud3=21.3,
    E=22.4, racAsk=22.7, collarUp=24.5, look=25.1, droop=25.7, ecSad=26.0, tear=27.5, cloud4=27.9,
    F=29.0, vicAsk=29.3, kick=31.2, hit5=32.1, sad5=32.4, dbSad=32.5, cloud5=33.9, G=35.0,
    colAsk=35.3, bkick=37.3, hit6=37.8, wrSad=38.1, cloud6=39.1, burst=39.6, flood=39.7, floodEnd=40.5,
    H=41.5, sun=41.7, confetti=42.1, hap1=42.7, hap2=43.1, barnes=43.5, dance=44.9, I=46.0,
    hug1=46.3, N2=46.6, rainStop=49.6, question=50.6, CTA=51.9, END=54.3)
D = T['END']; N = int(D * SR)
m = Mix2(D, ep=53); r = np.random.default_rng(5353); I = Inst(np.random.default_rng(53053))
STICKS = [T['ronPoint'], T['pick2'], T['fgSad'], T['droop'], T['hit5'], T['hit6']]; HAPS = [T['hap1'], T['hap2']]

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
S16 = .125   # 120 BPM: slower, living-room pace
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
# --- B..D: soft living-room groove (C minor, 120 BPM), lead = hook phrase; stops dead at the FULL TIME buzzer
PR = ['i', 'VI', 'III', 'VII']; PH = 32 * S16
groove(T['B'], T['fullTime'], PR, MINOR, .85, half=True)
tm = T['B'] + 2.4
while tm + PH <= T['fullTime']: tm = melody(tm, CALL if int((tm - T['B']) / PH) % 2 == 0 else CALL2, S16, .3)
# FULL TIME -> cloud 3 silence (buzzer, gum, "Very sad."), restart for Cantona/Beckham/Rooney
groove(T['cloud3'], T['burst'], PR, MINOR, .9, half=True)
tm = T['cloud3'] + .1
while tm + PH <= T['burst']: tm = melody(tm, CALL if int((tm - T['cloud3']) / PH) % 2 == 0 else CALL2, S16, .3)
# --- 35.9-37.8: UNDERWATER (render into a side buffer, low-pass, add)
TGT.append({k: np.zeros(N) for k in stems})
groove(T['burst'] + .1, T['H'], PR, MINOR, .8, half=True); melody(T['burst'] + .2, [(79, 6), (75, 6), (72, 8)], S16, .3)
uw = TGT.pop()
for k in stems: stems[k] += lp(uw[k], 450) * 1.4
# --- 37.8-42.0: Barnes house: MAJOR flip, bright and silly
groove(T['sun'], T['I'], ['I', 'IV', 'V', 'I'], MAJOR, 1.0)
melody(T['confetti'], [(72, 2), (76, 2), (79, 4), (84, 2), (79, 2), (76, 4), (77, 2), (79, 2), (81, 4), (79, 2), (76, 2), (72, 8)], S16, .3)
# --- 42.0-47.6: tender music-box hook under NARRATOR 2 -> resolves to C MAJOR when the rain stops
def mbox(n, d): k = tt(d); return np.sin(2 * np.pi * mtof(n) * k) * np.exp(-k * 3) * .5 + np.sin(2 * np.pi * mtof(n) * 2 * k) * np.exp(-k * 6) * .15
tb = T['I'] + .1
for j, (n, l) in enumerate([(79, 1), (75, 1), (72, 2), (74, 1), (75, 1), (77, 2), (79, 1), (75, 1), (72, 2)]):
    put('lead', mbox(n, 1.4), tb, .42); tb += .3 * l
for j, ch in enumerate(('i', 'VI', 'III', 'VII')):
    root, v = MINOR[ch]; [put('chords', mbox(x, 1.0), T['I'] + j * .8 + q * .05, .1) for q, x in enumerate(v)]; put('bass', tri(root, .75), T['I'] + j * .8, .35)
for x in (60, 64, 67, 72): put('chords', mbox(x, 2.4), T['rainStop'] + .05, .2)
put('bass', tri(36, 1.4), T['rainStop'] + .05, .5); chime(T['question'] + .1, HAPN, .35)
for x in (60, 64, 67): put('chords', mbox(x, 1.8), T['question'] + .05, .14)
put('bass', tri(36, 1.5), T['question'] + .05, .4)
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
def paddle_fx(t0, t1, step=.2, g=.25):
    t = t0
    while t < t1: F(bp(noise(.18), 400, 3000) * ex(.18, 14), t, .4, g, .1); t += step
def rubber_squeak(t, g=.2): d = .25; F(np.sin(2 * np.pi * np.cumsum(gl(900, 1300, d) * (1 + .1 * np.sin(2 * np.pi * 30 * tt(d)))) / SR) * fade(len(tt(d)), .02, .05) * .4, t, .4, g)
def water_rush(t, d=1.2, g=.4): k = tt(d); F(lp(noise(d), 1200) * np.clip(k * 3, 0, 1) * np.exp(-k * 1.0), t, 0, g, .2)
def umb_open(t, g=.4): d = .25; F(bp(noise(d), 300, 2500) * ex(d, 10), t, 0, g); m.whoosh(t, .25, g * .4, True)
def ask_pop(t): m.pop(t, .25, 900, -.4); bubble_stretch(t + .02, .25, .1)
def tv_hum(t, d=1.0, g=.12): F(bp(noise(d), 3000, 9000) * .25 * fade(len(tt(d)), .05, .2), t, .3, g, .02)
def plip_cloud(t, i): m.pop(t, .2, 1400 - 60 * i, .4); thunder(t + .1, 1.0 + .2 * i, .1 + .03 * i)
def room_rain(t, d, g): m.rain(t, d, g)
CUES = [
 # cold open: XCU on the living-room TV, the three defeats flip in, three L stamps, 3 IN A ROW, pull back
 (0.1, 'TV row flip blips (Liverpool 4-0)', lambda t: [put('lead', sq(84 + 2 * j, .04, .125), t + j * .035, .18) for j in range(5)]),
 (0.35, 'TV row flip blips (Brentford 0-4)', lambda t: [put('lead', sq(86 + 2 * j, .04, .125), t + j * .035, .18) for j in range(5)]),
 (0.6, 'TV row flip blips (Newcastle 2-1)', lambda t: [put('lead', sq(88 + 2 * j, .04, .125), t + j * .035, .2) for j in range(5)]),
 (0.9, 'L stamp 1 THUD (hook in the bass)', lambda t: (m.thud(t, .3), put('bass', tri(43, .3), t, .8))),
 (1.2, 'L stamp 2 THUD', lambda t: (m.thud(t, .32), put('bass', tri(39, .3), t, .8))),
 (1.5, 'L stamp 3 THUD + smack', lambda t: (m.thud(t, .38), m.smack(t, .25), put('bass', tri(36, .4), t, .9))),
 (1.85, '3 IN A ROW: HOOK chime + sub boom', lambda t: (m.sub_boom(t, .4), sadchime(t + .02, .45))),
 (2.2, 'pull-back whoosh', lambda t: m.whoosh(t, .8, .2, False)),
 (3.0, 'pull settles: soft thud', lambda t: m.thud(t, .12)),
 # B · WIDE Ronaldo's home (cold open), Georgina asks
 (0.0, 'rain on the window + TV hum', lambda t: (m.rain(t, T['C'] - t, .03), tv_hum(t, 2.5))),
 (4.9, 'he looks at the TV: low chip', lambda t: [put('lead', sq(n, .25, .25), t + j * .22, .2) for j, n in enumerate((55, 51))]),
 (5.6, 'SAD paddle 1: SLAP + HOOK chime', lambda t: (slap(t), sadchime(t + .03))),
 (7.0, 'cry', lambda t: m.put(m.vox, m.v('generic_m').cry('whimper', .8), t, .3, .1, .08)),
 (7.5, 'indoor raincloud 1: plip + rumble + drizzle', lambda t: (plip_cloud(t, 0), room_rain(t + .2, T['C'] - t - .2, .05))),
 # C · CU Bruno's kitchen, Ana asks
 (8.9, 'flash cut + kitchen tick', lambda t: (m.whoosh(t - .05, .25, .15), m.tick(t + .1, False, .1))),
 (11.3, 'the appeal to the TV: double boing + kazoo "huh?"', lambda t: (m.boing(t, .25, .45, 300, 700, .2), m.kazoo(t + .1, ['C5', 'F5'], .15, .14, .2))),
 (12.3, 'long sigh (breath) + deflate', lambda t: (F(bp(noise(.8), 500, 3000) * np.sin(np.pi * tt(.8) / .8) ** 1.5 * .5, t, .1, .25, .05), m.slide_whistle(t + .1, False, .5, .12))),
 (13.1, 'SAD paddle 2: SLAP + HOOK chime', lambda t: (slap(t), sadchime(t + .03))),
 (14.2, 'indoor raincloud 2: plip + rumble + drizzle', lambda t: (plip_cloud(t, 1), room_rain(t + .2, T['D'] - t - .2, .06))),
 # D · DUTCH Sir Alex's study, Darren asks
 (15.4, 'whip + clock tick', lambda t: (m.whip(t - .05, .25), m.tick(t + .1, True, .1))),
 (17.6, 'watch tap-tap', lambda t: (m.tick(t, True, .25), m.tick(t + .14, True, .25))),
 (17.8, 'Fergie-time stopwatch: fast ticking', lambda t: ticks(t, T['fullTime'], .08, .14)),
 (18.8, 'FULL TIME buzzer (music stops dead)', lambda t: (buzzer(t, .65, .45), m.record_scratch(t - .03, .12))),
 (19.1, 'gum bubble stretches', lambda t: bubble_stretch(t, .5, .2)),
 (19.6, 'gum POP', lambda t: (m.pop(t, .45, 700), m.cork(t + .02, .15))),
 (21.3, 'SAD paddle 3 HOOK chime + indoor raincloud 3', lambda t: (sadchime(t - .05), plip_cloud(t + .1, 2), room_rain(t + .3, T['E'] - t - .3, .07))),
 # E · XCU Cantona's loft, Rachida asks
 (22.4, 'leak cut + soft whoosh', lambda t: m.whoosh(t - .05, .3, .12)),
 (24.5, 'COLLAR FLIP: fwip + cool power chord', lambda t: (F(bp(noise(.11), 1500, 7000) * np.sin(np.pi * tt(.11) / .11), t, 0, .35), [put('lead', sq(n, .6, .25), t + .05, .16) for n in (48, 55, 60)])),
 (25.1, 'look at the TV: glint ting', lambda t: m.ding(t, 3136, .12, .3)),
 (25.7, 'SAD paddle 4: SLAP, collar wilts: slide whistle down', lambda t: (slap(t, .5), m.slide_whistle(t + .05, False, .3, .15))),
 (27.5, 'one tear plink + sad trombone + HOOK', lambda t: (m.pop(t, .2, 2200), m.wahwah(t + .05, .14), sadchime(t + .1, .4))),
 (27.9, 'indoor raincloud 4: plip + rumble + rain', lambda t: (plip_cloud(t, 3), room_rain(t + .2, T['F'] - t - .2, .08))),
 # F · WIDE Beckham's home, Victoria asks
 (29.0, 'whip cut', lambda t: m.whip(t - .05, .3)),
 (31.2, 'cushion free kick THWACK + curling whoosh', lambda t: (m.thwack(t, .5, .3), m.whoosh(t + .05, .85, .3, True, -.2))),
 (32.1, 'SAD paddle 5: cushion THUMP + SLAP + HOOK chime', lambda t: (m.thud(t, .35, -.4), slap(t), sadchime(t + .03))),
 (33.9, 'indoor raincloud 5: plip + thunder + rain', lambda t: (plip_cloud(t, 4), room_rain(t + .2, T['G'] - t - .2, .1))),
 # G · LOW Rooney's home, Coleen asks -> burst -> flood
 (35.0, 'flash cut', lambda t: m.whoosh(t - .05, .25, .15)),
 (37.3, 'OVERHEAD KICK with a slipper: whoosh + THWACK', lambda t: (m.whoosh(t - .3, .3, .3, True), m.thwack(t, .6), m.smack(t, .4))),
 (37.8, 'SAD paddle 6: SLAP + HOOK chime', lambda t: (slap(t, .65), sadchime(t + .05, .55))),
 (39.1, 'cloud 6 swells: big rumble', lambda t: thunder(t, 1.0, .3)),
 (39.6, 'THE CLOUD BURSTS: thunder + deluge', lambda t: (thunder(t, 2.4, .7), m.boom(t, .4), m.rain(t, T['H'] - t, .22))),
 (39.7, 'the living room floods: water rush', lambda t: water_rush(t, 1.4, .45)),
 (40.5, 'flood settles: bubbles', lambda t: [m.pop(t + j * .13, .1, 500 + 90 * j, (-.4, .3, 0)[j % 3]) for j in range(6)]),
 # H · DUTCH the Barnes house
 (41.5, 'whip cut', lambda t: m.whip(t - .05, .3)),
 (41.7, 'sunshine: sparkle + birdsong', lambda t: (m.sparkle(t, .8, .15), [m.ding(t + .3 + j * .14, 2600 + 300 * (j % 2), .06, .2) for j in range(4)])),
 (42.1, 'party popper + confetti', lambda t: (m.cork(t, .3), m.sparkle(t + .05, .6, .12))),
 (42.7, 'HAPPY paddle 1: SLAP + HOOK UPSIDE DOWN (major)', lambda t: (slap(t, .55), hapchime(t + .03))),
 (43.1, 'HAPPY paddle 2: SLAP + HOOK UPSIDE DOWN (major)', lambda t: (slap(t, .6), hapchime(t + .03, .6))),
 (44.9, 'laugh', lambda t: m.crowd(t, 'laugh', 1.0, .14, 0)),
 # I · SPLIT the six hugs (NARRATOR 2 window: soft only)
 (46.0, 'leak cut (soft)', lambda t: m.whoosh(t - .05, .3, .08, False)),
 (46.3, 'six hugs: soft cloth, one by one', lambda t: [F(bp(noise(.3), 800, 4000) * np.sin(np.pi * tt(.3) / .3) * .3, t + j * .45, (-.4, .4)[j % 2], .07) for j in range(6)]),
 (49.6, 'the rain stops: last drips + soft sparkle', lambda t: ([m.pop(t + j * .3, .06, 1800 - 200 * j, .2) for j in range(3)], m.sparkle(t + .4, .6, .08))),
 (50.6, 'question: soft whoosh up + HAPPY chime', lambda t: (m.whoosh(t, .3, .14, True), m.sparkle(t + .9, .7, .08))),
]
from narrate import say
# one generic voice per person (never an imitation of anyone's real voice); every question and every answer is spoken
VOICE_LINES = [(T['gAsk'], "Cristiano? Happy... or sad?", 'af_bella', .95, T['tvLook']),
               (T['ronSad'], "Sad.", 'am_michael', .95, T['ronCry']),
               (T['anaAsk'], "Bruno? Happy... or sad?", 'af_nicole', .95, T['appeal']),
               (T['brSad'], "Sad!", 'am_adam', .95, T['cloud2']),
               (T['darAsk'], "Dad? Happy... or sad?", 'bm_lewis', .95, T['watch']),
               (T['fgSad'], "Very sad.", 'bm_daniel', .9, T['cloud3']),
               (T['racAsk'], "Eric? Happy... or sad?", 'af_sky', .95, T['collarUp']),
               (T['ecSad'], "Poetically sad.", 'am_onyx', .9, T['tear']),
               (T['vicAsk'], "David? Happy... or sad?", 'bf_isabella', .95, T['kick']),
               (T['dbSad'], "Really sad.", 'bm_fable', .95, T['cloud5']),
               (T['colAsk'], "Wayne? Happy... or sad?", 'bf_lily', .95, T['bkick']),
               (T['wrSad'], "So sad.", 'am_fenrir', .95, T['cloud6']),
               (T['barnes'], "Happy! Twice.", 'am_liam', 1.0, T['dance'])]
VOICE_END = {v[0]: v[4] - .05 for v in VOICE_LINES}; VOICE_LINES = [v[:4] for v in VOICE_LINES]
NARR = [(T['N1'], 2.55, "Three defeats. So the families asked.", 1.0),
        (T['N2'], T['rainStop'] + .3, "Sad tonight. But at home, they're never alone.", .9)]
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
HITS = [T['fullTime'], T['kick'], T['bkick'], T['burst']] + STICKS + HAPS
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
