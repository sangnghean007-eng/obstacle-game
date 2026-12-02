"""Ep55 "MAGNET BOARD" sound: synthesized music + foley + cartoon voices, timed to the LOCKED `const T` in script_team.md,
plus the two NARRATOR lines (Kokoro offline voice 'bm_george' via sfx/narrate.py).
HOOK: a BAVARIAN OOMPAH POLKA in G major (tuba oom, accordion pah, bass drum + snare/cymbal "chick", clarinet runs, trumpets),
whose main motif is the German siren "TATUE-TATA": D5 - A4 - D5 - A4 (a falling fourth, the Martinshorn's two tones).
Every siren in the episode is tuned to those two notes, so the sirens ARE the tune.
  0.0  clarinet pickup -> 0.35 hook on trumpets IN UNISON with siren 1 (D5/A4 per quarter, q = 0.44 s ~136 BPM)
  4.4  soft accordion vamp under NARRATOR 1 (ducked ~-8 dB) -> 7.45 full band, hook variation (trumpet + clarinet in octaves)
  9.8  tiptoe tuba "pom... pom..." -> 10.6 SILENCE GAG (room tone + a distant cuckoo clock) -> 10.9 polka back, faster (q 0.40)
 11.5  hook #3 with siren 3 (louder) under the helicopter
 14.6  WARD 7: the polka turns into a gentle 3/4 accordion waltz with the hook in waltz time; 18.7 the 7 heart monitors BEEP the hook
 19.2  pizzicato sneak hook (staccato tuba + clarinet) -> STOP DEAD 20.0 -> accordion glissando on the spin -> clock 22.6
 23.2  Berni's squeaky toy "nee" = the hook's first note (D) -> 23.4 polka back -> rule of 3: hook played faster each siren 24.1/25.3/26.5
 28.65 three sirens at once (a chord of the hook) -> 28.7-30.0 TAPE SLOW-DOWN of the band + sirens (pitched-down groan)
 30.1  KA-RUNCH (music out) -> 31.5 accordion button chord -> 32.6 tender solo-accordion hook under NARRATOR 2
 35.95 full band plays the hook one last time -> 36.0 cadence + CTA tag.
Episode HOOK sound: the TATUE-TATA siren two-note (0.35, 11.5, 24.1/25.3/26.5, 28.65 x3; monitors 18.7; squeaky toy 23.2)."""
import os, sys, numpy as np
from scipy.signal import resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst, mtof, lp, hp, bp, adsr
from mix import Desk
from fx2 import Mix2
from vox2 import Voice
# ---------- the LOCKED timeline (copy of `const T` in script_team.md)
T = dict(
    A=0.0, clack1=0.2, siren1=0.35, pullBack=0.4, medicsIn=0.6, pullEnd=1.0, skid1=1.1, scoop=1.5, bandageMag=1.8, medicsOut=2.2, doorSwing=2.6, smile=3.0, nextMag=3.6,
    B=4.4, blink=4.5, N1=4.6, pick2=5.2, showMags=6.0, clack2=7.45, beep=7.55, wallCrash=7.9, doorsOpen=8.3, suck=8.5, magsFly=[8.55, 8.7, 8.85, 9.0], slam=9.2, driveOff=9.35, dust=9.6,
    C=9.8, slowPlace=10.0, clack3=10.5, silence=10.6, relief=10.9, laimerSlide=11.2, siren3=11.5, ambFull=11.6, roofRip=11.8, heli=12.0, downdraft=12.2, basket=12.5, liftOff=13.0, deadpan=13.4, heliOut=14.0,
    D=14.6, wardReveal=14.7, signFlip=15.0, beds=15.2, drips=15.6, nurse=16.0, rank=16.5, queueEnd=17.5, calendar=17.8, deadpanSmile=18.3, monitorBeep=18.7,
    E=19.2, sneak=19.3, creak=19.7, freeze=20.0, call=20.1, pull=20.6, spin=20.7, spinEnd=21.3, sweat=21.5, offer=21.9, gulp=22.2, place=22.5, wait=22.6, squeak=23.2, collapse=23.4,
    F=23.8, kitMan=24.0, siren6a=24.1, stretcher6=24.3, physio=25.2, siren6b=25.3, wheelOut=25.5, berni=26.4, siren6c=26.5, berniWave=26.6, hook=27.0, lifted=27.2, wave=27.6,
    G=28.2, marker=28.3, writeK=28.6, sirenAll=28.65, slowmo=28.7, slowEnd=30.0, crash=30.1, dust7=30.3, look=30.6, walk=30.8, liesDown=31.0, thumbs=31.5,
    H=32.6, rollOut=32.7, N2=32.8, ward=33.0, berniDown=33.6, count=34.3, smileAll=35.0, photo=35.95, question=35.95,
    CTA=36.0, END=38.4)
D = T['END']; N = int(D * SR)
m = Mix2(D, ep=55); r = np.random.default_rng(5555); I = Inst(np.random.default_rng(55055))

# =====================================================================  MUSIC: BAVARIAN OOMPAH POLKA, G major, hook = the siren
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}
TGT = [stems]                                   # put() writes into TGT[-1] (an offline buffer is pushed for the tape slow-down)
def put(k, x, t, g=1.0):
    S_ = TGT[-1]; L = len(S_[k]); i = int(round(t * SR)); x = np.asarray(x, float) * g
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), L - i)
    if n > 0: S_[k][i:i + n] += x[:n]
def tt(d): return np.arange(max(1, int(d * SR))) / SR
HI, LO = 74, 69                                  # D5 / A4: TA-TUE / TA-TA
HOOK = [(HI, 2), (LO, 2), (HI, 2), (LO, 2)]                                    # in eighths
ANS_A = [(71, 1), (72, 1), (74, 1), (76, 1), (74, 1), (72, 1), (71, 1), (69, 1)]   # clarinet answer (up and back)
ANS_B = [(72, 1), (71, 1), (69, 1), (66, 1), (67, 4)]                            # ... home to G
CH = {'G': (43, 38, (59, 62, 67)), 'D': (38, 45, (57, 62, 66)), 'D7': (38, 45, (57, 60, 66)), 'C': (36, 43, (60, 64, 67)), 'Em': (40, 47, (59, 64, 67))}
def tuba(n, d):
    k = tt(d); x = lp(I.brass(n, d), 650) * 2.2 + .55 * I.sub(n, d); return x * (1 + .25 * np.exp(-k * 25))
def accord(n, d, trem=True):  # musette accordion: three detuned reeds (saw + square), slight bellows swell
    k = tt(d); f = mtof(n); out = np.zeros(len(k))
    for det in (1.0, 1.0035, .9966):
        ph = np.cumsum(np.full(len(k), f * det)) / SR; out += .55 * (2 * (ph % 1) - 1) + .35 * np.sign(np.sin(2 * np.pi * ph))
    x = bp(out / 3, 200, 4500) * adsr(len(k), .012, .06, .82, .05)
    return x * (1 + (.06 * np.sin(2 * np.pi * 5.5 * k) if trem else 0)) * .42
def clar(n, d): return lp(I.lead(n, d, 'square', .008), 3800) * 1.1
def trumpet(n, d): return I.brass(n, d) * 1.1 + .25 * I.lead(n, d, 'saw', .005)
def melody(t0, phrase, unit, inst='trumpet', g=.55, k='lead', semis=0, legato=.85):
    t = t0
    for n, u in phrase:
        n += semis; d = max(.05, u * unit * legato)
        x = {'trumpet': lambda: trumpet(n, d) + .45 * trumpet(n - 12, d), 'clar': lambda: clar(n, d), 'accord': lambda: accord(n, d) + .4 * accord(n + 12, d),
             'pizz': lambda: clar(n, min(d, .08)) + .6 * accord(n, min(d, .08), False), 'tuba': lambda: tuba(n, d)}[inst]()
        put(k, x, t, g); t += u * unit
    return t
