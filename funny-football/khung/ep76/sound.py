# python3 sound.py <times.json> <out.wav>     build.sh runs this. Scene starts come from film.js.
import sys, json, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../audio')); from lib import *
T = json.load(open(sys.argv[1])); END = max(s['at'] + s['dur'] for s in T.values()); M = np.zeros((int(R * END), 2)); s1, s2, s3 = (T[k]['at'] for k in ('s1', 's2', 's3')); HIT = s1 + 1.55
bed = lambda a, b, br, k: (add(M, fade(crowd(b - a, br), .05, .08), a, k), add(M, fade(crowd(b - a, br), .05, .08), a, k * .5, -.6))
bed(0, HIT, .25, .12); bed(HIT + .55, s2, .15, .05); bed(s2, s3, .5, .20); bed(s3, END, .3, .10)
add(M, steps(.85, 3.4), s1, .14); add(M, steps(.42, 9), s1 + 1.12, .34); add(M, whoosh(.40, 250, 1300), HIT - .38, .30)            # jog, silence of the stop, charge
add(M, thump(48, .7), HIT, 1.0); add(M, thump(110, .2), HIT, .8); add(M, thump(190, .08), HIT, .5)                                     # the thud, then the stadium loses its breath
add(M, whoosh(.55, 1300, 350), HIT + .04, .20, .3); add(M, thump(75, .25), HIT + .6, .45, .4); add(M, take('gasp'), HIT + .22, .42); add(M, take('ooh_crowd'), HIT + .62, .26)
add(M, steps(.95, 5.2), s1 + 2.4, .16); add(M, steps(.88, 5.4), s2, .34); add(M, whoosh(.52, 500, 1500), s2 + .88, .30); add(M, thump(80, .2), s2 + 1.4, .5); add(M, steps(.9, 5.4), s2 + 1.42, .34)
add(M, steps(2.6, 3.6), s3, .24); add(M, whistle(.42), s3 + 2.1, .26)
N = 'vo/nat1.mp3'; SAY = [(voice(N, .20, 2.10, 1.24), .02, .60), (voice(N, 2.68, 5.10, 1.28), HIT + .55, .60), (voice(N, 6.60, 7.55, 1.12), s3 + .05, .60), (voice(N, 8.08, 9.28, 1.06), s3 + 1.05, .62)]
B = json.load(open('vo/buffon.json')); SAY += [(voice('vo/buffon.mp3', *B['ref']), s2 + .42, .62), (voice('vo/buffon.mp3', *B['reef']), s2 + .92, .70)]
finish(sys.argv[2], M, SAY, [(0, -4), (HIT - .5, -5), (HIT, 0), (HIT + .4, -3), (s2, -2), (s2 + .9, 0), (s3 - .05, 0), (s3 + .1, -4), (END, -4)])
