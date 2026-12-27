# python3 sound.py <times.json> <out.wav>     build.sh runs this. Scene starts come from film.js.
import sys, json, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../audio')); from lib import *
T = json.load(open(sys.argv[1])); END = max(s['at'] + s['dur'] for s in T.values()); M = np.zeros((int(R * END), 2)); s1, s2, s3, s4, s5, s6, s7 = (T[f's{i}']['at'] for i in range(1, 8)); HIT, LAND, REL, JP, BLOW = s4 + .26, s5 + .92, s1 + 2.30, s6 + .42, s7 + 2.45
bed = lambda a, b, br, k: (add(M, fade(crowd(b - a, br), .06, .10), a, k), add(M, fade(crowd(b - a, br), .06, .10), a, k * .5, -.6))
bed(0, s3 + .55, .35, .22); bed(s3 + .55, HIT, .1, .035); bed(HIT + .10, s5 + .2, .35, .22); bed(s5, s6, .55, .30); bed(s6, s7, .6, .30); bed(s7, END, .4, .20)
def creak(d): t = t_(d); f = 190 + 420 * (t / d) ** 1.6 + 14 * np.sin(6.283 * 23 * t); return norm(np.sin(np.cumsum(6.283 * f / R)) * (.35 + .65 * np.abs(np.sin(6.283 * 11 * t))) * (t / d) ** .7)          # a shirt that thinks it is rubber
def twang(d=.5): t = t_(d); return norm(np.sin(6.283 * (150 * t + 5 * np.sin(6.283 * 17 * t) * np.exp(-t * 5))) * np.exp(-t * 7) + .5 * np.sin(6.283 * 310 * t) * np.exp(-t * 14))
def slide(d, f0, f1): t = t_(d); f = f0 * (f1 / f0) ** (t / d); return fade(np.sin(np.cumsum(6.283 * f / R)) + .2 * np.sin(np.cumsum(12.566 * f / R)), .02, .05)
def bounce(k=1): x = thump(150, .16); y = thump(420, .06); x[:len(y)] += .4 * y; return norm(x) * k
def wind(d): t = t_(d); return norm(bp(nz(d), 300, 2400) * (.6 + .4 * np.sin(6.283 * 19 * t))) * np.minimum(1, t / .2)
# 1 ride
add(M, steps(2.9, 5.0), s1, .30, -.2); add(M, steps(2.8, 4.8), s1 + .07, .28, .3); add(M, creak(2.0), s1 + .28, .11, .1); add(M, fade(voice('vo/mat.mp3', .08, 3.2), .01, .1), s1 + .03, .17, .5)
add(M, twang(), REL, .55); add(M, swish(.3), REL - .03, .40)
# 2 the smile dies: a low heartbeat
add(M, steps(1.3, 4.6), s2, .22); add(M, slide(.5, 620, 300), s2 + 1.20, .10)
for b in (s2 + 1.50, s2 + 1.72, s3 + .05, s3 + .23, s3 + .55, s3 + .73): add(M, thump(52, .3), b, .62)
add(M, fade(bp(nz(.30), 900, 5000), .02, .22), s2 + 1.90, .15)
# 3 wind-up and charge, then nothing
add(M, whoosh(.35, 300, 900), s3 + .46, .26); add(M, steps(.40, 10), s3 + .84, .50); add(M, whoosh(.42, 260, 1500), s3 + .84, .24)
# 4 the hit
add(M, thump(46, .8), HIT, 1.0); add(M, thump(105, .22), HIT, .9); add(M, thump(210, .07), HIT, .6); add(M, bp(nz(.05), 400, 5000), HIT, .16); add(M, take('gasp'), HIT + .16, .46); add(M, twang(.7), HIT + .10, .26); add(M, whoosh(.45, 300, 1300), s5 - .32, .34)
# 5 flight
add(M, slide(.88, 420, 1500)[: int(.45 * R)], s5 + .02, .12, .2); add(M, slide(.45, 1480, 360), s5 + .47, .12, .3); add(M, take('ooh_crowd')[:int(1.0 * R)], s5 + .10, .38); add(M, thump(70, .3), LAND, .95); add(M, thump(120, .12), LAND + .26, .55); add(M, fade(bp(nz(.42), 700, 4200), .02, .3), LAND + .24, .14)
# 6 Buffon
add(M, whoosh(.40, 400, 1200), s6 + .02, .26); add(M, thump(85, .2), JP, .7); add(M, steps(1.66, 7.2), JP, .52); add(M, whoosh(.3, 500, 1500), s6 + 1.0, .22)
# 7 the referee and his ball
add(M, steps(5.7, 4.7), s7, .24)
k = [(n * np.pi - .4) / 5.6 for n in range(1, 11)]
for q in k:
    if q < 5.65: add(M, bounce(), s7 + q, .52, -.35)
add(M, slide(.75, 1300, 500), s7 + .45, .07, .2); add(M, take('ooh_crowd'), s7 + .5, .16, .4); add(M, wind(1.75), BLOW + .02, .26, .2); add(M, steps(.9, 7), s7 + 1.1, .30, .5)
SAY = []
for q in json.load(open(os.environ.get('SAY', 'say.json'))):
    if 'file' in q: x = voice(f"vo/{q['file']}.mp3", q['a'], q['b'], q.get('tempo', 1)); x = fade(x[:int(q['cut'] * R)], .005, .2) if 'cut' in q else x; SAY.append((x, T[q['scene']]['at'] + q['at'], q['k']))
finish(sys.argv[2], M, SAY, [(0, -2), (s2, -3), (s3, -4), (s3 + .8, -6), (HIT - .02, -6), (HIT, 0), (s5, -2), (LAND, -1), (s6, -2), (s6 + .6, 0), (s7 - .05, 0), (s7 + .3, -3), (BLOW - .05, -3), (BLOW, 0), (s7 + 3.95, 0), (s7 + 4.05, -3), (END, -2)])