def polka(t0, t1, q, chords, g=1.0, tmin=None, oom=True, pah=True, drums=True, pah_g=.2):
    """2/4 oom-pah on an eighth grid starting at t0 (events before tmin are skipped). chords: one per bar (2 quarters), cycled."""
    e = q / 2; t, i = t0, 0; tmin = t0 if tmin is None else tmin
    while t < t1 - 1e-6:
        s = i % 4; bar = i // 4; root, fifth, voic = CH[chords[bar % len(chords)]]
        if t >= tmin - 1e-6:
            if s in (0, 2):
                if oom: put('bass', tuba(root if s == 0 else fifth, q * .5), t, .8 * g)
                if drums: put('drums', I.kick(.22, .7, 55), t, .55 * g)
            else:
                if pah:
                    for n in voic: put('chords', accord(n, e * .62), t, pah_g * g)
                if drums: put('drums', I.snare(.1, .9), t, .22 * g); put('drums', I.hat(True), t, .12 * g)
        t += e; i += 1
def waltz(t0, t1, q, chords, g=1.0):  # 3/4 oom-pah-pah (ward lullaby)
    t, i = t0, 0
    while t < t1 - 1e-6:
        s = i % 3; bar = i // 3; root, fifth, voic = CH[chords[bar % len(chords)]]
        if s == 0: put('bass', tuba(root if bar % 2 == 0 else fifth, q * .7), t, .6 * g); put('drums', I.kick(.2, .5, 55), t, .25 * g)
        else:
            for n in voic: put('chords', accord(n, q * .5), t, .17 * g)
            put('drums', I.hat(False), t, .06 * g)
        t += q; i += 1
def run16(t, notes, step, g=.4, inst='clar'):  # clarinet run
    for j, n in enumerate(notes): put('lead', clar(n, step * .9) if inst == 'clar' else accord(n, step * .9), t + j * step, g)
    return t + len(notes) * step
def button(t, chord='G', g=.7, big=True):  # oom-PAH button chord
    root, fifth, voic = CH[chord]; put('bass', tuba(root, .35), t, .9 * g)
    for n in voic: put('chords', accord(n + 12, .3), t + .02, .3 * g); big and put('lead', trumpet(n + 12, .3), t + .02, .35 * g)
    put('drums', I.crash(1.2), t, .3 * g); put('drums', I.kick(.3, 1.0), t, .7 * g)
def cut(t0, t1, target=None):
    a, b = int(t0 * SR), int(t1 * SR); f = int(.012 * SR)
    for x in (target or stems).values(): x[a:a + f] *= np.linspace(1, 0, f); x[a + f:b] = 0

# --- A 0.0-4.4: clarinet pickup from frame 0, then oom-pah + the siren hook on trumpets (in unison with siren 1 at 0.35)
q = .44
run16(0.0, [62, 66, 69, 72], .085, .45)
polka(.35 - q, T['B'], q, ['D', 'D', 'D7', 'G', 'D7', 'G'], 1.0, tmin=0.0)
te = melody(T['siren1'], HOOK, q / 2, 'trumpet', .6); te = melody(te, ANS_A, q / 2, 'clar', .5)
melody(te, [(67, 2)], q / 2, 'trumpet', .5); put('drums', I.crash(1.4), T['siren1'], .25)
# --- B 4.4-7.45: soft accordion vamp under N1 (no drums, quiet tuba)
polka(T['B'], T['clack2'], q, ['G', 'C', 'D7', 'G'], .45, drums=False, pah_g=.24)
# --- 7.45-9.8: full band, hook variation (trumpet + clarinet an octave up), short answer
put('drums', I.crash(1.4), T['clack2'], .35)
polka(T['clack2'], T['C'] + .3, q, ['D', 'D7', 'G', 'G'], 1.05)
melody(T['clack2'], HOOK, q / 2, 'trumpet', .6); te = melody(T['clack2'], HOOK, q / 2, 'clar', .3, semis=12)
run16(te, [71, 67, 62, 59, 62, 67], .1, .4)
cut(T['C'], T['relief'])
# --- C 9.8-10.6: tiptoe tuba "pom... pom..." (staccato), then the SILENCE gag 10.6-10.9
for j, n in enumerate((43, 38, 43, 38)): put('bass', tuba(n, .09), T['C'] + .02 + j * .2, .55 if j % 2 == 0 else .35)
for j, n in enumerate((43, 45)): put('bass', tuba(n, .08), T['slowPlace'] + .2 + j * .2, .3)
# --- 10.9-14.6: polka back, FASTER (q .40); hook #3 lands on siren3 11.5 with trumpets + accordion
q = .40
polka(T['siren3'] - 2 * q, T['D'], q, ['G', 'D7', 'D', 'D7', 'G', 'D7', 'G', 'D7'], 1.0, tmin=T['relief'])
run16(T['relief'] + .02, [62, 64, 66, 67, 69, 71, 72], .075, .35)
put('drums', I.crash(1.6), T['siren3'], .4)
te = melody(T['siren3'], HOOK, q / 2, 'trumpet', .7); melody(T['siren3'], HOOK, q / 2, 'accord', .25, 'chords')
te = melody(te, ANS_A, q / 2, 'clar', .5); melody(te, ANS_B[:4], q / 2, 'clar', .45)
cut(T['D'], T['D'] + .01)
# --- D 14.6-19.2: WARD 7 waltz (3/4); the hook in waltz time on accordion; thins out for the monitor beeps at 18.7
waltz(T['D'], T['D'] + 1.2, .4, ['G'], 1.0); waltz(T['D'] + 1.2, T['monitorBeep'] - .1, .4, ['D7', 'D7', 'G'], .45)   # waltz drops to a whisper under the dialogue
WZ = [(HI, 2), (LO, 1), (HI, 2), (LO, 1), (71, 1), (72, 1), (74, 1), (76, 2), (74, 1)]
melody(T['D'], WZ[:2], .4, 'accord', .45, 'lead', legato=.92)   # hook in waltz time, done before the dialogue (16.05-18.5 = chords only)
put('bass', tuba(31, .7), T['calendar'] + .1, 1.1)              # dramatic tuba BWAMP on the calendar
put('chords', sum(accord(n, .5) for n in (59, 62, 67)), T['monitorBeep'] - .1, .1)
# --- E 19.2-20.0: pizzicato sneak hook (tiptoe polka) -> STOP DEAD at 20.0
polka(T['E'], T['freeze'], .4, ['D', 'D7'], .45, drums=False, pah_g=.12)
for j in range(4): put('drums', I.rim(), T['E'] + .1 + j * .2, .12)
melody(T['E'], HOOK, .1, 'pizz', .55, legato=.4)
cut(T['freeze'], T['collapse'] - .01)
# what lives inside the stop: accordion glissando on the spin, a held tension chord, nothing in the clock wait
for j, n in enumerate(list(range(60, 86, 2)) + list(range(86, 64, -3))): put('lead', accord(n, .05, False), T['spin'] + j * .025, .25)
for n in (57, 60, 66): put('chords', accord(n, T['wait'] - T['sweat']) * np.linspace(.4, 1, len(tt(T['wait'] - T['sweat']))), T['sweat'], .09)
put('bass', tuba(38, T['wait'] - T['sweat'] - .05), T['sweat'], .25)
# --- F 23.4-28.2: polka back (pickup on the collapse), faster; rule of 3: the hook shorter at each siren
q = .40; g0 = T['siren6a'] - 2 * q
put('drums', I.crash(1.2), T['F'], .3)
polka(g0, T['writeK'], q, ['G', 'D7', 'D', 'G', 'D', 'G', 'D', 'D7'], 1.05, tmin=T['collapse'])
run16(T['collapse'], [55, 59, 62, 66, 67], .07, .35)
melody(T['siren6a'], HOOK, q / 2, 'trumpet', .65); melody(T['siren6a'] + .8, ANS_A[:4], q / 2, 'clar', .45)
melody(T['siren6b'], HOOK, q / 4, 'trumpet', .65); melody(T['siren6b'] + .4, ANS_A, q / 4, 'clar', .45); melody(T['siren6b'] + .8, [(67, 2)], q / 2, 'trumpet', .45)
melody(T['siren6c'], HOOK[:2], q / 4, 'trumpet', .7); melody(T['berniWave'], ANS_B, q / 2, 'clar', .45, semis=12)
melody(T['hook'], ANS_A, q / 2, 'trumpet', .5)
cut(T['writeK'], T['crash'] + 2)
# hold one accordion tremolo + snare build over the marker 28.2-28.6
for j in range(8): put('drums', I.snare(.06), T['G'] + j * .05, .08 + .03 * j)
# --- 28.65: band hit on the sirens chord; 28.7-30.0 TAPE SLOW-DOWN of a polka bar + hook (pitched down, groaning)
def varispeed(src, d_out, s0=1.0, s1=.28, curve=.8):
    n = int(d_out * SR); u = np.linspace(0, 1, n); sp = s0 + (s1 - s0) * u ** curve; pos = np.cumsum(sp) - sp[0]
    return np.interp(pos, np.arange(len(src)), src, right=0.0)
