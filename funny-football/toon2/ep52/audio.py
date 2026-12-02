"""Ep52 WEEK BY WEEK sound — fully synthesized. HOOK: our noir-jazz arrangement of Chopin's Funeral March (Sonata No. 2, public domain):
a slow brushed-swing walk that gets a little heavier each 'week' — Anfield (crowd chant), Old Trafford (rain), St James' (storm), December (clock) — then a
deadpan button and the CTA. Every on-screen action has its own cue (CUES table)."""
import os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'sfx'))
from music import SR, Inst
from mix import Desk
from fx2 import Mix2
T = dict(A=0, P1=2.6, red=3.6, chant=4.6, s1=7.4, P2=9.6, bee=10.4, quote=11.6, banner=13.0, s2=14.6, P3=16.8, cloud=17.4, ko=19.0, beg=20.4, P4=23.6, think=24.0, dates=25.2, clock=27.6, OUT=30.4, CTA=31.6, END=34.0)
D = T['END']; d = Desk(D); m = Mix2(D, ep=52); I = Inst(np.random.default_rng(5252)); N = int(D * SR)
stems = {k: np.zeros(N) for k in ('drums', 'bass', 'chords', 'lead')}
def put(k, x, t, g=1.0):
    i = int(t * SR); x = np.asarray(x) * g; n = min(len(x), N - i)
    if 0 <= i < N and n > 0: stems[k][i:i + n] += x[:n]
def tt(dur): return np.arange(int(dur * SR)) / SR
# ---------- HOOK: Funeral March motif (B-flat minor) as noir jazz: 'dum dum da-dum, dum da-dum da-dum dum'
BPM = 76; B = 60 / BPM
MOTIF = [(58, 1), (58, .75), (58, .25), (58, 1), (61, .75), (60, .25), (60, .75), (58, .25), (58, .75), (57, .25), (58, 2)]   # Bb Bb Bb Bb Db C C Bb Bb A Bb
def march(t0, t1, inst='lead', g=.42, oct=0):
    t = t0; i = 0
    while t < t1 - .05:
        n, dur = MOTIF[i % len(MOTIF)]; d_ = dur * B
        x = I.lead(n + 12 * oct, d_ * .92, 'sine') * .7 + I.lead(n + 12 * oct, d_ * .92, 'saw') * .25 if inst == 'lead' else I.bell(n + 12 * oct, d_ * 2) if inst == 'bell' else I.brass(n + 12 * oct, d_ * .95)
        put('lead', x, t, g); t += d_; i += 1
def walk(t0, t1, g=1.0, heavy=0.0):   # brushed swing: kick on 1, brush snare 2 and 4, walking upright bass
    t, k = t0, 0; bass = [46, 49, 53, 51, 46, 44, 42, 41]
    while t < t1 - .05:
        if k % 4 == 0: put('drums', I.kick(.4, .8 + heavy * .4), t, .55 * g)
        if k % 2 == 1: put('drums', I.snare(.25, .5) * .4, t, .5 * g)
        put('drums', I.hat(), t + B * .66, .08 * g); put('bass', I.pluck(bass[k % len(bass)] - 12, B * .9, .3), t, .6 * g)
        if k % 4 == 0: put('chords', I.epiano(58 - 12, B * 3.5) + I.epiano(61 - 12, B * 3.5) + I.epiano(65 - 12, B * 3.5), t, .16 * g)
        t += B; k += 1
march(0.0, 2.6, 'bell', .5)                                  # music box intro: the motif alone from frame 0
walk(2.6, 9.6, 1.0, 0.0); march(2.6, 9.6, 'lead', .4)       # week 1
walk(9.6, 16.8, .9, .3); march(9.6, 16.8, 'brass', .32, -1)   # week 2 (heavier, in the rain)
walk(16.8, 23.6, .8, .6); march(16.8, 23.6, 'lead', .34, -1)  # week 3 (storm)
walk(23.6, 30.4, .7, .9); march(23.6, 30.4, 'bell', .4)      # week 4 (the clock)
march(30.4, 31.6, 'brass', .3); march(31.6, D - .05, 'bell', .34)
d.add_stems(stems)
def F(x, t, pan=0, g=1.0): m.f(x * g, t, pan)
def chant(t0, d_=2.6, g=.22):   # wordless terrace chant melody ("sacked in the morning" feel)
    notes = [64, 64, 64, 67, 64, 62, 60, 62, 64]; t = t0
    for i, n in enumerate(notes):
        dd = .28 if i % 3 else .38; voices = sum(np.sin(2 * np.pi * 440 * 2 ** ((n - 69 + j * .07) / 12) * tt(dd)) for j in range(-3, 4)) / 7
        F(voices * np.minimum(1, tt(dd) * 20) * np.minimum(1, (dd - tt(dd)) * 12), t, .3, g); t += dd + .02
def whistle(t, dur=.5, g=.3): k = tt(dur); F(np.sin(2 * np.pi * 3000 * k) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * k)) * np.minimum(1, k * 40) * np.minimum(1, (dur - k) * 30), t, .2, g)
def buzz(t0, dur, g=.1):
    k = tt(dur); f = 210 * (1 + .05 * np.sin(2 * np.pi * 5 * k)); ph = 2 * np.pi * np.cumsum(f) / SR; F((2 * ((ph / (2 * np.pi)) % 1) - 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 230 * k)) * np.minimum(1, k * 4) * np.minimum(1, (dur - k) * 4), t0, .4, g)
