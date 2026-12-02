"""Ep54 "DAD MODE" sound: fully synthesized (no samples, no TTS), timed to the LOCKED `const T` in script_team.md.
HOOK: our own FUNK arrangement of "Rock-a-bye Baby" (traditional, public domain), key of E, ~126 BPM: slap bass, tight drums with
ghost notes, clav + Rhodes comping, a horn section (brass in parallel fourths + octave) playing the lullaby.
  0.0  P1 "Rock-a-bye baby, on the treetop" on horns + slap bass ALONE from frame 0 (clean)
  3.8  full groove, P1+P2 double-time on horns ("When the wind blows, the cradle will rock")
  8.4  groove, 16th hats, clav riff, rising horn stabs on the 3 flashes
 12.8  bass + kick only (tension) -> Siuuu horn hit + bass drop 14.1 -> OUT on the whistle 15.6 (freeze), low cello 16.5
 17.4  near-silence: wind + ONE held horn note (the hook's first note) -> 20.0 groove back at half volume
 22.0  build (snare roll) + P1 double-time -> CUT DEAD at 24.0 (voice crack, record scratch, cricket) -> 24.9 back with a fill -> 25.5 hit
 26.6  tender Rhodes P1 (slow) -> 27.4 SLAM back, P3 "When the bough breaks..." -> 29.8 "DOWN will come baby" lands on the meter KA-BOOM
 31.4  -6 dB dressing room, DUN-DUN at 33.0 -> 35.0 the hook once more at full -> 36.0 button chord + hook tag ("...cradle and all") under the CTA
Episode HOOK sound: the baby-rattle jingle (0.0, 1.55, callback 29.2). Every T key has its own cue (CUES table)."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst, mtof, lp, hp, bp
from mix import Desk
from fx2 import Mix2
from vox2 import Voice
# ---------- the LOCKED timeline (copy of `const T` in script_team.md)
T = dict(
    A=0.0, sprint=0.05, pullBack=0.5, pullEnd=1.1, skid=1.3, swing=1.4, rattle=1.55, sticker=1.9, meter1=2.4, sink1=2.8, mwah=3.2,
    B=3.8, lap=3.9, sunscreen=4.5, hat=5.4, juice=6.2, spit=6.55, escape=6.9, lapped=7.3, meter2=7.6, tally1=8.0,
    C=8.4, dribble=8.5, bellySlide=8.6, flash=[9.0, 9.3, 9.6], whiteout=9.6, blind=9.9, domino=10.1, dominoEnd=10.55, drone=10.6, banner=10.9, wrap=11.3, meter3=11.9, photos=12.3,
    D=12.8, rondo=12.9, **{'pass': 13.3}, siuRun=13.6, siuJump=13.85, siuLand=14.1, shock=14.15, strike=14.4, shoulders=14.8, parade=15.0, whistle=15.6, freeze=15.65, meter4=16.0, shadow=16.5,
    E=17.4, coach=17.45, vein=17.75, point=17.9, slideOff=18.3, trudge=18.5, plunge=18.9, splash=18.95, shiver=19.3, finger=19.7, meter5=20.0, maxShake=20.05, facepalm=20.6, bucket=21.2, clunk=21.45,
    F=22.0, bibs=22.0, receive=22.3, nutmeg=22.6, shot=23.2, goal=23.4, score=23.4, turn=23.6, siu1=24.0, crack1=24.05, again=24.5, run2=24.9, jump2=25.2, siu2=25.5, boom=25.55, iceCrack=25.9,
    G=26.6, split=26.6, proud=26.7, tear=26.9, fountain=27.1, launch=27.4, glassBreak=27.8, dash=27.9, hug=28.6, spin=28.7, seat=29.2, hatBack=29.45, meterBoom=29.8, hearts=29.85, thumb=30.4,
    H=31.4, calendar=31.5, rip=31.8, ripEnd=32.9, june=33.0, circles=33.15, gulp=33.5, myDad=33.9, tearsAgain=34.2, look=34.6, question=35.0,
    CTA=36.0, END=38.4)   # ('pass' is a Python keyword, hence the ** form; same keys and values as the JS)
D = T['END']; N = int(D * SR)
m = Mix2(D, ep=54); r = np.random.default_rng(5454); I = Inst(np.random.default_rng(54054))

# =====================================================================  MUSIC: FUNK "Rock-a-bye Baby"
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}
def put(k, x, t, g=1.0):
    i = int(round(t * SR)); x = np.asarray(x, float) * g
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if n > 0: stems[k][i:i + n] += x[:n]
def tt(d): return np.arange(max(1, int(d * SR))) / SR
S16 = 3.8 / 32; S8 = 2 * S16                              # 16th = 0.119 s (~126 BPM); a hook phrase in 8ths = 3.8 s = beat A exactly
# the lullaby in E major (do = E4 64). (note, length in hook units). Our own phrasing of the traditional tune.
P1 = [(68, 2), (71, 1), (68, 2), (66, 1), (64, 2), (68, 2), (71, 1), (76, 2), (75, 3)]     # Rock-a-bye ba-by, on the tree-top
P2 = [(66, 2), (69, 1), (66, 2), (64, 1), (63, 2), (66, 2), (69, 1), (75, 2), (73, 3)]     # When the wind blows, the cra-dle will rock
P3 = [(68, 2), (71, 1), (68, 2), (66, 1), (64, 2), (68, 2), (71, 1), (76, 2), (80, 3)]     # When the bough breaks, the cra-dle will fall
P4 = [(78, 3), (76, 1), (75, 1), (73, 1), (71, 2), (69, 1), (68, 1), (66, 2), (64, 4)]     # DOWN will come ba-by, cra-dle and all
PICK = (71, 1)                                                                              # "and" (pickup into P4)
CH = {'E9': (40, (56, 59, 62, 66)), 'A9': (33, (55, 59, 61, 64)), 'B7': (35, (57, 59, 63, 66)), 'E': (40, (56, 59, 64, 68)), 'C#m7': (37, (56, 59, 61, 64))}

def horn(n, d, g=1.0, bright=1.0):  # horn section: trumpet + sax a 4th below + trombone an octave below, with a little saw bite and a fall-off
    x = I.brass(n, d) + .55 * I.brass(n - 5, d) + .5 * I.brass(n - 12, d) + .22 * bright * I.lead(n, d, 'saw', .006)
    return x * g
def clav(n, d):
    k = tt(d); x = hp(I.pluck(n, d, 1.0), 250) * np.exp(-k * 12) + .35 * bp(I.lead(n, d, 'square', 0), 500, 5000) * np.exp(-k * 22); return x
def rhodes(n, d): return I.epiano(n, d)
def melody(t0, phrase, unit, inst='horn', g=.55, k='lead', oct=0, legato=.82, accent_last=False):
    t = t0
    for j, (n, u) in enumerate(phrase):
        n += 12 * oct; d = u * unit
        if inst == 'horn': x = horn(n, max(.07, d * legato), 1.0, 1.2 if (accent_last and j == len(phrase) - 1) else 1.0)
        elif inst == 'rhodes': x = rhodes(n, d * 1.6) + .5 * rhodes(n - 12, d * 1.6)
        else: x = I.bell(n, d * 2.2)
        put(k, x, t, g); t += d
    return t
def stab(t, chord='E9', d=.16, g=.5, up=12):  # horn chord stab
    for n in CH[chord][1]: put('lead', horn(n + up, d, .45), t, g)
BL = [(0, 0, 1.0, 1), (3, 12, .55, 1), (4, 0, .8, 1), (6, 10, .6, 1), (7, 12, .5, 1)]               # 8-step slap cells: (step, interval, vel, len16)
BL2 = [(0, 0, 1.0, 2), (2, 7, .65, 1), (3, 12, .6, 1), (5, 10, .7, 1), (6, 7, .6, 1), (7, 5, .5, 1)]
KICK, SNARE, HAT = 'K..K..K...K.K...', '....S..g.g..S..g', 'h.hhh.hhh.hhh.ho'
def groove(t0, t1, chords, g=1.0, kick=True, snare=True, hats=True, bass=True, comp=True, hats16=False, rh=False):
    """chords: one chord name per half bar (8 sixteenths), cycled. Stops at t1."""
    t, i = t0, 0
    while t < t1 - 1e-6:
        s = i % 16; half = i // 8; ch = chords[half % len(chords)]; root, voic = CH[ch]
        if kick and KICK[s] == 'K': put('drums', I.kick(.35, 1.1), t, .95 * g)
        if snare and SNARE[s] == 'S': put('drums', I.snare(.22), t, .7 * g)
        if snare and SNARE[s] == 'g': put('drums', I.snare(.1, .7), t, .13 * g)
        if hats:
            if hats16: put('drums', I.hat(), t, (.24 if s % 2 == 0 else .14) * g)
            elif HAT[s] in 'ho': put('drums', I.hat(HAT[s] == 'o'), t, (.22 if s % 4 == 0 else .15) * g)
        if bass:
            for st, iv, vel, ln in (BL if half % 2 == 0 else BL2):
                if st == i % 8: put('bass', I.slap(root + iv, S16 * ln * .95), t, .75 * vel * g)
        if comp and s in (2, 5, 9, 11, 14):
            for n in voic: put('chords', clav(n + 12, S16 * .7), t, .16 * g)
        if rh and i % 8 == 0:
            for n in voic: put('chords', rhodes(n, S16 * 8), t, .2 * g)
        t += S16; i += 1
def fill(t0, n=8, g=.8):  # snare/tom fill (16ths)
    for j in range(n): put('drums', I.snare(.15) if j % 2 == 0 else I.conga(j % 4 == 1) * .7, t0 + j * S16, g * (.4 + .6 * j / n))
def snare_roll(t0, t1, g=.6):
    t = t0
    while t < t1 - .01:
        p = (t - t0) / (t1 - t0); put('drums', I.snare(.08), t, g * (.15 + .7 * p)); t += S16 if p < .5 else S16 / 2
def bass_drop(t, g=.9): put('bass', I.k808(28, 1.3, 40), t, g)
def hit(t, chord='E', g=.7, big=False):  # Siuuu horn hit: chord stab + crash (+ octave on the big one)
    for n in CH[chord][1]: put('lead', horn(n + 12, .55, .5), t, g); big and put('lead', horn(n + 24, .45, .3), t, g)
    put('drums', I.crash(1.6), t, .55 if big else .4); put('drums', I.kick(.5, 1.3), t, .9)

# --- A 0-3.8: P1 on horns + slap bass ALONE (clean), light rim/hat pulse so the funk reads from frame 0
melody(0.0, P1, S8, 'horn', .6)
groove(0.0, T['B'], ['E', 'E', 'B7', 'B7'], .85, kick=False, snare=False, hats=True, comp=False)
put('drums', I.crash(1.2), 0.0, .15)
# --- B 3.8-8.4: FULL groove; P1 + P2 double-time on horns (hook returns, variation: faster + Rhodes pad)
put('drums', I.crash(1.6), T['B'], .4); put('drums', I.kick(.5, 1.3), T['B'], .8)
groove(T['B'], T['C'], ['E9', 'B7', 'B7', 'A9', 'E9', 'A9'], 1.0, rh=True)
te = melody(T['B'], P1, S16, 'horn', .55); te = melody(te, P2, S16, 'horn', .55); stab(te + S16 * 2, 'A9', .14, .45); stab(te + S16 * 5, 'B7', .3, .5)
# --- C 8.4-12.8: groove, tight 16th hats, clav; rising horn stabs on the 3 flashes; meter3 stab
groove(T['C'], T['D'], ['E9', 'E9', 'A9', 'A9'], 1.0, hats16=True)
for j, tf in enumerate(T['flash']): stab(tf, ['E9', 'A9', 'B7'][j], .14, .32 + .1 * j, 12 + 2 * j)
melody(T['drone'], P2[:5], S16, 'rhodes', .5, 'chords', oct=1); stab(T['meter3'], 'E9', .2, .5)
# --- D 12.8-15.6: bass + kick only; Siuuu horn hit + bass drop at 14.1; OUT on the whistle
groove(T['D'], T['whistle'], ['E9', 'E9', 'A9', 'B7'], 1.0, snare=False, hats=False, comp=False)
hit(T['siuLand'], 'E', .75); bass_drop(T['siuLand'], .9)
melody(T['parade'], P1[:4], S16, 'horn', .4)                                                                   # "la-la-la" parade: the hook peeks in
# --- E 20.0-22.0: groove back at half volume (envelope), Rhodes
groove(T['meter5'], T['F'], ['E9', 'A9'], .9, rh=True)
# --- F 22.0-24.0: build (snare roll) + P1 double-time; cut dead at 24.0; back 24.9 with a fill; the big hit 25.5
groove(T['F'], T['siu1'], ['E9', 'B7', 'E9', 'B7'], 1.0, snare=False); snare_roll(T['F'], T['siu1'], .55)
melody(T['F'] + S16 * 2, P1, S16, 'horn', .55); stab(T['goal'], 'E', .25, .6, 12)
fill(T['run2'] - S16 * 2, 4, .7); groove(T['run2'], T['G'], ['E9', 'A9', 'B7', 'E9'], 1.0)
put('lead', I.riser(T['siu2'] - T['run2']), T['run2'], .25)
hit(T['siu2'], 'E', .9, big=True); bass_drop(T['siu2'], 1.0); melody(T['siu2'] + .25, P1[5:], S16, 'horn', .45)
# --- G 26.6-27.4: tender slow Rhodes hook; 27.4 SLAM; P3 double-time; "and DOWN will come baby" lands on 29.8
melody(T['G'], P1[:4], S8 * 1.0, 'rhodes', .9, 'chords')
for n in CH['E'][1]: put('chords', rhodes(n - 12, 1.0), T['G'], .25)
hit(T['launch'], 'E', .8); bass_drop(T['launch'], .8)
p3_start = T['meterBoom'] - S16 * (PICK[1] + sum(u for _, u in P3))
groove(T['launch'], T['meterBoom'], ['E9', 'E9', 'E9', 'B7'], 1.0)
melody(p3_start, P3, S16, 'horn', .6); melody(T['meterBoom'] - S16, [PICK], S16, 'horn', .6)
DOWN_UNIT = .15
melody(T['meterBoom'], P4, DOWN_UNIT, 'horn', .75, accent_last=True); melody(T['meterBoom'], P4, DOWN_UNIT, 'bell', .35, 'chords', oct=1)
for n in CH['B7'][1]: put('lead', horn(n + 12, .5, .35), T['meterBoom'], .9)
put('drums', I.crash(2.0), T['meterBoom'], .7); put('drums', I.impact(1.6), T['meterBoom'], .5); bass_drop(T['meterBoom'], 1.0)
groove(T['meterBoom'], T['H'], ['B7', 'B7', 'E', 'E'], 1.0)
# --- H 31.4-35.0: -6 dB (envelope); DUN-DUN at 33.0; 35.0 the hook at full; 36.0 button chord + tag under the CTA
groove(T['H'], T['question'], ['E9', 'A9', 'E9', 'C#m7'], .9, rh=True)
stab(T['june'], 'C#m7', .16, .7, 0); stab(T['june'] + .18, 'C#m7', .4, .8, 0)
put('drums', I.crash(1.4), T['question'], .45)
groove(T['question'], T['CTA'], ['E', 'B7'], 1.0); melody(T['question'], P1[:5], S16, 'horn', .6)
stab(T['CTA'], 'E9', .6, .6, 12); put('drums', I.crash(1.8), T['CTA'], .45); put('drums', I.kick(.5, 1.3), T['CTA'], .8)
groove(T['CTA'] + S16 * 2, D - .05, ['E9', 'B7', 'E9', 'E'], .9, rh=True)
te = melody(T['CTA'] + S16 * 2, P1[5:], S16, 'horn', .5); melody(te, P4[5:], S16, 'horn', .5, accent_last=True)

# hard cuts (whistle freeze 15.6-17.4, voice crack 24.0-24.9): every music tail chopped (10 ms fade)
def cut(t0, t1):
    a, b = int(t0 * SR), int(t1 * SR); f = int(.01 * SR)
    for x in stems.values(): x[a:a + f] *= np.linspace(1, 0, f); x[a + f:b] = 0
cut(T['whistle'], T['E']); cut(T['siu1'], T['run2'] - S16 * 2)
# what lives INSIDE the drops (added after the cuts): the low cello under the shadow, the ONE held horn note, the DUN stab on "ICE BATH. NOW."
put('chords', I.strings(40, 1.0, .4) + I.strings(28, 1.0, .3), T['shadow'], .9)
put('lead', horn(64, T['meter5'] - T['E'] - .1, .35, .6) * np.minimum(1, tt(T['meter5'] - T['E'] - .1) * 1.5), T['E'], 1.0)
for n in (52, 55, 59): put('lead', horn(n, .5, .5), T['point'], 1.0)
put('bass', I.sub(28, .6), T['point'], .7)

# =====================================================================  SFX + VOICES
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def noise(d): return r.standard_normal(len(tt(d)))
def fade(n, a=.005, rr=.03): e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(rr * SR))); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def sine(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def saw(f): ph = np.cumsum(f) / SR; return 2 * (ph % 1) - 1
def gl(f0, f1, d, c=1.0): return f0 + (f1 - f0) * np.linspace(0, 1, len(tt(d))) ** c
def ex(d, k): return np.exp(-tt(d) * k)
# ---- voices (vox2 formant synthesis; 'junior' + 'postecoglou' profiles added for ep54)
def vx(who, t, parts, gaps=None, g=.7, pan=0, lpf=None, echo=0.0, am=None):
    v = m.v(who); xs = []
    for p in parts:
        if isinstance(p, np.ndarray): xs.append(p)
        else: vw, d, p0, p1, gg, kw = p; xs.append(v.syl(vw, d, p0, p1, gg, **kw))
    x = v._seq(xs, gaps or [0] * len(xs))
    if am: x = x * (.45 + .55 * (np.sin(2 * np.pi * am * tt(len(x) / SR)) > 0))
    if lpf: x = lp(x, lpf)
    if echo: e = np.zeros(len(x) + int(.18 * SR)); e[:len(x)] += x; e[int(.18 * SR):] += x * echo; x = e
    m.put(m.vox, x / (np.abs(x).max() + 1e-9), t, g, pan, .06)
def S(vw, d, p0, p1, gg=1.0, **kw): return (vw, d, p0, p1, gg, kw)
def hiss(d, lo=3500, hi=9000, g=.4): n = len(tt(d)); return bp(r.standard_normal(n), lo, min(hi, 20000)) * g * fade(n, .01, .02)
def Mm(d, p): return lp(m.v('junior').syl('u', d, p, p * 1.05, .9), 450)
def sniff(t, g=.35, pan=0): F(bp(noise(.22), 1500, 6000) * np.sin(np.linspace(0, np.pi, len(tt(.22)))) ** 2, t, pan, g, .02)
# ---- foley (all synthesized; one fixed waveform for the sticker so the 33.9 callback is the SAME sound)
def mk_shlap():
    q = np.random.default_rng(1900); k = tt(.22)
    x = lp(q.standard_normal(len(k)), 900) * np.exp(-k * 28) + .8 * hp(q.standard_normal(len(k)), 2500) * np.exp(-k * 90) + .4 * bp(q.standard_normal(len(k)), 300, 1500) * np.exp(-k * 14) * (1 + np.sin(2 * np.pi * 45 * k))
    return x / np.abs(x).max()
SHLAP = mk_shlap()
def mk_rattle():  # THE EPISODE HOOK SOUND: baby-rattle jingle (3 shakes of tiny bells + bead rattle)
    q = np.random.default_rng(155); out = np.zeros(int(.6 * SR))
    for s in range(3):
        o = int(s * .14 * SR)
        for j in range(7):
            f = q.uniform(2800, 5200); d = .25; k = tt(d); b = np.sin(2 * np.pi * f * k) * np.exp(-k * q.uniform(18, 30)) * q.uniform(.3, .7)
            oo = o + int(q.uniform(0, .03) * SR); n = min(len(b), len(out) - oo); out[oo:oo + n] += b[:n]
        c = hp(q.standard_normal(int(.05 * SR)), 3000) * np.exp(-tt(.05) * 60) * .6; out[o:o + len(c)] += c
    return out / np.abs(out).max()
RATTLE = mk_rattle()
def rattle(t, g=.4, pan=0): F(RATTLE, t, pan, g, .15)
def creak(t, g=.18, pan=0, f0=170, f1=240):
    d = .2; k = tt(d); x = saw(gl(f0, f1, d)) * (.4 + .6 * (np.sin(2 * np.pi * 38 * k) > .3)); F(bp(x, 300, 2200) * fade(len(k), .02, .05), t, pan, g, .05)
def run_steps(t0, t1, step=.125, g=.3, seat=False, pan=0):
    j = 0; t = t0
    while t < t1 - .01:
        m.footstep(t, g * (1 if j % 2 else .8), pan + (.12 if j % 2 else -.12))
        if seat and j % 2 == 0: creak(t + .02, .12, pan)
        t += step; j += 1
def skrrt(t, g=.45):
    d = .6; k = tt(d); f = 1150 + 90 * np.sin(2 * np.pi * 23 * k) - 250 * k
    x = bp(saw(f), 800, 3200) * .6 + bp(noise(d), 1200, 5000) * .7; F(x * fade(len(k), .01, .2) * np.exp(-k * 2), t, -.3, g)
def splort(t, g=.5):
    d = .35; k = tt(d); x = lp(noise(d), 1200) * (1 + np.sin(2 * np.pi * 40 * k)) * np.exp(-k * 9) + .5 * sine(gl(300, 120, d)) * np.exp(-k * 12); F(x, t, .1, g)
    for j in range(2): dd = .12; F(lp(noise(dd), 900) * (1 + np.sin(2 * np.pi * 55 * tt(dd))) * fade(len(tt(dd)), .01, .04), t + .3 + j * .16, (-.2, .2)[j], g * .45)
def quack(t, g=.35, pan=0):
    d = .22; k = tt(d); x = saw(gl(620, 470, d)) * (1 + .5 * np.sin(2 * np.pi * 35 * k)); F((bp(x, 700, 1300) + .5 * bp(x, 1800, 2600)) * fade(len(k), .01, .06), t, pan, g, .1)
def fwump(t, g=.35): F(lp(noise(.25), 500) * ex(.25, 14), t, 0, g)
def ptoo(t, g=.45):
    m.pop(t, g * .8, 600); d = .35; F(hp(noise(d), 2500) * np.exp(-tt(d) * 8) * fade(len(tt(d)), .005, .05), t + .03, .3, g * .7, .1)
def scritch(t, g=.12): d = .25; F(hp(noise(d), 3000) * (.5 + .5 * np.sin(2 * np.pi * 60 * tt(d))) * fade(len(tt(d)), .01, .05), t, .5, g)
def tok(t, g=.3, pan=0, f=420): d = .07; F(sine(gl(f * 1.3, f * .8, d)) * ex(d, 55) + .3 * bp(noise(d), 800, 3000) * ex(d, 90), t, pan, g, .05)
def shhk(t, d=.6, g=.3): k = tt(d); F(bp(noise(d), 1500, 6000) * np.sin(np.pi * k / d) ** .7 * (.7 + .3 * np.sin(2 * np.pi * 17 * k)), t, -.4, g)
def shutter(t, g=.35, j=0):
    F(hp(noise(.012), 3000), t, .2, g); F(bp(noise(.04), 1800, 5000) * ex(.04, 80), t + .045, .2, g * .8)
    d = .28; F(sine(gl(2500, 9000 + 1500 * j, d)) * fade(len(tt(d)), .02, .08) * .25, t + .01, .2, g * (.5 + .25 * j))
def pssh(t, g=.35): d = 1.0; F(hp(noise(d), 5000) * ex(d, 4), t, .1, g, .2)
def ring(t, d=.8, g=.06): F(sine(np.full(len(tt(d)), 6200.0)) * fade(len(tt(d)), .02, .4), t, 0, g)
def clack(t, f=1200, g=.3, pan=0): d = .06; F(sine(np.full(len(tt(d)), f)) * ex(d, 70) + .6 * bp(noise(d), f * .7, min(f * 3, 15000)) * ex(d, 90), t, pan, g, .08)
def drone_buzz(t, d=1.3, g=.16, pan0=-.8, pan1=.8):
    k = tt(d); f = 190 * (1 + .04 * np.sin(2 * np.pi * 3 * k)) * (1 + .1 * k / d); x = (saw(f) + .5 * saw(f * 2.01)) * (.6 + .4 * np.sin(2 * np.pi * 240 * k)); x = bp(x, 150, 4000) * fade(len(k), .2, .3)
    for i, seg in enumerate(np.array_split(np.arange(len(k)), 8)): F(x[seg], t + seg[0] / SR, pan0 + (pan1 - pan0) * (i + .5) / 8, g)
def fwap(t, g=.35): m.whip(t, g * .7); d = .3; F(lp(noise(d), 1500) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 25 * tt(d)))) * ex(d, 10), t + .05, .3, g)
def nyoom(t, d=.5, g=.25, f0=110, f1=380): k = tt(d); F(bp(saw(gl(f0, f1, d, .7)) * (.6 + .4 * np.sin(2 * np.pi * 60 * k)), 200, 3000) * fade(len(k), .03, .1), t, 0, g)
def pins(t, g=.4):
    q = np.random.default_rng(1415); F(bp(noise(.5), 600, 6000) * ex(.5, 9), t, 0, g * .5)
    for j in range(9): clack(t + q.uniform(0, .45), q.uniform(700, 1700), g * q.uniform(.4, .8), q.uniform(-.7, .7))
def whistle(t, d=.6, g=.3): k = tt(d); F(np.sin(2 * np.pi * 3050 * k) * (.55 + .45 * np.sin(2 * np.pi * 32 * k)) * fade(len(k), .01, .05), t, .15, g, .2)
def beeps(t, n=3, f=1000, g=.15): [F(np.sign(np.sin(2 * np.pi * f * tt(.12))) * fade(len(tt(.12)), .003, .01), t + j * .2, .4, g) for j in range(n)]
def wind(t, d, g=.08):
    k = tt(d); x = lp(bp(noise(d), 200, 1800), 900) * (.55 + .45 * np.sin(2 * np.pi * (.4 + .2 * k / d) * k)); F(x * fade(len(k), .3, .4), t, -.2, g, .1)
def squelch(t, g=.25, pan=0): d = .2; k = tt(d); F(lp(noise(d), 700) * (1 + np.sin(2 * np.pi * 50 * k)) * fade(len(k), .02, .08), t, pan, g)
def sploosh(t, g=.7):
    d = 1.3; k = tt(d); F(lp(noise(d), 2200) * (np.minimum(1, k * 40) * np.exp(-k * 3.2)) + .6 * sine(gl(110, 40, d)) * np.exp(-k * 6), t, .3, g, .25)
    q = np.random.default_rng(1895)
    for j in range(14): dd = .05; F(sine(gl(q.uniform(400, 900), q.uniform(1200, 2400), dd)) * ex(dd, 40), t + .2 + q.uniform(0, .9), q.uniform(-.2, .7), g * .12)
def clinks(t, d=.9, n=12, g=.12, seed=0, pan=.3):
    q = np.random.default_rng(seed)
    for j in range(n): f = q.uniform(2600, 6000); dd = .12; x = sine(np.full(len(tt(dd)), f)) * ex(dd, 45); x[:441] += .3 * hp(noise(.01), 3000); F(x, t + q.uniform(0, d), pan + q.uniform(-.3, .3), g * q.uniform(.5, 1), .15)
def chatter(t, d=.8, g=.2): k = tt(d); x = hp(noise(d), 2000) * (np.sin(2 * np.pi * 22 * k) > .75); F(x * fade(len(k), .02, .1), t, .3, g)
def party_horn(t, g=.2): d = .5; k = tt(d); F(bp(saw(gl(380, 560, d, .4)) * (1 + .3 * np.sin(2 * np.pi * 30 * k)), 400, 3000) * fade(len(k), .02, .08), t + .05, .4, g)
def siren(t, d=1.1, g=.16): k = tt(d); f = np.where((k * 2.4) % 1 < .5, 950, 720) * 1.0; F(bp(saw(lp(f, 12)), 400, 3500) * fade(len(k), .02, .1), t, .5, g, .15)
def steam(t, d=1.0, g=.12, pan=.5): k = tt(d); F(hp(noise(d), 4000) * np.sin(np.pi * k / d) ** .5, t, pan, g)
def kshh(t, g=.3): d = .4; F(hp(noise(d), 2000) * np.sin(np.pi * tt(d) / d), t, .3, g); clinks(t + .05, .3, 8, g * .5, 2121)
def cricket(t, g=.12):
    for j in range(2):
        d = .18; k = tt(d); F(np.sin(2 * np.pi * 4600 * k) * (np.sin(2 * np.pi * 32 * k) > 0) * fade(len(k), .005, .02), t + j * .3, -.5, g, .2)
def zwip(t, g=.3): m.zip(t, g); d = .45; x = sine(np.concatenate([gl(600, 1500, d / 2), gl(1500, 600, d / 2)])); F(x * fade(len(x), .02, .08) * .6, t + .08, .3, g)
def krrk(t, g=.35):
    d = .5; k = tt(d); x = np.zeros(len(k)); idx = r.integers(0, len(k), 90); x[idx] = r.uniform(-1, 1, 90); F(bp(x, 800, 7000) * np.exp(-k * 3) * 4, t, -.6, g); clinks(t, .3, 5, g * .4, 2590, -.6)
def fsssh(t, d=1.1, g=.25): k = tt(d); F(bp(noise(d), 1500, 7000) * np.minimum(1, k * 8) * fade(len(k), .01, .3), t, .4, g, .15)
def shatter(t, g=.5):
    F(hp(noise(.3), 2500) * ex(.3, 12), t, 0, g); q = np.random.default_rng(2780)
    for j in range(16): f = q.uniform(3000, 9000); dd = .1; F(sine(np.full(len(tt(dd)), f)) * ex(dd, 40), t + q.uniform(0, .5), q.uniform(-.8, .8), g * .25)
def drip(t, g=.12): d = .05; F(sine(gl(1300, 2600, d)) * ex(d, 60), t, -.5, g, .3)
def rip(t, g=.3, pan=0): d = .16; k = tt(d); F(bp(noise(d), 1200, 7000) * (r.random(len(k)) > .3) * fade(len(k), .005, .03), t, pan, g)
def rustle(t, d=.35, g=.15): F(bp(noise(d), 2000, 7000) * (.4 + .6 * (np.sin(2 * np.pi * 18 * tt(d)) > 0)) * fade(len(tt(d)), .02, .05), t, .2, g)
def flutter(t, g=.2): m.whoosh(t, .5, g * .8, False); d = .5; F(bp(noise(d), 1000, 4000) * (np.sin(2 * np.pi * 21 * tt(d)) > 0) * np.sin(np.pi * tt(d) / d), t, -.3, g * .5)
def crowd_aw(t, d=1.0, g=.18, vowel='aw', p0=1.25, p1=.95, n=10, seed=1):
    q = np.random.default_rng(seed); out = np.zeros(int((d + .3) * SR))
    for j in range(n):
        v = Voice(['generic_m', 'generic_f', 'generic_m', 'kid'][j % 4], ep=54, var=seed * 40 + j); o = int(q.uniform(0, .12) * SR)
        x = v.syl(vowel, d * q.uniform(.75, 1.0), p0 * q.uniform(.95, 1.05), p1 * q.uniform(.95, 1.05), 1.0, breath=.25); mm = min(len(x), len(out) - o); out[o:o + mm] += x[:mm] * q.uniform(.4, .8)
    F(out / (np.abs(out).max() + 1e-9), t, 0, g, .25)

# =====================================================================  CUES (one per T key, in order; every on-screen action has its own sound)
CUES = [
 # B1 · XCU car park: the baby car seat
 (0.0, 'HOOK rattle jingle', lambda t: rattle(t + .02, .32)),
 (0.05, 'running boots + seat creak', lambda t: run_steps(t, T['skid'], .125, .3, seat=True)),
 (0.5, 'camera pull-back whoosh', lambda t: m.whoosh(t, .6, .3, False)),
 (1.1, 'pull-back settle thump', lambda t: m.thump(t, .25)),
 (1.3, 'boot SKRRRT skid', lambda t: skrrt(t, .45)),
 (1.4, 'seat pendulum whoo-whoo', lambda t: (m.whoosh(t, .22, .22, True, -.4), m.whoosh(t + .24, .22, .18, False, .4), creak(t + .1, .15), creak(t + .34, .12, 0, 220, 160))),
 (1.55, 'rattle jingle-BONK', lambda t: (rattle(t, .3, .2), m.bonk(t + .03, .55, .2))),
 (1.9, 'sticker SHLAP', lambda t: F(SHLAP, t, .1, .6)),
 (2.4, 'meter drop clunk-boing', lambda t: (m.thud(t, .45, .6), m.boing(t + .05, .3, .45, 160, 380, .6))),
 (2.5, 'meter ding L1', lambda t: m.ding(t, 1568, .28, .6)),
 (2.8, 'junior groan uuugh', lambda t: (vx('junior', t, [S('uh', .75, 1.0, .72, 1.0, breath=.3, shake=.02)], g=.6, pan=-.1), m.slide_whistle(t + .05, False, .5, .08))),
 (3.2, 'ronaldo MWAH kiss', lambda t: (m.smack(t + .02, .35), vx('ronaldo', t + .05, [lp(m.v('ronaldo').syl('u', .08, 1.2, 1.25, .7), 500), S('a', .4, 1.35, 1.0, 1.0, v2='aw', h=.0)], g=.8, pan=.2))),
 # B2 · warm-up laps: rule of 3
 (3.8, 'whip to warm-up laps', lambda t: m.whip(t - .1, .35)),
 (3.9, 'jogging footsteps', lambda t: run_steps(t, T['escape'], S8, .18)),
 (4.5, 'sunscreen SPLORT squirt + squish', lambda t: splort(t, .55)),
 (5.4, 'duck hat fwump + QUACK', lambda t: (fwump(t, .35), quack(t + .08, .35, .2))),
 (6.2, 'juice straw schlik + SLUUURP', lambda t: (m.squeak(t, .2), F(hp(noise(.05), 2500) * ex(.05, 50), t, .1, .25), m.slurp(t + .08, .32, .3))),
 (6.55, 'juice spit PTOO', lambda t: (vx('junior', t - .02, [S('u', .06, 1.3, 1.2, .6, h=.03)], g=.4), ptoo(t + .03, .45))),
 (6.9, 'turbo escape whoosh', lambda t: (m.whoosh(t, .5, .35), run_steps(t, T['meter2'], .07, .22))),
 (6.95, 'ronaldo hee-hee giggle', lambda t: vx('ronaldo', t, [S('i', .09, 1.9, 2.0, 1.0, h=.04), S('i', .11, 2.0, 1.85, 1.0, h=.04)], [.07, 0], g=.55, pan=.3)),
 (7.3, 'trainees lapped zip-zip-zip', lambda t: [m.zip(t + j * .12, .28) for j in range(3)]),
 (7.6, 'meter ding-ding L2', lambda t: (m.ding(t, 1568, .26, .6), m.ding(t + .14, 1976, .26, .6))),
 (8.0, 'pencil scritch tally', lambda t: scritch(t, .14)),
 # B3 · low: paparazzi dad
 (8.4, 'whip to cone drill', lambda t: m.whip(t - .1, .3)),
 (8.5, 'dribble touches', lambda t: [tok(t + j * .19, .22, (-.2, .2)[j % 2], 380) for j in range(3)]),
 (8.6, 'belly-slide SHHHK + slide whistle', lambda t: (shhk(t, .55, .3), m.slide_whistle(t + .02, False, .5, .16, -.4))),
 (9.0, 'camera shutter flash 1', lambda t: shutter(t, .3, 0)),
 (9.3, 'camera shutter flash 2', lambda t: shutter(t, .38, 1)),
 (9.6, 'camera shutter flash 3 + PSSH', lambda t: (shutter(t, .48, 2), pssh(t + .02, .3))),
 (9.65, 'whiteout tinnitus ring', lambda t: ring(t, .6, .05)),
 (9.9, 'blind CLONK thud into mannequin', lambda t: (m.thud(t, .5, .2), clack(t, 520, .35, .2), m.boing(t + .06, .22, .5, 300, 160, .2))),
 (10.1, 'domino clack x6', lambda t: [clack(t + j * .09, 900 * 1.09 ** j, .3, -.6 + .24 * j) for j in range(6)]),
 (10.55, 'last mannequin bounce thud', lambda t: (m.thud(t, .4, .6), m.thud(t + .16, .22, .6))),
 (10.6, 'drone whirr BZZZ', lambda t: drone_buzz(t, 1.6, .17)),
 (10.9, 'banner unfurl FWAP', lambda t: fwap(t, .35)),
 (11.3, 'banner wrap fwoomp', lambda t: (m.whoosh(t, .3, .25, False), F(lp(noise(.3), 400) * ex(.3, 10), t + .2, 0, .3))),
 (11.45, 'junior muffled mmf', lambda t: vx('junior', t, [Mm(.1, 1.3), Mm(.13, 1.45)], [.06, 0], g=.5)),
 (11.9, 'meter ding-ding-ding L3', lambda t: [m.ding(t + j * .13, (1568, 1976, 2349)[j], .25, .6) for j in range(3)]),
 (12.3, 'camera screen bip', lambda t: (F(np.sin(2 * np.pi * 2400 * tt(.06)) * fade(len(tt(.06))), t, -.4, .1), F(np.sin(2 * np.pi * 3200 * tt(.06)) * fade(len(tt(.06))), t + .09, -.4, .1))),
 # B4 · high: SIUUU for a 2-metre pass
 (12.8, 'whip to rondo', lambda t: m.whip(t - .1, .3)),
 (12.9, 'rondo passes tok', lambda t: [tok(t + j * .14, .16, (-.5, .5)[j % 2], 360) for j in range(2)]),
 (13.3, 'junior 2m pass tok', lambda t: tok(t, .3, 0, 300)),
 (13.6, 'dad nyoom run loop', lambda t: (nyoom(t, .25, .25), run_steps(t, T['siuJump'], .06, .2))),
 (13.85, 'ronaldo hup + spin', lambda t: (vx('ronaldo', t, [S('u', .1, 1.5, 1.7, 1.0, h=.04)], g=.6), m.whoosh(t + .02, .25, .3))),
 (14.1, 'ronaldo SIUUU (dad)', lambda t: vx('ronaldo', t - .1, [hiss(.16), S('i', .25, 1.3, 1.5, 1.0, v2='u'), S('u', .95, 1.65, 1.35, 1.0, shake=.03)], g=1.0)),
 (14.12, 'shockwave BWOMM', lambda t: m.sub_boom(t, .6)),
 (14.15, 'bowling pins crash', lambda t: pins(t, .4)),
 (14.4, 'STRIKE jingle', lambda t: (m.xylo(t, ['E5', 'G#5', 'B5', 'E6', 'B5', 'E6'], .06, .18), m.ding(t + .36, 2637, .16))),
 (14.8, 'ronaldo la-la-la parade chant', lambda t: vx('ronaldo', t, [S('a', .14, 1.4, 1.4, 1.0, h=.02), S('a', .14, 1.55, 1.55, 1.0, h=.02), S('a', .25, 1.7, 1.6, 1.0, h=.02)], [.05, .05, 0], g=.55, pan=.2)),
 (15.0, 'junior Dad! DAD!', lambda t: vx('junior', t + .05, [S('ae', .16, 1.3, 1.2, 1.0, h=.02), S('ae', .22, 1.7, 1.45, 1.0, h=.02)], [.12, 0], g=.55, pan=-.2)),
 (15.6, 'coach whistle FWEEEET', lambda t: whistle(t, .6, .32)),
 (15.65, 'freeze-frame ting', lambda t: (m.ding(t, 3136, .14), ring(t + .1, .7, .03))),
 (16.0, 'meter alarm beeps L4', lambda t: beeps(t, 3, 1040, .14)),
 (16.5, 'coach boot steps', lambda t: [m.thud(t + j * .32, .3, -.3) for j in range(3)]),
 # B5 · dutch: the coach snaps (ICE BATH)
 (17.4, 'wind', lambda t: wind(t, 2.8, .1)),
 (17.45, 'coach stomp in', lambda t: m.thump(t, .35)),
 (17.75, 'vein throb-throb', lambda t: m.heartbeat(t, .55)),
 (17.9, 'coach ICE BATH. NOW.', lambda t: vx('postecoglou', t + .05, [S('a', .2, 1.0, .98, 1.0, v2='i'), hiss(.09, 3500, 9000, .35), S('a', .22, .97, .95, 1.0, h=.02), hiss(.07, 2000, 6000, .3),
                                                                     S('a', .42, 1.0, .82, 1.0, v2='u', h=.03)], [0, .04, 0, .2, 0], g=.85, pan=-.25)),
 (18.3, 'slide wheee', lambda t: m.slide_whistle(t, False, .45, .2, .2)),
 (18.6, 'junior phew', lambda t: vx('junior', t, [hiss(.08, 1500, 5000, .4), S('u', .32, 1.15, .95, .8, breath=.5)], g=.45, pan=-.5)),
 (18.5, 'trudge squelch + sad trombone', lambda t: ([squelch(t + j * .2, .2, .4) for j in range(2)], m.fail_horn(t + .02, .08))),
 (18.9, 'cannonball whooo', lambda t: (vx('ronaldo', t - .1, [S('u', .14, 1.3, 1.9, 1.0, v2='o')], g=.55, pan=.4), m.whoosh(t - .05, .12, .25, False, .4))),
 (18.95, 'SPLOOSH splash', lambda t: sploosh(t, .7)),
 (19.1, 'ice cubes clink rain', lambda t: clinks(t, .9, 14, .12, 1910, .4)),
 (19.3, 'teeth chatter + BRRRR', lambda t: (chatter(t, .5, .25), vx('ronaldo', t + .1, [S('uh', .7, 1.1, 1.0, 1.0, shake=.2)], g=.55, pan=.4, am=28))),
 (19.7, 'foam finger SKWEEK + party horn', lambda t: (m.squeak(t, .3, .4), party_horn(t, .2))),
 (20.0, 'meter MAX siren', lambda t: siren(t, 1.1, .15)),
 (20.05, 'meter steam hiss + rattle', lambda t: (steam(t, 1.0, .1), [clack(t + j * .07, 2600, .05, .6) for j in range(8)])),
 (20.6, 'coach facepalm smack', lambda t: m.smack(t, .6, -.3)),
 (21.2, 'ice pour kshhh', lambda t: kshh(t, .3)),
 (21.45, 'bucket CLUNK thud', lambda t: (m.thud(t, .6, .3), m.clang(t + .01, .12, .3))),
 # B6 · training game: Junior scores, Siuuu x2
 (22.0, 'training-game peep', lambda t: whistle(t + .02, .18, .2)),
 (22.3, 'first touch', lambda t: (m.thud(t, .2), tok(t, .2, 0, 330))),
 (22.6, 'nutmeg zwip + spin wheeoo', lambda t: zwip(t, .3)),
 (23.2, 'shot THWACK', lambda t: m.thwack(t, .7)),
 (23.4, 'net SWISH', lambda t: m.net(t, .55, 0)),
 (23.42, 'scorecard flip', lambda t: (clack(t, 1500, .2, 0), clack(t + .05, 1100, .16))),
 (23.45, 'teammates cheer', lambda t: m.crowd(t, 'cheer', 1.0, .14)),
 (23.6, 'junior run + hup', lambda t: (run_steps(t, T['siu1'] - .1, .08, .18), vx('junior', t + .25, [S('u', .09, 1.5, 1.7, 1.0, h=.04)], g=.45))),
 (24.0, 'junior siu? voice crack', lambda t: vx('junior', t - .1, [hiss(.11), S('i', .14, 1.4, 1.5, 1.0), S('u', .12, 1.6, 3.1, 1.0), S('i', .09, 3.2, 3.6, .7)], g=.75)),
 (24.02, 'record scratch music cut', lambda t: m.record_scratch(t, .35)),
 (24.05, 'cricket chirp', lambda t: cricket(t + .25, .12)),
 (24.3, 'laugh', lambda t: m.crowd(t, 'laugh', .9, .12, .3)),
 (24.5, 'ronaldo AGAIN! from tub', lambda t: vx('ronaldo', t, [S('uh', .07, 1.2, 1.2, .7), S('eh', .34, 1.4, 1.8, 1.0, shake=.15)], [.02, 0], g=.55, pan=-.6, lpf=1900, echo=.4)),
 (24.9, 'junior run-up 2', lambda t: run_steps(t, T['jump2'], .07, .2)),
 (25.2, 'spin jump whoosh', lambda t: (m.whoosh(t, .3, .3), vx('junior', t, [S('u', .09, 1.3, 1.5, 1.0, h=.04)], g=.4))),
 (25.5, 'junior SIUUUU perfect', lambda t: vx('junior', t - .1, [hiss(.16), S('i', .22, 1.0, 1.1, 1.0, v2='u'), S('u', 1.0, 1.18, .95, 1.0, shake=.02)], g=1.0)),
 (25.55, 'shockwave boom + cone clatter', lambda t: (m.sub_boom(t, .6), [clack(t + .12 + j * .08, 700 + 150 * j, .2, .4) for j in range(3)], m.whoosh(t, .5, .25))),
 (25.9, 'ice KRRRK crack + steam', lambda t: (krrk(t, .35), steam(t + .2, .5, .08, -.6))),
 # B7 · split -> merge: the twist
 (26.6, 'split-screen swipe', lambda t: (m.whoosh(t - .05, .25, .2), clack(t + .18, 2000, .08))),
 (26.7, 'junior glow chime', lambda t: m.xylo(t, ['E6', 'G#6', 'B6'], .08, .1)),
 (26.9, 'ronaldo sniff', lambda t: sniff(t, .35, .4)),
 (27.1, 'cry', lambda t: vx('ronaldo', t, [m.v('ronaldo').cry('wail', 1.4)], g=.8, pan=.3)),
 (27.15, 'tear fountain FSSSH', lambda t: fsssh(t, 1.0, .22)),
 (27.4, 'ice bath KA-BLAM explosion', lambda t: (m.boom(t, .6), clinks(t + .1, 1.0, 18, .12, 2740))),
 (27.8, 'split-screen glass shatter', lambda t: shatter(t, .45)),
 (27.9, 'dad dash feet + tears whoosh', lambda t: (run_steps(t, T['hug'], .055, .2, pan=.2), m.whoosh(t, .7, .25, True, .3))),
 (28.6, 'hug OOF', lambda t: (m.thump(t, .4), vx('ronaldo', t, [m.v('ronaldo').oof()], g=.6, pan=.2))),
 (28.62, 'junior Daaad!', lambda t: vx('junior', t + .12, [S('ae', .45, 1.45, 1.1, 1.0, h=.02)], g=.5, pan=-.2)),
 (28.7, 'hug spin whoosh x3', lambda t: [m.whoosh(t + j * .17, .2, .22, j % 2 == 0, (-.5, .5)[j % 2]) for j in range(3)]),
 (29.2, 'car-seat clunk + rocking creak (HOOK rattle callback)', lambda t: (m.thud(t, .45), rattle(t + .05, .25, -.2), [creak(t + .25 + j * S8 * 2, .14, (-.3, .3)[j % 2], (170, 230)[j % 2], (240, 160)[j % 2]) for j in range(4)])),
 (29.45, 'duck hat QUACK callback', lambda t: (fwump(t, .25), quack(t + .06, .3, -.2))),
 (29.8, 'meter KA-BOOM', lambda t: (m.boom(t, .75), m.sub_boom(t, .4))),
 (29.85, 'hearts confetti pops + sparkle', lambda t: (m.firework(t + .1, .3, .5), m.sparkle(t + .2, .9, .14), m.boing(t + .3, .25, .4, 300, 600, .5))),
 (30.4, 'thumb ding + awww', lambda t: (m.ding(t, 2093, .2), crowd_aw(t + .1, .9, .2))),
 # B8 · OTS dressing room: June 2027
 (31.4, 'dressing-room drip', lambda t: [drip(t + .1 + j * .72, .12) for j in range(9)]),
 (31.5, 'calendar rustle', lambda t: rustle(t, .3, .15)),
 (31.8, 'calendar RIP x5', lambda t: [rip(t + o, .3, (-.4, .4, -.2, .3, 0)[j]) for j, o in enumerate((0, .3, .55, .75, .92))]),
 (32.9, 'paper flutter whoosh', lambda t: flutter(t, .22)),
 (33.0, 'JUNE 2027 timpani DUN-DUN', lambda t: (m.timpani(t, 82, .35), m.timpani(t + .18, 82, .4))),
 (33.15, 'red circle marker squeak', lambda t: (m.squeak(t, .18, .1), m.squeak(t + .2, .18, .1))),
 (33.5, 'ronaldo GULP + sweat plip', lambda t: (vx('ronaldo', t, [m.v('ronaldo').gulp()], g=.75), drip(t + .3, .16))),
 (33.9, 'MY DAD sticker SHLAP (callback)', lambda t: F(SHLAP, t, -.1, .6)),
 (34.2, 'ronaldo snf-snf', lambda t: (sniff(t, .3, .3), sniff(t + .26, .3, .3))),
 (34.4, 'junior heh', lambda t: vx('junior', t, [S('eh', .1, 1.25, 1.15, 1.0, h=.05), S('eh', .08, 1.2, 1.1, .7, h=.05)], [.05, 0], g=.45, pan=.3)),
 (34.6, '4th-wall point swish', lambda t: (m.whoosh(t, .25, .2), m.ding(t + .2, 2637, .12))),
 (35.0, 'question card pop', lambda t: (m.cork(t, .35), m.boing(t + .05, .2, .35, 220, 440))),
 (36.2, 'cta sniffles', lambda t: (sniff(t + .4, .12, .3), sniff(t + 1.4, .1, .3))),
]
# ambience bed (never true silence): training-ground air + far birds 0-31.4, dressing-room tone 31.4-END
wind(0.0, 31.6, .05); m.tweet(4.4, 3, .05); m.tweet(12.0, 2, .04)
F(lp(bp(noise(D - 31.3), 80, 600), 400) * fade(len(tt(D - 31.3)), .3, .05), 31.3, 0, .12)
# coverage check: every T action key has a cue at its time (±0.15 s)
keys = [(k, v) for k, v in T.items() if not isinstance(v, list)] + [('flash', f) for f in T['flash']]
times = [c[0] for c in CUES]; miss = [k for k, v in keys if k not in ('A', 'END', 'CTA') and min(abs(v - x) for x in times) > .15]
if miss: print('uncued T keys:', miss)
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]): fn(t0)
m.cta(D - 2.4)

# =====================================================================  DESK: exact length, post-compressor music envelope (the contrast plan)
ENV = [(0, 0), (19.95, 0), (20.0, -6), (21.9, -6), (22.0, 0), (26.6, -2), (27.35, -2), (27.4, 0), (31.3, 0), (31.45, -6), (34.95, -6), (35.0, 0), (35.95, 0), (36.1, -3), (D - .2, -3), (D, -14)]
k_ = np.arange(N) / SR; MENV = 10 ** (np.interp(k_, [p[0] for p in ENV], [p[1] for p in ENV]) / 20)
class Desk54(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        return y * MENV if k in ('music', 'drums', 'bass') else y
d = Desk54(D)
d.add_stems(stems); d.b['music'] *= 1.6; d.b['drums'] *= .7; d.b['bass'] *= .8      # the horns carry the lullaby on a phone speaker
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.35)
VOX = [T['sink1'], T['mwah'], T['escape'], T['siuLand'], T['shoulders'], T['parade'], T['point'], T['shiver'], T['siu1'], T['again'], T['siu2'], T['fountain'], T['hug'], T['gulp'], T['tearsAgain']]
HITS = [T['skid'], T['rattle'], T['sticker'], T['sunscreen'], T['spit'], T['blind'], T['splash'], T['clunk'], T['shot'], T['launch'], T['glassBreak'], T['myDad']]
d.duck('music', VOX + HITS, .45, .15, .35); d.duck('drums', VOX, .25, .12, .3); d.duck('bass', VOX, .2, .12, .3)
d.room('fx', 'room', .1); d.room('vox', 'room', .05)
# ---- NARRATOR (owner 2 Dec: "voice hay thấm thía") — Kokoro bm_george via sfx/narrate.py; funny at the start, heartfelt at the end
from narrate import say
NARR = [(0.30, "Monday training. A legend brings his son to work.", .95),
        (19.30, "Even legends get sent to the ice bath.", 1.0),
        (30.35, "Nothing ever felt like this.", .9),
        (32.75, "One dream left. Same shirt. Father and son.", 1.0)]
for t0, line, sp in NARR:
    x = say(line, 'bm_george', sp); d.add('crowd', x, t0, 1.15, 0)   # narrator on its own bus so the cartoon voices can duck under it
    tl = list(np.arange(t0, t0 + len(x) / SR, .1)); d.duck('music', tl, .78, .12, .3); d.duck('drums', tl, .75, .12, .3); d.duck('bass', tl, .6, .12, .3); d.duck('fx', tl, .7, .12, .3); d.duck('vox', tl, .75, .12, .3)
    CUES.append((t0, 'narrator ' + line.split('.')[0].lower()[:24], None))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep54-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
print(d.master(out, os.path.join(H, 'release', 'stems')), f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
