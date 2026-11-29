"""Ep47 BEST ACTOR sound — fully synthesized. Latin/tango drama bed (seed 47) that drops to a hush for the slow-mo dive;
knuckle cracks, an operatic 'aaah' rise for the twirl, SPLAT + rolls + wails, a whistle, applause + roses, VAR beeps and judge dings,
a record scratch on SIMULATION, card snaps, crickets for the fake dives, statuette fanfare, the curtain THUD, sad trombone, CTA."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import Song, SR
from mix import Desk
from fx2 import Mix2
D = 28.0; d = Desk(D); m = Mix2(D, ep=47)
song = Song('latin', key='D', minor=True, seed=4747).form([('intro', 2), ('verse', 3), ('drop', 3), ('break', 2), ('drop', 3), ('outro', 3)]); st = song.render()
L = min(len(st['drums']), int(D * SR)); env = np.ones(L)
for a, b, g in ((4.0, 5.4, 0.15), (16.6, 17.8, 0.2), (18.7, 19.4, 0.2), (21.6, 23.2, 0.25)): env[int(a * SR):int(b * SR)] = g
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
# A: losing, knuckle cracks
m.crowd(0.1, 'cheer', 2.5, .15); m.vo('generic_m', 'hmm', 1.0, .5, -.2); [crack(2.3 + i * .12) for i in range(4)]; m.vo('generic_m', 'hmm', 2.8, .45, -.2)
# B: the dive
m.whoosh(3.3, .4, .3); m.vo('generic_m', 'yelp', 4.0, .6, -.2); opera(4.05, 1.35, .22); m.slide_whistle(4.1, True, .6, .2); m.slide_whistle(4.75, False, .6, .2)
m.smack(5.4, .75); m.thump(5.42, .8); m.vo('generic_m', 'cry', 5.6, .6, 0, 'wail'); [m.thump(5.6 + i * .3, .3) for i in range(3)]; m.vo('generic_m', 'cry', 6.3, .55, 0, 'wail')
# C: penalty, curtains, roses, bow
whistle(7.4, .6, .35); m.crowd(7.5, 'cheer', 1.8, .4); m.zip(7.65, .25); m.vo('generic_m', 'yay', 8.0, .55, -.2); m.crowd(8.3, 'laugh', 1.0, .15)
# D: VAR
for i in range(4): beep(9.5 + i * .2)
for i in range(3): ding(10.8 + i * .3)
m.record_scratch(12.2, .5); m.sub_boom(12.25, .55); m.vo('generic_m', 'gasp', 12.4, .55, -.2)
# E: cards
whistle(13.3, .4, .3); m.whip(13.6, .45); m.whip(14.0, .45); m.vo('generic_m', 'no', 14.2, .6, -.2); m.crowd(14.3, 'gasp', 1.2, .25)
# F: dives at the card, nobody cares
m.vo('generic_m', 'yelp', 15.9, .6, -.2); m.slide_whistle(15.95, False, .6, .2); m.thump(16.6, .6); m.vo('generic_m', 'cry', 16.7, .5, 0, 'wail'); cricket(16.9, 17.9)
m.vo('generic_m', 'yelp', 18.0, .5, -.2); m.thump(18.7, .5); cricket(18.8, 19.4)
# G: BEST ACTOR + curtain THUD
fanfare(19.9, .32); m.crowd(20.2, 'cheer', 1.2, .25); m.vo('generic_m', 'yay', 20.4, .55, -.2); m.whoosh(21.6, .4, .35); m.boom(22.0, .8); m.vo('generic_m', 'yelp', 22.0, .5, 0)
m.fail_horn(22.5, .22)
# H: crawling out with the statuette
m.vo('generic_m', 'cry', 23.6, .5, 0, 'wail'); [m.thump(23.6 + i * .35, .15) for i in range(4)]
m.cta(D - 2.4)
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.25)
d.duck('music', [5.4, 7.4, 12.2, 13.6, 16.6, 20.0, 22.0], .45, .15, .4); d.room('fx', 'stadium', .12)
print(d.master(sys.argv[1], os.path.join(H, 'release', 'stems')))
