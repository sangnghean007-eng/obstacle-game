# python3 story.py out.wav      the sound of the opening. The voice sets the clock: times go to story.json (film.js reads them as story.js), the words on screen to say.json.
import sys, json, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../audio')); from lib import *
out = sys.argv[1]; S, T, CAP = [], {}, []; t = .08
def squeeze(x, keep):                                                     # no hole inside a line longer than keep seconds; also returns where each second went
    n = int(.01 * R); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x), n)]); on = e > e.max() * .035; o, run, at = [], 0, []
    for i, v in enumerate(on): run = 0 if v else run + 1; at.append(len(o) * .01); (v or run <= keep * 100) and o.append(x[i * n:(i + 1) * n])
    return fade(np.concatenate(o), .004, .02), at + [len(o) * .01]
def say(f, a, b, k=1., gap=.15, name=None, tempo=1., keep=9., words=None, y=352, size=165, hold=.12, who='narrator'):
    """words: (text, second in the file) ... ; a word shows when it is said"""
    global t; x, at = squeeze(voice(f'vo/{f}.mp3', a, b, tempo), keep); T[name] = [round(t, 2), round(t + len(x) / R, 2)]; S.append((x, t, k)); d = len(x) / R
    if words: W = [[w, round(at[min(len(at) - 1, max(0, int((s - a) / tempo * 100)))], 2)] for w, s in words]; W[0][1] = min(W[0][1], .05); CAP.append(dict(who=who, scene='p1', at=round(t, 2), a=0, b=round(d, 2), words=W, y=y, size=size, hold=hold)); T[name] += [round(t + s, 2) for _, s in W]
    t += d + gap
N = lambda n, a, b, words, k=1., gap=.15, keep=.16, tempo=1.1, **q: say('titan2', a, b, k, gap, n, tempo, keep, words, **q)
beep = lambda d, f=1000: fade(np.sin(6.283 * f * t_(d)), .004, .006)
quiet = False
N('n1', .06, 2.62, [('THE', .15), ('REFEREE', .24), ('\n*NEVER', 1.36), ('SAW', 1.84), ('THIS!', 2.16)], gap=.05)
N('n1b', 3.18, 5.36, [('SO', 3.2), ('*WHY', 3.6), ('DID', 3.92), ('HE', 4.08), ('\nSEND', 4.24), ('ZIDANE', 4.48), ('*OFF?!', 5.04)], gap=.16)
N('n2', 6.46, 8.36, [('*TEN', 6.69), ('MINUTES', 6.8), ('LEFT', 7.12), ('\nIN', 7.4), ('HIS', 7.52), ('CAREER...', 7.96)], .88, .14)
N('n2b', 9.02, 10.98, [('AND', 9.04), ('SOMEONE', 9.36), ('\nWANTS', 9.84), ('HIS', 10.24), ('*SHIRT.', 10.48)], .95, .04, hold=.3); T['tug1'] = [T['n2b'][-1]]
T['swat'] = [t + .22]; t += .42; say('zid2', .08, 3.56, .85, .08, 'zid', 1.1, .16, [('OHHH,', .16), ('MY', .8), ('*SHIRT?', 1.04), ('\nAFTER', 2.08), ('THE', 2.44), ('*MATCH...', 2.56), ('\nMONSIEUR.', 3.12)], who='zidane', size=128, y=335); T['ding'] = [t - .06]; t += .22
N('n3b', 12.98, 14.74, [('MATERAZZI', 13.01), ('\nPULLS', 13.68), ('*HARDER!', 14.08)], 1.1, .10); T['tug2'] = [T['n3b'][0]]; T['tug3'] = [T['n3b'][-1]]
# three insults: the first one costs him a shrug, the second hurts, the third never ends. The swearing is only ever a beep
def curse(i, a, b, c, d, k, tempo=1., gap=.10):
    global t; s = t; say('mat3', a, b, k, gap, f'm{i}', tempo); q = [s + (c - a) / tempo, s + (d - a) / tempo]; T[f'b{i}'] = [round(v, 2) for v in q]
    x, at, kk = S[-1]; i0, i1 = [int((v - at) * R) for v in q]; x[max(0, i0):i1] *= .12
