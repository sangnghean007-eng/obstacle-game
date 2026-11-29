"""Ep49 "Three Times NO" (Arsenal 2-2 Man City) sound: fully synthesized, timed to the LOCKED `const T` in script_team.md.
The HOOK is our own TRAP arrangement of Grieg's "In the Hall of the Mountain King" (public domain): clean pizzicato riff ALONE
from frame 0 (the creeping robot theme) -> 808 creeps in on the snap -> -6 dB CSI-filtered VAR room (dead silence at the "?")
-> fast-forward chipmunk trap for the goals montage -> out for detention (clock) -> build + hit on the hip -> -8 dB inset
-> faster drive for 97' (slow-mo dip) -> out -> Brahms lullaby quote (public domain) for the tucked-in arm, cut by the ceiling
crack -> the BIGGEST, fastest drop on the bus stamp -> -8 dB press room -> scratch + 0.1 s silence -> the riff in MAJOR for
the first YES -> trap oompah tug-of-war -> silence -> TWANG -> hit -> riff tag under the CTA.
Each NO makes the Mountain King faster and higher (tempo 0.100 -> 0.075 -> 0.080 -> 0.070 -> 0.062 s per 16th).
Every on-screen action has its own cue (CUES), per-character vox2 voices, the NO-BOT bitcrushed robot voice, boos/cheers."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst, mtof, lp, hp, bp
from mix import Desk, reverb_ir
from fx2 import Mix2
from vox2 import crowd as crowd_mix, Voice
from scipy.signal import fftconvolve
# ---------- the LOCKED timeline (copy of `const T` in script_team.md; the animation and the sound share this clock)
T = dict(A=0.0, sprint=0.05, yank=0.35, pullBack=0.45, stretch=0.5, pullEnd=1.1, snap=1.2, boing=1.25, point=1.6, myHair=1.65, wobEnd=1.65, timber=1.95, halo=2.0, never=2.1,
         B=2.6, boot=2.7, glass=2.95, trace=3.1, traceEnd=4.0, loose=4.05, whirr=4.3, stamp1=4.6, brooks1=4.85, nada=5.0, dokuSob=5.3,
         C=5.8, haaland=5.9, stomp=6.1, kick1=6.3, g1=6.5, chute=6.55, havertz=6.95, min40=7.0, header1=7.15, g2=7.3, min48=7.55, enzo=7.6, kick3=7.8, g3=8.0, whip=8.45, cherki=8.6, chalk=8.7, bubble=9.1, big=9.3, bigPop=9.8,
         D=10.0, eze=10.1, soap=10.3, cross1=10.6, nudge=10.9, fumble=11.0, juggle=11.05, hip=11.4, g4=11.6, hooray=11.7, celeb=11.8, inset=12.3, microscope=12.5, press=12.9, stamp2=13.2, stands=13.5, insetOut=14.0,
         E=14.2, foden=14.3, cross2=14.5, gvardiol=14.8, header2=15.0, arm=15.6, slowEnd=15.6, appeal=15.8, brooks2=16.2, playOn=16.3, freeze=16.8,
         F=17.4, zoomArm=17.5, quote=17.7, bed=18.2, tuck=18.4, zzz=18.9, crack=19.15, stamp3=19.5, flat=19.55, dust=19.6, neville=20.0, carra=20.3, pl=20.6,
         G=21.2, flash=21.2, quote2=21.35, pullBack2=21.9, pullEnd2=22.3, maybe=22.4, poof=22.7, save=23.0, wall=23.35, yes=23.7, mask=24.0, facepalm=24.25,
         H=24.6, grip=24.7, heave=[24.9, 25.3, 25.7], card=25.9, wobble=26.0, snap2=26.2, yankIn=26.25, bonk=26.45, swallow=26.5, legs=26.6, bot=26.75, turn=26.95, stamp4=27.2, crack2=27.25,
         CTA=27.4, END=29.8)
D = T['END']
N = int(D * SR); m = Mix2(D, ep=49); r = np.random.default_rng(4949)
CR = np.zeros((N, 2))                                   # crowd bus (boos, cheers, ooohs) in its own room
SILENT = [T['loose'], 23.6, T['wobble']]                # hard "cut to silence" points (every tail chopped, reverb too)
CUTS = SILENT + [T['crack'], T['freeze'], T['cherki']]  # reverb segments also stop where the music drops out

# ---------- THE HOOK: "In the Hall of the Mountain King" (Grieg, public domain) as a trap banger. Our own arrangement + synthesis, B minor.
I = Inst(np.random.default_rng(4949))
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}
def put(k, x, t, g=1.0):
    i = int(t * SR); x = np.asarray(x) * g; n = min(len(x), N - i)
    if 0 <= i < N and n > 0: stems[k][i:i + n] += x[:n]
# the theme in 16th units: B C# D E F# D F#-- | E# C# E#-- | E C E-- | B C# D E F# D F# B | A F# D F# A-------
MK = [(59, 2), (61, 2), (62, 2), (64, 2), (66, 2), (62, 2), (66, 4), (65, 2), (61, 2), (65, 4), (64, 2), (60, 2), (64, 4),
      (59, 2), (61, 2), (62, 2), (64, 2), (66, 2), (62, 2), (66, 2), (71, 2), (69, 2), (66, 2), (62, 2), (66, 2), (69, 8)]
MAJOR = {62: 63, 60: 61, 69: 70}                        # the same riff in B MAJOR for the robot's first YES
def melody(t0, t1, s16, inst='pizz', g=.5, k='lead', tr=0, oct=0, i0=0, major=False, legato=1.0):
    t, i = t0, i0
    while t < t1 - 1e-6:
        n, u = MK[i % len(MK)]; n = (MAJOR.get(n, n) if major else n) + tr + 12 * oct; d = min(u * s16, t1 - t) * legato
        x = {'pizz': lambda: I.pluck(n, d + .25, .35) * np.exp(-np.arange(int((d + .25) * SR)) / SR * 6),
             'bell': lambda: I.bell(n, d * 2.5), 'saw': lambda: I.lead(n, d * .95, 'saw') * 1.6, 'square': lambda: I.lead(n, d * .9, 'square'),
             'vox': lambda: I.vox_chop(n, d * .9), 'brass': lambda: I.brass(n, d * .85), 'chip': lambda: I.lead(n, d * .9, 'chip', 0)}[inst]()
        put(k, x, t, g); t += u * s16; i += 1
    return i
def trap(t0, t1, s16, g=1.0, hard=False, clap=True, bassline=(47, 47, 43, 42), hats=True):
    kick, t, i = 'K......K..K.....', t0, 0
    while t < t1 - 1e-6:
        s = i % 16
        if kick[s] == 'K': put('drums', I.kick(.4, 1.2 if hard else 1.0), t, .9 * g)
        if clap and s == 8: put('drums', I.clap(), t, .6 * g)
        if hats:
            if hard and s in (14, 15): [put('drums', I.hat(), t + j * s16 / 3, .16 * g) for j in range(3)]   # trap hat triplet rolls
            else: put('drums', I.hat(s == 6 and hard), t, (.22 if s % 4 == 0 else .15) * g)
        if s == 0 or s == 7 or s == 10:
            n = bassline[(i // 16) % len(bassline)]; put('bass', I.k808(n, s16 * (7 if s == 0 else 3) * .98, n + 7 if s == 10 else None), t, .6 * g)
        t += s16; i += 1
def pad(t0, d, notes=(47, 50, 54), g=.3, bright=.5): [put('chords', I.strings(n, d, bright), t0, g) for n in notes]
def impact(t, g=.6): put('drums', I.impact(1.8), t, g)
def crash(t, g=.45): put('drums', I.crash(1.8), t, g)
# B1 0-2.6: pizzicato riff ALONE (clean, the motif reads in the first 2 s); low octave pizz from the yank; 808 + hats creep in on the snap
p = melody(0.0, T['B'], .10, 'pizz', 1.7); melody(0.4, T['B'], .10, 'pizz', .7, 'chords', oct=-1, i0=2)
trap(T['boing'], T['B'], .10, .55, clap=False)
# B2 2.6-5.8: CSI pads + slow bell riff (-6 dB, lowpassed below); dead stop at the "?"; after the tiny NO it creeps on, an octave down
pad(T['B'], T['loose'] - T['B'] + .1, (47, 54, 59), .32); p = melody(T['B'], T['loose'], .14, 'bell', .45, i0=p)
trap(T['boot'], T['loose'], .14, .45, clap=False, hats=False)
pad(T['stamp1'], T['C'] - T['stamp1'], (47, 50, 54), .45); melody(T['stamp1'], T['C'], .14, 'pizz', 1.3, oct=-1)
# B3 5.8-8.45: FAST-FORWARD trap, +3 semitones (chipmunk), saw lead + bell double
impact(T['C'], .5); crash(T['C'], .35); p = melody(T['C'], T['whip'], .075, 'saw', .32, tr=3); melody(T['C'], T['whip'], .075, 'bell', .25, 'chords', tr=3, oct=1)
trap(T['C'], T['whip'], .075, 1.0, hard=True, bassline=(50, 50, 46, 45))
# (8.6-9.8 music OUT: detention clock)
# B4 10.0-11.6 BUILD: riff on square + bell, four-on-the-floor kick, accelerating snare roll, riser into the hip
melody(T['D'], T['g4'], .09, 'square', .22); melody(T['D'], T['g4'], .09, 'bell', .3, 'chords', oct=1)
for j in range(int((T['g4'] - T['D']) / .18)): put('drums', I.kick(.35), T['D'] + j * .18, .7)
k_ = 0; t_ = T['cross1']
while t_ < T['g4'] - .02: put('drums', I.snare(.12), t_, .2 + .5 * (t_ - T['cross1']) / (T['g4'] - T['cross1'])); t_ += .09 if t_ < 11.1 else .045
put('chords', I.riser(T['g4'] - 10.4), 10.4, .45); put('bass', I.k808(42, 1.2, 54), T['D'], .5)
# HIT on 2-2 -> full trap; inset 12.3-14.0 sits -8 dB and lowpassed (VAR synth); 14.0 back up
impact(T['g4'], .75); crash(T['g4'], .5); melody(T['g4'], T['E'], .08, 'saw', .3, i0=13); trap(T['g4'], T['E'], .08, 1.0, hard=True)
pad(T['inset'], T['insetOut'] - T['inset'], (47, 53, 59), .35, .3)
# B5 14.2-16.8 DRIVE (faster, +1): slow-mo 15.0-15.6 = the riff an octave down at 1/3 speed; out at the freeze
melody(T['E'], T['header2'], .07, 'saw', .32, tr=1); melody(T['E'], T['header2'], .07, 'vox', .22, 'chords', tr=1, oct=-1); trap(T['E'], T['header2'], .07, 1.0, hard=True, bassline=(48, 48, 44, 43))
melody(T['header2'], T['arm'], .2, 'square', .25, tr=1, oct=-1, i0=13); put('bass', I.k808(48, .65, 55), T['header2'], .55)
impact(T['arm'], .45); melody(T['arm'], T['freeze'], .07, 'saw', .32, tr=1, i0=13); trap(T['arm'], T['freeze'], .07, 1.0, hard=True, bassline=(48, 48, 44, 43))
# B6 17.4-19.15: synth drone + computer arps, then the BRAHMS LULLABY quote (music box) for the tucked-in arm, cut by the crack
pad(T['F'], T['tuck'] - T['F'] + .2, (35, 42, 47), .5, .5)
for j in range(int((T['tuck'] - T['F']) / .1)): put('chords', I.lead([71, 74, 78, 74][j % 4] + 12, .06, 'square', 0), T['F'] + j * .1, .06)
for n, du, o in zip([78, 78, 81, 78, 78, 81], [.13, .07, .2, .13, .07, .2], np.cumsum([0, .13, .07, .2, .13, .07])):   # "Guten Abend, gut' Nacht" (Brahms Wiegenlied)
    put('lead', I.bell(n, 1.2) * .9, T['tuck'] + o, .55); put('lead', I.bell(n + 12, .6) * .25, T['tuck'] + o, .55)
pad(T['tuck'], T['crack'] - T['tuck'], (54, 57, 62), .18, .3)
# THE DROP: bus stamp 19.5 -> fastest, hardest Mountain King (saw + vox chops + bell), +3 semitones
impact(T['stamp3'], .95); crash(T['stamp3'], .6); melody(T['stamp3'], T['G'], .062, 'saw', .34, tr=3); melody(T['stamp3'], T['G'], .062, 'vox', .26, 'chords', tr=3, oct=-1)
melody(T['stamp3'], T['G'], .124, 'bell', .2, 'chords', tr=3, oct=1); trap(T['stamp3'], T['G'], .062, 1.15, hard=True, bassline=(50, 50, 46, 45))
# B7 press room (-8 dB): bell riff + kick-only, a sarcastic hush; then the riff in B MAJOR for the first YES
melody(T['G'], 23.45, .12, 'bell', .4); trap(T['G'], 23.45, .12, .55, clap=False)
impact(T['yes'], .6); melody(T['yes'], T['H'], .08, 'brass', .4, major=True); melody(T['yes'], T['H'], .08, 'bell', .3, 'chords', major=True, oct=1)
trap(T['yes'], T['H'], .08, .9, bassline=(47, 52, 54, 47))
for n in (71, 75, 78): put('chords', I.brass(n, .6), T['yes'] + .05, .3)
# B8 tug-of-war: trap OOMPAH (tuba-ish brass on root/fifth, staccato riff), strains up each heave; all out at 26.0
s8 = .1; t_ = T['H']; j = 0
while t_ < T['wobble'] - .01:
    put('bass', I.brass([35, 42][(j // 2) % 2] + 12, s8 * 1.6), t_, .9) if j % 2 == 0 else put('chords', sum(I.brass(n, s8 * .9) for n in (59, 62, 66)) / 2, t_, .4)
    t_ += s8 * 2; j += 1
melody(T['H'], T['wobble'], .1, 'pizz', .7, legato=.6); trap(T['H'], T['wobble'], .1, .8, clap=True, hats=True)
# hit after the bonk: short, hard
impact(T['swallow'], .6); melody(T['swallow'], T['stamp4'], .062, 'saw', .3, tr=3); trap(T['swallow'], T['stamp4'], .062, 1.0, hard=True, bassline=(50, 50, 46, 45))
# CTA: button chord, then the riff TAG (from the top of the phrase, loopable)
for n in (47, 54, 59, 62, 66): put('chords', I.brass(n, .6), T['CTA'], .4)
impact(T['CTA'], .5); melody(T['CTA'] + .3, D - .05, .1, 'pizz', .7); melody(T['CTA'] + .3, D - .05, .1, 'bell', .25, 'chords', oct=1); trap(T['CTA'] + .3, D - .05, .1, .8)

# ---------- music dynamics: the contrast plan from the beat sheet (dB, applied AFTER the bus compressors so it survives)
ENV = [(0, 0), (2.55, 0), (2.68, -6), (4.03, -6), (4.05, -80), (4.58, -80), (4.6, -7), (5.77, -7), (5.8, 0), (8.45, 0), (8.58, -80), (9.97, -80), (10.0, -7), (11.55, -1),
       (11.6, 1), (12.25, 0), (12.35, -8), (13.95, -8), (14.08, -1), (15.0, 0), (15.05, -5), (15.55, -5), (15.6, 0), (16.77, 0), (16.8, -80), (17.38, -80), (17.45, -7),
       (18.35, -7), (18.4, -3), (19.13, -3), (19.15, -80), (19.49, -80), (19.5, 2), (20.9, 1), (21.15, 0), (21.28, -8), (23.42, -8), (23.45, -80), (23.69, -80), (23.7, 0),
       (24.55, 0), (24.6, -2), (25.3, -1), (25.7, 0), (25.98, 0), (26.0, -80), (26.49, -80), (26.5, 0), (27.15, -1), (27.2, -80), (27.39, -80), (27.4, 0), (27.9, -3), (D - .15, -3), (D, -80)]
def env_curve(pts):
    k = np.arange(int((D + .5) * SR) + 10) / SR; db = np.interp(k, [p[0] for p in pts], [p[1] for p in pts]); return np.where(db <= -79, 0, 10 ** (db / 20))

class Desk49(Desk):  # Desk + post-compressor music envelope + reverb chopped at the hard cuts (so "silence" really is silent)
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
desk = Desk49(D)
MENV = env_curve(ENV)
desk.add_stems(stems); desk.b['music'] *= 2.2; desk.b['drums'] *= .42; desk.b['bass'] *= .55   # lead/chords up, drums/808 down: the Grieg line must read on a phone speaker
def filt(bus, t0, t1, f=900):  # CSI / inset: lowpass the music buses inside a window (40 ms crossfades)
    x = desk.b[bus]; y = lp(x, f) if bus != 'bass' else x; k = np.arange(x.shape[1]) / SR
    msk = np.clip(np.minimum((k - t0) / .04, (t1 - k) / .04), 0, 1); desk.b[bus] = x * (1 - msk) + y * msk
for b_ in ('music', 'drums'): filt(b_, T['B'] + .05, T['C'], 1100); filt(b_, T['inset'], T['insetOut'], 1000); filt(b_, T['header2'], T['arm'], 700); filt(b_, T['G'] + .05, 23.45, 1400)

# ---------- SFX helpers (F places on the fx bus as F(x, t, pan, g))
def F(x, t, pan=0, g=1.0): m.put(m.fx, x, t, g, pan)
def tt(dur): return np.arange(max(1, int(dur * SR))) / SR
def noise(dur): return r.standard_normal(len(tt(dur)))
def fade(n, a=.005, rr=.03): e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(rr * SR))); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def saw(f): ph = np.cumsum(f) / SR; return 2 * (ph % 1) - 1
def sine(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def gl(f0, f1, d, c=1.0): return f0 + (f1 - f0) * np.linspace(0, 1, len(tt(d))) ** c
def put_crowd(x, t, g=.3, pan=0, lpf=None, fade_out=None):
    if lpf: x = lp(x, lpf)
    if fade_out: x = x[:int(fade_out * SR)] * fade(int(fade_out * SR), .01, .25)
    m.put(CR, x, t, g, pan)
def crowd_voices(t, d, vowel='o', p0=.95, p1=1.25, n=18, g=.3, seed=0, pan=0, lpf=None):  # crowd "ooooh" (rising) / "huh?" / "ayyy"
    q = np.random.default_rng(seed); out = np.zeros(int((d + .5) * SR))
    for j in range(n):
        v = Voice(['generic_m', 'generic_f', 'big', 'generic_m'][j % 4], ep=49, var=seed * 50 + j); o = int(q.uniform(0, .12) * SR)
        x = v.syl(vowel, d * q.uniform(.75, 1.0), p0 * q.uniform(.95, 1.05), p1 * q.uniform(.95, 1.05), 1.0, breath=.25); mm = min(len(x), len(out) - o); out[o:o + mm] += x[:mm] * q.uniform(.4, .8)
    out += lp(bp(q.standard_normal(len(out)), 200, 2500), 1500) * .3 * fade(len(out), .2, .4)
    put_crowd(out / (np.abs(out).max() + 1e-9), t, g, pan, lpf)
def roar(t, g=.5, d=2.0, seed=0):  # home crowd roar: cheering voices + noise swell
    put_crowd(crowd_mix('cheer', d, n=26, seed=seed), t, g, 0); m.crowd(t, d, g * .35)
def boos(t, g=.4, d=1.5, seed=0, pan=0): put_crowd(crowd_mix('boo', d, n=24, seed=seed), t, g, pan)
def horn(t, g=.22, d=.42):  # stadium goal horn
    k = tt(d); x = sum(saw(np.full(len(k), f)) for f in (155, 196, 233)); F(bp(x, 150, 2500) * fade(len(k), .02, .1) * g, t, .1)
def sub_boom(t, g=.8): m.sub_boom(t, g)
def scratch(t, g=.5): m.record_scratch(t, g)
# --- the hair
def make_twang(d=.95):  # the B1/B8 TWANG: one fixed waveform so the callback is the SAME sound (rubber-band snap + spring ring)
    q = np.random.default_rng(1200); k = tt(d); f = 95 * (1 + 1.8 * np.exp(-k * 14)) * (1 + .12 * np.sin(2 * np.pi * 17 * k) * np.exp(-k * 2.5))
    x = saw(f) * np.exp(-k * 3.2) + .7 * sine(f * 2.01) * np.exp(-k * 4) + .5 * hp(q.standard_normal(len(k)), 2500) * np.exp(-k * 60)
    return bp(x, 70, 5000) * fade(len(k), .001, .1)
TWANG = make_twang()
def twang(t, g=.8, pan=0, rate=1.0): x = TWANG if rate == 1 else np.interp(np.arange(0, len(TWANG), rate), np.arange(len(TWANG)), TWANG); F(x * g, t, pan)
def stretch_creak(t, d=.6, g=.3, f0=110, f1=520, pan=-.2):  # rubber-band creak rising as the rope stretches (stick-slip pulses)
    k = tt(d); f = gl(f0, f1, d, 1.3); x = saw(f) * (.5 + .5 * np.sign(np.sin(2 * np.pi * gl(30, 70, d) * k))); F(bp(x, 200, 3500) * fade(len(k), .03, .05) * g, t, pan)
def bwoing(t, g=.45): m.boing(t, g, .4, 520, 160); stretch_creak(t, .15, g * .4, 300, 600)
def afro_wobble(t, g=.35): [m.boing(t + i * .15, g * (1 - .25 * i), .2, 220 + 40 * i, 480 + 60 * i) for i in range(3)]
def rope_creak(t, d=.4, g=.25, f=80, pan=0):
    k = tt(d); ff = f * (1 + .25 * np.sin(2 * np.pi * 1.3 * k / d)); x = saw(ff) ** 3; F(bp(x, 350, 2200) * fade(len(k), .05, .1) * g, t, pan)
def choir_aah(t, d=.8, g=.12):  # angelic "aaah" (fx copy of the synth choir, so it stays off the music stems)
    k = tt(d); x = sum(saw(np.full(len(k), mtof(n)) * (1 + .003 * np.sin(2 * np.pi * (5 + j) * k))) for j, n in enumerate((74, 78, 81, 86)))
    F((bp(x, 500, 900) * .8 + bp(x, 1000, 1400) * .5 + bp(x, 2400, 3000) * .2) * fade(len(k), .15, .35) * g, t, -.3)
# --- the robot
def beep(t, f=1000, d=.07, g=.12, pan=0, sq=True): k = tt(d); x = np.sign(np.sin(2 * np.pi * f * k)) if sq else np.sin(2 * np.pi * f * k); F(x * fade(len(k), .003, .01) * g, t, pan)
def boot(t, g=.18): beep(t, 660, .09, g); beep(t + .12, 440, .09, g); beep(t + .26, 990, .2, g * 1.2)
def shing(t, g=.25, pan=.2): k = tt(.35); F((hp(noise(.35), 5000) * np.exp(-k * 14) * .6 + sine(gl(3200, 6200, .35)) * np.exp(-k * 9) * .3) * g, t, pan)
def server_hum(t, d, g=.05): k = tt(d); F((np.sin(2 * np.pi * 120 * k) + .5 * np.sin(2 * np.pi * 60 * k) + .2 * hp(noise(d), 6000)) * fade(len(k), .1, .1) * g, t, 0)
def tracking(t0, t1, n=8, g=.12): [beep(t0 + (t1 - t0) * i / n, 1200 * 2 ** (i / 9), .045, g, -.6 + 1.2 * i / n, False) for i in range(n)]
def caster(t, d=.9, g=.08): k = tt(d); F(bp(saw(1300 * (1 + .1 * np.sin(2 * np.pi * 3 * k))) * (.5 + .5 * np.sin(2 * np.pi * 11 * k)), 900, 3000) * fade(len(k), .05, .1) * g, t, .2)
def plink(t, f=2093, g=.25, pan=.3): k = tt(.5); F((np.sin(2 * np.pi * f * k) + .3 * np.sin(2 * np.pi * f * 4.02 * k)) * np.exp(-k * 7) * g, t, pan)
def gears(t, d=.35, g=.2): k = tt(d); F(bp(saw(gl(70, 210, d)) * (.4 + .6 * (np.sin(2 * np.pi * 28 * k) > .6)), 300, 4000) * fade(len(k), .02, .05) * g, t, 0); m.kettle(t + .1, .35, g * .5)
def hiss(t, d=.4, g=.2, lo=3500, pan=0): k = tt(d); F(hp(noise(d), lo) * fade(len(k), .01, d * .6) * g, t, pan)
def robot(t, word, d=.4, p=1.0, g=.7, pan=0, **kw): m.put(m.vox, m.v('nobot').robot(word, d, p, **kw), t, g, pan)
def stamp(t, size=1, g=1.0):  # stamp family: 1 = cute "pomf", 2 = hydraulic "KA-CHUNK", 3 = bus "KA-BOOOOM" (+ glass), 4 = glass "KRAK-THUNK"
    if size == 1: k = tt(.12); F((lp(noise(.12), 700) * np.exp(-k * 35) + .6 * sine(gl(220, 90, .12)) * np.exp(-k * 30)) * .5 * g, t, 0); m.pop(t + .01, .12 * g, 500)
    if size == 2: m.thump(t, .9 * g); m.clang(t + .01, .22 * g); m.smack(t, .6 * g); F(lp(noise(.4), 900) * np.exp(-tt(.4) * 12) * .5 * g, t + .02, 0)
    if size == 3: sub_boom(t, 1.0 * g); m.boom(t, .9 * g); m.thump(t, 1.0 * g); m.smack(t, .9 * g); glass(t + .03, .55 * g, 22)
    if size == 4: glass(t, .45 * g, 10, .9); m.thump(t + .04, .75 * g); m.smack(t + .04, .5 * g)
def glass(t, g=.5, n=18, d=1.0):  # shatter: crack burst + falling shards (random high pings)
    F(hp(noise(.25), 2500) * np.exp(-tt(.25) * 18) * g, t, 0); q = np.random.default_rng(int(t * 100))
    for j in range(n): f = q.uniform(2500, 7000); k = tt(.12); F(np.sin(2 * np.pi * f * k) * np.exp(-k * 40) * g * q.uniform(.15, .45), t + q.uniform(0, d * .8) ** 1.5, q.uniform(-.8, .8))
def piston(t, d=.3, g=.3): k = tt(d); F((hp(noise(d), 2000) * .7 + .5 * lp(saw(gl(140, 70, d)), 500)) * fade(len(k), .01, .08) * g, t, .2)
def pixels(t, g=.12): q = np.random.default_rng(5); [beep(t + j * .035, q.choice([220, 330, 440, 660, 880]), .03, g, q.uniform(-.7, .7)) for j in range(10)]
# --- pitch / foley
def giant_step(t, g=.6): m.thump(t, g); k = tt(.5); F(sine(gl(55, 35, .5)) * np.exp(-k * 6) * g * .7, t, 0); F(hp(noise(.08), 2000) * np.exp(-tt(.08) * 50) * g * .3, t + .01, .2)
def cannon(t, g=.7): m.thwack(t, g); k = tt(.7); F((lp(noise(.7), 600) * np.exp(-k * 8) + sine(gl(90, 38, .7)) * np.exp(-k * 5)) * g * .8, t, 0)
def fwump(t, g=.35): k = tt(.35); F(lp(noise(.35), 500) * np.sin(np.pi * k / .35) ** 2 * g, t, .2); m.whoosh(t, .3, g * .5, True)
def goal(t, g=1.0, home=True, horn_d=.42):
    m.net(t, .6 * g); horn(t + .03, .2 * g, horn_d)
    if home: roar(t + .05, .55 * g, 2.0, int(t * 10))
    else: put_crowd(crowd_mix('cheer', .9, n=8, seed=int(t * 10)), t + .05, .16 * g, .75)   # City end: short + thin, far right
def tick_tock(t0, t1, step=.5, g=.2): [m.tick(t0 + j * step, j % 2 == 0, g) for j in range(int((t1 - t0) / step))]
def chalk(t, d=.12, g=.16): k = tt(d); F((sine(3600 * (1 + .05 * np.sin(2 * np.pi * 31 * k)) + 300 * noise(d)) * .6 + .5 * bp(noise(d), 2500, 7000)) * fade(len(k), .005, .02) * g, t, .25)
def squeak_rubber(t, d=.25, f0=700, f1=900, g=.3, pan=0):  # rubber / balloon squeak (stick-slip roughness)
    k = tt(d); x = np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, len(k)) * (1 + .04 * np.sin(2 * np.pi * 37 * k))) / SR) * (1 + .5 * np.sign(np.sin(2 * np.pi * 45 * k)))
    F(bp(x, 400, 5000) * fade(len(k), .01, .05) * g, t, pan)
def big_pop(t, g=.8): m.pop(t, g, 400); F(hp(noise(.12), 900) * np.exp(-tt(.12) * 30) * g * .8, t, 0); m.firework(t + .05, g * .2)
def party_blower(t, d=.45, g=.2): k = tt(d); F(bp(saw(gl(520, 880, d * .3).tolist() + [880] * (len(k) - len(tt(d * .3)))) * (1 + .3 * np.sin(2 * np.pi * 30 * k)), 400, 3500) * fade(len(k), .02, .06) * g, t, .2)
def glint(t, g=.2): m.ding(t, 4186, g * .7, .3); shing(t, g * .8)
def squelch(t, g=.3, f=300): k = tt(.22); F((lp(noise(.22), 1800) * (1 + np.sin(2 * np.pi * 35 * k)) * .5 + .5 * sine(gl(f, f * .5, .22))) * fade(len(k), .005, .08) * g, t, -.1)
def boop(t, g=.3): k = tt(.09); F(sine(gl(950, 620, .09)) * fade(len(k), .003, .04) * g, t, .2)
def splort(t, f=260, g=.35): k = tt(.18); F((bp(noise(.18), 300, 2500) * np.exp(-k * 18) + sine(gl(f * 1.6, f * .7, .18)) * np.exp(-k * 10)) * g, t, -.1); bubbles(t + .05, 3, .08)
def bubbles(t, n=5, g=.1, spread=.3): q = np.random.default_rng(int(t * 1000)); [plink(t + q.uniform(0, spread), q.uniform(900, 2200), g, q.uniform(-.5, .5)) for _ in range(n)]
def pinball(t, g=.3):  # bumper "DING-DING-DING" + score-ticker rattle
    for j in range(3):
        k = tt(.18); x = (np.sign(np.sin(2 * np.pi * 1318 * k)) * .4 + np.sin(2 * np.pi * 1760 * k) + .4 * np.sin(2 * np.pi * 2637 * k)) * np.exp(-k * 14); F(x * g, t + j * .1, (-.3, .3, 0)[j])
    [m.tick(t + .05 + j * .022, j % 2 == 0, g * .45) for j in range(16)]
def fanfare(t, g=.35):  # "hip-hip-HOORAY" brass: short, short, long
    for o, d_, ch in ((0, .1, (62, 66, 69)), (.16, .1, (62, 66, 69)), (.32, .45, (66, 71, 74, 78))): F(sum(I.brass(n, d_) for n in ch) * g, t + o, 0)
def var_sting(t, g=.25): k = tt(.6); F(sum(saw(gl(mtof(n), mtof(n) * .94, .6)) for n in (59, 62, 65)) * .3 * fade(len(k), .01, .3) * g, t, .5); beep(t, 1760, .08, g * .4, .5)
def motor(t, d=.25, g=.15): k = tt(d); F(bp(saw(np.full(len(k), 90.0)) * (1 + .5 * np.sin(2 * np.pi * 40 * k)), 300, 3000) * fade(len(k), .02, .05) * g, t, .4); m.tick(t + d, True, g)
def whistle_tune(t0, notes, step=.14, g=.2, pan=.5):  # Brooks whistles (lips, not the ref whistle)
    for i, n in enumerate(notes): k = tt(step * .95); F(np.sin(2 * np.pi * mtof(n + 12) * (1 + .012 * np.sin(2 * np.pi * 6 * k)) * k) * fade(len(k), .02, .03) * g + .008 * noise(step * .95), t0 + i * step, pan)
def ref_whistle(t, d=.38, g=.3, pan=.4): k = tt(d); F(np.sin(2 * np.pi * 2900 * k + 2 * np.sin(2 * np.pi * 28 * k)) * (.65 + .35 * np.sin(2 * np.pi * 28 * k)) * fade(len(k), .01, .05) * g, t, pan)
def gust(t, d=.6, g=.35): k = tt(d); F(bp(noise(d), 200, 2500) * np.sin(np.pi * k / d) ** 1.5 * g, t, -.2); m.whoosh(t + .1, .4, g * .5, False, .4)
def freeze_shhk(t, g=.3): k = tt(.12); F(hp(noise(.12), 3000) * np.exp(-k * 25) * g, t, 0); m.tick(t, True, g * .6)
def bloop(t, g=.3): k = tt(.3); F(sine(gl(300, 950, .3) * (1 + .1 * np.sin(2 * np.pi * 18 * k))) * np.exp(-k * 7) * g, t, 0); bubbles(t + .1, 4, .07)
def mobile(t0, d=.7, g=.06): q = np.random.default_rng(7); [plink(t0 + j * .12, mtof(q.choice([78, 81, 83, 85, 90])), g, q.uniform(-.6, .6)) for j in range(int(d / .12))]
def tiny_snore(t, g=.22):  # "hnk-shhh" (a little hand snoring)
    k = tt(.3); F(bp(saw(np.full(len(k), 170.0)) * (1 + .7 * r.standard_normal(len(k))), 300, 2000) * np.sin(np.pi * k / .3) * g, t, .3); hiss(t + .33, .35, g * .5, 2500, .3)
def ceiling_creak(t, g=.35): rope_creak(t, .35, g, 60); [m.tick(t + .05 + j * .06, j % 2 == 0, g * .3) for j in range(5)]; F(lp(noise(.3), 2000) * fade(int(.3 * SR), .05, .1) * g * .2, t + .1, -.2)
def ka_pow(t, g=.45): m.boom(t, g * .6); m.pop(t, g, 600); m.firework(t + .05, g * .3, -.5)
def tv_click(t, g=.25): m.tick(t, True, g); k = tt(.25); F(sine(np.full(len(k), 15700.0)) * fade(len(k), .01, .05) * g * .1 + hp(noise(.25), 5000) * np.exp(-k * 15) * g * .3, t + .02, -.5)
def pundit(t, who_var, p=1.4, g=.5, pan=-.5):  # TV pundit shout: wordless "SHO-KAAA!" through a small TV speaker
    v = Voice('generic_m', ep=49, var=who_var); x = v._seq([v.syl('o', .14, p, p * 1.1, 1.0), v.syl('a', .35, p * 1.25, p * .95, 1.0, shake=.04)], [.02, 0]); m.put(m.vox, bp(x, 400, 3200), t, g, pan)
def spin(t, g=.25): k = tt(.5); F(sine(1200 + 600 * np.sin(2 * np.pi * 4 * k)) * fade(len(k), .02, .1) * g, t, -.5); m.whoosh(t, .4, g * .6, True, -.5)
def shutter(t, g=.3): m.tick(t, True, g); m.tick(t + .035, False, g * .8); k = tt(.15); F(np.sin(2 * np.pi * np.cumsum(np.linspace(3000, 5200, len(k))) / SR) * fade(len(k), .03, .05) * g * .12, t + .04, r.uniform(-.6, .6))
def murmur(t0, d, g=.1):  # press room: low babble of generic voices
    q = np.random.default_rng(21); out = np.zeros(int((d + .3) * SR))
    for j in range(8):
        v = Voice(['generic_m', 'generic_f'][j % 2], ep=49, var=300 + j); t = q.uniform(0, .2)
        while t < d - .2:
            x = v.syl(q.choice(['a', 'e', 'o', 'uh']), q.uniform(.07, .14), q.uniform(.9, 1.1), q.uniform(.85, 1.05), .6); i = int(t * SR); out[i:i + len(x)] += x[:len(out) - i]; t += q.uniform(.1, .25)
    put_crowd(lp(out / (np.abs(out).max() + 1e-9), 1800), t0, g, 0)
def poof(t, g=.45): k = tt(.4); F(lp(noise(.4), 1500) * np.exp(-k * 9) * g, t, -.4); m.whoosh(t, .3, g * .4)
def harp(t, notes=(59, 62, 66, 71, 74, 78, 83), step=.04, g=.18): [F(I.pluck(n, .7, .6) * g, t + i * step, -.6 + 1.2 * i / len(notes)) for i, n in enumerate(notes)]
def bricks(t, g=.6): m.crash(t, g * .4); m.thump(t, g); F(lp(noise(.6), 2500) * np.exp(-tt(.6) * 6) * g * .6, t, .6); [m.thud(t + .1 + j * .08, g * .35, .6 - .2 * j) for j in range(5)]
def game_show(t, g=.32):  # bright "DING-DING-DING! [correct]" (a totally different timbre from every NO)
    for j, f in enumerate((1568, 1976, 2349)): m.ding(t + j * .11, f, g, (-.3, 0, .3)[j])
    k = tt(.5); F((np.sin(2 * np.pi * 1046 * k) + np.sin(2 * np.pi * 1318 * k) + np.sin(2 * np.pi * 1568 * k)) * np.exp(-k * 3) * fade(len(k), .005, .1) * g * .35, t + .36, 0)
def brass_sting(t, g=.3): F(sum(I.brass(n, .35) for n in (59, 63, 66, 71)) * g, t, 0)
def clank(t, g=.3, pan=.5): m.clang(t, g * .25, pan); m.thud(t, g, pan)
def gulp(t, g=.5): k = tt(.22); F(sine(gl(260, 70, .22, .6)) * np.exp(-k * 9) * g, t, 0); m.pop(t + .12, g * .6, 220)
def shloop(t, g=.45): m.slurp(t, .35, g); k = tt(.3); F(sine(gl(700, 150, .3)) * fade(len(k), .01, .08) * g * .4, t + .05, 0)
def leg_kicks(t0, d=.75, g=.18): [m.thud(t0 + j * .09, g * (1 if j % 2 else .7), (-.25, .25)[j % 2]) for j in range(int(d / .09))]
def fwip(t, g=.25): m.whoosh(t, .12, g, True, -.6)
# ---------- per-character voices (vox2 formant voices; wordless, no TTS, no samples)
def P(dur=.02, lo=300, hi=1800, a=.6): return lambda v: bp(v.rng.standard_normal(int(dur * SR)), lo, hi) * np.exp(-np.arange(int(dur * SR)) / SR * 90) * a  # plosive
def Hh(dur=.05, a=.3): return lambda v: bp(v.rng.standard_normal(int(dur * SR)), 900, 4000) * fade(int(dur * SR), .01, .02) * a
def Mm(dur=.08, p=1.0): return lambda v: lp(v.syl('u', dur, p, p, .7), 450)
def vx(who, t, parts, gaps=None, g=.8, pan=0, lpf=None, cut=None):
    v = m.v(who); xs = [p(v) if callable(p) else v.syl(p[0], p[1], p[2], p[3], p[4] if len(p) > 4 else 1.0, **(p[5] if len(p) > 5 else {})) for p in parts]
    x = v._seq(xs, gaps if gaps is not None else [.02] * len(xs))
    if lpf: x = lp(x, lpf)
    if cut: x = x[:int(cut * SR)]; x = x * fade(len(x), .003, .012)
    m.put(m.vox, x, t, g, pan)
V = lambda who, what, *a: (lambda t, g=.7, pan=0: m.vo(who, what, t, g, pan, *a))
def mumble(who, t, n, step=.085, p=1.0, g=.6, pan=0, lpf=2600, seed=0):  # cartoon mumble line (the real words are on screen)
    q = np.random.default_rng(seed); parts = [(q.choice(['a', 'e', 'o', 'i', 'uh']), step * q.uniform(.7, 1.1), p * q.uniform(.9, 1.2), p * q.uniform(.85, 1.15), 1.0, {}) for _ in range(n)]
    vx(who, t, parts, [step * .25] * n, g, pan, lpf)
def robot_line(t, n=11, step=.042, g=.45):  # NO-BOT reads "it's the left hand, the left hand, tucked in": flat vocoder syllables
    q = np.random.default_rng(17); v = m.v('nobot')
    for j in range(n): m.put(m.vox, v.robot(q.choice(['i', 'e', 'a', 'uh']), step * .8, 1.0 + (.15 if j in (2, 3, 6, 7) else 0)), t + j * step, g, 0)
def heave_voice(t, j):  # "HNNNGH!" from both managers, harder each heave
    vx('arteta', t, [('uh', .35 + .05 * j, 1.0 + .12 * j, 1.25 + .15 * j, 1.0, {'shake': .08 + .03 * j})], g=.55 + .1 * j, pan=-.6, lpf=1500)
    vx('maresca', t + .03, [('uh', .35 + .05 * j, .95 + .12 * j, 1.2 + .15 * j, 1.0, {'shake': .08 + .03 * j})], g=.55 + .1 * j, pan=.6, lpf=1500)
    vx('doku', t + .12, [('a', .08, 2.0 + .2 * j, 1.7, .9, {'v2': 'u'})] * 3, [.03, .03, 0], .5, 0)   # "ow ow ow"

# ---------- THE CUE SHEET: one row (or more) per T key; every on-screen action has its own sound
CUES = [
 # B1 · XCU hook: the hair (pizzicato Mountain King alone)
 (0.0, 'stadium bed', lambda t: m.crowd(t, 2.6, .05)),
 (0.05, 'running boots', lambda t: [m.footstep(t + i / 9, .14, (i % 2 - .5) * .4) for i in range(11)]),
 (0.05, 'cheeks flap', lambda t: [squeak_rubber(t + i * .1, .05, 300, 260, .05) for i in range(3)]),
 (0.35, 'BWOING yank', lambda t: bwoing(t, .35)), (0.36, 'doku GAH', lambda t: vx('doku', t, [P(.02, 1500, 4000, .3), ('a', .22, 2.2, 1.8, 1.0, {'shake': .06})], [0, 0], .6)),
 (0.45, 'camera whoosh', lambda t: m.whoosh(t, .5, .25, False)),
 (0.5, 'rubber stretch creak', lambda t: stretch_creak(t, .62, .2)),
 (1.1, 'skid', lambda t: squeak_rubber(t, .12, 900, 700, .12, .2)),
 (1.2, 'TWANNNG snap', lambda t: twang(t, .85, -.4)),
 (1.25, 'afro boing-oing-oing', lambda t: afro_wobble(t, .35)),
 (1.6, 'clutch grab', lambda t: m.smack(t, .3, .2)),
 (1.65, 'doku MY HAIR!!', lambda t: vx('doku', t, [Mm(.05, 2.1), ('a', .16, 2.2, 2.4, 1.0, {'v2': 'i'}), Hh(.05), ('e', .4, 2.5, 2.0, 1.0, {'v2': 'uh', 'shake': .07})], [0, .02, 0, 0], .9, .2)),
 (1.95, 'timber palms up', lambda t: m.whoosh(t, .15, .12, True, -.4)),
 (2.0, 'halo ding + aaah', lambda t: (m.ding(t, 2637, .3, -.4), choir_aah(t + .02, .6, .14))),
 (2.1, 'timber hm-hm (innocent)', lambda t: vx('timber', t, [Mm(.12, 1.25), Mm(.16, 1.1)], [.07, 0], .7, -.4)),
 # B2 · VAR room, check 1: the hair (-6 dB CSI)
 (2.6, 'server hum', lambda t: server_hum(t, T['loose'] - t, .05)), (4.3, 'server hum', lambda t: server_hum(t, T['C'] - t, .05)),
 (2.7, 'robot boot bee-boo-BOOP', lambda t: boot(t)),
 (2.95, 'magnifier shing', lambda t: shing(t)),
 (3.1, 'tracking bips', lambda t: tracking(t, T['traceEnd'], 8)), (3.1, 'chair caster squeak', lambda t: caster(t, .9)),
 (4.05, 'SILENCE + plink ?', lambda t: plink(t + .02, 1760, .18, .3)),
 (4.3, 'gear whirr + psss', lambda t: (gears(t), hiss(t + .1, .35, .14, 4000, .5))),
 (4.6, 'STAMP 1 pomf', lambda t: stamp(t, 1, .9)), (4.68, 'robot "no." (tiny, high)', lambda t: robot(t, 'no', .22, 1.9, .5)),
 (4.85, 'brooks meh shrug', lambda t: (m.whoosh(t, .12, .1, True, .5), m.whoosh(t + .13, .12, .08, False, .5), vx('brooks', t + .05, [Mm(.12, 1.0), Mm(.15, .9)], [.05, 0], .35, .5))),
 (5.0, 'NOTHING GIVEN dun', lambda t: (m.pop(t, .25, 500), beep(t, 330, .15, .05, 0, False))),
 (5.3, 'doku sad trombone', lambda t: [F(bp(saw(gl(f, f * (.93 if i else 1), d_)), 250, 2000) * fade(len(tt(d_)), .02, .08) * .16, t + o, 0) for i, (f, d_, o) in enumerate(((330, .18, 0), (294, .45, .22)))]),
 (5.32, 'doku sob', lambda t: V('doku', 'cry', 'sob', .9)(t, .45)),
 # B3 · goals montage (fast-forward trap) + Cherki detention
 (5.8, 'tape fast-forward', lambda t: m.tape_rewind(t, .25, .2)),
 (5.9, 'giant footsteps', lambda t: [giant_step(t + i * .2, .45) for i in range(2)]),
 (6.1, 'STOMP rumble', lambda t: (giant_step(t, .8), sub_boom(t, .35))),
 (6.3, 'KA-THOOM kick', lambda t: cannon(t, .7)),
 (6.5, 'goal 0-1 (City end, thin)', lambda t: goal(t, .9, home=False)),
 (6.55, 'parachute FWUMP', lambda t: fwump(t, .4)),
 (6.95, 'havertz sproing', lambda t: m.spring(t, .35, .45)),
 (7.0, 'bug tick 40', lambda t: m.tick(t, True, .12)),
 (7.15, 'header BOING', lambda t: m.boing(t, .45, .35, 300, 700)),
 (7.3, 'goal 1-1 (home roar)', lambda t: goal(t, 1.0)), (7.32, 'neck slinky', lambda t: m.spring(t, .2, .3)),
 (7.55, 'bug tick 48', lambda t: m.tick(t, True, .12)),
 (7.6, 'enzo zip!', lambda t: m.zip(t, .35)),
 (7.8, 'kick thunk', lambda t: m.thwack(t, .6, .2)),
 (8.0, 'goal 1-2 (horn cut short)', lambda t: goal(t, .8, home=False, horn_d=.18)), (8.05, 'hammock sag + chalk erase', lambda t: (rope_creak(t, .3, .12, 110), hiss(t + .1, .3, .05, 2000))),
 (8.45, 'whip pan', lambda t: m.whip(t - .1, .45)),
 (8.6, 'classroom clock', lambda t: tick_tock(t, T['D'], .5, .18)),
 (8.7, 'chalk screech x3', lambda t: [chalk(t + i * .13, .11, .18) for i in range(3)]),
 (9.1, 'maresca mm-mm', lambda t: vx('maresca', t, [Mm(.12, 1.15), Mm(.18, .95)], [.06, 0], .7, .6)),
 (9.3, 'balloon inflate squeal', lambda t: squeak_rubber(t, .5, 420, 1900, .3)),
 (9.8, 'POP!', lambda t: big_pop(t, .8)), (9.85, 'party blower pweee', lambda t: party_blower(t, .45, .22)), (9.82, 'cherki ow', lambda t: V('generic_m', 'yelp')(t, .35, -.2)),
 # B4 · Eze corner, soap gloves, the hip = 2-2; VAR check 2 inset
 (10.05, 'corner whistle', lambda t: ref_whistle(t, .25, .14, .5)),
 (10.1, 'crowd ooooh', lambda t: crowd_voices(t, 1.4, 'o', .9, 1.3, 18, .3, 1)), (10.12, 'ball glint', lambda t: m.ding(t, 3520, .12, .7)),
 (10.3, 'soap sh-wing + squelch', lambda t: (glint(t, .2), squelch(t + .12, .3))),
 (10.6, 'cross whoosh', lambda t: (m.thwack(t - .05, .4, .6), m.whoosh(t, .35, .35, True, .5))),
 (10.9, 'tiny boop (nudge.)', lambda t: boop(t, .3)),
 (11.0, 'fumble SPLORT', lambda t: splort(t, 240, .4)), (11.05, 'SPLORT slips (higher)', lambda t: [splort(t + .12 + i * .11, 300 + 90 * i, .35) for i in range(2)]),
 (11.4, 'PINBALL hip DING-DING-DING', lambda t: pinball(t, .32)),
 (11.6, 'goal 2-2 HUGE home roar', lambda t: (goal(t, 1.3), m.crash(t, .3))),
 (11.7, 'HIP-HIP-HOORAY fanfare', lambda t: fanfare(t, .45)),
 (11.8, 'timber yay + hip wiggle', lambda t: (V('timber', 'yay')(t, .6, -.3), [m.boing(t + .1 + i * .16, .12, .12, 400, 520, -.3) for i in range(3)])),
 (11.85, 'donnarumma slides (foam)', lambda t: (squeak_rubber(t, .4, 600, 300, .12, .4), bubbles(t + .1, 6, .07, .6), V('donnarumma', 'groan', .6)(t + .1, .35, .4))),
 (12.3, 'split-screen slide + VAR sting', lambda t: (m.whoosh(t - .1, .25, .3, True, .5), var_sting(t, .25))),
 (12.5, 'microscope focus whirr', lambda t: motor(t, .25, .16)),
 (12.9, 'hydraulic PSSSHHT', lambda t: piston(t, .3, .35)),
 (13.2, 'STAMP 2 KA-CHUNK', lambda t: stamp(t, 2, 1.0)), (13.27, 'robot "NO." (mid)', lambda t: robot(t, 'no', .32, 1.0, .65, .5)),
 (13.5, 'GOAL STANDS ding', lambda t: m.ding(t, 1568, .28, .5)),
 (14.0, 'inset slides out', lambda t: m.whoosh(t - .1, .22, .25, False, .5)),
 # B5 · 90+7': Foden corner, Gvardiol header, the arm, Brooks plays on
 (14.2, 'stoppage-time clock', lambda t: tick_tock(t, T['freeze'], .25, .12)),
 (14.25, 'corner whistle', lambda t: ref_whistle(t, .22, .12, .6)),
 (14.3, 'corner thwack', lambda t: m.thwack(t, .6, .7)), (14.5, 'cross whoosh', lambda t: m.whoosh(t, .3, .3, True, .4)),
 (14.8, 'gvardiol rocket FWOOOSH', lambda t: (m.whoosh(t, .45, .45), F(lp(noise(.5), 900) * np.exp(-tt(.5) * 4) * .3, t, 0), m.slide_whistle(t + .02, True, .35, .22))),
 (15.0, 'header thock + slow-mo swoop', lambda t: (m.thud(t, .45), m.thwack(t, .35), m.slowdown(t + .02, .5, .3))),
 (15.1, 'heartbeat x2', lambda t: [m.heartbeat(t + k * .25, .35) for k in range(2)]),
 (15.6, 'BOINK (tucked arm)', lambda t: (m.boing(t, .5, .3, 260, 140), m.bonk(t, .35, -.3))), (15.62, 'arm jelly wobble', lambda t: m.spring(t, .18, .4)),
 (15.8, 'City "PEN!!" x5', lambda t: [vx(w, t + o, [P(.02, 300, 1500, .6), ('e', .3, p_, p_ * .9, 1.0, {'shake': .04}), Mm(.06, p_ * .9)], [0, 0, 0], .45, pn) for w, o, p_, pn in
                                       (('gvardiol', 0, 1.6, .2), ('generic_m', .03, 1.7, .5), ('big', .05, 1.5, .7), ('generic_m', .07, 1.8, .35), ('kid', .09, 1.3, .6))]),
 (15.82, 'crowd uproar', lambda t: (roar(t, .35, 1.2, 158), boos(t + .2, .2, 1.0, 1580, .6))),
 (16.2, 'brooks whistles a tune', lambda t: whistle_tune(t, [71, 73, 74, 76], .12, .2, .6)),
 (16.25, 'City end boos', lambda t: boos(t, .32, 1.2, 1625, .7)),
 (16.3, 'gust FWOOSH', lambda t: gust(t, .5, .35)),
 (16.8, 'freeze shhk + record scratch', lambda t: (freeze_shhk(t, .35), scratch(t + .02, .45))),
 # B6 · VAR room, check 3: "left hand, tucked in" (lullaby, then the bus stamp DROP)
 (17.4, 'computer beeps', lambda t: [beep(t + j * .09, [880, 1320, 990, 1760][j % 4], .04, .06, .3) for j in range(4)]), (17.4, 'server hum', lambda t: server_hum(t, T['stamp3'] - t, .04)),
 (17.5, 'enhance beep-beep-BEEP', lambda t: (beep(t, 1000, .06, .13), beep(t + .1, 1000, .06, .13), beep(t + .2, 1500, .16, .16))),
 (17.7, 'robot reads the line', lambda t: robot_line(t, 11, .042, .42)), (17.78, '"left hand" beeps', lambda t: (beep(t, 2000, .05, .14, 0, False), beep(t + .17, 2000, .05, .14, 0, False))),
 (18.2, 'monitor ripple bloop', lambda t: bloop(t, .3)),
 (18.4, 'blanket fwump + mobile tinkle', lambda t: (F(lp(noise(.3), 600) * np.sin(np.pi * tt(.3) / .3) * .25, t, .2), mobile(t + .1, .7, .05))),
 (18.9, 'hand snores hnk-shhh', lambda t: tiny_snore(t, .22)),
 (19.15, 'ceiling CRRRK', lambda t: ceiling_creak(t, .35)), (19.3, 'falling stamp whistle', lambda t: m.slide_whistle(t, False, .2, .18)),
 (19.5, 'STAMP 3 KA-BOOOOM (biggest)', lambda t: stamp(t, 3, 1.0)), (19.62, 'robot squashed "no..."', lambda t: robot(t, 'no', .3, 2.4, .55, 0, squash=1)),
 (19.55, 'screens shatter into NO pixels', lambda t: pixels(t, .1)),
 (19.6, 'dust hiss + one lullaby plink', lambda t: (hiss(t, 1.0, .08, 1500), plink(t + .45, mtof(78), .18, .1))),
 (19.7, 'City end boos', lambda t: boos(t, .3, 1.4, 1970, .6)),
 (20.0, 'TV click + KA-POW + "SHOCKER!"', lambda t: (tv_click(t, .25), ka_pow(t + .08, .4), pundit(t + .1, 1, 1.3, .5, -.5))),
 (20.3, 'spin wheeeoo + "SHOCKING!"', lambda t: (spin(t, .2), pundit(t + .15, 2, 1.15, .45, -.5))),
 (20.6, 'PL tag dry ding', lambda t: m.ding(t, 1175, .22, .2)),
 (20.75, 'full-time whistle', lambda t: [ref_whistle(t + o, d_, .14, .5) for o, d_ in ((0, .12), (.16, .12), (.32, .3))]),
 # B7 · press room: Maresca's quote, Gyokeres the keeper, the first YES
 (21.2, 'press murmur', lambda t: murmur(t, 2.3, .07)),
 (21.2, 'camera shutters + TING x3', lambda t: [(shutter(t + o, .28), m.ding(t + o + .02, 3136 + 300 * i, .16, .1 * i)) for i, o in enumerate((0, .1, .2))]),
 (21.35, 'maresca line 1 (mumble)', lambda t: mumble('maresca', t, 7, .075, 1.0, .65, .1, seed=1)),
 (21.9, 'pull-back whoosh', lambda t: m.whoosh(t, .4, .2, False)),
 (22.3, 'maresca line 2 (mumble)', lambda t: mumble('maresca', t, 5, .07, 1.15, .65, .1, seed=2)),
 (22.4, 'eyebrow boing-boing', lambda t: (m.boing(t + .05, .2, .12, 500, 800, .1), m.boing(t + .2, .2, .12, 520, 820, .1))),
 (22.7, 'magic POOF + harp gliss', lambda t: (poof(t, .45), harp(t + .03))),
 (23.0, 'gyokeres hup! + glove THWAP', lambda t: (vx('gyokeres', t - .08, [('u', .1, 1.5, 1.7, 1.0, {'h': .04}), P(.02, 300, 1200, .4)], g=.7, pan=-.4), m.whoosh(t - .1, .2, .25), m.smack(t + .05, .6, -.4), m.thud(t + .3, .4, -.4))),
 (23.05, 'reporters ooooh', lambda t: crowd_voices(t, .7, 'o', 1.0, 1.25, 8, .2, 2, lpf=2000)),
 (23.35, 'brick wall KRSSSH', lambda t: bricks(t, .6)),
 (23.45, 'record scratch -> silence', lambda t: scratch(t, .5)),
 (23.7, 'GREEN STAMP DING-DING-DING', lambda t: (game_show(t, .35), m.thump(t, .3))), (23.78, 'robot "YES." (first time)', lambda t: robot(t, 'yes', .38, 1.5, .75, 0, ring=30.0)),
 (24.0, 'crowd ayyy + brass sting', lambda t: (crowd_voices(t, .7, 'e', 1.1, 1.4, 10, .22, 3), brass_sting(t + .02, .3), V('gyokeres', 'laugh', 'snicker', .4)(t + .1, .35, -.4))),
 (24.25, 'facepalm SLAP + squeaky shine', lambda t: (m.smack(t, .7, .1), m.squeak(t + .12, .25, .1), m.ding(t + .14, 4186, .12, .1))),
 # B8 · tug-of-war with Doku's hair, the snap, the swallow, the 4th-wall stamp
 (24.6, 'stadium bed', lambda t: m.crowd(t, 1.4, .08)),
 (24.7, 'managers grip grunts', lambda t: (V('arteta', 'grunt')(t, .5, -.6), V('maresca', 'grunt')(t + .05, .5, .6), squeak_rubber(t, .15, 400, 300, .1))),
 *[(h, f'heave {j + 1} HNNNGH + rope creak', (lambda j_: lambda t: (heave_voice(t, j_), rope_creak(t, .35, .2 + .06 * j_, 80 + 10 * j_, (-.5, .5, -.5)[j_]), m.whoosh(t, .2, .12, j_ % 2 == 0)))(j)) for j, h in enumerate(T['heave'])],
 (25.9, 'card-mime fwip + crowd huh?', lambda t: (fwip(t, .25), crowd_voices(t + .08, .35, 'uh', .95, 1.35, 12, .2, 4))),
 (26.0, 'SILENCE + one rope creeeak', lambda t: (rope_creak(t + .02, .17, .16, 70), vx('arteta', t + .04, [('uh', .08, 1.0, .8, .6, {})], g=.25, pan=-.6), vx('maresca', t + .06, [('uh', .08, .95, .75, .6, {})], g=.25, pan=.6))),
 (26.2, 'double TWANNNG (callback)', lambda t: (twang(t, .75, -.6), twang(t + .015, .75, .6, .94))),
 (26.25, 'managers fly whooshes', lambda t: (m.whoosh(t, .2, .3, True, -.6), m.whoosh(t + .02, .2, .3, True, .6))),
 (26.45, 'BONK + birdies', lambda t: (m.bonk(t, .7, -.1), m.bonk(t + .01, .6, .1), m.tweet(t + .1, 3, .12))),
 (26.5, 'afro SHLOOP + GULP', lambda t: (shloop(t, .45), gulp(t + .15, .5))),
 (26.55, 'muffled mmf! mmf!', lambda t: (vx('arteta', t, [Mm(.1, 1.3), Mm(.12, 1.4)], [.06, 0], .4, -.2, lpf=400), vx('maresca', t + .1, [Mm(.1, 1.2), Mm(.12, 1.3)], [.06, 0], .4, .2, lpf=400))),
 (26.6, 'legs kicking + crowd laugh', lambda t: (leg_kicks(t, .75, .16), put_crowd(crowd_mix('laugh', 1.0, n=16, seed=4926), t, .2, 0), V('doku', 'hmph')(t + .05, .4))),
 (26.75, 'robot clank-clank', lambda t: [clank(t + i * .1, .25, .6) for i in range(2)]),
 (26.95, 'robot "Review..."', lambda t: (robot(t, 'review', .25, 1.1, .6, .2), m.whoosh(t, .15, .1, True, .3))),
 (27.2, 'STAMP 4 glass KRAK-THUNK', lambda t: stamp(t, 4, 1.0)), (27.25, 'crack spreads', lambda t: [m.tick(t + j * .03, j % 2 == 0, .12) for j in range(5)]),
]
# coverage check: every T action key has a cue at its time (±0.12 s)
keys = [(k, v) for k, v in T.items() if not isinstance(v, list)] + [('heave', h) for h in T['heave']]
times = sorted(c[0] for c in CUES); miss = [k for k, v in keys if len(k) > 1 and k not in ('END', 'CTA') and min(abs(v - x) for x in times) > .12]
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
desk.duck('music', [T['yank'], T['snap'], T['g1'], T['g2'], T['g3'], T['g4'], T['stamp2'], T['arm'], T['appeal'], T['stamp3'], T['neville'], T['yes'], T['snap2'], T['stamp4']], .4, .15, .4)
desk.room('fx', 'room', .12); desk.room('crowd', 'stadium', .22); desk.room('vox', 'room', .06)
print(desk.master(sys.argv[1], os.path.join(H, 'release', 'stems')), f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
