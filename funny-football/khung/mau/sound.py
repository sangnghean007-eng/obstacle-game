# python3 sound.py <times.json> <out.wav>     build.sh runs this. Strikes, nets and scene starts come from film.js, so the sound follows when the film changes.
import sys, json, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../audio')); from lib import *
T = json.load(open(sys.argv[1])); END = max(s['at'] + s['dur'] for s in T.values()); M = np.zeros((int(R * END), 2)); LV = [(0, -5)]; SAY = []
add(M, crowd(END, .3), 0, .12); add(M, crowd(END, .3), 0, .05, -.6)
for s in T.values():
    for h in s['hits']: add(M, whoosh(.28, 400, 1500), h - .26, .2); add(M, thump(105, .16), h, .6)
    if s['net']:
        n = s['net']; add(M, thump(60, .4), n, .8); add(M, swish(), n + .01, .4); add(M, take('cheer_crowd'), n + .05, .45); add(M, crowd(1.8, .9) * np.exp(-t_(1.8)), n + .05, .3); LV += [(n - .35, -5), (n, 0)]
# ---- sounds of this film only
g1 = T['g1']; add(M, steps(g1['hits'][0]), g1['at'], .22); add(M, thump(130, .1), g1['at'] + 1.43, .6); add(M, take('ooh_crowd'), g1['at'] + 1.45, .3)
# SAY += [(voice('vo/D.mp3', 0.17, 2.42), 1.0, .62)]          # narrator: file, from, to; film second; loudness
finish(sys.argv[2], M, SAY, LV + [(END, 0)])