N('i1', 15.84, 16.92, [('INSULT', 15.92), ('*ONE.', 16.64)], .8, .05, size=190, y=390); curse(1, .98, 1.92, 1.34, 1.62, .72, 1.05, .12)
N('i2', 19.12, 20.62, [('OOOH...', 19.2), ('*TWO.', 20.16)], .95, .04, size=200, y=400); curse(2, 3.42, 4.86, 4.14, 4.80, .88, 1.05, .12)
N('i3', 21.74, 22.44, [('*THREE?!', 21.76)], 1.1, .0, size=250, y=450, hold=.5); curse(3, 6.14, 9.0, 6.98, 8.62, 1.0, 1.1, .0)
T['hush'] = [round(t, 2)]; t += .30; N('now', 23.38, 25.86, [('NOW...', 23.88), ('*WATCH', 24.32), ('\nHIS', 25.12), ('SMILE...', 25.44)], .72, .62, .24, 1.08, y=1690, size=140, hold=.3); T['hit'] = [round(t, 2)]; CAP.append(dict(scene='p1', at=round(t, 2), words=[['THUD!', 0]], y=450, size=260, hold=.8)); t += 2.0; T['land'] = [round(T['hit'][0] + 1.55, 2)]
N('buf', 27.26, 29.02, [('BUFFON', 27.49), ('SAW', 27.92), ('\nIT', 28.2), ('*ALL!', 28.48)], 1.1, .02); say('buffon', 1.44, 2.72, .95, .30, 'reef', words=[('*REEEF!!', 1.44)], who='buffon', y=440, size=215)
N('ref', 29.86, 30.74, [('AND', 29.98), ('THE', 30.04), ('\n*REFEREE?', 30.2)], .9, .06, hold=.1); T['blow'] = [round(t, 2)]; say('buffon', 1.44, 2.72, 1.1, .30, 'reef2', words=[('*REEEEF!!!', 1.44)], who='buffon', y=430, size=235); N('ball', 31.72, 33.26, [('WATCHING...', 32.0), ('\nTHE', 32.82), ('*BALL.', 33.0)], .78, .62, .24, 1.06, hold=.5)
N('then', 34.48, 35.96, [('THEN...', 34.6), ('A', 35.45), ('*VOICE...', 35.6)], .7, .10, .25, 1.0, hold=.4); T['radio'] = [round(t, 2)]; t += .34; N('ear', 36.56, 37.4, [('IN', 36.6), ('HIS', 36.84), ('*EAR...', 37.04)], .75, .42, tempo=1.0); CAP.append(dict(who='narrator', scene='p1', at=round(t - .34, 2), words=[['*WHOSE?!', 0]], y=430, size=230, hold=.8)); t += .42; END = t
M = np.zeros((int(R * END), 2)); g_ = lambda k, i=0: T[k][i]; hush, hit = g_('hush'), g_('hit')
def bed(a, b, br, k): add(M, fade(crowd(b - a, br), .12, .25), a, k); add(M, fade(crowd(b - a, br), .12, .25), a, k * .5, -.6)
bed(0, g_('i1'), .35, .15); bed(g_('i1') - .2, hush + .25, .6, .26); bed(hush, hit, .1, .03); bed(hit + .1, g_('buf'), .5, .30); bed(g_('buf') - .1, g_('ref'), .6, .30); bed(g_('ref') - .1, g_('then'), .4, .16); bed(g_('then') - .1, END, .1, .05)
# music: a low pulse and a clock; each insult lifts it a step, the hush kills it
def pulse(f, d=.30): x = t_(d); return norm(np.tanh(2 * np.sin(6.283 * f * x)) * np.exp(-x * 9) + .4 * np.sin(12.566 * f * x) * np.exp(-x * 13))
def tick(d=.05): x = t_(d); return norm(bp(nz(d), 3500, 9000) * np.exp(-x * 90))
def score(a, b, step, up=lambda s: 0, k=.30):
    s, i = a, 0
    while s < b: add(M, pulse((55, 55, 65.4, 55, 55, 82.4, 73.4, 55)[i % 8] * 2 ** (up(s) / 12)), s, k * (1 if i % 4 == 0 else .7)); add(M, tick(), s + step / 2, k * .28, .4 if i % 2 else -.4); s += step; i += 1