SLOW_D = T['slowEnd'] - T['sirenAll']
tmp = {k: np.zeros(int(1.6 * SR)) for k in stems}; TGT.append(tmp)
polka(0.0, 1.6, .4, ['D', 'D7'], 1.1); melody(0.0, HOOK, .2, 'trumpet', .75); melody(0.0, HOOK, .2, 'tuba', .5, 'bass', semis=-36)
TGT.pop()
for k, x in tmp.items():
    y = varispeed(x, SLOW_D); y *= np.minimum(1, np.linspace(1.4, 0, len(y)) ** .5); put(k, y, T['sirenAll'])
# --- 30.1: music OUT for the crash; 31.5 accordion button chord; soft vamp bridge into the tender hook
button(T['thumbs'], 'G', .6, big=False)
polka(T['thumbs'] + .44, T['H'], .44, ['G', 'D7'], .3, drums=False, pah_g=.2)
# --- H 32.6-35.95: tender solo accordion hook (slow), under NARRATOR 2
melody(T['H'], [(HI, 2), (LO, 2), (HI, 2), (LO, 1), (66, 1)], .4, 'accord', .4, 'lead', legato=.95)
for j, ch in enumerate(('D', 'D7', 'D', 'G')):
    root, fifth, voic = CH[ch]
    for n in voic: put('chords', accord(n, .78, False), T['H'] + j * .8, .1)
    put('bass', tuba(root, .5), T['H'] + j * .8, .3)
# --- 35.95: full band, the hook one last time -> cadence + tag under the CTA
q = .4
put('drums', I.crash(1.8), T['photo'], .45); put('drums', I.kick(.4, 1.2), T['photo'], .8)
polka(T['photo'], D - .5, q, ['D', 'D7', 'G', 'D7', 'G'], 1.0)
te = melody(T['photo'], HOOK, q / 2, 'trumpet', .7); melody(T['photo'], HOOK, q / 2, 'clar', .35, semis=12)
te = run16(te, [72, 71, 69, 66], .1, .45)
button(te, 'G', .8); melody(te, [(67, 3)], q / 2, 'trumpet', .55); melody(te, [(79, 3)], q / 2, 'clar', .3)
button(D - .55, 'G', .55, big=False)

