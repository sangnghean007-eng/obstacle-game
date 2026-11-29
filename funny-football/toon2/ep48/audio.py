"""Ep48 THE BEES sound — fully synthesized. The hook is our own phonk arrangement of "Flight of the Bumblebee" (Rimsky-Korsakov, public domain):
music-box intro → drop on the first bee → dressing-room break → harder drop at the corner → sad press-room bell → reprise that loops. Under it a bee BUZZ grows from one bee
to a swarm; swats, misses, a sting + yelp, goal thuds, beekeeper-hat rustle, the arrow 'charge', the chase panic, boos, an old-bee 'finally',
the real quote moment, the sting on Pochettino, honey-jar flight, sad trombone, CTA."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import Song, SR, Inst
from mix import Desk
from fx2 import Mix2
D = 29.8; d = Desk(D); m = Mix2(D, ep=48)
# ---------- THE HOOK: "Flight of the Bumblebee" (Rimsky-Korsakov, public domain) as a phonk banger — our own arrangement + synthesis.
# 140 bpm, A minor; drop when the first bee arrives, break in the dressing room, bigger drop at the corner, sad half-time in the press room, reprise.
BPM = 140; ST = 60 / BPM / 4; I = Inst(np.random.default_rng(4848)); N = int(D * SR)
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}
def put(k, x, t, g=1.0):
    i = int(t * SR); x = np.asarray(x) * g; n = min(len(x), N - i)
    if i < N and n > 0: stems[k][i:i + n] += x[:n]
BEE1 = [81, 80, 79, 78, 77, 82, 81, 80, 81, 80, 79, 78, 77, 78, 79, 80]     # the famous chromatic buzz (transposed)
BEE2 = [76, 75, 74, 73, 72, 77, 76, 75, 76, 75, 74, 73, 72, 73, 74, 75]
RUN = [76, 77, 78, 79, 80, 81, 82, 83, 84, 83, 81, 79, 76, None, 81, None]
PHRASE = BEE1 + BEE1 + BEE2 + RUN                                              # 4 bars
def melody(t0, t1, inst='saw', g=.5, k='lead', every=1, oct=0):
    t, i = t0, 0
    while t < t1 - 1e-6:
        n = PHRASE[(i * every) % len(PHRASE)]
        if n is not None:
            nn = n + 12 * oct; d = ST * every * .95
            x = I.lead(nn, d, 'saw') if inst == 'saw' else I.bell(nn, d * 3) if inst == 'bell' else I.lead(nn, d, 'square') if inst == 'square' else I.vox_chop(nn, d)
            put(k, x, t, g)
        t += ST * every; i += 1
def beat(t0, t1, hard=False, g=1.0):
    pat = {'kick': 'K.....K...K.....', 'clap': '....C.......C...', 'hat': 'hhhhhhhhhhhhhhhh' if not hard else 'hhhhhhhhhhhhhhhh', 'cow': 'x..x..x...x..x..'}
    bassline = [45, 45, 48, 45, 43, 43, 45, 40]; t, i = t0, 0
    while t < t1 - 1e-6:
        s16 = i % 16
        if pat['kick'][s16] == 'K': put('drums', I.kick(.4, 1.2 if hard else 1.0), t, .9 * g)
        if pat['clap'][s16] == 'C': put('drums', I.clap(), t, .55 * g)
        if pat['hat'][s16] == 'h' and (hard or s16 % 2 == 0): put('drums', I.hat(), t, (.18 if s16 % 4 else .26) * g)
        if pat['cow'][s16] == 'x': put('chords', I.cowbell(), t, .5 * g)            # phonk cowbell
        if s16 % 4 == 0: n = bassline[(i // 4) % len(bassline)]; put('bass', I.k808(n, ST * 4 * .98), t, .55 * g)
        t += ST; i += 1
def riser(t0, d, g=.4): put('chords', I.riser(d), t0, g)
def impact(t, g=.6): put('drums', I.impact(1.8), t, g)
# intro (tunnel): music-box version, half speed
melody(0.0, 3.0, 'bell', .32, 'lead', every=2)
# DROP 1: the first bee
impact(3.0, .5); beat(3.0, 9.6); melody(3.0, 9.6, 'saw', .30)
# BREAK: dressing room — filtered square motif + riser into the corner
melody(9.6, 13.2, 'square', .16, 'lead', every=2, oct=-1); riser(11.8, 1.4, .45)
# DROP 2: corner + chase — harder, vocal chops double the hook an octave down
impact(13.2, .65); beat(13.2, 20.2, hard=True); melody(13.2, 20.2, 'saw', .30); melody(13.2, 20.2, 'vox', .22, 'chords', oct=-1)
# press room: just 808 + a slow sad bell version
for i, n in enumerate([45, 44, 43, 42]): put('bass', I.k808(n, 1.0), 20.2 + i * 1.05, .45)
melody(20.2, 24.4, 'bell', .22, 'lead', every=4)
# reprise to the end (loops back to the intro pickup)
impact(24.4, .45); beat(24.4, D - 0.1, g=.85); melody(24.4, D - 0.1, 'saw', .26)
d.add_stems(stems)
r = np.random.default_rng(4848)
def tt(dur): return np.arange(int(dur * SR)) / SR
def buzz(t0, dur, n=1, g=.08, pan=0):   # n detuned buzzing bees (sawtooth + wing tremolo)
    k = tt(dur); x = np.zeros(len(k))
    for i in range(n):
        f = 190 * (1 + .06 * r.standard_normal()) * (1 + .05 * np.sin(2 * np.pi * (3 + i % 5) * k + i))
        ph = 2 * np.pi * np.cumsum(f) / SR; x += (2 * ((ph / (2 * np.pi)) % 1) - 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 230 * k))
    x = x / max(1, np.sqrt(n)) * np.minimum(1, k * 4) * np.minimum(1, (dur - k) * 4); m.f(x * g, t0, pan)
def fanfare(t, g=.3, notes=(392, 494, 587, 784)):
    for i, f in enumerate(notes): k = tt(.14 if i < 3 else .5); m.f((np.sign(np.sin(2 * np.pi * f * k)) * .5 + np.sin(2 * np.pi * f * 2 * k) * .3) * np.minimum(1, k * 40) * np.minimum(1, ((.14 if i < 3 else .5) - k) * 20) * g * .5, t + i * .12, .2)
# A: tunnel, honey jar gift, first 'bzz?'
m.crowd(0.2, 'cheer', 1.6, .3); fanfare(0.5, .25); m.cork(1.6, .35); m.vo('generic_m', 'yay', 1.8, .5, 0); buzz(2.2, .9, 1, .07, .5)
# B: newspaper swat → BONK on the keeper, goal 1
buzz(3.1, 2.3, 1, .1, .3); [m.whip(a - .15, .45) for a in (3.9, 4.6, 5.15)]; m.smack(3.9, .7, -.4); m.vo('generic_m', 'yelp', 3.95, .55, -.4); m.smack(4.6, .7, 0); m.vo('generic_m', 'yelp', 4.65, .6, 0); m.smack(5.15, .8, .3); m.vo('generic_m', 'no', 5.2, .6, .3); m.spring(5.25, .25); m.thump(5.4, .7); m.crowd(5.5, 'gasp', 1.0, .25)
# C: bug spray backwards, cough, goal 2
buzz(6.6, 2.0, 2, .1, -.2); m.f(np.convolve(r.standard_normal(len(tt(.7))), np.ones(6) / 6, 'same') * .25 * np.minimum(1, tt(.7) * 10), 7.4, 0); m.slide_whistle(7.7, True, .8, .2); m.slide_whistle(8.3, False, .5, .2); m.vo('generic_m', 'gasp', 8.0, .55, -.2); m.thump(8.6, .4); m.thump(8.6, .7)
# D: dressing room, Plan B on the whiteboard
m.record_scratch(9.6, .3); [m.squeak(9.9 + i * .18, .12) for i in range(6)]; m.vo('generic_m', 'hmm', 11.0, .5, .3); m.cork(11.3, .3); m.vo('generic_m', 'yay', 11.6, .45, .3); m.vo('generic_m', 'gasp', 11.9, .45, -.3)
# E: corner, the keeper slips into the honey trap, STUCK, goal 3
buzz(13.2, 3.2, 10, .12, .2); m.smack(13.9, .5); m.f(np.sin(2 * np.pi * np.cumsum(200 - 120 * tt(.5) / .5) / SR) * np.exp(-tt(.5) * 4) * .3, 13.92, 0); m.vo('generic_m', 'yelp', 14.0, .55, 0); [m.spring(14.1 + i * .33, .18) for i in range(3)]; m.smack(15.0, .7); m.rain(15.0, .5, .2); m.thump(15.6, .7); m.boom(15.6, .35)
# F: everyone runs, boos, goal 4, old bee
buzz(16.6, 3.4, 16, .14, 0); m.vo('generic_m', 'yelp', 16.8, .6, -.3); m.vo('generic_m', 'yelp', 17.0, .6, .3); m.crowd(16.7, 'gasp', 2.4, .25); [m.honk(16.9 + i * .5, .12) for i in range(3)]; m.zip(17.9, .3); m.thump(18.1, .5); m.thump(18.4, .7); m.fail_horn(18.6, .16); m.vo('generic_m', 'yay', 19.1, .45, .3)
# G: press conference: camera clicks, the quote, mic feedback, the sting
for i in range(8): m.f(r.standard_normal(len(tt(.03))) * np.exp(-tt(.03) * 120) * .3, 20.3 + i * .21, (i % 3 - 1) * .4)
m.vo('generic_m', 'hmm', 20.8, .5, 0); buzz(20.8, 2.4, 1, .1, .4); k = tt(.7); m.f(np.sin(2 * np.pi * 2900 * k) * np.minimum(1, k * 20) * np.exp(-k * 2) * .2, 22.0, 0); m.thump(22.0, .4)
m.f(np.sin(2 * np.pi * 1800 * tt(.06)) * np.exp(-tt(.06) * 50) * .4, 22.8, 0); m.vo('generic_m', 'yelp', 22.82, .7, 0); m.slide_whistle(22.9, True, 1.2, .22)
# H: the hive in United's goal, table
m.whoosh(24.4, .5, .3); buzz(24.6, 2.6, 6, .1, 0); m.kazoo(24.8, ['G4', 'E4', 'C4'], .3, .16); m.vo('generic_m', 'cry', 25.5, .45, 0, 'wail')
m.cta(D - 2.4)
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.25)
d.duck('music', [4.45, 5.4, 8.6, 13.9, 15.6, 18.4, 22.0, 22.8], .45, .15, .4); d.room('fx', 'stadium', .12)
print(d.master(sys.argv[1], os.path.join(H, 'release', 'stems')))
