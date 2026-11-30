"""Ep50 "The Plank" (Real Madrid 1-2 Alaves, the walk of shame) sound: fully synthesized, timed to the LOCKED `const T` in script_team.md.
HOOK: our own ORCHESTRAL/comic arrangement of Tchaikovsky's "Swan Lake" (Scene, Act II; public domain). The dives are ballet:
oboe + violins play the theme ALONE from frame 0 (motif complete by 1.6 s) and the orchestra SWELLS (string crescendo + timpani roll
+ cymbal) on every Plank fall -> a tiny MUSIC-BOX version through the TV speaker (-7 dB, band-passed) in the video room -> a brisk
training-montage march (flute + violins, horn after-beats, snare) with a choir dip on Jude's slow-mo Plank -> the full Bernabeu tutti
with driving timpani, HARD CUT on BEEP BEEP -> a tense low tremolo drone, a tutti stab on yellow+yellow=RED and a brass "power" flex
-> a slow SAD trombone version in the rain -> a cheeky PIZZICATO version for the slap line-up, an orchestral drum roll and a DEAD STOP
on the whiff -> silence -> the theme in warm B MAJOR for the group laugh -> major music-box tag under the CTA.
Running gag: ONE fixed Plank sample (tree-creak + "TIMBER" whoosh) + ONE fixed THUD, reused on every fall (B1, B3 x3, B4, B7);
Raphinha does it with his mouth (B6). Per-character vox2 voices, wordless; all words are on screen."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst, mtof, lp, hp, bp, adsr
from mix import Desk, reverb_ir
from fx2 import Mix2
from vox2 import crowd as crowd_mix, Voice
from scipy.signal import fftconvolve, lfilter
# ---------- the LOCKED timeline (copy of `const T` in script_team.md; the animation and the sound share this clock)
T = dict(A=0.0, play=0.05, def_=0.4, shadow=0.7, touch=0.9, tip=1.0, land=1.5, roll=[1.6, 1.8, 2.0], clutch=2.15, whistle=2.3, pen=2.4, pause=2.6,
         B=2.8, reveal=2.8, revealEnd=3.15, pointer=3.2, lean=3.4, line1=3.55, line2=4.0, shrug=4.15, wink=4.3, nod=[4.45, 4.55, 4.65], notes=4.7,
         C=5.0, mb=5.1, feather=5.3, fall1=5.4, flop1=5.62, card1=5.75, vini=6.05, torch=6.18, fall2=6.35, flop2=6.57, card2=6.7, jude=6.95, point=7.1, fall3=7.25, flop3=7.55, bounce=7.7, card3=7.75, kiss=7.85, star=8.1,
         D=8.4, run=8.5, def2=8.85, stop=9.2, gap=9.3, fall4=9.6, flop4=10.6, whistle2=10.95, wink2=11.3, kiss2=11.5, beep=11.9, cup=12.0, uhoh=12.25, sweat=12.45,
         E=12.8, screen=12.95, wm=13.15, frz=13.5, circle=13.6, ruler=13.9, contact=14.2, shake=14.6, erase=15.0, y1=15.45, y2=15.7, red=15.95, flex=16.05, jaw=16.3, starOff=16.5,
         F=16.8, trudge=16.9, yamal=17.2, raph=17.6, flop5=17.95, fingers=18.3, table=18.5, sign=18.9, haha=19.2, zap=19.4,
         G=19.8, lineup=19.9, tick=20.2, mou=20.4, slap1=21.05, mbap=21.5, slap2=21.85, vini2=22.2, jump=22.75, whiff=22.9, spin=23.0, fallV=23.4, cutout=23.6, freeze=23.9,
         H=24.4, snort=24.5, laugh=24.7, lift=25.1, pat=25.6, hug=25.9, bounce2=[26.0, 26.3, 26.6], tv=26.7, ask=26.9,
         CTA=27.4, END=29.8)   # (`def` is a Python keyword, so it is `def_` here; same time 0.5)
D = T['END']
N = int(D * SR); m = Mix2(D, ep=50); r = np.random.default_rng(5050)
CR = np.zeros((N, 2))                                   # crowd bus (Bernabeu roar, "awww") in its own room
SILENT = [T['beep'], T['whiff'], T['freeze']]           # hard "cut to silence" points (every tail chopped, reverb too)
CUTS = SILENT + [T['G']]                                # reverb segments also stop where the music drops out

def tt(dur): return np.arange(max(1, int(dur * SR))) / SR
def fade(n, a=.005, rr=.03): e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(rr * SR))); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def saw(f): ph = np.cumsum(f) / SR; return 2 * (ph % 1) - 1
def sine(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def gl(f0, f1, d, c=1.0): return f0 + (f1 - f0) * np.linspace(0, 1, len(tt(d))) ** c
def noise(dur): return r.standard_normal(len(tt(dur)))

# ================= THE HOOK: "Swan Lake" (Tchaikovsky, public domain), our own orchestral/comic arrangement + synthesis, B minor =================
I = Inst(np.random.default_rng(5050))
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}   # drums = orchestral percussion (timpani, cymbals, snare, bass drum)
def put(k, x, t, g=1.0):
    i = int(t * SR); x = np.asarray(x) * g
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if i < N and n > 0: stems[k][i:i + n] += x[:n]
# the theme in EIGHTHS: F#----- B C# D E | F#.. D F#.. D | F#.. B D B G D | B------- (4 bars, loops)
SW = [(78, 4), (71, 1), (73, 1), (74, 1), (76, 1), (78, 3), (74, 1), (78, 3), (74, 1), (78, 3), (71, 1), (74, 1), (71, 1), (67, 1), (74, 1), (71, 8)]
SW_E = np.cumsum([0] + [u for _, u in SW])               # eighth offset of each note
MAJOR = {74: 75, 67: 68, 62: 63}                          # D -> D#, G -> G#: the same theme in B MAJOR (group laugh, CTA)
# harmony per half-bar (4 eighths): (bass, triad)
CH_MIN = [(35, (59, 62, 66)), (35, (59, 62, 66)), (38, (57, 62, 66)), (35, (59, 62, 66)), (35, (59, 62, 66)), (43, (59, 62, 67)), (40, (59, 64, 67)), (35, (59, 62, 66))]
CH_MAJ = [(35, (59, 63, 66)), (35, (59, 63, 66)), (39, (58, 63, 66)), (35, (59, 63, 66)), (35, (59, 63, 66)), (44, (59, 63, 68)), (40, (59, 64, 68)), (35, (59, 63, 66))]
# --- orchestral voices (all synthesized)
def ens(note, d, n=5, det=.006, vib=.006, att=.03, rel=.08, cut=3800, trem=0.0):
    k = tt(d); f = mtof(note); vb = 1 + vib * np.sin(2 * np.pi * 5.3 * k) * np.minimum(1, k * 3); x = 0
    for j in range(n): x = x + saw(np.full(len(k), f * (1 + det * (j - (n - 1) / 2) / max(1, (n - 1) / 2))) * vb)
    x = lp(x / n, cut) * adsr(len(k), att, .1, .85, rel)
    if trem: x = x * (.55 + .45 * np.abs(np.sin(2 * np.pi * trem * k)))
    return x
def violins(n, d, trem=0): return ens(n, d, 6, .007, .007, .025, .07, 4200, trem)
def cellos(n, d, trem=0): return ens(n, d, 4, .005, .005, .05, .12, 1800, trem) * 1.2
def basses(n, d): k = tt(d); return (ens(n, d, 3, .004, .003, .06, .12, 700) + .5 * np.sin(2 * np.pi * mtof(n) * k) * adsr(len(k), .05, .1, .9, .1)) * 1.3
def oboe(n, d):
    k = tt(d); f = mtof(n) * (1 + .008 * np.sin(2 * np.pi * 5.6 * k) * np.minimum(1, k * 4)); x = saw(f)
    return (bp(x, 900, 1600) * 1.0 + bp(x, 2400, 3600) * .5 + lp(x, 700) * .25) * adsr(len(k), .025, .06, .85, .05) * 1.4
def flute(n, d): return I.lead(n, d, 'flute', .01) * 1.3
def horn(n, d): k = tt(d); x = saw(np.full(len(k), mtof(n))) + saw(np.full(len(k), mtof(n) * 1.003)); return lp(x, 1100) * adsr(len(k), .05, .1, .85, .1) * .5
def trombone(n, d, droop=.0):
    k = tt(d); f = mtof(n) * (1 - droop * (k / d) ** 2) * (1 + .01 * np.sin(2 * np.pi * 5 * k) * np.minimum(1, k * 2)); x = saw(f)
    return lp(x, 1500) * adsr(len(k), .05, .1, .85, .12) * .55
def pizz(n, d=.35): k = tt(d + .2); return I.pluck(n, d + .2, .45) * np.exp(-k * 7)
def mbox(n, d=.7): k = tt(d); f = mtof(n); return (np.sin(2 * np.pi * f * k) + .35 * np.sin(2 * np.pi * f * 4.02 * k) * np.exp(-k * 6) + .12 * np.sin(2 * np.pi * f * 2 * k)) * np.exp(-k * 4) * fade(len(k), .002, .05) * .5
def harp(n, d=.9): return I.pluck(n, d, .65) * .8
def timp(note, d=1.1): k = tt(d); f = mtof(note) * (1 + .08 * np.exp(-k * 30)); return (sine(f) + .4 * sine(f * 1.5) * np.exp(-k * 5)) * np.exp(-k * 3.5) + .25 * lp(np.random.default_rng(int(note)).standard_normal(len(k)), 400) * np.exp(-k * 25)
def bdrum(d=.8): k = tt(d); return sine(gl(60, 38, d)) * np.exp(-k * 5) + .3 * lp(np.random.default_rng(3).standard_normal(len(k)), 250) * np.exp(-k * 18)
def choir(notes, d):
    k = tt(d); x = sum(saw(np.full(len(k), mtof(n)) * (1 + .003 * np.sin(2 * np.pi * (5 + j) * k))) for j, n in enumerate(notes))
    return (bp(x, 500, 900) * .8 + bp(x, 1000, 1400) * .5 + bp(x, 2400, 3000) * .2) * adsr(len(k), .25, .1, .9, .3) * .5
INST = {'oboe': oboe, 'violins': violins, 'flute': flute, 'horn': horn, 'trombone': lambda n, d: trombone(n, d, .0), 'pizz': lambda n, d: pizz(n, d),
        'mbox': lambda n, d: mbox(n, max(.5, d * 1.6)), 'cellos': cellos, 'harp': lambda n, d: harp(n, max(.6, d * 2))}
def melody(t0, t1, s8, inst='violins', g=.5, k='lead', tr=0, oct=0, i0=0, major=False, legato=.95):
    t, i = t0, i0
    while t < t1 - 1e-6:
        n, u = SW[i % len(SW)]; n = (MAJOR.get(n, n) if major else n) + tr + 12 * oct; d = min(u * s8, t1 - t) * legato
        put(k, INST[inst](n, d), t, g); t += u * s8; i += 1
    return i
def harmony(t0, t1, s8, style='pad', g=.3, major=False, e0=0, tr=0):
    """style: pad (sustained strings) | after (horn after-beats) | pizz (pizz bass on quarters) | trem (tremolo) | waltz (bass + two chords)"""
    CH = CH_MAJ if major else CH_MIN; t, e = t0, e0
    while t < t1 - 1e-6:
        bass, tri = CH[(e // 4) % 8]; d = min(4 * s8, t1 - t)
        if style == 'pad': [put('chords', ens(n + tr, d * 1.02, 4, .006, .005, .08, .15, 2600), t, g * .5) for n in tri]; put('bass', cellos(bass + 12 + tr, d * 1.02), t, g * .6)
        if style == 'trem': [put('chords', violins(n + tr, d, 11), t, g * .45) for n in tri]; put('bass', basses(bass + tr, d), t, g * .6)
        if style == 'after':
            put('bass', pizz(bass + 12 + tr, s8 * 1.5) * 1.4, t, g); put('bass', pizz(bass + 19 + tr, s8 * 1.5) * 1.2, t + 2 * s8, g * .8)
            for o in (1, 3): [put('chords', horn(n + tr - 12, s8 * .7), t + o * s8, g * .5) for n in tri]
        if style == 'pizz':
            put('bass', pizz(bass + 12 + tr, s8 * 1.6) * 1.5, t, g); put('chords', sum(pizz(n + tr - 12, s8) for n in tri) * .5, t + 2 * s8, g * .7)
        if style == 'waltz':
            put('bass', basses(bass + 12 + tr, s8 * 1.5), t, g * .8); [put('chords', ens(n + tr, s8 * .8, 4, .006, .004, .02, .06, 3000), t + o * s8, g * .35) for n in tri for o in (2,)]
        t += 4 * s8; e += 4
def swell(t0, t1, g=.6, note=59, step=.045):  # the PLANK SWELL: strings crescendo + timpani roll into the landing, cymbal + bass drum on impact
    d = t1 - t0 + .05; k = tt(d); e = (k / d) ** 1.5
    for n in (note, note + 7, note + 12, note + 19): put('chords', violins(n, d) * (.15 + e), t0, g * .35)
    for j in range(int((t1 - t0) / step)): put('drums', timp(47, .3) * .35, t0 + j * step, g * (.15 + .7 * j * step / (t1 - t0)))
    put('drums', I.crash(1.6) * .9, t1, g); put('drums', bdrum(), t1, g * .9); put('drums', timp(35, 1.2), t1, g * .9)
def stab(t, chord=(59, 62, 66, 71), g=.6, crash=True, bass=35):  # orchestral tutti hit
    for n in chord: put('chords', violins(n, .4) + horn(n - 12, .4), t, g * .3)
    put('bass', basses(bass + 12, .45), t, g * .7); put('drums', timp(bass + 12, 1.0), t, g * .8)
    if crash: put('drums', I.crash(1.4), t, g * .6); put('drums', bdrum(), t, g * .6)
def snare_roll(t0, t1, g0=.08, g1=.6, step=.035):
    t = t0
    while t < t1 - 1e-3: put('drums', I.snare(.08, 1.2), t, g0 + (g1 - g0) * (t - t0) / (t1 - t0)); t += step

# ---- B1 0-2.8 (XCU, the tape): the theme ALONE on oboe + violins (clean, motif done by 1.6 s); harp + soft strings under; SWELL on the Plank
melody(0.0, T['B'], .1, 'oboe', .9); melody(0.0, T['B'], .1, 'violins', .35, 'chords', oct=-1)
harmony(0.0, T['B'], .1, 'pad', .18)
for j, n in enumerate((47, 54, 59, 62, 66, 71)): put('chords', harp(n), .02 + j * .05, .25)
swell(T['tip'], T['land'], .75); stab(T['pen'], (59, 62, 66, 71), .45, crash=False)
# ---- B2 2.8-5.0 (video room): a tiny MUSIC-BOX Swan Lake from the TV speaker (band-passed below), pizz bass ticks
melody(T['B'], T['C'], .1, 'mbox', .8); melody(T['B'], T['C'], .2, 'pizz', .25, 'bass', oct=-2)
# ---- B3 5.0-8.4 (training): brisk march (faster): violins + flute up top, horn after-beats, snare; a SWELL on each Plank, choir dip on Jude's
s3 = .085
melody(T['C'], T['D'], s3, 'violins', .55); melody(T['C'], T['D'], s3, 'flute', .35, 'chords', oct=1)
harmony(T['C'], T['D'], s3, 'after', .55)
for j in range(int((T['D'] - T['C']) / (2 * s3))):
    tq = T['C'] + j * 2 * s3; put('drums', I.snare(.1, .9), tq + s3, .14 if j % 2 else .1)
    if j % 4 == 0: put('drums', timp(47, .6), tq, .35)
for a, b in ((T['fall1'], T['flop1']), (T['fall2'], T['flop2'])): swell(a, b, .55)
swell(T['fall3'] - .05, T['flop3'], .8, 54); put('chords', choir((71, 74, 78, 83), .8), T['fall3'] - .1, .9)   # angelic "aaah" on the slow-mo
stab(T['star'], (59, 63, 66, 71), .35, crash=False, bass=35)    # a bright B MAJOR chord for the gold star
# ---- B4 8.4-11.9 (Bernabeu): FULL TUTTI run-in -> the boot STOPS SHORT (orchestra halts on a held question chord) -> SLOW-MO x0.4 Plank:
#      the theme at 0.4x speed an octave down + a slowed-down swell into the THUD -> penalty stab, tutti again -> HARD CUT on BEEP BEEP (11.9)
s4 = .09
melody(T['D'], T['stop'], s4, 'violins', .6); melody(T['D'], T['stop'], s4, 'horn', .6, 'chords', oct=-1); melody(T['D'], T['stop'], s4, 'flute', .3, 'chords', oct=1)
harmony(T['D'], T['stop'], s4, 'trem', .45)
for j in range(int((T['stop'] - T['D']) / s4)): put('drums', timp(47 if (j // 4) % 2 == 0 else 42, .4), T['D'] + j * s4, .32 if j % 2 == 0 else .18)
stab(T['D'], (59, 62, 66, 71), .55)
put('chords', sum(violins(n, T['fall4'] - T['stop'] + .1, 12) for n in (66, 71, 73)) * .5, T['stop'], .35)       # held "?" (F#sus4 tremolo)
put('bass', pizz(42, .3) * 1.4, T['stop'], .6); put('chords', pizz(78, .3), T['gap'], .5)
s_slow = s4 / .4                                                                                                     # x0.4 slow motion
melody(T['fall4'], T['flop4'], s_slow, 'cellos', .8, 'lead', oct=-1); melody(T['fall4'], T['flop4'], s_slow, 'horn', .45, 'chords', oct=-1)
put('bass', basses(35, T['flop4'] - T['fall4']), T['fall4'], .5)
swell(T['fall4'], T['flop4'], .9, 47, step=.11)
stab(T['whistle2'], (59, 62, 66, 71, 78), .6)
melody(T['whistle2'] + .05, T['beep'], s4, 'violins', .6); melody(T['whistle2'] + .05, T['beep'], s4, 'horn', .55, 'chords', oct=-1)
harmony(T['whistle2'] + .05, T['beep'], s4, 'trem', .45)
for j in range(int((T['beep'] - T['whistle2']) / s4)): put('drums', timp(47 if (j // 4) % 2 == 0 else 42, .4), T['whistle2'] + .05 + j * s4, .32 if j % 2 == 0 else .18)
# ---- B5 12.8-16.8 (VAR): x0.25 replay = the theme crawling at quarter speed on low cellos (deep, slowed) -> FREEZE: high string tension, low drone,
#      timpani heartbeat; stingers on circle / CONTACT? / "nope"; pizz stabs on the yellows, tutti stab on RED, brass "power" flex
melody(T['screen'], T['frz'], s4 / .25, 'cellos', .7, 'lead', oct=-1); put('bass', basses(35, T['frz'] - T['screen'] + .05), T['screen'], .5)
dz = T['red'] - T['frz']
put('bass', basses(35, dz) * fade(int(dz * SR), .2, .05), T['frz'], .7); put('bass', cellos(48, dz, 9) * .7, T['frz'], .5)
put('chords', violins(83, dz, 13) * .5 + violins(84, dz, 13) * .4, T['frz'], .25)
for j in range(int(dz / .45)): put('drums', timp(35, .5), T['frz'] + .1 + j * .45, .3 + .04 * j)
put('chords', sum(pizz(n, .3) for n in (71, 78, 83)) * .6, T['circle'], .5)                                          # circle "plink"
for n in (59, 65, 70): put('chords', horn(n, .6) * 1.2, T['contact'], .45)                                          # CONTACT? (dissonant question)
put('drums', timp(42, .8), T['contact'], .5)
for o, n in ((0, 47), (.18, 42)): put('bass', pizz(n, .3) * 1.5, T['shake'] + o, .7)                                 # "nope." (two pizz notes down)
for tq in (T['y1'], T['y2']): put('bass', pizz(35, .3) * 1.5, tq, .7); put('chords', pizz(66, .3), tq, .4)
stab(T['red'], (59, 62, 65, 71), .8)                                                                                 # diminished-ish shock
for n in (47, 54, 59, 66): put('chords', horn(n, .7) * 1.3 + trombone(n - 12, .7) * .8, T['flex'], .5)           # the brass "POWER" chord
for j in range(6): put('drums', timp(35, .3) * .4, T['flex'] + j * .04, .5)
put('chords', cellos(47, 16.8 - 16.4, 0) * .6, 16.4, .3)
# ---- B6 16.8-19.8 (tunnel): the SAD version: slow trombone (an octave down, drooping), mournful cellos, harp drops in the rain
melody(T['F'] + .1, T['G'], .17, 'trombone', .75, oct=-1); harmony(T['F'] + .1, T['G'], .17, 'pad', .3)
for j, n in enumerate((83, 78, 74, 71, 66)): put('chords', harp(n), 18.4 + j * .12, .12)
# ---- B7 19.8-22.9 (slap line-up): the CHEEKY PIZZICATO version (tiptoe), a pause before slap 1, stabs on the slaps; drum roll; DEAD STOP on the whiff
melody(T['lineup'], 20.95, .12, 'pizz', 1.0, legato=.5); harmony(T['lineup'], 20.95, .12, 'pizz', .5)
stab(T['slap1'], (59, 62, 66), .45, crash=False)
melody(21.15, 21.8, .09, 'pizz', 1.0, i0=5, legato=.5); harmony(21.15, 21.8, .09, 'pizz', .5, e0=8)
stab(T['slap2'], (59, 62, 66, 71), .6, crash=True)
melody(21.95, T['vini2'], .075, 'pizz', 1.0, i0=10, legato=.5)
snare_roll(T['vini2'], T['whiff'], .1, .7); [put('drums', timp(47, .25) * .3, T['vini2'] + j * .05, .12 + .5 * j / 14) for j in range(14)]
put('chords', violins(71, T['whiff'] - T['vini2'], 12) * np.linspace(.2, 1.2, len(tt(T['whiff'] - T['vini2']))), T['vini2'], .35)
put('chords', violins(78, T['whiff'] - T['vini2'], 12) * np.linspace(.1, 1.0, len(tt(T['whiff'] - T['vini2']))), T['vini2'], .25)
# (22.9-24.7 music OUT: whiff, cricket, the accidental Plank, the freeze)
# ---- B8 24.7-27.4 (group laugh): the theme in warm B MAJOR: violins + horns, harp gliss, full strings, timpani; hops get accents
for j, n in enumerate((47, 51, 54, 59, 63, 66, 71, 75, 78)): put('chords', harp(n), T['laugh'] - .1 + j * .03, .3)
put('drums', I.crash(1.8), T['laugh'], .45); put('drums', timp(35, 1.2), T['laugh'], .7)
melody(T['laugh'], T['CTA'], .1, 'violins', .6, major=True); melody(T['laugh'], T['CTA'], .1, 'horn', .5, 'chords', oct=-1, major=True)
harmony(T['laugh'], T['CTA'], .1, 'waltz', .5, major=True)
for h in T['bounce2']: put('drums', timp(47, .5), h, .5); put('bass', pizz(35, .3) * 1.5, h, .6)
# CTA 27.4: tutti B MAJOR button, then the theme TAG on music box + pizz (major, loopable from the top)
for n in (47, 59, 63, 66, 71): put('chords', violins(n, .7) + horn(n - 12, .7), T['CTA'], .3)
put('drums', timp(35, 1.2), T['CTA'], .6); put('drums', I.crash(1.4), T['CTA'], .3)
melody(T['CTA'] + .3, D - .05, .1, 'mbox', .9, major=True); melody(T['CTA'] + .3, D - .05, .2, 'pizz', .3, 'bass', oct=-2, major=True)
harmony(T['CTA'] + .3, D - .05, .1, 'pad', .15, major=True)

# VHS warble on the tape (B1 only): a slow wow on the music (time-varying delay, ~0.6 % pitch wobble), cross-faded out by 3.2 s
def wow(x, t0, t1, depth=.0013, rate=.75):
    i0, i1 = int(t0 * SR), int(t1 * SR); k = np.arange(i1 - i0); dly = depth * SR * (1 + np.sin(2 * np.pi * rate * k / SR - np.pi / 2))
    src = np.clip(i0 + k - dly, 0, len(x) - 1); y = np.interp(src, np.arange(len(x)), x); xf = np.clip((i1 - i0 - k) / (.15 * SR), 0, 1)
    x = x.copy(); x[i0:i1] = y * xf + x[i0:i1] * (1 - xf); return x
for k_ in stems: stems[k_] = wow(stems[k_], 0, T['B'])

# ---------- music dynamics: the contrast plan (dB, applied AFTER the bus compressors so it survives)
ENV = [(0, -1), (.95, -1), (1.5, 1.5), (2.0, -1), (2.75, -1), (2.85, -9), (4.95, -9), (5.05, -1), (5.4, -1), (5.62, .5), (5.9, -1), (6.57, .5), (6.8, -1),
       (7.2, -1), (7.27, -9), (7.5, -9), (7.56, 1), (7.9, -1), (8.35, -1), (8.42, 3), (9.18, 3), (9.22, -6), (9.55, -6), (9.6, -3), (10.55, 3), (10.65, 4), (10.9, 1),
       (10.95, 3), (11.88, 3), (11.9, -80), (12.78, -80), (12.8, -12), (13.45, -10), (13.5, -6), (13.6, -12), (15.9, -7), (15.95, 1), (16.4, 0), (16.6, -10),
       (16.78, -10), (16.85, -7), (19.75, -8), (19.8, -80), (19.88, -80), (19.9, -5), (20.95, -6), (21.05, -4), (21.85, -3),
       (22.2, -8), (22.88, -1), (22.9, -80), (24.68, -80), (24.7, 4), (25.5, 3), (26.65, 2), (26.75, -3), (27.38, -3), (27.4, -1), (27.8, -4), (D - .15, -4), (D, -80)]
def env_curve(pts):
    k = np.arange(int((D + .5) * SR) + 10) / SR; db = np.interp(k, [p[0] for p in pts], [p[1] for p in pts]); return np.where(db <= -79, 0, 10 ** (db / 20))

class Desk50(Desk):  # Desk + post-compressor music envelope + reverb chopped at the hard cuts (so "silence" really is silent)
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
desk = Desk50(D)
MENV = env_curve(ENV)
desk.add_stems(stems); desk.b['music'] *= 2.0; desk.b['drums'] *= .55; desk.b['bass'] *= .6    # melody up front: Swan Lake must read on a phone speaker
def filt(bus, t0, t1, fn):  # apply a filter to a music bus inside a window (40 ms crossfades)
    x = desk.b[bus]; y = fn(x); k = np.arange(x.shape[1]) / SR
    msk = np.clip(np.minimum((k - t0) / .04, (t1 - k) / .04), 0, 1); desk.b[bus] = x * (1 - msk) + y * msk
for b_ in ('music', 'drums', 'bass'): filt(b_, T['B'] + .03, T['C'], lambda x: bp(x, 350, 3200) * 1.6)   # "TV speaker"
for b_ in ('music', 'drums'): filt(b_, T['fall3'], T['flop3'] + .05, lambda x: lp(x, 900))                # slow-mo underwater dip
for b_ in ('music', 'drums', 'bass'): filt(b_, T['screen'], T['frz'], lambda x: lp(x, 1300))                # the x0.25 replay through the monitor

# ================= SFX =================
def F(x, t, pan=0, g=1.0): m.put(m.fx, x, t, g, pan)
def put_crowd(x, t, g=.3, pan=0, lpf=None):
    if lpf: x = lp(x, lpf)
    m.put(CR, x, t, g, pan)
def crowd_voices(t, d, vowel='o', p0=.95, p1=1.25, n=18, g=.3, seed=0, pan=0, lpf=None):
    q = np.random.default_rng(seed); out = np.zeros(int((d + .5) * SR))
    for j in range(n):
        v = Voice(['generic_m', 'generic_f', 'big', 'generic_m'][j % 4], ep=50, var=seed * 50 + j); o = int(q.uniform(0, .12) * SR)
        x = v.syl(vowel, d * q.uniform(.75, 1.0), p0 * q.uniform(.95, 1.05), p1 * q.uniform(.95, 1.05), 1.0, breath=.25); mm = min(len(x), len(out) - o); out[o:o + mm] += x[:mm] * q.uniform(.4, .8)
    out += lp(bp(q.standard_normal(len(out)), 200, 2500), 1500) * .3 * fade(len(out), .2, .4)
    put_crowd(out / (np.abs(out).max() + 1e-9), t, g, pan, lpf)
def roar(t, g=.5, d=2.0, seed=0): put_crowd(crowd_mix('cheer', d, n=26, seed=seed), t, g, 0); m.crowd(t, d, g * .35)
def plink(t, f=2093, g=.25, pan=.3): k = tt(.5); F((np.sin(2 * np.pi * f * k) + .3 * np.sin(2 * np.pi * f * 4.02 * k)) * np.exp(-k * 7) * g, t, pan)
def beep(t, f=1000, d=.07, g=.12, pan=0, sq=True): k = tt(d); x = np.sign(np.sin(2 * np.pi * f * k)) if sq else np.sin(2 * np.pi * f * k); F(x * fade(len(k), .003, .01) * g, t, pan)
def hiss(t, d=.4, g=.2, lo=3500, pan=0): k = tt(d); F(hp(noise(d), lo) * fade(len(k), .01, d * .6) * g, t, pan)
def squeak_rubber(t, d=.25, f0=700, f1=900, g=.3, pan=0):
    k = tt(d); x = np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, len(k)) * (1 + .04 * np.sin(2 * np.pi * 37 * k))) / SR) * (1 + .5 * np.sign(np.sin(2 * np.pi * 45 * k)))
    F(bp(x, 400, 5000) * fade(len(k), .01, .05) * g, t, pan)
def ref_whistle(t, d=.38, g=.3, pan=.4, lofi=False):
    k = tt(d); x = np.sin(2 * np.pi * 2900 * k + 2 * np.sin(2 * np.pi * 28 * k)) * (.65 + .35 * np.sin(2 * np.pi * 28 * k)) * fade(len(k), .01, .05)
    if lofi: x = bp(np.round(x * 6) / 6, 800, 3500)
    F(x * g, t, pan)
def squelch(t, g=.3, f=300, pan=-.1): k = tt(.22); F((lp(noise(.22), 1800) * (1 + np.sin(2 * np.pi * 35 * k)) * .5 + .5 * sine(gl(f, f * .5, .22))) * fade(len(k), .005, .08) * g, t, pan)
def boop(t, g=.3, f0=950, f1=620, pan=.2): k = tt(.09); F(sine(gl(f0, f1, .09)) * fade(len(k), .003, .04) * g, t, pan)
def chalk(t, d=.12, g=.16): k = tt(d); F((sine(3600 * (1 + .05 * np.sin(2 * np.pi * 31 * k)) + 300 * noise(d)) * .6 + .5 * bp(noise(d), 2500, 7000)) * fade(len(k), .005, .02) * g, t, .25)
def echo(x, taps=((.11, .45), (.23, .3), (.37, .18))):  # tunnel slap-back echo (fixed taps)
    out = np.zeros(len(x) + int(.5 * SR)); out[:len(x)] += x
    for d_, a in taps: i = int(d_ * SR); out[i:i + len(x)] += lp(x, 2500) * a
    return out
# --- the VHS tape
def tape_hiss(t, d, g=.05): k = tt(d); F((hp(noise(d), 4500) * .6 + np.sin(2 * np.pi * 60 * k) * .25 + .15 * np.sin(2 * np.pi * 15734 * k)) * fade(len(k), .05, .1) * g, t, 0)
def tracking(t, d=.18, g=.25):  # VHS tracking wobble: a noisy band + a pitch-wobbling hum
    k = tt(d); x = bp(noise(d), 1200, 6000) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 23 * k))) + .6 * sine(400 * (1 + .25 * np.sin(2 * np.pi * 9 * k)))
    F(x * fade(len(k), .005, .05) * g, t, .1)
def vcr_clunk(t, g=.3): m.thud(t, g * .7, -.2); m.tick(t + .02, False, g); F(sine(gl(80, 160, .3)) * fade(len(tt(.3)), .05, .1) * g * .3, t + .05, -.2)   # PLAY: clunk + motor spin-up
def tape_pause(t, g=.3): m.tick(t, False, g); m.tick(t + .06, True, g * .9); tracking(t + .02, .1, g * .6)   # "kh-chk"
# --- THE PLANK sample (fixed waveforms, reused on every fall so the ear learns it)
def resonator(x, f, q=30): w = 2 * np.pi * f / SR; rr = np.exp(-w / (2 * q)); return lfilter([1 - rr], [1, -2 * rr * np.cos(w), rr * rr], x)
def make_creak(d=.55):  # tree-creak: friction stick-slip impulses (rate rising 22->95 Hz) through wood modes, + "TIMBER" whoosh into the fall
    q = np.random.default_rng(50); k = tt(d); rate = 22 + 73 * (k / d) ** 1.4; ph = np.cumsum(rate) / SR
    imp = (np.diff(np.floor(ph), prepend=0) > 0) * q.uniform(.5, 1.0, len(k)); imp = imp * (.4 + .6 * k / d)
    x = resonator(imp, 210, 25) + .8 * resonator(imp, 470, 30) + .5 * resonator(imp, 1150, 35) + .25 * resonator(imp, 2300, 40)
    x = x / (np.abs(x).max() + 1e-9)
    wh = q.standard_normal(len(k)); y = np.zeros(len(k)); seg = len(k) // 10
    for j in range(10): f = 2600 - 2000 * j / 10; y[j * seg:(j + 1) * seg] = bp(wh[j * seg:(j + 1) * seg], f * .6, f * 1.3)
    y = y * (k / d) ** 2.5 * .8
    return (x * .9 + y) * fade(len(k), .01, .02)
def make_thud(d=.6):  # the landing: deep body THUD + wooden THOCK
    q = np.random.default_rng(51); k = tt(d); click = np.zeros(len(k)); click[0] = 1
    wood = resonator(click, 190, 12) + .6 * resonator(click, 520, 15); wood /= np.abs(wood).max() + 1e-9
    x = sine(gl(115, 42, d, .4)) * np.exp(-k * 7) + .5 * lp(q.standard_normal(len(k)), 350) * np.exp(-k * 22) + .7 * wood * np.exp(-k * 18)
    return x / np.abs(x).max() * fade(len(k), .001, .05)
CREAK, THUD = make_creak(), make_thud()
def resamp(x, rate): return x if rate == 1 else np.interp(np.arange(0, len(x) - 1, rate), np.arange(len(x)), x)
def plank(tip, land, g=.7, pan=0, thud_rate=1.0, thud_g=None, rate=None):  # rate < 1 = slow motion (slower, deeper creak)
    L = land - tip; rate = rate or min(1.5, max(1.0, len(CREAK) / SR / L)); c = resamp(CREAK, rate); n = int(L * SR)
    c = c[-n:] if len(c) > n else c; F(c * g, land - len(c) / SR, pan); F(resamp(THUD, thud_rate) * (thud_g or g), land, pan)
def mattress(t, g=.4, d=.35): k = tt(d); F(lp(noise(d), 450) * np.sin(np.pi * k / d) ** .6 * np.exp(-k * 4) * g, t, 0); F(hp(noise(.5), 2500) * fade(len(tt(.5)), .05, .4) * g * .15, t + .05, .3)   # PFUMP + dust
def fwump(t, g=.3, f=180, pan=0): k = tt(.2); F((lp(noise(.2), 600) * np.exp(-k * 14) + .6 * sine(gl(f, f * .6, .2)) * np.exp(-k * 12)) * g, t, pan)
# --- the cardboard ref
def spring_boing(t, g=.4, pan=.6): m.boing(t, g, .45, 160, 520, pan); k = tt(.6); F(sine(260 * (1 + .35 * np.sin(2 * np.pi * 16 * k) * np.exp(-k * 5))) * np.exp(-k * 5) * g * .5, t, pan)
def flip_card(t, g=.25, pan=.6): [F(bp(noise(.03), 1200, 5000) * np.exp(-tt(.03) * 90) * g, t + j * .045, pan) for j in range(3)]; m.whoosh(t, .14, g * .6, True, pan)
def cardboard(t, g=.45, dd=1, pan=.6):
    spring_boing(t, g, pan); flip_card(t + .08, g * .7, pan)
    for j in range(dd): m.ding(t + .18 + j * .14, 2093 * (1.26 if j else 1), .28, pan)
# --- impacts / slaps family (escalating)
def slap(t, g=.8, pan=0, big=False):
    m.smack(t, g, pan); F(hp(noise(.025), 3000) * np.exp(-tt(.025) * 120) * g * (1.2 if big else .9), t, pan)
    if big: m.thump(t, g * .6); F(lp(noise(.12), 900) * np.exp(-tt(.12) * 30) * g * .6, t, pan)
def whirr(t, d=.35, g=.3, turns=1, pan=0):  # head-spin "whirrrr": FM whirl whose rate follows the turns
    k = tt(d); f = 700 + 500 * np.sin(2 * np.pi * (3 * turns / d * .35) * k); F(sine(f) * fade(len(k), .01, .08) * g * .5, t, pan); m.whoosh(t, d, g * .7, True, pan)
def cuckoo(t, g=.25): [F(sine(np.full(len(tt(.16)), f)) * fade(len(tt(.16)), .01, .06) * g, t + o, .3) for f, o in ((784, 0), (622, .2))]
def pistol(t, g=.6): F(hp(noise(.05), 1200) * np.exp(-tt(.05) * 70) * g, t, .1); F(lp(noise(.5), 500) * np.exp(-tt(.5) * 9) * g * .6, t, .1); m.thump(t, g * .3)
def knuckles(t, g=.3): [F(bp(noise(.02), 1500, 6000) * np.exp(-tt(.02) * 160) * g * (1.2 if j == 2 else 1), t + j * .09, .5) for j in range(3)]
def cricket(t, g=.12): [F(np.sin(2 * np.pi * 4600 * tt(.07)) * (.5 + .5 * np.sin(2 * np.pi * 55 * tt(.07))) * fade(len(tt(.07)), .005, .02) * g, t + j * .11, .7) for j in range(3)]
def top_spin(t, d=.4, g=.25, pan=.6): k = tt(d); F(bp(saw(gl(140, 90, d)) * (.5 + .5 * np.sin(2 * np.pi * 26 * k)), 200, 3000) * fade(len(k), .02, .12) * g, t, pan)
def pat(t, g=.35): k = tt(.05); F(lp(noise(.05), 1500) * np.exp(-k * 80) * g, t, 0); F(sine(np.full(len(k), 300.0)) * np.exp(-k * 60) * g * .4, t, 0)
# --- misc foley
def feather(t, d=.3, g=.2): k = tt(d); F(bp(noise(d), 3000, 9000) * (.6 + .4 * np.sin(2 * np.pi * 14 * k)) * np.sin(np.pi * k / d) * g, t, -.4)
def shadow_slide(t, d=.25, g=.2): k = tt(d); F((lp(noise(d), 1200) * .7 + .3 * sine(gl(500, 260, d))) * np.sin(np.pi * k / d) * g, t, .2)
def pointer_tok(t, g=.25): [(m.tick(t + j * .12, True, g), F(sine(np.full(len(tt(.05)), 2400.0)) * np.exp(-tt(.05) * 60) * g * .3, t + j * .12, .3)) for j in range(2)]
def glass_bloop(t, g=.3): k = tt(.35); F(sine(gl(260, 900, .35) * (1 + .12 * np.sin(2 * np.pi * 16 * k))) * np.exp(-k * 6) * g, t, .3)
def scribble(t, d=.45, g=.14): k = tt(d); F(bp(noise(d), 2000, 6000) * (.3 + .7 * (np.sin(2 * np.pi * 11 * k) > 0)) * fade(len(k), .01, .05) * g, t, .1)
def popcorn(t, g=.15): q = np.random.default_rng(55); [m.pop(t + q.uniform(0, .25), g, q.uniform(900, 1800), q.uniform(-.6, .2)) for _ in range(7)]
def torch_click(t, g=.25): m.tick(t, True, g); m.tick(t + .03, False, g * .6)
def ping(t, g=.3, pan=-.4): k = tt(.14); F(sine(gl(2600, 900, .14)) * np.exp(-k * 15) * g * .6, t, pan); m.ding(t + .05, 1760, g, .2)   # "pew-PING"
def kiss(t, g=.3, pan=-.4): m.pop(t, g, 1400, pan); m.sparkle(t + .05, .5, .09)
def sticker(t, g=.3): m.whoosh(t - .06, .08, g * .5, True); m.smack(t, g * .4, .2); m.ding(t + .03, 2637, g, .2); m.ding(t + .1, 3136, g * .7, .3); m.sparkle(t + .1, .6, .08)
def footsteps(t, n, step, g=.15, pan=0, heavy=False): [m.footstep(t + j * step, g * (1.4 if heavy else 1), pan + (j % 2 - .5) * .2) for j in range(n)]
def slide_shhk(t, g=.35, pan=.4): k = tt(.35); F(bp(noise(.35), 1500, 6000) * np.exp(-k * 6) * g, t, pan)
def poof(t, g=.45): k = tt(.4); F(lp(noise(.4), 1500) * np.exp(-k * 9) * g, t, 0); m.whoosh(t, .3, g * .4); m.thud(t + .06, g * .4)
def sly_ting(t, g=.25, pan=0): m.ding(t, 3520, g, pan); F(hp(noise(.2), 5000) * np.exp(-tt(.2) * 14) * g * .4, t, pan)
def earpiece(t, g=.22): [beep(t + o, 1046, .11, g, .6) for o in (0, .17)]
def static(t, d=.3, g=.15): k = tt(d); F(bp(noise(d), 1500, 6000) * (r.random(len(k)) > .6) * fade(len(k), .01, .08) * g, t, .6)
def womwom(t, g=.3): [F(bp(saw(gl(f, f * .85, .3)), 80, 900) * fade(len(tt(.3)), .02, .1) * g, t + o, 0) for f, o in ((110, 0), (82, .3))]
def rewind(t, d=.4, g=.25): k = tt(d); F((saw(gl(1800, 300, d)) * .25 + bp(noise(d), 2000, 6000) * .5) * fade(len(k), .01, .08) * g, t, 0)
def question_ding(t, g=.25): m.ding(t, 1318, g, .4); m.ding(t + .12, 1760, g * .8, .4)
def inflate(t, g=.3): k = tt(.3); F(lp(noise(.3), 1200) * (k / .3) * g * .6, t, .3); squeak_rubber(t + .05, .25, 280, 700, g * .7, .3)
def zap(t, g=.3, pan=0): k = tt(.25); F(bp(np.sign(np.sin(2 * np.pi * 120 * k)) * (1 + noise(.25)), 400, 5000) * (r.random(len(k)) > .3) * fade(len(k), .005, .05) * g, t, pan)
def fuse(t, g=.6): m.clang(t, g * .5); m.thump(t, g); zap(t, g * .6); [F(saw(np.full(len(tt(.16)), f)) * fade(len(tt(.16)), .005, .03) * g * .12, t + .15 + j * .17, 0) for j, f in enumerate((880, 660, 880))]
def power_chord(t, d=.7, g=.3):  # the "power" flex: a distorted chord (fx, not on the music stems)
    k = tt(d); x = sum(saw(np.full(len(k), mtof(n) * (1 + .002 * j))) for j, n in enumerate((35, 42, 47, 54))); F(lp(np.tanh(x * 4), 3000) * fade(len(k), .005, .3) * np.exp(-k * 1.5) * g, t, 0)
def clunk(t, g=.6): m.thud(t, g, -.6); m.clang(t, g * .15, -.6); k = tt(.15); F(bp(noise(.15), 300, 1500) * np.exp(-k * 30) * g * .6, t, -.6)
def flutter(t, d=.35, g=.15): k = tt(d); F(bp(noise(d), 1500, 5000) * (np.sin(2 * np.pi * 18 * k) > .3) * fade(len(k), .02, .1) * g, t, -.5)
def thunder(t, g=.35): F(bp(noise(.12), 800, 5000) * np.exp(-tt(.12) * 25) * g, t, -.1); k = tt(.8); F(lp(noise(.8), 250) * np.exp(-k * 4) * g * 1.2, t + .08, -.1)
def tv_click(t, g=.25): m.tick(t, True, g); F(hp(noise(.2), 5000) * np.exp(-tt(.2) * 15) * g * .3, t + .02, .5)
def thwap(t, g=.3): m.smack(t, g, .1); F(bp(noise(.06), 800, 4000) * np.exp(-tt(.06) * 50) * g * .5, t, .1)
def ta_da(t, g=.25): [F(sum(I.brass(n, d_) for n in ch) * g, t + o, -.3) for o, d_, ch in ((0, .09, (66, 71, 74)), (.12, .3, (71, 75, 78)))]
def count_blips(t, g=.14): [beep(t + j * .045, 1320 * 2 ** (j / 12), .03, g, -.3, False) for j in range(5)]; beep(t + .3, 660, .08, g * 1.3, -.3, False)   # 5 ... 1
def hum(t, d, g=.04): k = tt(d); F((np.sin(2 * np.pi * 100 * k) + .4 * np.sin(2 * np.pi * 200 * k) + .3 * hp(noise(d), 6000)) * fade(len(k), .1, .1) * g, t, 0)
def drips(t0, t1, g=.1):
    q = np.random.default_rng(57); tq = t0
    while tq < t1: plink(tq, q.uniform(1100, 1700), g, q.uniform(-.2, .4)); tq += q.uniform(.35, .7)
def rattle(t, d=.7, g=.15): [m.tick(t + j * .035, j % 2 == 0, g * (.6 + .4 * np.random.default_rng(j).random())) for j in range(int(d / .035))]; F(lp(noise(d), 200) * fade(len(tt(d)), .1, .2) * g, t, .5)
def projector(t, d, g=.04): k = tt(d); F(bp(saw(np.full(len(k), 55.0)) * (1 + .3 * np.sin(2 * np.pi * 24 * k)), 100, 1500) * fade(len(k), .1, .1) * g + hp(noise(d), 3000) * g * .2, t, .4)

# ---------- per-character voices (vox2 formant voices; wordless)
def P(dur=.02, lo=300, hi=1800, a=.6): return lambda v: bp(v.rng.standard_normal(int(dur * SR)), lo, hi) * np.exp(-np.arange(int(dur * SR)) / SR * 90) * a
def Hh(dur=.05, a=.3): return lambda v: bp(v.rng.standard_normal(int(dur * SR)), 900, 4000) * fade(int(dur * SR), .01, .02) * a
def Mm(dur=.08, p=1.0): return lambda v: lp(v.syl('u', dur, p, p, .7), 450)
def vx(who, t, parts, gaps=None, g=.8, pan=0, lpf=None, post=None):
    v = m.v(who); xs = [p(v) if callable(p) else v.syl(p[0], p[1], p[2], p[3], p[4] if len(p) > 4 else 1.0, **(p[5] if len(p) > 5 else {})) for p in parts]
    x = v._seq(xs, gaps if gaps is not None else [.02] * len(xs))
    if lpf: x = lp(x, lpf)
    if post: x = post(x)
    m.put(m.vox, x, t, g, pan)
V = lambda who, what, *a: (lambda t, g=.7, pan=0: m.vo(who, what, t, g, pan, *a))
def mumble(who, t, n, step=.085, p=1.0, g=.6, pan=0, lpf=2600, seed=0, rise=0.0, post=None):
    q = np.random.default_rng(seed); parts = [(q.choice(['a', 'e', 'o', 'i', 'uh']), step * q.uniform(.7, 1.1), p * q.uniform(.9, 1.2) * (1 + rise * j / n), p * q.uniform(.85, 1.15) * (1 + rise * j / n), 1.0, {}) for j in range(n)]
    vx(who, t, parts, [step * .25] * n, g, pan, lpf, post)
def tvspk(x): return bp(x, 400, 3500) * 1.4
def hup(who, t, p=1.4, g=.6, pan=0): vx(who, t, [('u', .12, p, p * 1.15, 1.0, {'h': .04})], g=g, pan=pan)
def sniffle(who, t, g=.4, pan=0): vx(who, t, [Hh(.12, .35), Hh(.08, .25)], [.06, 0], g, pan, post=lambda x: bp(x, 1500, 5000))
def snort(t, g=.6): vx('bellingham', t, [P(.02, 200, 900, .5), ('u', .14, .75, .65, 1.0, {'breath': .6})], [0, 0], g, 0, lpf=900); F(bp(noise(.12), 300, 1200) * np.exp(-tt(.12) * 20) * .3, t, 0)

# ---------- THE CUE SHEET: one row (or more) per T key; every on-screen action has its own sound
CUES = [
 # B1 · XCU on the TV: the Ronaldo tape, "THE PLANK"
 (0.0, 'VHS hiss + 60 Hz hum', lambda t: tape_hiss(t, T['B'] - t, .035)), (0.0, 'tracking wobble', lambda t: tracking(t, .18, .2)),
 (0.05, 'VCR PLAY clunk', lambda t: vcr_clunk(t, .3)), (0.1, 'ronaldo jog steps', lambda t: footsteps(t, 4, .18, .08, -.1)),
 (0.4, 'defender trots (soft)', lambda t: footsteps(t, 3, .1, .05, .4)),
 (0.7, 'shadow shhhh slide', lambda t: shadow_slide(t, .2, .22)),
 (0.9, 'tik spark', lambda t: (m.tick(t, True, .25), plink(t, 4186, .1, -.1))),
 (1.0, 'THE PLANK: creak + TIMBER whoosh + THUD', lambda t: plank(t, T['land'], .75, -.1)),
 *[(h, f'roll {j + 1} fwump', (lambda j_: lambda t: fwump(t, .3, 160 + 50 * j_, -.2 + .2 * j_))(j)) for j, h in enumerate(T['roll'])],
 (2.0, 'ronaldo AIII!', lambda t: vx('ronaldo', t + .02, [('a', .08, 1.5, 1.9, 1.0), ('i', .26, 2.1, 1.7, 1.0, {'shake': .05})], [0, 0], .75, -.1)),
 (2.15, 'clutch smacks x3 + ohhh', lambda t: ([m.smack(t + j * .04, .2, -.2 + .2 * j) for j in range(3)], vx('ronaldo', t + .08, [('o', .12, 1.2, .9, .7, {'v2': 'u'})], g=.4))),
 (2.3, 'tape whistle (lo-fi)', lambda t: ref_whistle(t, .12, .16, .5, True)),
 (2.4, 'PENALTY stamp KA-CHUNK', lambda t: (m.thump(t, .7), m.clang(t + .01, .12), m.smack(t, .45))),
 (2.6, 'tape pause kh-chk + laser bip', lambda t: (tape_pause(t, .3), beep(t + .08, 2200, .06, .12, .3, False))),
 # B2 · WIDE video room: Ronaldo leans out of the TV
 (2.8, 'pull-back whoosh + projector whirr', lambda t: (m.whoosh(t, .35, .2, False), projector(t, T['C'] - t, .05))),
 (3.15, 'chairs creak', lambda t: squeak_rubber(t, .1, 400, 330, .08, -.5)),
 (3.2, 'pointer tok-tok', lambda t: pointer_tok(t, .25)),
 (3.4, 'glass bloop (leans out)', lambda t: glass_bloop(t, .3)),
 (3.55, 'ronaldo "simple as that" (mumble)', lambda t: mumble('ronaldo', t, 4, .085, 1.0, .7, .3, seed=1)),
 (4.0, 'ronaldo "what do you think, lads?" (mumble, rising)', lambda t: mumble('ronaldo', t, 5, .06, 1.0, .7, .3, seed=2, rise=.35)),
 (4.15, 'shrug fwip', lambda t: m.whoosh(t + .05, .1, .15, True, .3)),
 (4.3, 'wink sparkle TING', lambda t: (sly_ting(t, .28, .3), m.sparkle(t + .05, .3, .08))),
 *[(h, f'nod {j + 1} boop', (lambda j_: lambda t: boop(t, .22, 700 + 180 * j_, 500 + 180 * j_, -.7 + .3 * j_))(j)) for j, h in enumerate(T['nod'])],
 (4.56, 'popcorn scatter', lambda t: popcorn(t, .12)), (4.66, 'chair tips (jude)', lambda t: squeak_rubber(t + .02, .1, 380, 250, .1, -.1)),
 (4.7, 'pencil skritch-skritch', lambda t: scribble(t + .03, .27, .14)),
 # B3 · LOW training pitch: three Planks, less contact each time (faster)
 (5.0, 'cut whoosh + morning birds', lambda t: (m.whoosh(t - .1, .2, .2), m.tweet(t + .2, 2, .05))),
 (5.1, 'mbappe sprints in', lambda t: footsteps(t, 3, .06, .12, .5)),
 (5.3, 'feather fffft', lambda t: feather(t, .16, .22)),
 (5.4, 'PLANK 1 (mbappe)', lambda t: plank(t, T['flop1'], .6, .2)), (5.62, 'mattress PFUMP', lambda t: mattress(t, .4)),
 (5.75, 'cardboard ref boing + flip + ding', lambda t: cardboard(t, .42, 1)),
 (6.05, 'vini step-overs', lambda t: footsteps(t, 3, .045, .1, .5)),
 (6.18, 'torch click + bunny BOOP', lambda t: (torch_click(t, .25), boop(t + .08, .3, 1200, 800, .1))),
 (6.35, 'PLANK 2 (vini) + samba whistle', lambda t: (plank(t, T['flop2'], .6, .2), ref_whistle(t, .07, .1, .3), ref_whistle(t + .1, .07, .1, .3))),
 (6.57, 'mattress PFUMP', lambda t: mattress(t, .42)),
 (6.7, 'cardboard ref boing + flip + ding', lambda t: cardboard(t, .42, 1)),
 (6.95, 'jude jogs in (heavier)', lambda t: footsteps(t, 2, .07, .12, .5, True)),
 (7.1, 'mourinho POINT pew-PING', lambda t: ping(t, .3, -.5)),
 (7.25, 'PLANK 3 (jude, slow-mo) + slowdown', lambda t: (plank(t, T['flop3'], .7, 0, .8), m.slowdown(t - .05, .35, .15))),
 (7.56, 'mattress deep PFUMMMP', lambda t: mattress(t, .55, .4)),
 (7.7, 'second bounce boing', lambda t: m.boing(t, .4, .3, 200, 520)),
 (7.75, 'cardboard ref DOUBLE ding-ding', lambda t: cardboard(t, .45, 2)),
 (7.85, 'mourinho mwah!', lambda t: (vx('mourinho', t, [Mm(.04, 1.3), ('a', .16, 1.45, 1.0, 1.0, {'v2': 'u'})], [0, 0], .7, -.5), kiss(t + .04, .3, -.5))),
 (8.1, 'gold star thwip + chime', lambda t: sticker(t, .3)),
 # B4 · Bernabeu: the boot stops short (the gap), SLOW-MO x0.4 Plank anyway, penalty given, then the earpiece
 (8.4, 'stadium bed + cut whoosh', lambda t: (m.crowd(t, T['beep'] - t, .09, False), m.whoosh(t - .1, .2, .2))),
 (8.5, 'jude dribble steps + ball taps', lambda t: (footsteps(t, 3, .1, .12, -.2, True), [m.thwack(t + .05 + j * .15, .12, -.2) for j in range(2)])),
 (8.85, 'alaves slide SHHHK', lambda t: slide_shhk(t, .3, .5)),
 (9.2, 'boot STOPS short: skid eerk + tiny thmp', lambda t: (squeak_rubber(t, .12, 1300, 900, .22, .4), m.thud(t + .02, .2, .4))),
 (9.3, 'the gap "?" plink', lambda t: (plink(t, 1568, .22, .1), plink(t + .09, 2093, .2, .1))),
 (9.4, 'defender pulls foot back (whoosh) + innocent hm?', lambda t: (m.whoosh(t, .2, .22, False, .5), vx('generic_m', t + .2, [Mm(.1, 1.2), Mm(.14, 1.45)], [.05, 0], .45, .5))),
 (9.6, 'SLOW-MO x0.4 PLANK (jude): slowed deeper creak + deep THUD', lambda t: (m.slowdown(t - .05, 1.0, .22), plank(t, T['flop4'], .8, 0, .6, .95, rate=.5))),
 (9.75, 'jude slow-mo "nooooo" (deep, slowed)', lambda t: vx('bellingham', t, [('o', .75, .55, .42, 1.0, {'v2': 'u', 'shake': .02})], g=.45, pan=0, lpf=1200)),
 (10.6, 'grass dust puff + crowd ohhh', lambda t: (hiss(t + .02, .3, .06, 1500), crowd_voices(t + .05, .6, 'o', 1.15, .85, 14, .18, 115))),
 (10.95, 'ref whistle FWEEET + home roar', lambda t: (ref_whistle(t, .4, .3, .5), roar(t + .05, .75, .9, 1175))),
 (11.3, 'jude sly wink ting', lambda t: sly_ting(t, .25, 0)),
 (11.5, 'tiny mwah from the inset', lambda t: vx('mourinho', t, [Mm(.04, 1.3), ('a', .15, 1.45, 1.0, 1.0, {'v2': 'u'})], [0, 0], .4, -.6, post=lambda x: bp(x, 500, 3000))),
 (11.9, 'MUSIC CUT + earpiece BEEP BEEP', lambda t: earpiece(t, .25)),
 (12.0, 'radio static kssh', lambda t: static(t, .3, .16)),
 (12.25, 'jude uh-oh + wom-wom', lambda t: (V('bellingham', 'uhoh')(t, .65, -.1), womwom(t + .05, .3))),
 (12.45, 'sweat plip', lambda t: plink(t, 1200, .2, -.1)),
 # B5 · CU monitor: x0.25 replay, the FREEZE (circle, tape, CONTACT?), "nope", eraser, yellow + yellow = red
 (12.8, 'VAR tape rewind wheeeooop', lambda t: (m.whoosh(t - .08, .16, .2), rewind(t, .2, .25))),
 (12.95, 'slow replay: monitor buzz + slowed-down groan', lambda t: (hum(t, T['red'] - t, .03), m.slowdown(t, .5, .18))),
 (13.15, 'watermark ding?', lambda t: question_ding(t, .25)),
 (13.5, 'FREEZE-FRAME: record stop + flash', lambda t: (m.record_scratch(t, .4), m.tick(t, True, .3), hiss(t, .15, .1, 5000))),
 (13.6, 'red circle marker squeak + ding', lambda t: (squeak_rubber(t, .22, 900, 1400, .16, .2), m.ding(t + .22, 1046, .18, .2))),
 (13.9, 'measuring tape zip-ratchet + "? cm" plink', lambda t: ([m.tick(t + j * .022, j % 2 == 0, .12) for j in range(10)], m.zip(t, .2), plink(t + .25, 1760, .18, .3))),
 (14.2, 'CONTACT? sting', lambda t: (question_ding(t, .3), m.thump(t, .3))),
 (14.6, 'ref head-shake "nope." (uh-uh) + whooshes', lambda t: (m.whoosh(t, .1, .15, True, -.4), m.whoosh(t + .12, .1, .15, False, .4),
                                                              vx('ref', t + .02, [('uh', .1, 1.05, 1.15, .9, {}), ('uh', .16, .95, .8, .9, {})], [.07, 0], .65, .3))),
 (15.0, 'eraser squeak x3 + crumbs', lambda t: ([squeak_rubber(t + j * .14, .12, 650 + 80 * (j % 2), 560, .22, -.2 + .2 * j) for j in range(3)], hiss(t + .38, .3, .08, 3000))),
 (15.42, 'CANCELLED stamp', lambda t: (m.thump(t, .45), m.smack(t, .3, .1))),
 (15.45, 'bicep fwoomp + ref HUP', lambda t: (inflate(t, .3), hup('ref', t + .05, 1.0, .6, .3))),
 (15.7, 'bicep fwoomp + ref HUP', lambda t: (inflate(t, .32), hup('ref', t + .05, 1.1, .65, -.1))),
 (15.95, 'yellow+yellow fuse KA-CLANG zap + alarm', lambda t: fuse(t, .6)),
 (16.05, 'power chord + ref HNNG', lambda t: (power_chord(t, .6, .22), vx('ref', t + .05, [('uh', .28, .9, 1.1, 1.0, {'shake': .08})], g=.5, pan=.3, lpf=1500))),
 (16.3, 'jaw slide-whistle down + CLUNK', lambda t: (m.slide_whistle(t, False, .15, .25), clunk(t + .15, .6))),
 (16.5, 'star flutter + tink', lambda t: (flutter(t, .22, .14), plink(t + .24, 2637, .2, -.5))),
 # B6 · tunnel walk of shame
 (16.8, 'FT whistle (distant) + rain', lambda t: ([ref_whistle(t + o, d_, .08, .5) for o, d_ in ((0, .1), (.14, .1), (.28, .25))], m.rain(t, T['G'] - t, .07))),
 (16.9, 'wet squelch steps', lambda t: [squelch(t + j * .42, .2, 260 + 20 * (j % 2), .3 - .1 * j) for j in range(7)]),
 (17.0, 'jude SOB', lambda t: (V('bellingham', 'cry', 'sob', 1.0)(t, .55, .2), sniffle('bellingham', t + 1.05, .35, .1))),
 (17.2, 'yamal hee-hee-HAA', lambda t: vx('yamal', t, [('i', .07, 1.6, 1.55, .8, {'h': .02}), ('i', .07, 1.7, 1.6, .8, {'h': .02}), ('a', .38, 1.95, 1.4, 1.0, {'h': .05})], [.05, .05, 0], .7, -.6, post=echo)),
 (17.6, 'raphinha mouth crrrreak', lambda t: vx('raphinha', t, [('aw', .32, .7, .6, 1.0, {'shake': .25, 'breath': .3})], g=.55, pan=-.4, post=lambda x: x * (.3 + .7 * (np.sin(2 * np.pi * np.cumsum(np.linspace(20, 60, len(x))) / SR) > 0)))),
 (17.95, 'mini mattress pff', lambda t: (mattress(t, .25, .2), m.pop(t + .05, .08, 400, -.4))),
 (18.3, 'ta-da + 5-1 finger blips', lambda t: (ta_da(t, .2), count_blips(t + .02, .13))),
 (18.5, 'wall TV click + stat ding', lambda t: (tv_click(t, .22), m.ding(t + .08, 1568, .2, .5))),
 (18.9, 'sticky note THWAP + jude whimper', lambda t: (thwap(t, .3), V('bellingham', 'cry', 'whimper', .6)(t + .15, .35, .1))),
 (19.2, 'yamal + raphinha laugh together (tunnel echo)', lambda t: (vx('yamal', t, [('a', .14, 1.6, 1.5, 1.0, {'h': .03})] * 4 + [('a', .3, 1.7, 1.2, 1.0, {'h': .04})], [.06] * 5, .5, -.6, post=echo),
                                                               m.put(m.vox, echo(m.v('raphinha').laugh('cackle')), t + .05, .5, -.3))),
 (19.4, 'mini thunder krk-BOOM + bzzt', lambda t: (thunder(t, .3), zap(t + .05, .18, .1))),
 # B7 · slap line-up
 (19.8, 'corridor hum + drips', lambda t: (hum(t, T['whiff'] - t, .025), drips(t + .1, 22.8, .08))),
 (19.9, 'jude shuffles in (wet)', lambda t: [squelch(t + j * .2, .12, 240, -.4 + .1 * j) for j in range(2)]),
 (20.2, 'banner tick (chalk)', lambda t: chalk(t, .1, .15)),
 (20.4, 'mourinho "I have to believe the player" (warm mumble)', lambda t: mumble('mourinho', t, 8, .07, .95, .7, -.4, seed=3)),
 (21.05, 'SLAP! + 360 whirr + cuckoo boing', lambda t: (slap(t, .8, -.1), whirr(t + .02, .3, .3, 1), cuckoo(t + .3, .2), m.boing(t + .3, .18, .3, 300, 500))),
 (21.5, 'starting pistol BANG + speed-lines whoosh', lambda t: (pistol(t, .5), m.whoosh(t + .1, .25, .3, True, .2))),
 (21.85, 'SMACK!! + 720 double whirr + birdies', lambda t: (slap(t, 1.0, .1, True), whirr(t + .02, .45, .38, 2), m.tweet(t + .35, 3, .12))),
 (22.2, 'knuckle cracks x3 + windmill whooshes', lambda t: (knuckles(t, .3), [m.whoosh(t + .2 + j * .16, .16 - .02 * j, .2 + .1 * j, j % 2 == 0, .5) for j in range(3)])),
 (22.75, 'vini hup!', lambda t: hup('vinicius', t, 1.6, .6, .5)),
 (22.9, 'WHIFF (air only, no impact)', lambda t: (m.whoosh(t, .32, .7, True, .3), F(sine(gl(1800, 2600, .3)) * fade(len(tt(.3)), .05, .1) * .05, t, .3))),
 (23.0, 'vini spins like a top brrrr', lambda t: top_spin(t, .3, .16, .5)), (23.18, 'cricket', lambda t: cricket(t, .1)),
 (23.4, 'PLANK 5 (vini, by accident)', lambda t: plank(t, 23.58, .65, .5)),
 (23.6, 'cardboard ref PENALTY boing + ding', lambda t: cardboard(t, .45, 1, .7)),
 (23.9, 'FREEZE: awkward beat, one blink tink', lambda t: plink(t + .4, 3136, .14, 0)),
 (24.02, 'freeze cricket', lambda t: [plink(t + k * .11, 4300, .07, .4) for k in range(3)]),   # QA: no silence >= 0.3 s
 # B8 · group laugh, the pat, Ronaldo asks
 (24.5, 'jude snort HNK', lambda t: snort(t, .65)),
 (24.7, 'GROUP LAUGH (4 voices)', lambda t: (V('bellingham', 'laugh', 'belly', 1.6)(t, .55, 0), V('mourinho', 'laugh', 'belly', 1.5)(t + .04, .5, -.5),
                                            V('mbappe', 'laugh', 'point', 1.2)(t + .08, .45, .5), V('vinicius', 'laugh', 'giggle', 1.4)(t + .02, .45, .2))),
 (25.1, 'jude lift HUP + slide whistle up', lambda t: (hup('bellingham', t, 1.0, .55, 0), m.slide_whistle(t + .05, True, .4, .2))),
 (25.38, 'windmill whoosh (callback)', lambda t: [m.whoosh(t + j * .07, .08, .12 + .04 * j, True, .2) for j in range(3)]),
 (25.6, 'the tiny pat.', lambda t: pat(t, .4)),
 (25.9, 'group hug squeeze + awww', lambda t: (squeak_rubber(t, .12, 500, 420, .08), crowd_voices(t, .8, 'aw', 1.15, .85, 10, .2, 3))),
 *[(h, f'hop {j + 1} boing', (lambda j_: lambda t: m.boing(t, .25, .25, 260 + 60 * j_, 520 + 60 * j_))(j)) for j, h in enumerate(T['bounce2'])],
 (26.7, 'trolley wheels rattle', lambda t: rattle(t, .6, .12)),
 (26.9, 'ronaldo "what do you think, lads?" + wink TING', lambda t: (mumble('ronaldo', t, 5, .08, 1.0, .6, .4, seed=2, rise=.35, post=tvspk), sly_ting(t + .45, .25, .4))),
]
# coverage check: every T action key has a cue at its time (±0.12 s)
keys = [(k, v) for k, v in T.items() if not isinstance(v, list)] + [(k, h) for k, v in T.items() if isinstance(v, list) for h in v]
times = sorted(c[0] for c in CUES); miss = [k for k, v in keys if k not in ('END', 'CTA') and min(abs(v - x) for x in times) > .12]
if miss: print('uncued T keys:', miss)
def cut_all(tc):  # chop every sfx/voice/crowd bus at a hard cut (10 ms fade); later cues play into true silence
    i = int(tc * SR); g = np.ones(N); a = int(.01 * SR); g[max(0, i - a):i] = np.linspace(1, 0, i - max(0, i - a)); g[i:] = 0
    for b_ in (m.fx, m.vox, m.music, CR): b_ *= g[:, None]
pending = sorted(SILENT)
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    while pending and t0 >= pending[0]: cut_all(pending.pop(0))
    fn(t0)
for c in pending: cut_all(c)
m.cta(D - 2.4)
desk.add('fx', (m.fx + m.music).T, 0, 1.0); desk.add('vox', m.vox.T, 0, 1.35); desk.add('crowd', CR.T, 0, 1.0)
desk.duck('music', [T['land'], T['pen'], T['line1'], T['line2'], T['flop1'], T['flop2'], T['flop3'], T['flop4'], T['whistle2'], T['red'], T['yamal'], T['haha'],
                    T['mou'], T['slap1'], T['slap2'], T['laugh'], T['pat'], T['ask']], .4, .15, .4)
desk.room('fx', 'room', .12); desk.room('crowd', 'stadium', .22); desk.room('vox', 'room', .06)
print(desk.master(sys.argv[1], os.path.join(H, 'release', 'stems')), f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