# =====================================================================  SFX + VOICES
def F(x, t, pan=0, g=1.0, rev=.1): m.put(m.fx, np.asarray(x, float), t, g, pan, rev)
def noise(d): return r.standard_normal(len(tt(d)))
def fade(n, a=.005, rr=.03): e = np.ones(n); na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(rr * SR))); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def sine(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def saw(f): ph = np.cumsum(f) / SR; return 2 * (ph % 1) - 1
def gl(f0, f1, d, c=1.0): return f0 + (f1 - f0) * np.linspace(0, 1, len(tt(d))) ** c
def ex(d, k): return np.exp(-tt(d) * k)
def panned(x, t, pan0, pan1, g, segs=8, rev=.1):
    for i, seg in enumerate(np.array_split(np.arange(len(x)), segs)): F(x[seg], t + seg[0] / SR, pan0 + (pan1 - pan0) * (i + .5) / segs, g, rev)
# ---- voices
def vx(who, t, parts, gaps=None, g=.7, pan=0, lpf=None, echo=0.0):
    v = m.v(who); xs = []
    for p in parts:
        if isinstance(p, np.ndarray): xs.append(p)
        else: vw, d, p0, p1, gg, kw = p; xs.append(v.syl(vw, d, p0, p1, gg, **kw))
    x = v._seq(xs, gaps or [0] * len(xs))
    if lpf: x = lp(x, lpf)
    if echo: e = np.zeros(len(x) + int(.18 * SR)); e[:len(x)] += x; e[int(.18 * SR):] += x * echo; x = e
    m.put(m.vox, x / (np.abs(x).max() + 1e-9), t, g, pan, .06)
def S(vw, d, p0, p1, gg=1.0, **kw): return (vw, d, p0, p1, gg, kw)
def hiss(d, lo=3500, hi=9000, g=.4): n = len(tt(d)); return bp(r.standard_normal(n), lo, min(hi, 20000)) * g * fade(n, .01, .02)
def kk(g=.35): return hp(r.standard_normal(int(.025 * SR)), 2500) * g * fade(int(.025 * SR), .002, .01)   # a "k"/"t" click
def phew(who, t, g=.45, pan=0): d = .5; k = tt(d); F(bp(noise(d), 700, 3500) * np.sin(np.pi * k / d) ** 1.5 * .5, t, pan, g * .5, .05)   # breath only (no voice)
# ---- THE HOOK SOUND: the German siren, tuned to the polka (D5/A4 alternating per quarter)
def siren_wave(d, step=.44, semis=0, dop=None, start_hi=True):
    k = tt(d); idx = (k // step).astype(int); hi = (idx % 2 == 0) == start_hi
    f = np.where(hi, mtof(HI), mtof(LO)) * 2 ** (semis / 12); f0 = f[0]; f = f0 + lp(f - f0, 18)
    amp = np.ones(len(k))
    if dop == 'out': f = f * np.linspace(1, .9, len(k)) ** 1.5; amp = np.linspace(1, 0, len(k)) ** 1.4
    if dop == 'in': f = f * np.linspace(1.07, 1, len(k)); amp = np.minimum(1, .25 + k / max(d * .4, 1e-3))
    ph = np.cumsum(f) / SR; x = .55 * (2 * (ph % 1) - 1) + .35 * np.sign(np.sin(2 * np.pi * ph)) + .25 * np.sin(4 * np.pi * ph)
    x = bp(x, 380, 4200) * (1 + .04 * np.sin(2 * np.pi * 7 * k))
    return x * amp * fade(len(k), .02, .06)
def siren(t, d, g=.2, step=.44, semis=0, dop=None, pan0=0, pan1=0):
    panned(siren_wave(d, step, semis, dop), t, pan0, pan1, g, 6, .15)
def light_sweep(t, g=.05): d = .6; F(sine(gl(300, 900, d)) * np.sin(np.pi * tt(d) / d) * .3, t, .3, g, .1)
# ---- foley (one fixed CLACK waveform for every name magnet: the callback sound)
def mk_clack():
    q_ = np.random.default_rng(5520); k = tt(.12)
    x = np.sin(2 * np.pi * 2300 * k) * np.exp(-k * 90) + .7 * hp(q_.standard_normal(len(k)), 2500) * np.exp(-k * 140) + .9 * np.sin(2 * np.pi * np.cumsum(180 * np.exp(-k * 20) + 90) / SR) * np.exp(-k * 35)
    return x / np.abs(x).max()
CLACK = mk_clack()
def clack(t, g=.5, pan=.2, pitch=1.0):
    x = CLACK if pitch == 1.0 else np.interp(np.arange(0, len(CLACK), pitch), np.arange(len(CLACK)), CLACK); F(x, t, pan, g, .08)
def clink(t, g=.12, pan=0, f=3400): d = .15; F(sine(np.full(len(tt(d)), f)) * ex(d, 40) + .2 * hp(noise(d), 4000) * ex(d, 120), t, pan, g, .15)
def eek(t, g=.12, pan=0, f=2100): d = .07; F(bp(saw(gl(f, f * 1.25, d)), 1200, 5000) * fade(len(tt(d)), .005, .03), t, pan, g, .05)
def wheels(t0, t1, step=.14, g=.12, pan0=0, pan1=0, f=2100):
    j = 0; t = t0
    while t < t1 - .01: p = pan0 + (pan1 - pan0) * (t - t0) / max(t1 - t0, 1e-3); eek(t, g, p, f * (1.0 if j % 2 else 1.12)); t += step; j += 1
def run_steps(t0, t1, step=.11, g=.28, pan0=0, pan1=0):
    j = 0; t = t0
    while t < t1 - .01: p = pan0 + (pan1 - pan0) * (t - t0) / max(t1 - t0, 1e-3); m.footstep(t, g * (1 if j % 2 else .8), p); t += step; j += 1
def skrrt(t, g=.45):
    d = .5; k = tt(d); f = 1150 + 90 * np.sin(2 * np.pi * 23 * k) - 250 * k
    F((bp(saw(f), 800, 3200) * .6 + bp(noise(d), 1200, 5000) * .7) * fade(len(k), .01, .2) * np.exp(-k * 2), t, .2, g)
def fwip(t, g=.25, pan=0): d = .11; k = tt(d); F(bp(noise(d), 1500, 7000) * np.sin(np.pi * k / d) * (1 + .5 * np.sin(2 * np.pi * 60 * k)), t, pan, g)
def creak(t, d=.5, g=.2, pan=0, f0=140, f1=210):
    k = tt(d); x = saw(gl(f0, f1, d)) * (.35 + .65 * (np.sin(2 * np.pi * 26 * k) > .4)); F(bp(x, 300, 2400) * fade(len(k), .03, .08), t, pan, g, .08)
def door_thwacks(t, g=.55):
    for j, (dt, gg) in enumerate(((0, 1), (.28, .55), (.5, .3))): m.thwack(t + dt, g * gg, .6); creak(t + dt + .03, .18, .12 * gg, .6, 220, 170)
def brick_tok(t, g=.3, pan=0): d = .08; F(lp(noise(d), 1200) * ex(d, 45) + .5 * sine(gl(260, 150, d)) * ex(d, 40), t, pan, g, .05)
def wall_crash(t, g=.7):
    m.boom(t, g * .8); m.smack(t, g * .7, .5); F(bp(noise(1.0), 300, 5000) * ex(1.0, 4.5), t, .5, g * .5, .2)
    q_ = np.random.default_rng(7900)
    for j in range(12): brick_tok(t + .08 + q_.uniform(0, .8), g * q_.uniform(.25, .5), q_.uniform(.1, .9))
def clunk(t, g=.4, pan=.5): m.thud(t, g, pan); m.clang(t + .01, g * .25, pan)
def shhhloop(t, d=.6, g=.35):
    k = tt(d); x = bp(noise(d), 800, 6000) * np.minimum(1, k * 6) * fade(len(k), .01, .08); y = sine(gl(300, 1400, d, 1.5)) * .2 * (k / d)
    panned(x * .8 + y, t, -.2, .6, g, 6, .1)
def pip(t, f, g=.18, pan=.5): d = .08; F(sine(gl(f, f * 1.4, d)) * fade(len(tt(d)), .003, .03), t, pan, g, .1)
def vroom(t, d=.8, g=.3):
    k = tt(d); f = gl(55, 120, d, .6); x = lp(saw(f) + .5 * saw(f * 1.01) + .3 * np.sign(np.sin(2 * np.pi * np.cumsum(f * .5) / SR)), 900)
    panned(x * fade(len(k), .03, .3) * (1 - .6 * k / d), t, .4, 1.0, g, 6, .05)
def rustle(t, d=.35, g=.12, pan=.2): F(bp(noise(d), 2000, 7000) * (.4 + .6 * (np.sin(2 * np.pi * 18 * tt(d)) > 0)) * fade(len(tt(d)), .02, .05), t, pan, g)
def tension(t, d=.5, g=.04): k = tt(d); F(sine(np.full(len(k), 2637.0) * (1 + .004 * np.sin(2 * np.pi * 6 * k))) * fade(len(k), .15, .1), t, 0, g, .2)
def cuckoo(t, g=.1):  # distant cuckoo clock: two soft flute notes, falling third
    for j, f in enumerate((1047, 880)): d = .22; k = tt(d); F((np.sin(2 * np.pi * f * k) + .2 * np.sin(4 * np.pi * f * k)) * fade(len(k), .02, .08), t + j * .26, -.7, g, .5)
    clack(t - .06, .04, -.7, 1.8)
def shhk(t, d=.35, g=.25, pan=-.3): k = tt(d); F(bp(noise(d), 1500, 6000) * np.sin(np.pi * k / d) ** .7, t, pan, g)
def metal_rip(t, d=.9, g=.55):
    k = tt(d); f = gl(900, 240, d, .7) * (1 + .2 * lp(noise(d), 30) * 5); x = bp(saw(f), 300, 6000) * (.4 + .6 * (r.random(len(k)) > .55))
    F((x + .5 * hp(noise(d), 3000) * (r.random(len(k)) > .8)) * fade(len(k), .005, .15) * (1 - .5 * k / d), t, 0, g, .2)
    m.clang(t + d * .85, g * .3, -.3)
def heli(t, d, g=.3, pan0=-.6, pan1=.6, rate=(11, 11), fi=.3, fo=.6):
    k = tt(d); rr = np.linspace(rate[0], rate[1], len(k)); ph = np.cumsum(rr) / SR; blade = (.5 + .5 * np.cos(2 * np.pi * ph)) ** 6
    x = lp(noise(d), 500) * (.25 + 1.3 * blade) + .3 * bp(noise(d), 1500, 4000) * blade + .05 * np.sin(2 * np.pi * 2300 * k)
    panned(x * fade(len(k), fi, fo), t, pan0, pan1, g, 10, .1)
def wind(t, d, g=.1, pan=-.2):
    k = tt(d); x = lp(bp(noise(d), 150, 2500), 1200) * (.6 + .4 * np.sin(2 * np.pi * (.7 + .3 * k / d) * k)); F(x * fade(len(k), .2, .4), t, pan, g, .1)
def flutter(t, d=.6, g=.15, pan=-.3): F(bp(noise(d), 1000, 4500) * (np.sin(2 * np.pi * 21 * tt(d)) > 0) * np.sin(np.pi * tt(d) / d), t, pan, g)
def winch(t, d=.5, g=.15, up=False): k = tt(d); f = gl(300, 520, d) if up else gl(520, 300, d); F(bp(saw(f) * (1 + .5 * np.sin(2 * np.pi * 40 * k)), 300, 3000) * fade(len(k), .03, .08), t, .1, g)
def drip_plink(t, f, g=.12, pan=0): d = .25; k = tt(d); F(np.sin(2 * np.pi * np.cumsum(gl(f * .8, f * 1.2, d, .3)) / SR) * np.exp(-k * 18), t, pan, g, .3)
def pap(t, g=.15, pan=0): F(lp(noise(.05), 2500) * ex(.05, 60), t, pan, g)
def zzt(t, g=.12): d = .25; k = tt(d); F(bp(np.sign(np.sin(2 * np.pi * 160 * k)) * (1 + .5 * noise(d)), 500, 4000) * fade(len(k), .01, .05), t, .3, g)
def monitor_beeps(t, g=.13):  # 7 heart monitors beep the hook: TA-TUE-TA-TA (D6 A5 D6 A5), slightly detuned + spread
    for b in range(7):
        for j, n in enumerate((HI + 12, LO + 12, HI + 12, LO + 12)):
            d = .1; f = mtof(n) * (1 + .002 * (b - 3)); F(np.sin(2 * np.pi * f * tt(d)) * fade(len(tt(d)), .003, .02), t + j * .14 + b * .004, -.75 + .25 * b, g / 2.2, .15)
def tiptoes(t0, t1, g=.12): [F(hp(lp(noise(.04), 4000), 600) * ex(.04, 80), t0 + j * .16, (-.3, .3)[j % 2], g) for j in range(int((t1 - t0) / .16))]
def zzzip(t, g=.3): m.zip(t, g); d = .25; F(bp(noise(d), 2500, 8000) * (r.random(len(tt(d))) > .5) * fade(len(tt(d)), .005, .05), t, -.3, g * .6)
def fwirrl(t, d=.6, g=.3):
    k = tt(d); x = bp(noise(d), 1200, 6000) * (.5 + .5 * np.sin(2 * np.pi * 8 * k)) * fade(len(k), .03, .15); top = sine(gl(420, 700, d)) * (.6 + .4 * np.sin(2 * np.pi * 8 * k)) * .3
    panned(x + top * fade(len(k), .05, .1), t, -.6, .6, g, 8, .1)
def sweat_plips(t, g=.1): [drip_plink(t + j * .12, 1700 + 300 * j, g, (-.4, .4, 0)[j]) for j in range(3)]
def clock_ticks(t0, t1, g=.14): [m.tick(t0 + j * .3, j % 2 == 0, g) for j in range(int((t1 - t0) / .3) + 1)]
def squeaky_toy(t, g=.35, pan=.6, f=None, d=.24):  # rubber toy "nee": nasal squeak pitched on the hook's D (D6)
    f = f or mtof(HI + 12); k = tt(d); fr = f * (1 + .06 * np.sin(np.pi * k / d)); x = bp(saw(fr) + .3 * np.sign(np.sin(2 * np.pi * np.cumsum(fr * 2) / SR)), 900, 5000)
    F((x + .15 * bp(noise(d), 2000, 6000)) * fade(len(k), .01, .05), t, pan, g, .1)
def gulp_fx(t, g=.3, pan=0): d = .14; k = tt(d); F(np.sin(2 * np.pi * np.cumsum(gl(420, 140, d)) / SR) * np.exp(-k * 18), t, pan, g, .05); m.pop(t + .1, g * .5, 300, pan)   # cartoon GLK (no voice)
def yawn(t, g=.4, pan=.3): m.put(m.vox, m.v('medic').yawn(1.0), t, g, pan, .06)
def crutches(t, g=.2): [brick_tok(t + j * .16, g * (1 - .1 * j), (-.2, .3)[j % 2]) for j in range(5)]
def hup(t, g=.4):
    for j, who in enumerate(('generic_m', 'generic_f', 'medic', 'generic_m')):
        x = Voice(who, ep=55, var=j + 3).syl('uh', .16, 1.25, 1.35, 1.0, h=.04); m.put(m.vox, x, t + j * .012, g / 2.2, (-.4, .2, .5, -.1)[j], .1)
def hoo_hoo(t, g=.6): vx('berni', t, [S('u', .17, 1.3, 1.55, 1.0, h=.05), S('u', .22, 1.4, 1.75, 1.0, h=.05)], [.08, 0], g, pan=.2)
def wheee(t, g=.55):
    v = m.v('berni'); x = v.syl('i', 1.0, 1.3, 2.3, 1.0, h=.04); x = x * np.linspace(1, .35, len(x)); m.put(m.vox, lp(x, 3500), t, g, -.1, .15)
def marker_squeak(t, g=.2): d = .25; k = tt(d); F(bp(saw(gl(2400, 2900, d)) * (np.sin(2 * np.pi * 30 * k) > -.2), 1500, 6000) * fade(len(k), .01, .05), t, .1, g)
def hubcap(t, d=1.3, g=.2):
    k = tt(d); wr = np.cumsum(gl(4, 22, d, 2)) / SR; x = (np.sin(2 * np.pi * 1850 * k) + .5 * np.sin(2 * np.pi * 2960 * k)) * np.abs(np.sin(2 * np.pi * wr)) * (1 - k / d) ** .5
    F(x * fade(len(k), .01, .1), t, .4, g, .2)
def karunch(t, g=.8):
    m.boom(t, g); m.sub_boom(t, g * .5); m.smack(t, g * .7)
    for j in range(3): m.clang(t + j * .07, g * .3, (-.5, .4, 0)[j])
    q_ = np.random.default_rng(30100)
    for j in range(10): brick_tok(t + .05 + q_.uniform(0, .6), g * q_.uniform(.15, .35), q_.uniform(-.8, .8))
    heli(t + .05, .65, g * .35, 0, 0, (6, 2.5), .01, .3)          # rotor "whup... whup... whp"
def flash_whine(t, g=.12): d = .5; F(sine(gl(2500, 9500, d)) * fade(len(tt(d)), .02, .15) * .3, t + .02, .2, g)
def camera_click(t, g=.4): F(hp(noise(.012), 3000), t, .2, g); F(bp(noise(.04), 1800, 5000) * ex(.04, 80), t + .045, .2, g * .8)
DING = 2349.3   # the thumbs-up / smile ding (D7: the hook's note) - same pitch at 3.0, 13.4, 31.5
def crowd_laugh(t, d=1.1, g=.16, seed=1):
    q_ = np.random.default_rng(seed); out = np.zeros(int((d + .3) * SR))
    for j in range(8):
        v = Voice(['generic_m', 'generic_f', 'medic', 'nurse'][j % 4], ep=55, var=seed * 30 + j); o = int(q_.uniform(0, .15) * SR)
        x = v.laugh(['belly', 'giggle', 'snicker', 'point'][j % 4], d * q_.uniform(.7, 1.0)); mm = min(len(x), len(out) - o); out[o:o + mm] += x[:mm] * q_.uniform(.4, .8)
    F(out / (np.abs(out).max() + 1e-9), t, 0, g, .25)

# =====================================================================  CUES (one per T key, in order; every on-screen action has its own sound)
CUES = [
 # B1 · XCU -> pull-back: the KANE magnet on a stretcher
 (0.2, 'magnet CLACK (Kane)', lambda t: clack(t, .6, .3)),
 (0.35, 'HOOK siren 1 TATUE-TATA + blue light', lambda t: (siren(t, T['medicsOut'] - t + .05, .2, .44, 0, None, .6, .2), light_sweep(t))),
 (0.4, 'pull-back whoosh', lambda t: m.whoosh(t, .55, .22, False)),
 (0.6, 'medics burst in: boots + squeaky stretcher wheels', lambda t: (m.smack(t, .25, .7), run_steps(t, T['skid1'], .09, .26, .7, 0), wheels(t, T['skid1'], .1, .14, .7, 0))),
 (1.0, 'pull-back settle thud', lambda t: m.thud(t, .22)),
 (1.1, 'stretcher SKRRT skid', lambda t: skrrt(t, .42)),
 (1.5, 'tweezer tink', lambda t: (clack(t - .04, .2, .2, 1.4), m.ding(t, 4186, .07, .2))),
 (1.8, 'bandage fwip-fwip-fwip', lambda t: [fwip(t + j * .12, .22, (-.2, .2, 0)[j]) for j in range(3)]),
 (2.2, 'medics sprint out + siren doppler out', lambda t: (run_steps(t, t + .4, .08, .24, 0, .8), wheels(t, t + .4, .08, .12, 0, .9), siren(t + .05, .9, .2, .44, 0, 'out', .4, 1.0))),
 (2.6, 'door THWACK-thwack-thwack', lambda t: door_thwacks(t, .55)),
 (3.0, 'smile ding', lambda t: m.ding(t - .05, DING, .1, -.3)),
 (3.6, 'magnet bag rummage clinks', lambda t: [clink(t + j * .1, .1, -.4, 3000 + 400 * j) for j in range(3)]),
 # B2 · WIDE: two at once, the ambulance
 (4.4, 'cut whoosh to wide', lambda t: m.whoosh(t - .1, .3, .14)),
 (4.5, 'blink plink', lambda t: m.pop(t, .06, 2400)),
 (5.2, 'soft magnet clink (pick)', lambda t: (clink(t, .1, -.3, 3600), clink(t + .09, .08, -.3, 4100))),
 (6.0, 'both? eyebrow boing (soft)', lambda t: m.boing(t, .07, .3, 400, 700, -.2)),
 (7.45, 'magnet CLACK-CLACK', lambda t: (clack(t, .55, -.1), clack(t + .1, .5, .1, 1.06))),
 (7.55, 'ambulance reverse beeper (hook notes)', lambda t: [F(np.sign(np.sin(2 * np.pi * mtof(n) * tt(.09))) * fade(len(tt(.09)), .003, .01) * .5, t + j * .12, .8, .14, .05) for j, n in enumerate((HI + 12, LO + 12, HI + 12))]),
 (7.9, 'wall crash KRRRSH + bricks', lambda t: wall_crash(t, .75)),
 (8.3, 'back doors clunk-clunk', lambda t: (clunk(t, .35), clunk(t + .14, .3, .7))),
 (8.5, 'vacuum SHHHLOOP', lambda t: shhhloop(t, .65, .4)),
 *[(tf, f'magnet {j + 1} flies in pip', (lambda j: lambda t: (pip(t, 900 * 1.19 ** j, .17), rustle(t, .15, .05, .5)))(j)) for j, tf in enumerate(T['magsFly'])],
 (9.2, 'doors slam THUD', lambda t: (m.thud(t, .5, .6), m.smack(t, .35, .6))),
 (9.35, 'engine VROOM + siren doppler out', lambda t: (vroom(t, .8, .32), siren(t + .1, .8, .15, .44, 0, 'out', .8, 1.0))),
 (9.6, 'brick tok + dust brush', lambda t: (brick_tok(t, .35, -.2), rustle(t + .15, .3, .08, -.3))),
 # B3 · LOW: Neuer slowly... silence... Laimer -> helicopter
 (9.8, 'low-angle whoosh', lambda t: m.whoosh(t - .08, .3, .12, False)),
 (10.0, 'slow-place tension tone', lambda t: tension(t, .5, .035)),
 (10.5, 'tiny magnet click', lambda t: clack(t, .2, -.2, 1.3)),
 (10.6, 'silence gag: distant cuckoo clock', lambda t: cuckoo(t + .04, .09)),
 (10.9, 'relieved exhale (breath)', lambda t: phew('kompany', t, .45, -.3)),
 (11.2, 'magnet slide shhhk + NEW! ting', lambda t: (shhk(t, .3, .22, .2), m.ding(t + .3, 3136, .14, .3))),
 (11.5, 'HOOK siren 3 (louder)', lambda t: siren(t, 1.1, .26, .4, 0, 'in', .8, .3)),
 (11.6, 'AMBULANCE FULL sad honk-honk', lambda t: (m.honk(t + .05, .22), m.honk(t + .38, .2))),
 (11.8, 'roof metal RRRIIIP', lambda t: (metal_rip(t, .9, .55), m.boom(t + .05, .2))),
 (12.0, 'helicopter WHUP-WHUP-WHUP', lambda t: heli(t, 2.4, .34, -.6, .4, (11, 12), .25, .5)),
 (12.2, 'downdraft wind roar + paper flutter', lambda t: (wind(t, 1.9, .16), flutter(t + .1, .6, .14, -.4), flutter(t + .7, .6, .12, .4), creak(t + .3, .6, .1, .3, 120, 160))),
 (12.5, 'rescue basket drop clank + winch', lambda t: (winch(t, .4, .12), m.clang(t + .4, .2, .1))),
 (13.0, 'basket lift-off whoosh + winch up', lambda t: (winch(t, .45, .12, True), m.whoosh(t, .4, .2, True))),
 (13.4, 'deadpan smile ding', lambda t: m.ding(t, DING, .24, -.3)),
 (14.0, 'helicopter tilts away + paper flap on face', lambda t: (heli(t, .6, .2, .4, 1.0, (12, 12), .01, .55), fwip(t + .45, .22, -.3), m.smack(t + .5, .12, -.3))),
 # B4 · HIGH: WARD 7
 (14.6, 'top-down whoosh', lambda t: m.whoosh(t - .1, .3, .14)),
 (14.7, 'ward reveal shimmer', lambda t: m.sparkle(t, .6, .07)),
 (15.0, 'sign flip-clack', lambda t: (fwip(t, .15), clack(t + .08, .35, 0, .9))),
 (15.2, 'seven beds roll in eek-eek on the beat', lambda t: wheels(t, t + 7 * .2, .1, .1, -.7, .7, 2300)),
 (15.6, 'drip stands plink x7 rising', lambda t: [drip_plink(t + j * .06, mtof(67 + (0, 2, 4, 5, 7, 9, 11)[j] + 12), .08, -.7 + .23 * j) for j in range(7)]),
 (16.0, 'nurse clipboard tap-tap', lambda t: (brick_tok(t, .12, .3), brick_tok(t + .12, .1, .3))),
 (16.5, 'bed pushes bonk + number stickers pap x7', lambda t: [m.thud(t + j * .14, .06, -.6 + .2 * j) for j in range(6)] + [(m.bonk(t + .84, .06, .6), pap(t + .9, .04, .6))]),
 (17.5, 'TAKE A NUMBER ticket machine ding-zzt', lambda t: (m.ding(t, 1760, .05, .4), zzt(t + .2, .03))),
 (17.8, 'calendar scrape skrrt (+ tuba BWAMP in music)', lambda t: (creak(t, .35, .06, .3, 260, 180), shhk(t, .3, .05, .3))),
 (18.3, 'deadpan glint ting', lambda t: m.ding(t, 3136, .08, 0)),
 (18.7, 'HOOK: seven heart monitors beep TA-TUE-TA-TA', lambda t: monitor_beeps(t, .16)),
 # B5 · DUTCH: the fit two disguised as mummies
 (19.2, 'dutch tilt swish', lambda t: m.whoosh(t - .08, .25, .1, False)),
 (19.3, 'tiptoe tip-tip-tip', lambda t: tiptoes(t, T['freeze'], .13)),
 (19.7, 'floorboard CREEEAK', lambda t: creak(t, .32, .28, 0, 120, 95)),
 (20.0, 'freeze hit (music stops dead)', lambda t: (m.record_scratch(t - .02, .2), m.thud(t, .2))),
 (20.6, 'toilet-paper zzzip', lambda t: zzzip(t, .12)),
 (20.7, 'unravel FWIRRRL + spinning-top hum (accordion gliss)', lambda t: fwirrl(t, .62, .14)),
 (21.3, 'spin-out landing ta-da pop', lambda t: (m.pop(t, .2, 1200), m.thud(t + .02, .2))),
 (21.5, 'sweat plip-plip', lambda t: sweat_plips(t, .1)),
 (21.9, 'magnets offered clink', lambda t: (clink(t, .1, -.5, 3300), clink(t + .07, .1, -.5, 3900))),
 (22.2, 'double GULP', lambda t: (gulp_fx(t, .3, -.3), gulp_fx(t + .16, .3, .3))),
 (22.5, 'own magnets clack... clack', lambda t: (clack(t, .4, -.3), clack(t + .07, .38, .3, 1.05))),
 (22.6, 'silence + ticking clock', lambda t: clock_ticks(t + .05, T['squeak'] - .05, .14)),
 (23.2, 'HOOK squeaky toy nee (D) + slide whistle up', lambda t: (squeaky_toy(t, .38), m.slide_whistle(t + .14, True, .35, .2))),
 (23.4, 'double phewww + slump flump thud', lambda t: (phew('olise', t, .38, -.3), phew('diaz', t + .1, .38, .3), m.thud(t + .3, .3))),
 # B6 · OTS: plan B kit man / physio / Berni (rule of 3)
 (23.8, 'OTS swish', lambda t: m.whoosh(t - .08, .25, .12)),
 (24.0, 'KIT MAN magnet CLACK', lambda t: clack(t, .55, .2)),
 (24.1, 'HOOK siren short #1', lambda t: siren(t, .82, .2, .2, 0, None, .7, .5)),
 (24.3, 'bored medics: slow steps + lazy wheels', lambda t: (run_steps(t, t + .85, .28, .16, .6, -.2), wheels(t + .1, t + .85, .28, .08, .6, -.2))),
 (25.2, 'PHYSIO magnet CLACK', lambda t: clack(t, .55, .2, 1.04)),
 (25.3, 'HOOK siren short #2', lambda t: siren(t, .42, .2, .1, 0, None, .7, .5)),
 (25.5, 'door bang + crutch tok-tok + wheelchair squeak', lambda t: (m.smack(t, .45, .6), crutches(t + .1, .2), wheels(t + .1, t + .7, .12, .1, .6, -.4, 1700))),
 (25.75, 'cry', lambda t: m.put(m.vox, Voice('generic_m', ep=55, var=25).cry('whimper', .9), t, .3, -.3, .08)),
 (26.4, 'BERNI magnet CLACK', lambda t: clack(t, .55, .2, 1.08)),
 (26.5, 'HOOK siren shortest #3', lambda t: siren(t, .22, .2, .1, 0, None, .7, .5)),
 (26.6, 'berni squeaky toy squeak-squeak', lambda t: (squeaky_toy(t, .3, .3), squeaky_toy(t + .3, .25, .3))),
 (27.0, 'helicopter hook whup + clink', lambda t: (heli(t - .15, 1.0, .2, -.2, .2, (11, 11), .15, .4), m.clang(t + .05, .15, 0), clink(t + .07, .1, 0, 2600))),
 (27.2, 'berni lift slide-whistle up', lambda t: m.slide_whistle(t, True, .7, .22)),
 (27.6, 'squeaky toy wave fading up', lambda t: [squeaky_toy(t + j * .2, .2 * (1 - .3 * j), .1 * j, mtof(HI + 12) * (1 + .03 * j), .14) for j in range(3)]),
 # B7 · SLOWMO: his own name -> all three crews -> KA-RUNCH
 (28.2, 'close-up swish', lambda t: m.whoosh(t - .08, .2, .1)),
 (28.3, 'marker cap pop', lambda t: m.cork(t, .3)),
 (28.6, 'marker squeak (the K)', lambda t: marker_squeak(t, .22)),
 (28.65, 'HOOK x3: three sirens at once (a chord), into tape slow-down', lambda t: [panned(varispeed(siren_wave(2.0, .4, s), T['slowEnd'] - t), t, p, p, .17, 6, .15) for s, p in ((0, -.6), (4, 0), (7, .6))]),
 (28.7, 'slow-mo whoosh down', lambda t: m.slowdown(t, 1.2, .3)),
 (30.0, 'reverse suck into the crash', lambda t: F(I.riser(.12) * 2, t - .02, 0, .3)),
 (30.1, 'KA-RUNCH pile-up crash (metal, wood, rotor whup-whp)', lambda t: karunch(t, .85)),
 (30.3, 'hubcap wobble-wobble + siren light whirr', lambda t: (hubcap(t, .5, .2), light_sweep(t + .2, .03))),
 (30.35, 'groan', lambda t: m.crowd(t, 'groan', .4, .08, .1)),
 (30.6, 'look to camera: soft tick', lambda t: m.tick(t, True, .08)),
 (30.8, 'calm walk footsteps', lambda t: [m.footstep(t + j * .1, .08, -.1 + .1 * j) for j in range(2)]),
 (31.0, 'stretcher creak as he lies down', lambda t: (creak(t, .5, .07, .1, 150, 110), m.thud(t + .05, .07))),
 (31.5, 'thumbs-up ding (+ accordion button chord)', lambda t: m.ding(t + .06, DING, .24, .1)),
 (31.75, 'laugh', lambda t: crowd_laugh(t, 1.0, .14, 3)),
 # B8 · WIDE: training-pitch line-up (NARRATOR 2 window: soft sounds only)
 (32.6, 'pitch air whoosh (soft)', lambda t: m.whoosh(t - .08, .3, .08, False)),
 (32.7, 'stretcher wheel squeak (low)', lambda t: wheels(t, t + .8, .2, .05, -.2, 0, 1800)),
 (33.0, 'the ward rolls out: soft bed squeaks', lambda t: wheels(t, t + 1.2, .3, .035, .6, .2, 2000)),
 (33.6, 'berni lowered: soft winch + squeak', lambda t: (winch(t, .4, .05), squeaky_toy(t + .45, .06, .5, d=.12))),
 (34.3, '11? soft ding', lambda t: m.ding(t, 1760, .08, 0)),
 (35.0, 'everyone smiles: soft sparkle', lambda t: m.sparkle(t, .5, .05)),
 (35.95, 'team-photo camera CLICK + flash whine', lambda t: (camera_click(t, .45), flash_whine(t, .12))),
 (35.97, 'question card rises', lambda t: m.whoosh(t, .3, .14, True)),
]
# ambience bed (never true silence): dressing-room air + vent hum 0-32.6, pitch air 32.6-END; a bit louder in the silence gags
def room_tone(t0, d, g, hum=True):
    k = tt(d); x = lp(bp(noise(d), 80, 1400), 700) + (.25 * np.sin(2 * np.pi * 100 * k) + .12 * np.sin(2 * np.pi * 200 * k) if hum else 0)
    F(x * fade(len(k), .2, .2), t0, 0, g, 0)
room_tone(0.0, T['H'] + .2, .05); wind(T['H'] - .1, D - T['H'] + .1, .08)
for a, b in ((10.5, 11.0), (20.0, 20.8), (22.5, 23.3), (29.95, 30.2)): room_tone(a, b - a, .035)
# SPOKEN LINES (owner: "few voice lines, but high quality and CLEAR"): Kokoro via sfx/narrate.py (returns 44.1 kHz = the desk rate).
# Generic voices only (never an imitation of a real person). Each line must END before the next voice line / big impact (asserted).
from narrate import say
VOICE_LINES = [(3.0, "I just need eleven.", 'bm_lewis', 1.0),
               (16.05, "Return dates?", 'bm_lewis', .95),
               (17.32, "No. Just a queue.", 'bf_emma', 1.0),
               (20.1, "Michael? Luis?", 'bm_lewis', 1.0),
               (30.8, "I'll walk.", 'bm_lewis', 1.0)]
VOICE_END = {3.0: 4.5, 16.05: 17.3, 17.32: 18.65, 20.1: 21.3, 30.8: 31.55}     # next voice line / big impact (4.6 N1, 17.32 nurse, 18.7 monitors, 21.3 spin-out, 31.56 ding)
NARR = [(T['N1'], 7.4, "Picking eleven at Bayern? Bring a stretcher.", 1.05),
        (T['N2'], 35.9, "Fit or not, they always turn up together.", .95)]
SAY_AS = {"Michael? Luis?": "Michael? Lu-ees?"}   # pronunciation hint only: Kokoro reads "Luis" as English "Lewis"
def fit_line(t0, tmax, line, voice, sp):
    for s_ in [sp] + [x for x in (.95, 1.0, 1.05, 1.1) if x > sp]:
        x = say(SAY_AS.get(line, line), voice, s_); nz = np.nonzero(np.abs(x) > .02)[0]; nt = np.nonzero(np.abs(x) > .004)[0]; x = x[max(0, nz[0] - 400): nt[-1] + 900].copy(); x[-900:] *= np.linspace(1, 0, 900)   # keep the soft final 's'
        if t0 + len(x) / SR <= tmax - .03: break
    assert t0 + len(x) / SR <= tmax, (line, round(len(x) / SR, 2), tmax)
    print(f'{voice} @{t0}: speed {s_}, {len(x) / SR:.2f} s, ends {t0 + len(x) / SR:.2f} (max {tmax})  "{line}"'); return x
NX = []   # (t0, audio) for every spoken line
for t0, tmax, line, sp in NARR:
    NX.append((t0, fit_line(t0, tmax, line, 'bm_george', sp))); CUES.append((t0, 'narrator ' + ' '.join(line.lower().split()[:2]), None))
for t0, line, voice, sp in VOICE_LINES:
    NX.append((t0, fit_line(t0, VOICE_END[t0], line, voice, sp))); CUES.append((t0, 'line: ' + line.lower(), None))
# coverage check: every T action key has a cue at its time (+-0.15 s)
keys = [(k, v) for k, v in T.items() if not isinstance(v, list)] + [('magsFly', f) for f in T['magsFly']]
times = [c[0] for c in CUES]; miss = [k for k, v in keys if k not in ('A', 'END', 'CTA') and min(abs(v - x) for x in times) > .15]
if miss: print('uncued T keys:', miss)
for t0, kind, fn in sorted(CUES, key=lambda c: c[0]):
    if fn: fn(t0)
m.cta(D - 2.4)

# =====================================================================  DESK: exact length, post-compressor music envelope
ENV = [(0, 0), (T['crash'] - .02, 0), (T['crash'], -4), (T['thumbs'] - .05, -4), (T['thumbs'], 0), (D - .25, 0), (D, -14)]
k_ = np.arange(N) / SR; MENV = 10 ** (np.interp(k_, [p[0] for p in ENV], [p[1] for p in ENV]) / 20)
def voice_env(depth_db, att=.08, rel=.3):
    g = np.zeros(N)
    for t0, x in NX:
        a0, a1, b1 = t0 - att, t0, t0 + len(x) / SR; b2 = b1 + rel
        g = np.maximum(g, np.interp(k_, [a0, a1, b1, b2], [0, 1, 1, 0], left=0, right=0))
    return 10 ** (-depth_db * g / 20)
VENV = {'music': voice_env(13), 'drums': voice_env(14), 'bass': voice_env(13), 'fx': voice_env(10.5), 'vox': voice_env(12)}   # vox = cartoon reactions
class Desk55(Desk):
    def __init__(self, dur):
        super().__init__(dur); self.n = N; self.b = {k: np.zeros((2, N)) for k in self.BUS}
    def _bus_chain(self, k, x):
        y = super()._bus_chain(k, x)
        if k in ('music', 'drums', 'bass'): y = y * MENV
        return y * VENV[k] if k in VENV else y
d = Desk55(D)
d.add_stems(stems); d.b['music'] *= 1.5; d.b['drums'] *= .75; d.b['bass'] *= .9     # trumpets + accordion carry the siren hook on a phone speaker
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.35)
VOX = [T['squeak'], T['berniWave'], T['lifted']]
HITS = [T['clack1'], T['clack2'], T['wallCrash'], T['slam'], T['roofRip'], T['kitMan'], T['physio'], T['berni'], T['crash'], T['photo']]
d.duck('music', VOX + HITS, .4, .15, .35); d.duck('drums', VOX, .25, .12, .3); d.duck('bass', VOX, .2, .12, .3)
d.room('fx', 'room', .1); d.room('vox', 'room', .05)
for t0, x in NX: d.add('crowd', x, t0, 1.2, 0)   # spoken lines on their own clean bus (no comp), a little hot; post-chain ducking (VENV) clears the room under every line
from mix import peak as _peq; d.b['crowd'] = _peq(_peq(d.b['crowd'], 2500, 5000, 2.5), 5000, 9000, 4)  # light presence lift
d.room('crowd', 'room', .03)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'release', 'ep55-sound.wav')
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
info = d.master(out, os.path.join(H, 'release', 'stems'))
# true-peak guard (qa.py wants <= -1 dBTP): measure inter-sample peaks at 4x and trim the gain so they sit at -1.3 dBTP
import wave
with wave.open(out) as w: st = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32767
tp = max(np.abs(resample_poly(st[:, c], 4, 1)).max() for c in range(2)); lim = 10 ** (-1.3 / 20)
if tp > lim:
    st *= lim / tp
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype('<i2').tobytes())
info.update(true_peak_db=round(20 * np.log10(min(tp, lim)), 2), peak=float(np.abs(st).max()))
print(info, f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
