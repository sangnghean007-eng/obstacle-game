"""Ep47 BEST ACTOR sound — fully synthesized. Latin/tango drama bed (seed 47) that drops to a hush for the slow-mo dive;
knuckle cracks, an operatic 'aaah' rise for the twirl, SPLAT + rolls + wails, a whistle, applause + roses, VAR beeps and judge dings,
a record scratch on SIMULATION, card snaps, crickets for the fake dives, statuette fanfare, the curtain THUD, sad trombone, CTA."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import Song, SR
from mix import Desk
from fx2 import Mix2
D = 29.6; d = Desk(D); m = Mix2(D, ep=47)
song = Song('latin', key='D', minor=True, seed=4748).form([('intro', 2), ('verse', 3), ('drop', 3), ('break', 2), ('drop', 3), ('outro', 3)]); st = song.render()
L = min(len(st['drums']), int(D * SR)); env = np.ones(L)
for a, b, g in ((4.2, 5.0, 0.15), (12.2, 13.0, 0.3)): env[int(a * SR):int(b * SR)] = g
env = np.convolve(env, np.ones(1500) / 1500, 'same'); d.add_stems({k: v[:L] * env for k, v in st.items()})
r = np.random.default_rng(4747)
def tt(dur): return np.arange(int(dur * SR)) / SR
def fanfare(t, g=.3, notes=(587, 740, 880, 1175)):
    for i, f in enumerate(notes): k = tt(.14 if i < 3 else .55); m.f((np.sign(np.sin(2 * np.pi * f * k)) * .5 + np.sin(2 * np.pi * f * 2 * k) * .3) * np.minimum(1, k * 40) * np.minimum(1, ((.14 if i < 3 else .55) - k) * 20) * g * .5, t + i * .12, .2)
def whistle(t, dur=.5, g=.3): k = tt(dur); m.f(np.sin(2 * np.pi * 3000 * k) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * k)) * np.minimum(1, k * 40) * np.minimum(1, (dur - k) * 30) * g, t, .3)
def beep(t, f=1400, g=.25): k = tt(.12); m.f(np.sign(np.sin(2 * np.pi * f * k)) * np.minimum(1, (0.12 - k) * 60) * g * .4, t, .3)
def ding(t, g=.25): k = tt(.6); m.f((np.sin(2 * np.pi * 1568 * k) + .5 * np.sin(2 * np.pi * 2349 * k)) * np.exp(-k * 6) * g, t, .2)
def opera(t, dur=1.3, g=.2):   # wordless operatic 'aaah' that rises through the twirl
    k = tt(dur); f = 330 * 2 ** (k / dur * 1.0); ph = 2 * np.pi * np.cumsum(f * (1 + .012 * np.sin(2 * np.pi * 5.5 * k))) / SR
    m.f((np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * np.minimum(1, k * 6) * np.minimum(1, (dur - k) * 5) * g, t, 0)
def cricket(t0, t1, g=.15):
    t = t0
    while t < t1: k = tt(.18); m.f(np.sin(2 * np.pi * 4300 * k) * (np.sin(2 * np.pi * 40 * k) > 0) * np.exp(-k * 8) * g, t, .5); t += .45
def crack(t, g=.25): k = tt(.04); m.f(r.standard_normal(len(k)) * np.exp(-k * 150) * g * 2, t, -.2)
# A: dribbling, losing
m.crowd(0.1, 'cheer', 2.5, .15); m.vo('generic_m', 'hmm', 1.2, .5, -.2); m.vo('generic_m', 'hmm', 2.4, .45, -.2)
# B: Valentini slides short, the swimmer's dive, SPLASH
m.whoosh(3.4, .5, .35); m.zip(3.5, .25); m.vo('generic_m', 'yelp', 4.2, .6, -.2); opera(4.2, .8, .22); m.slide_whistle(4.25, False, .7, .22)
m.smack(5.0, .6); m.thump(5.02, .7); m.rain(5.0, .8, .25); m.vo('generic_m', 'cry', 5.5, .6, 0, 'wail'); m.vo('generic_m', 'cry', 6.0, .55, 0, 'wail')
# C: penalty + wink
whistle(6.6, .6, .35); m.crowd(6.7, 'cheer', 1.4, .35); m.vo('generic_m', 'yay', 6.9, .5, .3); m.spring(7.4, .2); m.f(np.sin(2 * np.pi * 2600 * tt(.08)) * np.exp(-tt(.08) * 40) * .3, 7.45, 0)
# D: diving judges 10 · 10 · 10, Barça + Atlético laughing
m.kazoo(8.9, ['C5', 'E5', 'G5', 'C6'], .14, .14); [ding(9.6 + i * .35) for i in range(3)]; m.crowd(10.6, 'laugh', 1.6, .35); m.crowd(11.0, 'laugh', 1.0, .25)
# E: VAR, simulation, cards
for i in range(4): beep(12.25 + i * .15)
m.record_scratch(12.8, .5); m.sub_boom(12.85, .5); whistle(13.3, .4, .3); m.whip(13.4, .45); m.whip(13.8, .45); m.vo('generic_m', 'no', 14.0, .6, -.2); m.crowd(14.1, 'gasp', 1.0, .25)
# F: dive again → judges 0 · 0 · 0, Raphinha's imitation, Yamal "kha kha kha"
m.vo('generic_m', 'yelp', 15.5, .6, -.2); m.slide_whistle(15.55, False, .6, .2); m.smack(16.3, .5); m.rain(16.3, .6, .2); m.vo('generic_m', 'cry', 16.4, .5, 0, 'wail')
for i in range(3): m.wahwah(16.8 + i * .3, .14)
m.crowd(17.4, 'laugh', 1.4, .4); m.slide_whistle(17.6, False, .6, .2); m.smack(18.4, .4); m.rain(18.4, .5, .2)
# G: podium hops, Bellingham drips onto 3rd
for i, t0 in enumerate((18.9, 19.1, 19.4)): m.spring(t0 + .25, .2); m.thump(t0 + .5, .3)
fanfare(19.0, .25); [m.squeak(19.8 + i * .4, .15) for i in range(4)]; m.fail_horn(21.2, .2); m.crowd(21.6, 'laugh', 1.2, .3)
# G2: Mbappé and Mourinho slap him on the podium
[m.thump(21.4 + i * .15, .2) for i in range(4)]; m.vo('generic_m', 'no', 21.7, .5, .3); m.smack(22.0, .8, .2); m.vo('generic_m', 'yelp', 22.1, .55, 0)
[m.thump(22.3 + i * .3, .15) for i in range(3)]; m.vo('generic_m', 'hmm', 22.6, .5, .4); m.smack(23.2, .85, .3); m.vo('generic_m', 'yelp', 23.3, .55, 0); m.crowd(23.4, 'laugh', 1.0, .3)
m.smack(23.9, .9, .2); m.smack(23.95, .9, -.2); m.boom(23.95, .4); m.vo('generic_m', 'cry', 24.1, .55, 0, 'wail')
# H: goggles + duck ring PLOP, quack
m.whoosh(25.2, .5, .3); m.thump(25.7, .4); m.honk(25.8, .3); m.honk(26.1, .25); m.vo('generic_m', 'cry', 26.1, .5, 0, 'wail'); m.crowd(26.4, 'laugh', 1.2, .3)
m.cta(D - 2.4)
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.25)
d.duck('music', [5.0, 6.6, 12.8, 13.4, 16.3, 18.4, 22.0, 23.2, 23.9, 25.8], .45, .15, .4); d.room('fx', 'stadium', .12)
print(d.master(sys.argv[1], os.path.join(H, 'release', 'stems')))
