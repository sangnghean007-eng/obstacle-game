"""Ep74 v5, scene 3 (half-time, one take, 18.1 s): python3 scene3.py out.wav. Times are the scene's own clock, the same as in v5/scene.js."""
import sys, json; from kit import *
D = 18.1; X, V, M, A = Desk(D), Desk(D), Desk(D), Desk(D); nar = rd('ep74/nar_take1.mp3'); LINES = []
cut = lambda x, a, b: x[int(a * S):int(b * S)].copy()
def say(t0, a, b, text, lv=.17):
    y = cut(nar, a, b); n = int(.012 * S); y[:n] *= np.linspace(0, 1, n); y[-2 * n:] *= np.linspace(1, 0, 2 * n); V.put(nrm(y, lv), t0); LINES.append(dict(text=text, t=round(t0, 2), end=round(t0 + b - a, 2)))
say(.40, 3.80, 4.62, 'Five-nil up.'); say(1.58, 4.94, 5.44, 'The deal?'); say(2.45, 5.91, 7.43, "Don't humiliate Brazil.")
say(7.75, .19, 1.52, 'Legend says...'); say(9.30, 1.76, 3.09, 'this man missed a meeting.')
# the whistle: behind the door from the first frame, so faint you notice it only when they have gone
BT = 60 / 138; w = whistle(TUNE + TUNE, BT); far = filt(tiles(w, .7, .25), 300, 2600); n = int(10.45 * S); g = np.interp(np.arange(n) / S, [0, 1.4, 1.5, 2.2, 4.4, 5.9, 7.5, 10.4, 10.45], [.05, .05, .0, .035, .045, .07, .20, .20, 0]); A.put(far[:n] * g, 0, .9, .25)
# room tone: a lamp that hums, and dies with the light
t = tt(D); hum = (np.sin(2 * np.pi * 100 * t) * .4 + np.sin(2 * np.pi * 200 * t) * .3 + filt(R.normal(size=len(t)), 200, 900) * .5) * .010; hum *= np.interp(t, [0, 8.86, 8.87, D], [1, 1, .25, .25]); A.put(hum, 0)
# a crowd far away through the walls
cr = nrm(rd('ep70/crowd_tense.mp3'), .02); cr = filt(np.concatenate([cr] * 4), 80, 500)[:int(D * S)]; A.put(cr, 0, 1.4)
# Löw throws his arms up: air, cloth, a stamp; three words, three hits
whoosh(X, 1.44, .30, .42, -.3); X.boom(1.56, 140, 55, .07, .75); X.hiss(1.56, .02, 300, 2500, .35)
def marker(t0, l, g=.16): u = tt(l); X.put(filt(R.normal(size=len(u)), 2000, 6500) * (np.abs(np.sin(2 * np.pi * 9 * u)) ** .6) * np.sin(np.pi * u / l) ** .4 + .12 * np.sin(2 * np.pi * np.cumsum(2300 + 500 * np.sin(2 * np.pi * 9 * u)) / S) * np.sin(np.pi * u / l), t0, g, -.45)
marker(2.45, .22); marker(2.72, .40); marker(3.38, .38, .2); marker(3.78, .2, .22); X.boom(4.0, 260, 120, .03, .5, None, -.4)
# three nods, one plucked low note each; Müller's two extra ones a little too high
def pluck(m, t0, g, pan=0.): u = tt(.5); f = hz(m); X.put(sum(np.sin(2 * np.pi * f * k * u) * np.exp(-u * (5 + 3 * k)) / k for k in range(1, 7)) * np.minimum(1, u / .004), t0, g, pan)
for q, m in enumerate((43, 43, 48)): pluck(m, 4.52 + .36 * q, .5); X.hiss(4.52 + .36 * q, .02, 400, 1800, .10)
pluck(60, 5.72, .28, .3); pluck(63, 5.98, .28, .3)
# studs on tiles, tiptoe, going away to the left; a door; the light
for q in range(17):
    h = 6.0 + q * .155 + .02 * R.random(); pan = -.1 - .8 * min(1, q / 11); g = .34 * (1 - q / 20) * (1 if q % 3 else .75); X.hiss(h, .006, 2200, 8000, g, pan); X.boom(h, 420, 240, .010, g * .5, None, pan)
squeak(X, 8.25, .07, True, .35, -.85); X.boom(8.62, 110, 55, .06, .6, None, -.8); X.hiss(8.62, .03, 200, 1500, .3, -.8)
X.hiss(8.85, .004, 1500, 6000, .75, -.6); X.boom(8.86, 300, 160, .012, .6, None, -.6)                  # click: dark
# whistle stops; flush; lock; the door bursts
u = tt(1.25); X.put(tiles(filt(R.normal(size=len(u)), 250, 2600) * np.interp(u, [0, .07, .55, 1.25], [0, 1, .7, 0]) * (1 + .5 * np.sin(2 * np.pi * (6 + 8 * u) * u))), 10.55, .62, .2); X.hiss(10.53, .005, 800, 3500, .6, .2)
X.hiss(11.35, .004, 1500, 5500, .7, .15); X.hiss(11.39, .004, 1000, 3900, .8, .15); X.boom(11.70, 170, 60, .08, 1.0); X.hiss(11.70, .035, 300, 4000, .9); whoosh(X, 11.72, .3, .25)
X.boom(12.04, 120, 52, .06, .9); X.hiss(12.04, .02, 700, 6000, .5)
# his own fanfare, by mouth would need a voice: the band plays two notes and there is nobody
for q, (m, l) in enumerate(((67, .13), (72, .42))):
    for d_, g in ((0, .22), (4, .16), (7, .16)): M.put(hall(horn(m + d_, l)), 12.02 + q * .16, g, -.1 + .1 * q)
ck = rd('crickets_silence.mp3'); ck = nrm(ck, .035); i = int(12.95 * S); e = min(len(ck), int(1.75 * S)); y = ck[:e] * np.minimum(1, np.minimum(np.arange(e) / (.25 * S), (e - np.arange(e)) / (.2 * S))); A.put(y, 12.95)
for h in (13.42, 13.96): whoosh(X, h - .06, .16, .10, -.2 if h < 13.7 else .3)
X.hiss(14.13, .008, 2500, 7000, .10)                                                                            # blink
squeak(X, 14.30, .08, True, .16); squeak(X, 14.66, .06, False, .14)                                             # the shrug
# off he goes, tune in front, studs under it, away to the left
w2 = tiles(whistle(TUNE, .36), .5, .3); n2 = int(2.9 * S); u = np.arange(n2) / S; g = np.interp(u, [0, 1.6, 2.2, 2.9], [.24, .22, .10, .0]); X.put(w2[:n2] * g, 14.98, 1., -.25)
for q in range(6): h = 15.17 + q * .36; pan = .1 - .16 * q; X.hiss(h, .008, 1800, 8000, .42 - .05 * q, pan); X.boom(h, 180, 80, .03, .5 - .06 * q, None, pan)
Y = Desk(D); duck = np.ones(int(D * S)); env = np.convolve(np.abs(V.y[0]), np.ones(4800) / 4800, 'same'); duck = 1 - .45 * np.clip(env / .05, 0, 1); Y.y = V.y * 1.25 + (X.y * .5 + A.y * .8 + M.y) * duck
Y.save(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else .5); json.dump(LINES, open(sys.argv[1][:-4] + '.json', 'w'), ensure_ascii=False, indent=1); print(LINES)
