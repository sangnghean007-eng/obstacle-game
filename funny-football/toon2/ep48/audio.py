"""Ep48 "Poke the Hive" (v5) sound — fully synthesized, timed to the LOCKED `const T` in script_team.md.
The HOOK is our own phonk arrangement of "Flight of the Bumblebee" (Rimsky-Korsakov, public domain):
clean music-box intro (alone, 0-2 s) → DROP on the first sting/launch → harder 2nd phrase in the chase → lo-fi -8 dB dressing-room break
→ crane build → 0.2 s silence → BIGGER drop on the eruption → -10 dB heartbeat hush → hit on 0-4 → silence + violin → -8 dB press-room bell
→ full reprise → silence before the poke → hit → dead black → hook tag under the CTA.
Every on-screen action has its own cue (CUES), per-character voices (vox2), a real crowd BOO and a wordless fan chant."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst, mtof, lp, hp, bp
from mix import Desk, reverb_ir
from fx2 import Mix2
from vox2 import crowd as crowd_mix, Voice
from scipy.signal import fftconvolve
# ---------- the LOCKED timeline (copy of `const T` in script_team.md; the animation and the sound share this clock)
T = dict(A=0.0, boop=0.15, beeWake=0.45, beeBack=0.6, pullBack=0.7, pullEnd=1.3, handOver=1.5, pokeIt=1.6, gulp=2.0,
         B=2.4, tiptoe=2.5, poke1=3.5, freeze1=3.55, wilsonOut=3.95, sting1=4.25, launch1=4.3, kick1=4.6, dive1=4.65, g1=4.9, amadLaugh=5.0, fall1=5.1, land1=5.5,
         C=6.0, poleOut=6.1, poleEnd=6.6, poke2=6.9, wilsonOut2=7.1, amadStop=7.25, chase=7.4, amadHide=8.0, sting2=8.1, launch2=8.15, kick2=8.35, dive2=8.4, g2=8.6, land2=9.1,
         D=9.4, donut=9.55, marker=9.6, planB=10.0, slap=10.5, nod1=10.7, nod2=10.95, nod3=11.2, bounce=11.4,
         E=11.8, crane=11.9, craneStop=12.6, swing=12.7, poke3=13.3, wobbleEnd=13.9, hush=13.9, uhoh=14.1, erupt=14.3, flee=14.4, sting3=14.6, whistle=14.75, cross=14.85, header=15.1, g3=15.2,
         F=15.6, shh=15.8, schade=16.1, flick=16.5, chip=16.6, bonk=17.05, g4=17.1, turnstile=17.1, boo=17.2, look=17.8, tear=18.0, waiter=18.2,
         G=19.0, flash=19.0, quote=19.2, copy=20.0, paste=20.4, micBee=21.5, swat=21.9, sting5=22.2, inflate=22.2, lift=22.7,
         H=23.2, deflate=23.3, landP=23.75, drop=[23.8, 23.9, 24.0, 24.1, 24.2, 24.3], bees=24.4, grow=24.5, growEnd=25.0, brunoNo=25.0,
         tiptoe2=25.1, brace=25.8, turn=26.0, poke4=26.15, magpie=26.3, backTap=26.4, erupt2=26.45, brawl=26.5, black=26.9, eyes=27.0, ow=27.2, CTA=27.4, END=29.8)
D = T['END']
N = int(D * SR); m = Mix2(D, ep=48); r = np.random.default_rng(4848)
CR = np.zeros((N, 2))                                   # crowd bus (boos, groans, chant) — its own room
CUTS = [T['freeze1'], T['amadStop'], T['hush'], T['look'], T['brace'], T['black']]   # hard "cut to silence" points (tails chopped, reverb too)

# ---------- THE HOOK: "Flight of the Bumblebee" (public domain) as a phonk banger — our own arrangement + synthesis. 140 bpm, A minor.
BPM = 140; ST = 60 / BPM / 4; I = Inst(np.random.default_rng(4848))
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}
def put(k, x, t, g=1.0):
    i = int(t * SR); x = np.asarray(x) * g; n = min(len(x), N - i)
    if 0 <= i < N and n > 0: stems[k][i:i + n] += x[:n]
BEE1 = [81, 80, 79, 78, 77, 82, 81, 80, 81, 80, 79, 78, 77, 78, 79, 80]     # the famous chromatic buzz (transposed)
BEE2 = [76, 75, 74, 73, 72, 77, 76, 75, 76, 75, 74, 73, 72, 73, 74, 75]
RUN = [76, 77, 78, 79, 80, 81, 82, 83, 84, 83, 81, 79, 76, None, 81, None]
PHRASE = BEE1 + BEE1 + BEE2 + RUN                                              # 4 bars
def melody(t0, t1, inst='saw', g=.5, k='lead', every=1, oct=0, i0=0, ring=1.0):
    t, i = t0, i0
    while t < t1 - 1e-6:
        n = PHRASE[(i * every) % len(PHRASE)]
        if n is not None:
            nn = n + 12 * oct; dd = ST * every * .95
            x = I.lead(nn, dd, 'saw') if inst == 'saw' else I.bell(nn, dd * 3 * ring) if inst == 'bell' else I.lead(nn, dd, 'square') if inst == 'square' else I.pluck(nn, dd * 2) if inst == 'pluck' else I.vox_chop(nn, dd)
            put(k, x, t, g * (1.6 if inst == 'saw' else 1.0))   # saw lead sits up front in the drops: the tune must read over the 808
        t += ST * every; i += 1
def beat(t0, t1, hard=False, g=1.0, kick_only=False):
    pat = {'kick': 'K.....K...K.....' if not kick_only else 'K...K...K...K...', 'clap': '....C.......C...', 'cow': 'x..x..x...x..x..'}
    bassline = [45, 45, 48, 45, 43, 43, 45, 40]; t, i = t0, 0
    while t < t1 - 1e-6:
        s16 = i % 16
        if pat['kick'][s16] == 'K': put('drums', I.kick(.4, 1.2 if hard else 1.0), t, .9 * g)
        if not kick_only:
            if pat['clap'][s16] == 'C': put('drums', I.clap(), t, .55 * g)
            if hard or s16 % 2 == 0: put('drums', I.hat(), t, (.18 if s16 % 4 else .26) * g)
            if pat['cow'][s16] == 'x': put('chords', I.cowbell(), t, .5 * g)            # phonk cowbell
        if s16 % 4 == 0: n = bassline[(i // 4) % len(bassline)]; put('bass', I.k808(n, ST * 4 * .98), t, .55 * g)
        t += ST; i += 1
def riser(t0, d, g=.4): put('chords', I.riser(d), t0, g)
def impact(t, g=.6): put('drums', I.impact(1.8), t, g)
def at(t): return round((t - T['launch1']) / ST)                               # phrase position, so later sections continue the tune
# B1/B2 intro: music box ALONE, fast 16ths so the Bumblebee is recognisable from frame 0 (the hum is ducked under it)
melody(0.0, T['freeze1'], 'bell', .62, 'lead', every=1, ring=.6); melody(0.0, T['freeze1'], 'pluck', .22, 'chords', every=4, oct=-2)
riser(T['wilsonOut'], T['launch1'] - T['wilsonOut'] + .05, .5)
# DROP 1 on the launch
impact(T['launch1'], .55); beat(T['launch1'], T['amadStop'] + .05); melody(T['launch1'], T['amadStop'], 'saw', .30)
# 2nd phrase, harder: the chase (vocal chops double the hook an octave down)
beat(T['chase'], T['D'], hard=True); melody(T['chase'], T['D'], 'saw', .30, i0=at(T['chase'])); melody(T['chase'], T['D'], 'vox', .2, 'chords', oct=-1, i0=at(T['chase']))
# BREAK: half-time dressing room — square motif half speed, soft beat (filtered + slapback below, -8 dB)
melody(T['D'], T['E'], 'square', .2, 'lead', every=2, oct=-1); beat(T['D'], T['E'], g=.7)
# BUILD: crane — four-on-the-floor kick + 808, the tune half speed, riser into the KA-BONK
beat(T['E'], T['hush'], g=.8, kick_only=True); melody(T['E'], T['hush'], 'saw', .22, every=2); riser(T['swing'], T['poke3'] - T['swing'], .5); impact(T['poke3'], .5)
# BIGGER DROP on the eruption
impact(T['erupt'], .8); put('drums', I.crash(2.0), T['erupt'], .5); beat(T['erupt'], T['F'] + .05, hard=True, g=1.1)
melody(T['erupt'], T['F'], 'saw', .34, i0=at(T['erupt'])); melody(T['erupt'], T['F'], 'vox', .26, 'chords', oct=-1, i0=at(T['erupt']))
# HUSH: Plan C — heartbeat 808 + a thin drone
for k in range(3): t = T['F'] + k * .5; put('bass', I.k808(45, .25), t, .5); put('bass', I.k808(45, .2), t + .18, .32)
put('chords', I.strings(57, T['g4'] - T['F']), T['F'], .35)
# HIT on 0-4 (one bar, dies before Bruno's stare)
impact(T['g4'], .8); put('drums', I.crash(1.5), T['g4'], .45); beat(T['g4'], T['look'] - .05, hard=True); melody(T['g4'], T['look'] - .05, 'saw', .3, i0=at(T['g4']))
# PRESS ROOM: sad bell version, descending 808 (-8 dB)
for i, n in enumerate([45, 44, 43, 42]): put('bass', I.k808(n, 1.0), T['G'] + i * 1.05, .45)
melody(T['G'], T['H'], 'bell', .3, 'lead', every=4)
# REPRISE (full arrangement) → out at the brace
impact(T['H'], .5); beat(T['H'], T['brace'], g=1.0); melody(T['H'], T['brace'], 'saw', .28); melody(T['H'], T['brace'], 'bell', .2, 'chords', every=2, oct=1)
# HIT on the magpie poke → black
impact(T['poke4'], .7); beat(T['poke4'], T['black'], hard=True, g=1.1); melody(T['poke4'], T['black'], 'saw', .32, i0=at(T['poke4']))
# CTA: button chord, then the hook TAG (loopable: ends on the phrase pickup)
for n in (57, 60, 64, 69): put('chords', I.brass(n, .7), T['CTA'], .45)
impact(T['CTA'], .55); melody(T['CTA'] + .3, D - .05, 'saw', .26); melody(T['CTA'] + .3, D - .05, 'bell', .22, 'chords', every=2, oct=1); beat(T['CTA'] + .3, D - .05, g=.8)

# ---------- music dynamics: the contrast plan from the beat sheet (dB, applied AFTER the bus compressors so it survives)
ENV = [(0, 0), (T['freeze1'] - .02, 0), (T['freeze1'], -80), (T['wilsonOut'] - .01, -80), (T['wilsonOut'], -6), (T['launch1'], 0),
       (T['amadStop'] - .01, 0), (T['amadStop'], -80), (T['chase'] - .01, -80), (T['chase'], 0), (T['D'] - .03, 0), (T['D'] + .03, -8),
       (T['E'] - .03, -8), (T['E'] + .03, -6), (T['poke3'], -1), (T['hush'] - .02, 0), (T['hush'], -80), (T['erupt'] - .01, -80), (T['erupt'], 1),
       (T['F'] - .05, 1), (T['F'] + .08, -10), (T['g4'] - .02, -10), (T['g4'], 0), (T['look'] - .2, -2), (T['look'], -80), (T['G'] - .02, -80), (T['G'] + .05, -8),
       (T['H'] - .02, -8), (T['H'], 0), (T['brace'] - .02, 0), (T['brace'], -80), (T['poke4'] - .01, -80), (T['poke4'], 0), (T['black'] - .005, 0), (T['black'], -80),
       (T['CTA'] - .01, -80), (T['CTA'], 0), (T['CTA'] + .5, -3), (D - .15, -3), (D, -80)]
def env_curve(pts):
    k = np.arange(int((D + .5) * SR) + 10) / SR; db = np.interp(k, [p[0] for p in pts], [p[1] for p in pts]); return np.where(db <= -79, 0, 10 ** (db / 20))

class Desk48(Desk):  # Desk + post-compressor music envelope + reverb that is chopped at the hard cuts (so "silence" really is silent)
    def _bus_chain(self, k, x):
        kind, wet = self.sends[k]; self.sends[k] = ('none', 0); y = super()._bus_chain(k, x); self.sends[k] = (kind, wet)
        ir = reverb_ir(kind)
        if ir is not None and wet > 0:
            src = y.mean(axis=0); w = np.zeros_like(y); edges = [0] + sorted(int(c * SR) for c in CUTS) + [self.n]
            for a, b in zip(edges[:-1], edges[1:]):  # each segment's tail stops at the next hard cut
                if b > a: seg = np.stack([fftconvolve(src[a:b], ir[c])[:b - a] for c in range(2)]); w[:, a:b] += seg
            y = y + w * wet
        if k in ('music', 'drums', 'bass'): y = y * MENV[:y.shape[1]]
        return y * GATE[:y.shape[1]]
desk = Desk48(D)
MENV = env_curve(ENV)
GATE = env_curve([(0, 0), (T['black'] - .004, 0), (T['black'], -80), (T['eyes'] - .004, -80), (T['eyes'], 0), (D + .5, 0)])  # true black: 0.1 s of nothing
desk.add_stems(stems); desk.b['drums'] *= .7; desk.b['bass'] *= .8   # drums/808 a notch down so the Bumblebee line reads on a phone speaker
def lofi(bus, t0, t1, f=900, slap=.16):  # dressing room: lowpass + slapback echo on the music buses
    x = desk.b[bus]; y = lp(x, f) if bus != 'bass' else x; k = np.arange(x.shape[1]) / SR
    msk = np.clip(np.minimum((k - t0) / .04, (t1 - k) / .04), 0, 1); e = np.roll(y, int(slap * SR), axis=1) * .35
    desk.b[bus] = x * (1 - msk) + (y + e) * msk
for b_ in ('music', 'drums', 'bass'): lofi(b_, T['D'], T['E'])

# ---------- SFX helpers (F places on the fx bus as F(x, t, pan); Mix.f's 3rd arg is gain, not pan)
def F(x, t, pan=0, g=1.0): m.put(m.fx, x, t, g, pan)
def tt(dur): return np.arange(max(1, int(dur * SR))) / SR
def noise(dur): return r.standard_normal(len(tt(dur)))
def fade(n, a=.005, rr=.03): e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(rr * SR))); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def saw(f): ph = np.cumsum(f) / SR; return 2 * (ph % 1) - 1
def buzz(t0, dur, n=1, g=.08, pan=0, f=190):  # bees: n detuned buzzing voices
    k = tt(dur); x = np.zeros(len(k))
    for i in range(n):
        ff = f * (1 + .06 * r.standard_normal()) * (1 + .05 * np.sin(2 * np.pi * (3 + i % 5) * k + i)); x += saw(ff) * (0.7 + 0.3 * np.sin(2 * np.pi * 230 * k))
    F(bp(x, 120, 6000) / max(1, np.sqrt(n)) * np.minimum(1, k * 4) * np.minimum(1, (dur - k) * 4) * g, t0, pan)
def pan_buzz(t0, dur, g=.14, f=230, swings=1.4):  # a bee chasing left-right-left (pan follows the sine path)
    step = .05
    for j in range(int(dur / step)):
        k = tt(step); u = j * step; ff = f * (1 + .15 * np.cos(2 * np.pi * swings * u)); x = saw(np.full(len(k), ff)) * (0.7 + 0.3 * np.sin(2 * np.pi * 240 * (k + u)))
        F(x * fade(len(k), .005, .005) * g, t0 + u, .85 * np.sin(2 * np.pi * swings * u))
def doppler_buzz(t0, dur, g=.12, f=220, pan0=.6, pan1=-.2):  # one bee zooming in/past: pitch + pan sweep
    k = tt(dur); ff = f * (1.25 - .5 * k / dur); x = saw(ff) * (0.7 + 0.3 * np.sin(2 * np.pi * 240 * k)) * np.sin(np.pi * k / dur)
    h = len(k) // 2; F(x[:h] * g, t0, pan0); F(x[h:] * g, t0 + h / SR, pan1)
def bee_voice(t, d=.32, f0=260, f1=480, g=.35):  # angry "BZZ?!" — buzz through an 'i' formant, rising like a question
    k = tt(d); x = saw(np.linspace(f0, f1, len(k)) ** 1) * (1 + .6 * np.sin(2 * np.pi * 70 * k)); x = bp(x, 1800, 3400) + .6 * bp(x, 250, 500)
    F(x * fade(len(k), .01, .06) * g, t, 0)
def eep(t, g=.25): k = tt(.09); F(np.sin(2 * np.pi * np.cumsum(np.linspace(1500, 2400, len(k))) / SR) * fade(len(k), .005, .03) * g, t, .1)
def tok(t, g=.5, f=820, pan=-.1):   # stick on wood: woody knock (f lower = bigger stick)
    k = tt(.14); x = (np.sin(2 * np.pi * f * k) * .6 + np.sin(2 * np.pi * f * 1.66 * k) * .3) * np.exp(-k * 45) + lp(noise(.14), 3000) * np.exp(-k * 80) * .5; F(x * g, t, pan)
def rumble(t, d=.8, g=.3):  # angry hive: low swelling multi-buzz
    k = tt(d); x = sum(np.sin(2 * np.pi * np.cumsum(110 * (1 + .03 * i) * (1 + .1 * np.sin(2 * np.pi * 7 * k + i))) / SR) for i in range(6)) / 6
    F(x * np.minimum(1, k * 3) * np.minimum(1, (d - k) * 4) * g * 2, t, 0)
def sting(t, g=.5, f0=3000, pan=0):  # needle "thwip" (f0 varied so the 6 stings stay fresh)
    k = tt(.08); F(np.sin(2 * np.pi * np.cumsum(f0 + 30000 * k) / SR) * np.exp(-k * 30) * g, t, pan); m.pop(t + .05, g * .6, f0 * .6, pan); m.whip(t - .2, g * .25, pan)
def pizz(t, note, g=.35, pan=0): F(I.pluck(note, .35, .4) * fade(int(.35 * SR), .001, .08) * g, t, pan)
def tiptoe(t0, notes, step, g=.4): [pizz(t0 + i * step, n, g, (i % 2 - .5) * .3) for i, n in enumerate(notes)]
def cricket(t, g=.12):
    for j in range(3): k = tt(.06); F(np.sin(2 * np.pi * 4700 * k) * (.5 + .5 * np.sin(2 * np.pi * 55 * k)) * fade(len(k), .005, .01) * g, t + j * .09, .5)
def rocket(t, g=.4): m.whoosh(t, .55, g); k = tt(.6); F(lp(noise(.6), 900) * np.exp(-k * 4) * g * .8, t, 0); m.slide_whistle(t + .02, True, .45, g * .6)
def horn(t, g=.22, d=.42):  # stadium goal horn — kept SHORT so the welt gag sits on top
    k = tt(d); x = sum(saw(np.full(len(k), f)) for f in (155, 196, 233)); F(bp(x, 150, 2500) * fade(len(k), .02, .1) * g, t, .1)
def welt(t, n, g=.45):  # the running gag: "boing-ding", a step higher for every goal number
    m.boing(t + .02, g, .35, 200 + 40 * n, 520 + 120 * n); m.ding(t + .2, 1568 * 2 ** ((n - 1) * 2 / 12), g * .9)
def goal(t, n, g=1.0, welt_g=.45):
    m.net(t, .65 * g); horn(t + .03, .2 * g); welt(t, n, welt_g)
    put_crowd(crowd_mix('groan', 1.1, n=16, seed=480 + n), t + .1, .28 * g, 0)                     # home end: "ohhh"
    put_crowd(crowd_mix('cheer', 1.0, n=8, seed=490 + n), t + .05, .12 * g, .7)                     # away end, far right
def put_crowd(x, t, g=.3, pan=0, lpf=None, fade_out=None):
    if lpf: x = lp(x, lpf)
    if fade_out: x = x[:int(fade_out * SR)] * fade(int(fade_out * SR), .01, .25)
    m.put(CR, x, t, g, pan)
def ratchet(t0, n, dt0, dt1, g=.3, f=1600):  # telescoping pole: clicks (accelerating when dt1 < dt0)
    t = t0
    for i in range(n): m.tick(t, i % 2 == 0, g); tok(t, g * .3, f + 40 * i, .2); t += dt0 + (dt1 - dt0) * i / max(1, n - 1)
def creak(t, d=.5, g=.25, f=90):  # wood creak: stick-slip pulses through a resonant band
    k = tt(d); ff = f * (1 + .25 * np.sin(2 * np.pi * 1.3 * k / d)) * (1 + .03 * r.standard_normal(len(k)).cumsum() / 300); x = saw(ff) ** 3
    F(bp(x, 350, 2200) * fade(len(k), .05, .1) * g, t, .3)
def splat(t, g=.6): m.smack(t, g); k = tt(.35); F(lp(noise(.35), 1500) * np.exp(-k * 12) * (1 + np.sin(2 * np.pi * 40 * k)) * g * .6, t + .01, 0); m.thud(t, g * .7)
def squeak_rubber(t, d=.25, f0=700, f1=900, g=.3, pan=0):  # donut / balloon rubber squeak (stick-slip roughness)
    k = tt(d); x = np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, len(k)) * (1 + .04 * np.sin(2 * np.pi * 37 * k))) / SR) * (1 + .5 * np.sign(np.sin(2 * np.pi * 45 * k)))
    F(bp(x, 400, 5000) * fade(len(k), .01, .05) * g, t, pan)
def marker(t, d=.08, g=.18, f=2300):  # whiteboard marker squeak per stroke
    k = tt(d); x = np.sin(2 * np.pi * np.cumsum(f * (1 + .06 * np.sin(2 * np.pi * 23 * k)) + 200 * r.standard_normal(len(k))) / SR) + .4 * bp(noise(d), 2000, 6000)
    F(x * fade(len(k), .005, .02) * g, t, .25)
def woodblock(t, f=950, g=.35): k = tt(.12); F((np.sin(2 * np.pi * f * k) + .4 * np.sin(2 * np.pi * f * 2.4 * k)) * np.exp(-k * 40) * g, t, 0)
def chug(t0, d, g=.25):  # diesel engine
    k = tt(d); x = lp(saw(np.full(len(k), 48.0)), 400) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 9 * k))) + .3 * lp(noise(d), 300); F(x * fade(len(k), .1, .2) * g, t0, -.5)
def wub(t, d=.6, g=.35):  # hive wobble "wub-wub-wub", decaying
    k = tt(d); F(np.sin(2 * np.pi * 70 * k) * (.5 + .5 * np.sin(2 * np.pi * 7 * k - np.pi / 2)) * np.exp(-k * 3) * g, t, .2)
def drip(t, g=.25, pan=.3): k = tt(.09); F(np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1500, len(k))) / SR) * np.exp(-k * 35) * g, t, pan)
def ref_whistle(t, d=.38, g=.3):  # pea whistle "tweet" (fast trill)
    k = tt(d); F(np.sin(2 * np.pi * 2900 * k + 2 * np.sin(2 * np.pi * 28 * k)) * (.65 + .35 * np.sin(2 * np.pi * 28 * k)) * fade(len(k), .01, .05) * g, t, .5)
def chatter(t0, d, g=.12, pan=0): [m.tick(t0 + i / 17, i % 2 == 0, g) for i in range(int(d * 17))]
def whistle_tune(t0, notes, step=.1, g=.2, pan=.5):  # Schade bee whistles the hook, casually
    for i, n in enumerate(notes):
        k = tt(step * .95); F(np.sin(2 * np.pi * mtof(n + 12) * (1 + .01 * np.sin(2 * np.pi * 6 * k)) * k) * fade(len(k), .015, .03) * g + .01 * noise(step * .95), t0 + i * step, pan)
def turnstile(t, g=.5):  # KA-CHUNK + flip-counter clatter
    m.thump(t, g * .8); m.clang(t + .01, g * .25, -.7); k = tt(.12); F(lp(noise(.12), 1200) * np.exp(-k * 30) * g, t + .06, -.7)
    for i in range(8): m.tick(t + .1 + i * .028, i % 2 == 0, g * .35)
def violin(t, d=.9, g=.25): k = tt(d); x = I.strings(88, d, 1.6) * (1 + .05 * np.sin(2 * np.pi * 6 * k)); F(x * g, t, 0)
def shutter(t, g=.3): m.tick(t, True, g); m.tick(t + .035, False, g * .8); k = tt(.15); F(np.sin(2 * np.pi * np.cumsum(np.linspace(3000, 5200, len(k))) / SR) * fade(len(k), .03, .05) * g * .12, t + .04, r.uniform(-.6, .6))
def murmur(t0, d, g=.06):  # reporter bees: syllabic "bzz-bzz" chatter
    for j in range(4): k = tt(d); x = saw(np.full(len(k), 170 + 40 * j)) * np.clip(np.sin(2 * np.pi * (4 + j * .7) * k + j), 0, 1); F(bp(x, 300, 2500) * fade(len(k), .2, .3) * g, t0 + j * .07, -.6 + .4 * j)
def chant(t0, reps=2, g=.3):  # "You're not fit to wear the shirt" FEEL — wordless crowd melody ("oh oh-oh oh-oh oh OHHH"), muffled through the wall
    notes = [67, 67, 69, 67, 64, 62, 64]; durs = [.15, .15, .15, .15, .15, .15, .45]; out = np.zeros(int((sum(durs) * reps + 1.0) * SR))
    for j in range(14):
        v = Voice(['generic_m', 'big', 'generic_m', 'generic_f'][j % 4], ep=48, var=60 + j); off = r.uniform(0, .04); t = off
        for rep in range(reps):
            for n, du in zip(notes, durs):
                tgt = mtof(n - (12 if v.f0 < 180 else 0)) * r.uniform(.98, 1.02); x = v.syl('o' if du < .3 else 'aw', du * .9, tgt / v.f0, tgt / v.f0, 1.0, h=.01)
                i = int(t * SR); out[i:i + len(x)] += x[:len(out) - i] * .5; t += du
    put_crowd(out / np.abs(out).max(), t0, g, 0, lpf=900)
def magpie(t, g=.4):  # "KRAAA!" harsh chatter-screech + wing flaps
    k = tt(.5); x = saw(np.linspace(950, 720, len(k))) * (1 + .8 * np.sign(np.sin(2 * np.pi * 62 * k))) + .5 * noise(.5); F(bp(x, 900, 4200) * fade(len(k), .01, .12) * g, t, .55)
    for j in range(4): kk = tt(.07); F(lp(noise(.07), 700) * np.exp(-kk * 30) * g * .8, t + .05 + j * .1, .5)
def raspberry(t, d=.5, g=.35):  # balloon "pfffft"
    k = tt(d); x = saw(110 * (1 - .4 * k / d) * (1 + .3 * np.sin(2 * np.pi * 31 * k))) * .6 + bp(noise(d), 600, 3000) * .5; F(lp(x, 2500) * fade(len(k), .01, .08) * g, t, 0)
# NB fx2's record_scratch / sub_boom pass g as the pan argument (they render silent) — fixed copies here, fx2 left untouched
def scratch(t, g=.5): k = tt(.45); f = 900 * np.exp(-k * 7) + 80; F(bp(noise(.45), 300, 3000) * (1 + np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-k * 5) * g, t, 0)
def sub_boom(t, g=.8): k = tt(1.6); F((np.sin(2 * np.pi * np.cumsum(np.linspace(60, 32, len(k))) / SR) * np.exp(-k * 2.2) + lp(noise(1.6), 180) * np.exp(-k * 6) * .6) * g, t, 0)
def plip(t, g=.2, pan=0): m.pop(t, g, 2200, pan)
# ---------- CAVE (owner change: half-time 9.4-11.8 and the ending 26.9-29.8 happen hiding in a cave)
CAVE_WIN = [(T['D'], T['E'], T['E'] + .05), (T['black'], D, D)]          # (start, end, where the cave echo tail must stop)
def cave_drips(t0, t1, g=.2, seed=0):  # irregular water drips: pitched plinks at random gaps, random pans
    q = np.random.default_rng(seed); t = t0 + q.uniform(.05, .3)
    while t < t1 - .1:
        f0 = q.uniform(900, 1700); k = tt(.07); F(np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f0 * 1.9, len(k))) / SR) * np.exp(-k * 45) * g * q.uniform(.5, 1), t, q.uniform(-.8, .8))
        t += q.uniform(.22, .65)
def cave_tone(t0, d, g=.09):  # low cave room tone: dark rumble + faint 55 Hz resonance, breathing slowly
    k = tt(d); x = lp(noise(d), 160) * 3 + .25 * np.sin(2 * np.pi * 55 * k); F(x * (.8 + .2 * np.sin(2 * np.pi * .4 * k)) * fade(len(k), .25, .3) * g, t0, 0)
def swarm_outside(t0, d, g=.12, pan=.7):  # the swarm at the cave mouth, heard through rock: low-passed buzz
    k = tt(d); x = sum(saw(185 * (1 + .05 * r.standard_normal()) * (1 + .05 * np.sin(2 * np.pi * (3 + i) * k + i))) for i in range(8)) / 3
    F(lp(lp(x, 380), 380) * (.75 + .25 * np.sin(2 * np.pi * .7 * k)) * fade(len(k), .3, .3) * g, t0, pan)
def echo_steps(t0, n=5, rate=11, g=.3):  # running into the cave: footsteps with slap echoes off the rock
    for i in range(n):
        t = t0 + i / rate; p_ = (i % 2 - .5) * .5; m.footstep(t, g, p_)
        for j, (dl, a) in enumerate(((.07, .45), (.15, .28), (.24, .16))): m.footstep(t + dl, g * a, -p_)
def hollow_thud(t, g=.7):  # diving into the cave: body thump with a hollow, boomy cave resonance
    m.thump(t, g); k = tt(.6); F((np.sin(2 * np.pi * np.cumsum(np.linspace(140, 70, len(k))) / SR) * .7 + bp(noise(.6), 180, 600) * .4) * np.exp(-k * 6) * g, t, 0)
def cave_ir(t60=1.7):  # dark rocky cave: strong early slaps + long dull tail (stereo, decorrelated)
    q = np.random.default_rng(77); n = int(t60 * SR); k = np.arange(n) / SR; ir = []
    for c in range(2):
        x = lp(q.standard_normal(n), 2200) * np.exp(-6.9 * k / t60)
        for dl, a in ((.045, .9), (.11, .6), (.19, .45), (.29, .3), (.42, .2)): i = int((dl + .007 * c) * SR); x[i] += a * 25
        ir.append(x / np.sqrt((x ** 2).sum()))
    return ir
def cave_verb(wet=.55):  # everything inside the cave windows (fx + voices) gets the cave echo
    out = np.zeros((N, 2)); ir = cave_ir()
    for t0, t1, te in CAVE_WIN:
        i0, i1, ie = int(t0 * SR), min(N, int(t1 * SR)), min(N, int(te * SR)); src = (m.fx[i0:i1] + m.vox[i0:i1] * 1.3).mean(1)
        for c in range(2): w = fftconvolve(src, ir[c])[:ie - i0]; out[i0:i0 + len(w), c] += w * fade(len(w), .005, .04) * wet
    return out
# ---------- per-character voices (vox2 formant voices; no TTS, no samples)
def P(dur=.02, lo=300, hi=1800, a=.6): return lambda v: bp(v.rng.standard_normal(int(dur * SR)), lo, hi) * np.exp(-np.arange(int(dur * SR)) / SR * 90) * a  # plosive p/b/t/k
def Ss(dur=.12, a=.35): return lambda v: hp(v.rng.standard_normal(int(dur * SR)), 4000) * fade(int(dur * SR), .02, .04) * a
def Mm(dur=.08, p=1.0): return lambda v: lp(v.syl('u', dur, p, p, .7), 450)
def vx(who, t, parts, gaps=None, g=.8, pan=0, lpf=None, cut=None):
    v = m.v(who); xs = [p(v) if callable(p) else v.syl(p[0], p[1], p[2], p[3], p[4] if len(p) > 4 else 1.0, **(p[5] if len(p) > 5 else {})) for p in parts]
    x = v._seq(xs, gaps if gaps is not None else [.02] * len(xs))
    if lpf: x = lp(x, lpf)
    if cut: x = x[:int(cut * SR)]; x = x * fade(len(x), .003, .012)
    m.put(m.vox, x, t, g, pan)
V = lambda who, what, *a: (lambda t, g=.7, pan=0: m.vo(who, what, t, g, pan, *a))

# ---------- THE CUE SHEET: one row (or more) per T key — every on-screen action has its own sound
CUES = [
 # B1 · XCU hook (music box alone; hum ducked -6 dB until 2.4)
 (0.0, 'hive hum', lambda t: buzz(t, 2.4, 3, .022, .35, 150)), (2.4, 'hive hum', lambda t: buzz(t, 1.15, 3, .045, .35, 150)),
 (0.15, 'boop', lambda t: (m.boing(t, .38, .18, 420, 260), squeak_rubber(t, .08, 900, 600, .2))), (0.18, 'bee eep', lambda t: eep(t, .22)),
 (0.45, 'bee BZZ?!', lambda t: (bee_voice(t, .3, 240, 470, .38), buzz(t, .2, 1, .1, 0, 260))),
 (0.6, 'zip into hive', lambda t: (m.whoosh(t, .22, .3), m.cork(t + .15, .4))), (0.7, 'camera whoosh', lambda t: m.whoosh(t, .5, .22, False)),
 (1.3, 'poch hops', lambda t: [m.footstep(t + i / 6, .12, -.3) for i in range(6)]), (1.5, 'stick handoff', lambda t: tok(t, .45, 700, -.2)),
 (1.6, 'poch POKE IT', lambda t: vx('pochettino', t, [P(), ('o', .17, 1.8, 1.55, 1.0, {'v2': 'u'}), P(.025, 1500, 4500), ('i', .13, 1.95, 2.2, 1.0, {}), P(.02, 2000, 5000, .4)], [0, .012, 0, 0, 0], .85, -.3)),
 (2.0, 'bruno gulp', lambda t: (vx('bruno', t, [('uh', .07, 1.1, .6, .8, {})], g=.6, lpf=900), m.pop(t + .08, .45, 260))),
 # B2 · poke 1 (twig), Wilson 19'
 (2.5, 'tiptoe pizzicato', lambda t: tiptoe(t, [57, 60, 64, 60], .25, .45)),
 (3.5, 'twig tik', lambda t: m.tick(t, True, .35)),
 (3.6, 'cricket', lambda t: cricket(t)),
 (3.95, 'cork pop', lambda t: m.cork(t, .45)), (3.97, 'angry buzz', lambda t: (rumble(t, .5, .3), buzz(t, 1.6, 2, .09, .2, 175))),
 (4.25, 'sting', lambda t: sting(t, .6, 3000)), (4.27, 'bruno OW!!', lambda t: vx('bruno', t, [('a', .42, 2.3, 1.7, 1.0, {'v2': 'u', 'shake': .04})], g=.95)),
 (4.3, 'rocket launch', lambda t: rocket(t, .42)), (4.62, 'legs bicycling', lambda t: [m.whoosh(t + i * .12, .1, .08, i % 2 == 0, .3) for i in range(4)]),
 (4.6, 'kick', lambda t: m.thwack(t, .75, .1)),
 (4.65, 'lammens hup', lambda t: (vx('lammens', t, [('u', .11, 1.6, 1.7, 1.0, {'h': .04}), P(.02, 300, 1200, .4)], g=.7, pan=.2), m.thud(t + .2, .55, .2))),
 (4.9, 'goal', lambda t: goal(t, 1)),
 (5.0, 'amad point laugh', lambda t: (V('amad', 'laugh', 'point', 1.2)(t, .8, -.4), [m.smack(t + .1 + i * .22, .35, -.4) for i in range(3)])),
 (5.1, 'fall whistle', lambda t: m.slide_whistle(t, False, .4, .2)),
 (5.5, 'bruno flump', lambda t: (m.thud(t, .7), m.smack(t + .01, .3))), (5.55, 'bruno groan', lambda t: vx('bruno', t, [('o', .55, .95, .7, .8, {'v2': 'u', 'breath': .3})], g=.55)),
 # B3 · poke 2 (telescopic pole), Wilson 32' — 2nd phrase, harder
 (6.0, 'amad giggle', lambda t: V('amad', 'laugh', 'giggle', .8)(t, .5, -.1)), (6.0, 'hive hum', lambda t: buzz(t, 1.1, 3, .04, .5, 150)),
 (6.1, 'telescope ratchet', lambda t: ratchet(t, 6, .1, .1, .32)),
 (6.6, 'pole wobble', lambda t: m.spring(t, .22, .35)),
 (6.9, 'pole BONK', lambda t: (tok(t, .8, 520, .4), m.bonk(t, .35, .4))), (6.95, 'hive creak-swing', lambda t: (creak(t, .5, .22), creak(t + .55, .35, .14, 80))),
 (7.0, 'amad HA HA—', lambda t: vx('amad', t, [('a', .1, 1.45, 1.35, 1.0, {'h': .05}), ('a', .1, 1.4, 1.3, 1.0, {'h': .05}), ('a', .2, 1.38, 1.3, 1.0, {'h': .05})], [.05, .05, 0], .8, -.1, cut=.25)),
 (7.1, 'bee doppler', lambda t: doppler_buzz(t, .35, .16, 240, .7, 0)),
 (7.25, 'record scratch', lambda t: scratch(t, .45)),
 (7.4, 'amad AAAAH', lambda t: vx('amad', t, [('a', .75, 2.3, 2.7, 1.0, {'shake': .08})], g=.85)), (7.4, 'running', lambda t: [m.footstep(t + i / 11, .32, (i % 2 - .5) * .6) for i in range(7)]),
 (7.4, 'bee chase', lambda t: pan_buzz(t, .65, .14)),
 (8.0, 'amad dive', lambda t: (m.whoosh(t, .2, .3), m.thud(t + .08, .35))),
 (8.1, 'sting', lambda t: sting(t, .6, 3600, -.2)), (8.12, 'bruno OWW', lambda t: vx('bruno', t, [('a', .38, 2.1, 1.5, 1.0, {'v2': 'u'}), ('u', .2, 1.5, 1.3, .8, {})], [.0, 0], .9)),
 (8.15, 'spring hop', lambda t: m.spring(t, .35, .5)),
 (8.35, 'kick', lambda t: m.thwack(t, .7, .15)),
 (8.4, 'lammens hup', lambda t: (vx('lammens', t, [('u', .1, 1.75, 1.85, 1.0, {'h': .04})], g=.65, pan=-.2), m.thud(t + .18, .5, -.2))),
 (8.6, 'goal', lambda t: goal(t, 2)),
 (9.1, 'squash SPLAT', lambda t: splat(t, .7)), (9.15, 'amad mmf', lambda t: vx('amad', t, [('u', .16, 1.2, 1.0, 1.0, {}), ('u', .12, 1.0, .9, .8, {})], [.06, 0], .6, lpf=450)),
 # B4 · half-time dressing room (music -8 dB, lo-fi)
 (9.4, 'cave scramble', lambda t: (echo_steps(t - .05, 3, 12, .22), m.thud(t + .1, .3))),
 (9.4, 'cave room tone', lambda t: cave_tone(t, T['E'] - t, .1)), (9.45, 'cave drips', lambda t: cave_drips(t, T['E'], .2, 1)),
 (9.4, 'swarm outside (muffled)', lambda t: swarm_outside(t, T['E'] - t, .12, .7)),
 (9.55, 'donut squeak', lambda t: squeak_rubber(t, .3, 520, 780, .35, -.6)), (9.6, 'bruno ngh', lambda t: vx('bruno', t, [('uh', .22, 1.3, 1.5, 1.0, {})], g=.5, pan=-.6, lpf=1300)),
 (9.6, 'marker squeaks', lambda t: [marker(t + o, d_, .2, f_) for o, d_, f_ in ((0, .06, 2300), (.08, .06, 2500), (.17, .05, 2200), (.24, .05, 2400), (.3, .1, 2000), (.42, .05, 2600))]),
 (10.0, 'marker PLAN B', lambda t: ([marker(t + i * .045, .035, .18, 2100 + 90 * (i % 3)) for i in range(4)], marker(t + .2, .24, .26, 2700))),
 (10.5, 'board slap WHAP', lambda t: (m.smack(t, .8), [tok(t + .03 + i * .04, .15, 400) for i in range(4)])),
 (10.7, 'nod woodblock', lambda t: woodblock(t, 900)), (10.95, 'nod woodblock', lambda t: woodblock(t, 1010)), (11.2, 'nod woodblock', lambda t: woodblock(t, 1130)),
 (11.25, 'bruno sigh', lambda t: vx('bruno', t, [lambda v: bp(v.rng.standard_normal(int(.5 * SR)), 500, 2500) * fade(int(.5 * SR), .05, .35) * .5, ('a', .45, .9, .7, .5, {'breath': .7})], [0, 0], .45, -.6)),
 (11.4, 'poch YES', lambda t: (vx('pochettino', t, [P(.015, 2000, 5000, .3), ('e', .26, 1.7, 2.1, 1.0, {'v2': 'eh'}), Ss()], [0, 0, 0], .8, .4), V('pochettino', 'laugh', 'snicker', .45)(t + .45, .5, .4))),
 # B5 · poke 3 (the crane), Ajer 82' from a corner
 (11.9, 'crane beeper', lambda t: [F(np.sign(np.sin(2 * np.pi * 1100 * tt(.12))) * fade(int(.12 * SR), .005, .01) * .08, t + i * .24, -.5) for i in range(3)]),
 (11.9, 'diesel chug', lambda t: chug(t, .8, .28)), (11.95, 'track clanks', lambda t: [m.clang(t + i * .17, .05, -.5) for i in range(4)]),
 (11.8, 'hive hum', lambda t: buzz(t, 2.1, 4, .04, .45, 155)),
 (12.6, 'crane stop', lambda t: (m.thump(t, .4), F(lp(noise(.25), 2000) * np.exp(-tt(.25) * 10) * .12, t, -.4))),
 (12.7, 'cable creak', lambda t: creak(t, .55, .2, 140)), (12.75, 'pendulum whoosh', lambda t: m.whoosh(t, .55, .4)),
 (13.3, 'crane KA-BONK', lambda t: (tok(t, 1.0, 300, .3), m.bonk(t + .03, .5, .3), m.thump(t, .7), sub_boom(t, .35))),
 (13.32, 'hive wobble', lambda t: wub(t, .58, .4)), (13.4, 'honey drips', lambda t: [drip(t + i * .12, .22, .2 + .1 * i) for i in range(4)]),
 (13.9, 'hard cut to silence', lambda t: None),  # CUTS chop every tail here: 0.2 s of nothing before the uh-oh
 (14.1, 'bruno uh-oh', lambda t: V('bruno', 'uhoh')(t, .42, -.4)),
 (14.3, 'swarm roar', lambda t: (buzz(t, 1.3, 26, .2, 0, 180), sub_boom(t, .7), m.whoosh(t, .6, .35))),
 (14.4, 'bruno AAH', lambda t: vx('bruno', t, [('a', .5, 2.0, 2.3, 1.0, {'shake': .06})], g=.75, pan=-.5)),
 (14.45, 'amad AAH', lambda t: vx('amad', t, [('a', .45, 2.4, 2.8, 1.0, {'shake': .07})], g=.7, pan=-.2)),
 (14.42, 'lammens NOPE', lambda t: vx('lammens', t, [Mm(.06, 1.7), ('o', .22, 1.7, 1.45, 1.0, {'v2': 'u'}), P(.03, 300, 1500, .7)], [0, 0, 0], .8, .3)),
 (14.4, 'glove slap', lambda t: (m.smack(t + .05, .35, .4), m.smack(t + .15, .3, .5))),
 (14.6, 'sting', lambda t: sting(t, .45, 2600, -.8)), (14.62, 'bruno OWW', lambda t: V('bruno', 'ow')(t, .6, -.85)),
 (14.75, 'corner whistle', lambda t: ref_whistle(t, .34, .3)),
 (14.85, 'cross whoosh', lambda t: m.whoosh(t, .25, .35, True, .6)),
 (15.1, 'header thock', lambda t: (m.thud(t, .4), m.bonk(t, .25), m.thwack(t, .4))),
 (15.2, 'goal', lambda t: goal(t, 3, welt_g=.3)), (15.25, 'boos start', lambda t: put_crowd(crowd_mix('boo', 1.6, n=18, seed=4815), t, .08, 0)),
 # B6 · Plan C: hide in the net, Schade 90+1' (music -10 dB: heartbeat hush)
 (15.6, 'swarm hover', lambda t: buzz(t, 2.2, 8, .02, 0, 200)),
 (15.6, 'heartbeat', lambda t: [m.heartbeat(t + k * .5, .22) for k in range(3)]),
 (15.8, 'lammens shhh', lambda t: vx('lammens', t, [lambda v: bp(v.rng.standard_normal(int(.6 * SR)), 1800, 5500) * fade(int(.6 * SR), .06, .25) * .8], g=.6, pan=.4)),
 (15.9, 'teeth chatter', lambda t: (chatter(t, .5, .07, -.2), chatter(t + .03, .45, .055, .3))),
 (16.1, 'schade whistle', lambda t: whistle_tune(t, [81, 80, 79, 78, 77], .075, .18, .55)), (16.1, 'tiny footsteps', lambda t: [m.tick(t + i * .1, i % 2 == 0, .12) for i in range(4)]),
 (16.5, 'keepy-up tok', lambda t: (m.thwack(t, .3, .4), m.pop(t, .2, 700, .4))),
 (16.6, 'lob fwiiip', lambda t: m.slide_whistle(t, True, .42, .16)),
 (17.05, 'bonk on backside', lambda t: m.bonk(t, .7, -.2)), (17.07, 'bruno mmph', lambda t: vx('bruno', t, [('u', .3, 1.5, 1.05, 1.0, {})], g=.6, pan=-.2, lpf=500)),
 (17.1, 'goal', lambda t: goal(t, 4, .9, .5)), (17.1, 'turnstile KA-CHUNK', lambda t: turnstile(t, .55)),
 (17.2, 'crowd BOO', lambda t: put_crowd(crowd_mix('boo', 1.7, n=30, seed=4817), t, .75, 0, fade_out=.6)),
 (17.8, 'violin sting', lambda t: violin(t, 1.1, .3)),
 (18.0, 'bruno whimper', lambda t: V('bruno', 'cry', 'whimper', 1.0)(t, .55)),
 (18.2, 'service bell', lambda t: m.ding(t, 2637, .3, .5)), (18.3, 'waiter mm-hm?', lambda t: vx('waiterbee', t, [Mm(.14, 1.0), Mm(.2, 1.0)], [.08, 0], .7, .5)),
 # B7 · press room (music -8 dB, sad bell)
 (19.0, 'camera shutters', lambda t: [shutter(t + o, .28) for o in (0, .12, .25, .4, .55)]),
 (19.0, 'reporter murmur', lambda t: murmur(t, 2.4, .032)), (19.0, 'fan chant (wordless)', lambda t: chant(t + .1, 2, .26)),
 (19.2, 'walker squeaks', lambda t: [squeak_rubber(t + i * .3, .07, 1400, 1700, .12, -.7) for i in range(4)]),
 (19.6, 'oldbee YAAAY', lambda t: vx('oldbee', t, [('e', .7, 1.05, 1.6, 1.0, {'v2': 'i', 'shake': .08})], g=.6, pan=-.6)),
 (20.0, 'mouse click COPY', lambda t: (m.tick(t, True, .35), m.tick(t + .06, True, .3))),
 (20.4, 'PASTE click + CHUNK', lambda t: (m.tick(t, True, .35), m.thump(t + .03, .55), m.clang(t + .04, .1))),
 (21.5, 'mic feedback', lambda t: F(np.sin(2 * np.pi * 2900 * tt(.45)) * np.minimum(1, tt(.45) * 20) * np.exp(-tt(.45) * 3) * .18, t, 0)),
 (21.5, 'bee on mic', lambda t: F(bp(saw(np.full(int(.4 * SR), 210.0)), 500, 3000) * fade(int(.4 * SR), .02, .05) * .14, t + .05, 0)),
 (21.9, 'newspaper WHAP', lambda t: (m.smack(t, .7), F(hp(noise(.15), 3000) * np.exp(-tt(.15) * 20) * .25, t, 0))),
 (21.95, 'mic clatter', lambda t: [(m.clang(t + o, .07, p_), m.thud(t + o, .2, p_)) for o, p_ in ((0, -.3), (.1, .2), (.22, .4))]),
 (22.2, 'sting', lambda t: sting(t, .55, 3300, .1)), (22.22, 'poch OW', lambda t: V('pochettino', 'ow')(t, .9)),
 (22.3, 'balloon inflate', lambda t: (squeak_rubber(t, .4, 450, 1500, .3), F(bp(noise(.4), 2000, 6000) * fade(int(.4 * SR), .05, .05) * .06, t, 0))),
 (22.7, 'float slide whistle', lambda t: m.slide_whistle(t, True, .55, .25)),
 # B8 · finale: reprise, letters, absurd stick, magpie, blackout
 (23.2, 'hive hum', lambda t: buzz(t, 2.6, 3, .035, 0, 150)),
 (23.3, 'balloon pfffft', lambda t: raspberry(t, .45, .4)), (23.3, 'zigzag whooshes', lambda t: [m.whoosh(t + i * .13, .14, .2, i % 2 == 0, (-.6, .6)[i % 2]) for i in range(3)]),
 (23.75, 'landing thud', lambda t: m.thud(t, .6)),
 (23.8, 'letters xylo', lambda t: [m.xylo(t + i * .1, [n], .05, .25) for i, n in enumerate(['C6', 'A5', 'F5', 'D5', 'B4', 'G4'])]),
 (24.3, 'S bonks head', lambda t: (m.bonk(t, .55), m.tweet(t + .1, 3, .14))),
 (24.4, 'ding ta-da', lambda t: (m.ding(t, 2093, .3), F(I.brass(67, .18) * .5, t + .05, .1), F(I.brass(72, .45) * .5, t + .22, .1))),
 (24.5, 'telescope ratchet', lambda t: ratchet(t, 12, .07, .022, .28, 1400)),
 (25.0, 'bruno NO!!', lambda t: vx('bruno', t, [Mm(.05, 2.0), ('o', .55, 2.1, 1.5, 1.0, {'v2': 'u', 'shake': .05})], [0, 0], .95, -.5)),
 (25.1, 'tiptoe pizzicato', lambda t: tiptoe(t, [57, 60, 64, 60], .18, .4)),
 (25.8, 'hard cut to silence', lambda t: None),  # the stick 2 px from the hive: music + hum out
 (26.0, 'wink ting', lambda t: m.ding(t, 3136, .25, -.2)), (26.03, 'swivel whoosh', lambda t: m.whoosh(t, .18, .3, True, .3)),
 (26.15, 'nest boink', lambda t: m.boing(t, .4, .22, 300, 700, .5)),
 (26.3, 'magpie KRAAA', lambda t: magpie(t, .45)),
 (26.4, 'back tap tok', lambda t: tok(t, .55, 760, -.5)),
 (26.45, 'swarm roar', lambda t: (buzz(t, .45, 22, .2, -.3, 185), rumble(t, .45, .3))),
 (26.5, 'brawl pecks', lambda t: [m.tick(t + i * .06, i % 2 == 0, .3) for i in range(6)]), (26.55, 'sting', lambda t: sting(t, .35, 3900, -.3)),
 (26.5, 'poch ow-ow-ow', lambda t: vx('pochettino', t, [('a', .11, 2.0, 1.5, 1.0, {'v2': 'u'})] * 3, [.03, .03, 0], .75)),
 (26.5, 'running echo', lambda t: echo_steps(t, 5, 11, .3)),
 (26.6, 'brawl smacks', lambda t: [m.smack(t + i * .09, .3, (-.4, .4)[i % 2]) for i in range(3)]),
 (26.9, 'hard cut to silence', lambda t: None),  # TRUE BLACK: 0.1 s of nothing (GATE + CUTS)
 (27.0, 'cave dive thud', lambda t: hollow_thud(t, .5)),  # lands in the dark right after the 0.1 s true black
 (27.0, 'cave room tone', lambda t: cave_tone(t, D - t, .1)), (27.05, 'cave drips', lambda t: cave_drips(t, D, .18, 2)),
 (27.0, 'swarm outside (muffled)', lambda t: swarm_outside(t, D - t, .14, .75)),
 (27.0, 'eyes blink plip', lambda t: (plip(t, .2), plip(t + .07, .2))), (27.08, 'soft bzz', lambda t: buzz(t, .25, 1, .05, -.6, 210)), (27.12, 'soft kra', lambda t: magpie(t, .08)),
 (27.2, 'sting', lambda t: sting(t, .5, 3200)), (27.22, 'poch OW', lambda t: vx('pochettino', t, [('a', .32, 2.2, 1.6, 1.0, {'v2': 'u'})], g=.9)),
]
# coverage check: every T action key has a cue at its time (±0.12 s)
times = sorted(c[0] for c in CUES); miss = [k for k, v in T.items() if not isinstance(v, list) and len(k) > 1 and k not in ('END', 'CTA') and min(abs(v - x) for x in times) > .12]
if miss: print('uncued T keys:', miss)
def cut_all(tc):  # chop every sfx/voice/crowd bus at a hard cut (10 ms fade) — later cues play into true silence
    i = int(tc * SR); g = np.ones(N); a = int(.01 * SR); g[max(0, i - a):i] = np.linspace(1, 0, i - max(0, i - a)); g[i:] = 0
    for b_ in (m.fx, m.vox, m.music, CR): b_ *= g[:, None]
pending = sorted(CUTS)
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    while pending and t0 >= pending[0]: cut_all(pending.pop(0))
    fn(t0)
for c in pending: cut_all(c)
m.cta(D - 2.4)
desk.b['cave'] = np.zeros((2, desk.n)); desk.sends['cave'] = ('none', 0); desk.add('cave', cave_verb().T, 0, 1.0)   # cave echo bus (GATE keeps the true black)
desk.add('fx', (m.fx + m.music).T, 0, 1.0); desk.add('vox', m.vox.T, 0, 1.35); desk.add('crowd', CR.T, 0, 1.0)
desk.duck('music', [T['sting1'], T['g1'], T['sting2'], T['g2'], T['poke3'], T['g3'], T['g4'], T['sting5'], T['brunoNo'], T['magpie']], .4, .15, .4)
desk.room('fx', 'stadium', .12); desk.room('crowd', 'stadium', .22)
print(desk.master(sys.argv[1], os.path.join(H, 'release', 'stems')), f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
