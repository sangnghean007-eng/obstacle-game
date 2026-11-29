"""Ep48 THE BEES (v4 "poke the hive") sound — fully synthesized. The hook is our own phonk arrangement of "Flight of the Bumblebee" (Rimsky-Korsakov, public domain):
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
def buzz(t0, dur, n=1, g=.08, pan=0, f=190):
    k = tt(dur); x = np.zeros(len(k))
    for i in range(n):
        ff = f * (1 + .06 * r.standard_normal()) * (1 + .05 * np.sin(2 * np.pi * (3 + i % 5) * k + i)); ph = 2 * np.pi * np.cumsum(ff) / SR; x += (2 * ((ph / (2 * np.pi)) % 1) - 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 230 * k))
    m.f(x / max(1, np.sqrt(n)) * np.minimum(1, k * 4) * np.minimum(1, (dur - k) * 4) * g, t0, pan)
def doppler_buzz(t0, dur, g=.12):  # a single bee zooming past: pitch + pan sweep
    k = tt(dur); f = 220 * (1.25 - .5 * k / dur); ph = 2 * np.pi * np.cumsum(f) / SR; x = (2 * ((ph / (2 * np.pi)) % 1) - 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 240 * k)) * np.sin(np.pi * k / dur)
    m.f(x * g, t0, 0)
def tok(t, g=.5):   # stick on hive: woody knock
    k = tt(.12); m.f((np.sin(2 * np.pi * 820 * k) * .6 + np.sin(2 * np.pi * 1360 * k) * .3) * np.exp(-k * 45) + np.convolve(r.standard_normal(len(k)), np.ones(8) / 8, 'same') * np.exp(-k * 80) * .5, t, -.1); m.f(np.zeros(1), t, 0)
    m.put(m.fx, ((np.sin(2 * np.pi * 820 * k) * .6) * np.exp(-k * 45)) * g, t, 1, .1, .1)
def rumble(t, d=.8, g=.3):  # angry hive: low swelling multi-buzz
    k = tt(d); x = sum(np.sin(2 * np.pi * np.cumsum(110 * (1 + .03 * i) * (1 + .1 * np.sin(2 * np.pi * 7 * k + i))) / SR) for i in range(6)) / 6
    m.f(x * np.minimum(1, k * 3) * np.minimum(1, (d - k) * 4) * g * 2, t, 0)
def sting(t, g=.5):  # needle zap
    k = tt(.07); m.f(np.sin(2 * np.pi * np.cumsum(3000 + 30000 * k) / SR) * np.exp(-k * 30) * g, t, 0); m.pop(t + .05, g * .6, 1800)
def steps(t0, t1, rate=7, g=.25, tip=False):  # footsteps on grass, or a tiptoe pizzicato
    t, i = t0, 0
    while t < t1:
        if tip: m.xylo(t, [['E5', 'C5', 'G4', 'C5'][i % 4]], .05, g * .5)
        else: k = tt(.08); m.f(np.convolve(r.standard_normal(len(k)), np.ones(20) / 20, 'same') * np.exp(-k * 40) * g * 3 + np.sin(2 * np.pi * 70 * k) * np.exp(-k * 30) * g, t, (i % 2 - .5) * .4)
        t += 1 / rate; i += 1
def shake_rattle(t0, t1, g=.25):  # hive shaken: rapid wooden rattle + thumps
    t = t0
    while t < t1: tok(t, g * .6); m.f(np.convolve(r.standard_normal(len(tt(.05))), np.ones(4) / 4, 'same') * np.exp(-tt(.05) * 60) * g, t + .02, .2); t += .07
def scribble(t0, t1, g=.18):
    t = t0
    while t < t1: k = tt(.12); m.f(np.convolve(r.standard_normal(len(k)), np.ones(3) / 3, 'same') * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * k)) * np.exp(-k * 8) * g, t, .2); t += .14
def click(t, g=.3): m.f(r.standard_normal(len(tt(.03))) * np.exp(-tt(.03) * 120) * g, t, r.uniform(-.5, .5))
def feedback(t, d=.7, g=.2): k = tt(d); m.f(np.sin(2 * np.pi * 2900 * k) * np.minimum(1, k * 20) * np.exp(-k * 2) * g, t, 0)
def inflate(t, d=1.2, g=.22): m.slide_whistle(t, True, d, g); k = tt(d); m.f(np.convolve(r.standard_normal(len(k)), np.ones(30) / 30, 'same') * .2 * g, t, 0)
V = lambda who, what, *a: (lambda t, g=.7, pan=0: m.vo(who, what, t, g, pan, *a))
# ---------- THE CUE SHEET: every on-screen action has its own sound (owner 29 Nov: "chưa có âm thanh hợp lý đa dạng khi hành động hay tiếng cười khóc va đập")
CUES = [
 # A — pitch, hive humming, Poch hands Bruno a stick
 (0.0, 'hive hum', lambda t: buzz(t, 14.6, 4, .05, .3, 150)), (0.1, 'crowd', lambda t: m.crowd(t, 'cheer', 1.6, .2)), (0.8, 'keeper gasp', lambda t: V('lammens', 'gasp')(t, .5)),
 (1.0, 'bruno hmph', lambda t: V('bruno', 'hmph')(t, .6, .2)), (1.7, 'poch laugh', lambda t: V('pochettino', 'laugh', 'belly', 1.0)(t, .7, -.3)), (2.1, 'bruno sly laugh', lambda t: V('bruno', 'laugh', 'snicker', .8)(t, .55, .2)),
 # B — tiptoe, poke, bee out, sting, rocket jump, landing, Amad laughs, goal
 (3.0, 'tiptoe', lambda t: steps(t, 3.75, 6, .5, tip=True)), (3.8, 'poke', lambda t: tok(t, .8)), (3.85, 'hive rumble', lambda t: rumble(t, .8, .35)), (3.9, 'bee zip', lambda t: doppler_buzz(t, .5, .16)),
 (4.4, 'sting', lambda t: sting(t, .6)), (4.42, 'bruno ow', lambda t: V('bruno', 'ow')(t, .9)), (4.45, 'rocket up', lambda t: m.slide_whistle(t, True, .5, .28)), (4.6, 'amad laugh', lambda t: V('amad', 'laugh', 'point', 1.2)(t, .7, -.4)),
 (5.1, 'landing boing', lambda t: m.boing(t, .45, .5, 300, 120)), (5.15, 'bruno whimper', lambda t: V('bruno', 'cry', 'whimper', 1.0)(t, .55)), (5.0, 'kick', lambda t: m.thwack(t, .7)), (5.3, 'keeper dive', lambda t: m.thud(t, .6)),
 (5.4, 'net', lambda t: m.net(t, .6)), (5.45, 'crowd gasp', lambda t: m.crowd(t, 'gasp', 1.0, .3)),
 # C — long stick, double poke, Amad's laugh cut short, chase, wrong-way dive, goal
 (6.7, 'amad giggle', lambda t: V('amad', 'laugh', 'giggle', .6)(t, .55, -.3)), (7.2, 'poke', lambda t: tok(t, .8)), (7.32, 'poke', lambda t: tok(t, .8)), (7.25, 'hive rumble', lambda t: rumble(t, .7, .35)),
 (7.45, 'amad yelp', lambda t: V('amad', 'yelp')(t, .8)), (7.4, 'running', lambda t: steps(t, 8.7, 9, .35)), (7.4, 'bee chase', lambda t: buzz(t, 1.2, 1, .12, .2, 230)), (7.9, 'amad yelp', lambda t: V('amad', 'yelp')(t, .7, .3)), (8.3, 'amad ow', lambda t: V('amad', 'ow')(t, .7, -.3)),
 (8.25, 'dive whoosh', lambda t: m.whoosh(t, .3, .4)), (8.45, 'keeper thud', lambda t: m.thud(t, .7)), (8.0, 'kick', lambda t: m.thwack(t, .6)), (8.6, 'net', lambda t: m.net(t, .6)), (8.7, 'crowd laugh', lambda t: m.crowd(t, 'laugh', 1.2, .3)),
 # D — dressing room: marker scribble, Poch's shaking demo, chuckles, Bruno sighs
 (9.6, 'record scratch', lambda t: m.record_scratch(t, .3)), (9.7, 'marker scribble', lambda t: scribble(t, 11.2)), (10.2, 'poch grunt', lambda t: V('pochettino', 'grunt')(t, .6, .3)),
 (11.2, 'shake demo rattle', lambda t: shake_rattle(t, 12.4, .15)), (11.5, 'team chuckle', lambda t: V('lammens', 'laugh', 'snicker', .8)(t, .45)), (11.9, 'bruno sigh', lambda t: V('bruno', 'hmm')(t, .5, -.3)),
 # E — shake it, grunts, the eruption, uh-oh, run, header, goal
 (13.5, 'hive shaken', lambda t: shake_rattle(t, 14.6, .3)), (13.55, 'bruno grunt', lambda t: V('bruno', 'grunt')(t, .6, -.2)), (13.9, 'keeper grunt', lambda t: V('lammens', 'grunt')(t, .6, .2)), (14.0, 'hive rumble', lambda t: rumble(t, .6, .4)),
 (14.6, 'eruption boom', lambda t: m.sub_boom(t, .6)), (14.6, 'swarm', lambda t: buzz(t, 2.0, 14, .14, 0)), (14.65, 'bruno uh-oh', lambda t: V('bruno', 'uhoh')(t, .7, -.2)), (14.75, 'keeper gasp', lambda t: V('lammens', 'gasp')(t, .6, .2)),
 (15.0, 'running', lambda t: steps(t, 16.0, 10, .35)), (15.1, 'bruno yelp', lambda t: V('bruno', 'yelp')(t, .7, -.4)), (15.3, 'keeper yelp', lambda t: V('lammens', 'yelp')(t, .7, .4)), (15.5, 'header', lambda t: m.bonk(t, .4)), (15.6, 'net', lambda t: m.net(t, .6)),
 # F — chase in circles, boos, dive into the net, goal anyway, the old bee
 (16.6, 'swarm', lambda t: buzz(t, 3.6, 16, .14, 0)), (16.6, 'running', lambda t: steps(t, 17.9, 11, .35)), (16.8, 'bruno yelp', lambda t: V('bruno', 'yelp')(t, .7, -.3)), (17.0, 'amad yelp', lambda t: V('amad', 'yelp')(t, .7, .3)), (17.2, 'keeper ow', lambda t: V('lammens', 'ow')(t, .6)),
 (16.7, 'crowd boo', lambda t: m.crowd(t, 'gasp', 2.2, .25)), (17.9, 'dive into net', lambda t: m.zip(t, .3)), (18.05, 'net rattle', lambda t: m.net(t, .5)), (18.3, 'kick', lambda t: m.thwack(t, .6)), (18.4, 'ball on head', lambda t: m.bonk(t, .5)),
 (18.6, 'fail horn', lambda t: m.fail_horn(t, .16)), (19.0, 'old bee yay', lambda t: V('oldbee', 'yay')(t, .6, .3)), (19.2, 'old bee laugh', lambda t: V('oldbee', 'laugh', 'cackle', .9)(t, .45, .3)),
 # G — press: camera clicks, sigh, mic feedback, sting, balloon nose inflates, laughter
 (20.3, 'camera clicks', lambda t: [click(t + i * .21) for i in range(10)]), (20.8, 'poch sigh', lambda t: V('pochettino', 'hmm')(t, .6)), (20.8, 'bee buzz', lambda t: buzz(t, 1.2, 1, .1, .4)),
 (22.0, 'mic feedback', lambda t: feedback(t)), (22.0, 'swat on mic', lambda t: m.bonk(t, .45)), (22.8, 'sting', lambda t: sting(t, .6)), (22.82, 'poch ow', lambda t: V('pochettino', 'ow')(t, .9)), (22.9, 'nose inflates', lambda t: inflate(t, 1.3, .24)),
 (23.6, 'reporters laugh', lambda t: m.crowd(t, 'laugh', 1.2, .3)),
 # H — tiptoe back with the stick, NO!, poke, the mega swarm in the dark, screams
 (24.4, 'tiptoe', lambda t: steps(t, 25.6, 6, .5, tip=True)), (24.8, 'poch snicker', lambda t: V('pochettino', 'laugh', 'snicker', .7)(t, .55, -.3)), (25.3, 'bruno NO', lambda t: V('bruno', 'no', 1.0)(t, .95, .2)),
 (26.0, 'poke', lambda t: tok(t, .9)), (26.05, 'hive rumble', lambda t: rumble(t, .5, .45)), (26.25, 'blackout boom', lambda t: m.sub_boom(t, .7)), (26.3, 'mega swarm', lambda t: buzz(t, 2.4, 20, .18, 0)),
 (26.4, 'poch scream', lambda t: V('pochettino', 'cry', 'wail', 1.0)(t, .8, -.3)), (26.5, 'bruno scream', lambda t: V('bruno', 'yelp')(t, .8, .3)),
]
for t0, kind, fn in CUES: fn(t0)
m.cta(D - 2.4)
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.35)
d.duck('music', [4.4, 5.4, 7.45, 8.6, 14.6, 15.6, 18.4, 22.0, 22.8, 25.3, 26.0], .45, .15, .4); d.room('fx', 'stadium', .12)
print(d.master(sys.argv[1], os.path.join(H, 'release', 'stems')))