score(.05, g_('i1'), .30); score(g_('i1'), hush, .22, lambda s: sum(s > g_(f'm{i}') for i in (1, 2, 3)) * 2, .40); score(g_('buf'), g_('ref'), .20, k=.34); score(g_('then'), END, .40, k=.20)
def riser(d): x = t_(d); return norm(np.sin(np.cumsum(6.283 * (140 * (4.5 ** (x / d))) / R)) * .5 + .5 * bp(nz(d), 500, 5000)) * (x / d) ** 2
add(M, riser(hush - g_('m3')), g_('m3'), .22)
# deeds
ding = lambda: norm(np.sin(6.283 * 2350 * t_(.8)) * np.exp(-t_(.8) * 7) + .4 * np.sin(6.283 * 5200 * t_(.8)) * np.exp(-t_(.8) * 14))      # the bell of a hotel desk
rip = lambda d: norm(bp(nz(d), 700, 3800) * (.3 + .7 * np.abs(np.sin(6.283 * 17 * t_(d)))) * np.linspace(.4, 1, int(R * d)))      # cloth under strain
add(M, steps(g_('swat') - .1, 4.8), 0, .20, -.2); add(M, rip(.5), g_('tug1'), .20, .2); add(M, swish(.3), g_('swat'), .5); add(M, thump(190, .10), g_('swat') + .10, .95); add(M, bp(nz(.05), 1200, 6000), g_('swat') + .10, .22)
add(M, whoosh(.4, 300, 1200), g_('tug2') - .25, .3); add(M, rip(.7), g_('tug2'), .34, .2); add(M, thump(80, .25), g_('tug2') + .1, .6); add(M, steps(hush - g_('i1'), 4.2), g_('i1'), .20); add(M, rip(.5), g_('tug3'), .34, -.2); add(M, thump(90, .2), g_('tug3') + .05, .6); add(M, fade(ding(), .001, .1), g_('ding'), .30, .2)
for i in (1, 2, 3): a, b = T[f'b{i}']; add(M, beep(b - a), a, .17 + .03 * i, .1); add(M, thump(62, .3), g_(f'i{i}') + .02, .7)
s, k = hush + .15, .75
while s < hit - .55: add(M, thump(50, .3), s, k); add(M, thump(46, .3), s + .2, k * .8); s += .85
add(M, whoosh(.40, 260, 1700), hit - .42, .30)
add(M, thump(44, .9), hit, 1.1); add(M, thump(105, .22), hit, .9); add(M, thump(210, .07), hit, .6); add(M, bp(nz(.05), 400, 5000), hit, .18); add(M, take('gasp'), hit + .18, .5); add(M, take('ooh_crowd')[:int(1.3 * R)], hit + .55, .45); add(M, whoosh(.6, 300, 1300), hit + .75, .3); add(M, thump(70, .3), g_('land'), .95); add(M, thump(120, .12), g_('land') + .24, .5)
add(M, steps(g_('ref') - g_('buf'), 7.2), g_('buf'), .42); add(M, fade(bp(nz(1.25), 300, 2400), .15, .15), g_('blow'), .22, -.2)
for i in range(int((g_('then') - g_('ref')) / .52)): q = g_('ref') + .1 + i * .52; q < g_('then') - .1 and add(M, thump(150, .16), q, .4, -.35)
def static(d): return norm(bp(nz(d), 900, 3600) * (g.random(int(d * 40) + 1).repeat(R // 40 + 1)[:int(R * d)] > .35))
add(M, static(.35), g_('radio'), .34, .3); add(M, beep(.07), g_('radio') + .30, .2, .3); add(M, static(.55), END - .75, .22, .3); add(M, thump(48, .5), g_('ear', 1) + .02, .8)
finish(out, M, S, [(0, -2), (g_('i1'), -1), (g_('m3'), 0), (hush, 0), (hush + .1, -5), (hit - .5, -6), (hit - .42, -4), (hit - .01, -5), (hit, 0), (g_('ref') - .1, -1), (g_('ref') + .1, -3), (g_('then'), -4), (END, -3)])
T['end'] = [round(END, 2)]; json.dump(T, open(f'{H}/story.json', 'w')); open(f'{H}/story.js', 'w').write('// written by story.py: when everything is said and done, in film seconds\nconst ST = ' + json.dumps(T) + ';\n'); json.dump(CAP, open(f'{H}/say.json', 'w'), indent=0, ensure_ascii=False); print(round(END, 2), T)
