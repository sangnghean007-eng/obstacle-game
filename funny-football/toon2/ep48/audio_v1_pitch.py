"""Ep48 THE BEES sound — fully synthesized. Trailer-style bed (new genre in the last 6) under a constant bee BUZZ that grows from one bee
to a swarm; swats, misses, a sting + yelp, goal thuds, beekeeper-hat rustle, the arrow 'charge', the chase panic, boos, an old-bee 'finally',
the real quote moment, the sting on Pochettino, honey-jar flight, sad trombone, CTA."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import Song, SR
from mix import Desk
from fx2 import Mix2
D = 29.4; d = Desk(D); m = Mix2(D, ep=48)
song = Song('trailer', key='E', minor=True, seed=4848).form([('intro', 2), ('verse', 3), ('drop', 3), ('break', 2), ('drop', 3), ('outro', 3)]); st = song.render()
L = min(len(st['drums']), int(D * SR)); env = np.ones(L)
for a, b, g in ((0, 3.2, 0.4), (20.0, 24.0, 0.3)): env[int(a * SR):int(b * SR)] = g
env = np.convolve(env, np.ones(1500) / 1500, 'same'); d.add_stems({k: v[:L] * env for k, v in st.items()})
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
# A: home debut
m.crowd(0.2, 'cheer', 1.4, .2); m.wahwah(0.9, .15); m.vo('generic_m', 'hmm', 1.2, .5, 0); fanfare(1.9, .25); m.vo('generic_m', 'yay', 2.1, .5, 0)
# B: one bee, swat, miss, goal 1
buzz(3.3, 3.4, 1, .1, .3); m.whip(4.3, .4); m.whip(4.6, .35); m.wahwah(4.9, .15); m.thump(5.4, .7); m.whoosh(5.35, .4, .3); m.crowd(5.5, 'gasp', 1.0, .25)
# C: sting, goal 2
buzz(6.8, 2.2, 2, .1, -.2); m.f(np.sin(2 * np.pi * 1800 * tt(.06)) * np.exp(-tt(.06) * 50) * .4, 7.6, 0); m.vo('generic_m', 'yelp', 7.62, .7, -.2); m.slide_whistle(7.65, True, .5, .2); m.thump(8.4, .7); m.crowd(8.5, 'gasp', 1.0, .25)
# D: beekeeper hats
m.zip(9.9, .25); [m.f(np.convolve(r.standard_normal(len(tt(.15))), np.ones(30) / 30, 'same') * .4, 10.2 + i * .35, .1) for i in range(4)]; m.vo('generic_m', 'yay', 11.4, .5, .3); m.spring(11.6, .2)
# E: swarm arrow, corner, goal 3
buzz(13.0, 3.4, 10, .12, .2); m.timpani(13.6, 60, .3, .6); m.thump(15.2, .8); m.boom(15.2, .4)
# F: chase, boos, goal 4, old bee
buzz(16.4, 3.6, 16, .14, 0); m.vo('generic_m', 'yelp', 16.6, .6, -.3); m.vo('generic_m', 'yelp', 16.8, .6, .3); m.vo('generic_m', 'gasp', 17.0, .5, 0)
m.crowd(16.5, 'gasp', 2.4, .25); [m.honk(16.7 + i * .5, .12) for i in range(4)]; m.thump(18.3, .7); m.fail_horn(18.5, .18); m.vo('generic_m', 'yay', 19.1, .45, .3)
# G: two scoreboards, the quote, the sting
m.sub_boom(20.1, .45); m.vo('generic_m', 'hmm', 20.6, .5, 0); buzz(20.6, 2.2, 1, .1, .4); m.f(np.sin(2 * np.pi * 1800 * tt(.06)) * np.exp(-tt(.06) * 50) * .4, 22.3, 0); m.vo('generic_m', 'yelp', 22.32, .7, 0); m.spring(22.4, .3)
# H: table, honey jar flies off
m.record_scratch(24.0, .4); buzz(24.4, 2.6, 2, .08, .3); m.kazoo(24.6, ['G4', 'E4', 'C4'], .3, .16); m.vo('generic_m', 'cry', 25.2, .45, 0, 'wail')
m.cta(D - 2.4)
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.25)
d.duck('music', [5.4, 7.6, 8.4, 15.2, 18.3, 22.3, 24.0], .45, .15, .4); d.room('fx', 'stadium', .12)
print(d.master(sys.argv[1], os.path.join(H, 'release', 'stems')))