def tick(t, hi=True, g=.22): k = tt(.05); F(np.sin(2 * np.pi * (2600 if hi else 1900) * k) * np.exp(-k * 90), t, .3 if hi else -.3, g)
def thunder(t, g=.6): m.boom(t, g); m.rain(t, 1.2, .15)
V = lambda who, what, *a: (lambda t, g=.7, pan=0: m.vo(who, what, t, g, pan, *a))
CUES = [
 (0.0, 'title sting', lambda t: m.xylo_rise(t + .2, .12)), (2.6, 'whip to Anfield', lambda t: m.whip(t, .4)), (2.65, 'anfield crowd', lambda t: m.crowd(t, 'cheer', 2.0, .25)),
 (3.62, 'red card smack', lambda t: m.smack(t, .5)), (3.6, 'red card whistle', lambda t: whistle(t, .6, .35)), (3.75, 'red card sting', lambda t: m.record_scratch(t, .3)), (3.8, 'poch groan', lambda t: V('pochettino', 'hmph')(t, .6)),
 (4.6, 'sacked chant', lambda t: chant(t, 2.6, .24)), (4.7, 'kop laugh', lambda t: m.crowd(t, 'laugh', 2.0, .25)), (6.4, 'sacked chant again', lambda t: chant(t, 2.0, .2)),
 (7.4, 'score 4-0 stamp', lambda t: m.sub_boom(t, .5)), (7.45, 'fail horn', lambda t: m.fail_horn(t, .18)),
 (9.6, 'whip to Old Trafford', lambda t: m.whip(t, .4)), (9.6, 'heavy rain', lambda t: m.rain(t, 7.0, .14)), (10.4, 'bee buzz', lambda t: buzz(t, 3.0, .12)), (10.5, 'poch gasp', lambda t: V('pochettino', 'gasp')(t, .6)),
 (11.6, 'quote pop', lambda t: m.pop(t, .3, 900)), (11.7, 'poch sob', lambda t: V('pochettino', 'cry', 'sob', 1.0)(t, .55)), (13.0, 'banner flap', lambda t: m.zip(t, .25)), (13.1, 'save OT chant', lambda t: m.crowd(t, 'cheer', 1.4, .2)),
 (14.6, 'score 0-4 stamp', lambda t: m.sub_boom(t, .5)), (14.65, 'home boos', lambda t: m.crowd(t, 'boo', 1.6, .3)), (15.3, 'wah-wah', lambda t: m.wahwah(t, .2)),
 (16.8, 'whip to St James', lambda t: m.whip(t, .4)), (16.85, 'magpie crowd', lambda t: m.crowd(t, 'cheer', 1.6, .2)), (17.4, 'thunder 1', lambda t: thunder(t, .6)), (18.9, 'thunder 2', lambda t: thunder(t, .45)), (20.5, 'thunder 3', lambda t: thunder(t, .5)), (22.0, 'thunder 4', lambda t: thunder(t, .4)),
 (19.0, 'KO bell', lambda t: m.xylo(t, ['C6', 'G5', 'C6'], .12, .18)), (19.2, 'toon laughs', lambda t: m.crowd(t, 'laugh', 1.5, .2)), (20.4, 'poch please', lambda t: V('pochettino', 'cry', 'whimper', 1.2)(t, .55)), (20.5, 'mystery ? ?', lambda t: m.slide_whistle(t, True, .6, .18)),
 (23.6, 'whip to December', lambda t: m.whip(t, .4)), (23.7, 'dusty wind', lambda t: F(np.convolve(np.random.default_rng(3).standard_normal(int(6 * SR)), np.ones(60) / 60, 'same') * .25, t, 0, .6)), (24.0, 'thought bubble', lambda t: m.spring(t, .2)), (24.4, 'poch sigh', lambda t: V('pochettino', 'hmm')(t, .55)),
 (25.2, 'date 5', lambda t: m.pop(t, .25, 700)), (25.52, 'date 8', lambda t: m.pop(t, .25, 760)), (25.84, 'date 13', lambda t: m.pop(t, .25, 820)), (26.16, 'date 20', lambda t: m.pop(t, .25, 880)), (26.48, 'date 27', lambda t: m.pop(t, .25, 940)), (26.8, 'date 30', lambda t: m.pop(t, .25, 1000)),
 (27.6, 'clock ticking', lambda t: [tick(t + i * .5, i % 2 == 0) for i in range(6)]), (27.7, 'pen scribble', lambda t: m.squeak(t, .12)), (30.4, 'zoom out whoosh', lambda t: m.whoosh(t, .8, .35)), (30.6, 'deadpan button', lambda t: m.timpani(t, 58, .3)),
]
for t0, kind, fn in CUES: fn(t0)
m.cta(D - 2.4)
d.add('fx', (m.fx + m.music).T, 0, 1.0); d.add('vox', m.vox.T, 0, 1.3)
d.duck('music', [3.6, 7.4, 11.6, 14.6, 17.4, 20.4, 27.6], .5, .15, .4); d.room('fx', 'stadium', .1)
print(d.master(sys.argv[1], os.path.join(H, 'release', 'stems')), f'{len(CUES)} cues / {len(set(c[1] for c in CUES))} kinds')
