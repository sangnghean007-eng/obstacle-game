# python3 story.py vin|titan out.wav      sound-only trial of the opening: the voice sets the clock, the pictures follow (times are printed and saved to story_<voice>.json)
import sys, json, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../audio')); from lib import *
who, out = sys.argv[1:3]; W = {'vin': dict(n1=(.08, 2.3), n1b=(2.75, 4.95), n2=(5.7, 9.6), n3a=(10.2, 12.7), n3b=(13.2, 15.2), i1=(16.0, 17.6), i2=(18.84, 19.6), i3=(20.0, 21.1), now=(21.7, 24.1), buf=(24.6, 26.5), ref=(27.1, 28.15), ball=(28.5, 29.7), then=(30.2, 31.0), ear=(31.15, None)),
  'titan': dict(n1=(0.02, 2.05), n1b=(2.15, 4.25), n2=(5.0, 9.15), n3a=(9.85, 12.3), n3b=(13.0, 15.1), i1=(16.0, 17.2), i2=(18.52, 19.2), i3=(19.5, 20.5), now=(21.0, 23.5), buf=(24.2, 26.2), ref=(26.9, 28.1), ball=(28.45, 29.75), then=(30.45, 31.2), ear=(31.4, None))}[who]
S, T = [], {}; t = .10
def squeeze(x, keep):                                                     # no hole inside a line longer than keep seconds
    n = int(.01 * R); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x), n)]); on = e > e.max() * .035; o, run = [], 0
    for i, v in enumerate(on): run = 0 if v else run + 1; (v or run <= keep * 100) and o.append(x[i * n:(i + 1) * n])
    return fade(np.concatenate(o), .004, .02)
def say(f, a, b, k=1., gap=.15, name=None, tempo=1., keep=9.): global t; x = squeeze(voice(f'vo/{f}.mp3', a, b, tempo), keep); T[name] = [round(t, 2), round(t + len(x) / R, 2)]; S.append((x, t, k)); t += len(x) / R + gap
N = lambda n, k=1., gap=.15, keep=.16: say(who, *W[n], k, gap, n, 1.07, keep)
beep = lambda d: fade(np.sin(6.283 * 1000 * t_(d)), .004, .006)
quiet = who == 'vin'
N('n1', .85 if quiet else 1, .06); N('n1b', .95, .16); N('n2', .85, .08, .22); T['tug1'] = [t - .45]; say('zid', .22, 3.05, .8, .02, 'zid', 1.05, .14); T['swat'] = [t]; t += .28
N('n3b', 1.1, .06); T['tug2'] = [T['n3b'][0] + .9]
for i, (a, b, c, d) in enumerate([(.62, 1.36, .74, 1.24), (2.50, 3.45, 2.72, 3.34), (5.06, 6.98, 5.36, 5.95)]): N(f'i{i + 1}', .85 + .13 * i, .02); s = t; say('mat2', a, b, .72 + .16 * i, .05, f'm{i + 1}'); T[f'b{i + 1}'] = [s + c - a, s + d - a]
T['hush'] = [t]; t += .25; N('now', .62 if quiet else .7, .85, .30); T['hit'] = [t]; t += 1.60; T['land'] = [T['hit'][0] + 1.30]
N('buf', 1.1, .02); say('buffon', 1.44, 2.72, .95, .30, 'reef'); N('ref', .85, .22); N('ball', .8, .30)
N('then', .7, .10); T['radio'] = [t]; t += .40; N('ear', .75, .7); END = t
M = np.zeros((int(R * END), 2)); g_ = lambda k, i=0: T[k][i]; hush, hit = g_('hush'), g_('hit')
def bed(a, b, br, k): add(M, fade(crowd(b - a, br), .12, .25), a, k); add(M, fade(crowd(b - a, br), .12, .25), a, k * .5, -.6)
bed(0, g_('i1'), .35, .15); bed(g_('i1') - .2, hush + .25, .6, .26); bed(hush, hit, .1, .03); bed(hit + .1, g_('buf'), .5, .30); bed(g_('buf') - .1, g_('ref'), .6, .30); bed(g_('ref') - .1, g_('then'), .4, .16); bed(g_('then') - .1, END, .1, .05)
# music: a low pulse and a clock; each insult lifts it a step, the hush kills it
def pulse(f, d=.30): x = t_(d); return norm(np.tanh(2 * np.sin(6.283 * f * x)) * np.exp(-x * 9) + .4 * np.sin(12.566 * f * x) * np.exp(-x * 13))
def tick(d=.05): x = t_(d); return norm(bp(nz(d), 3500, 9000) * np.exp(-x * 90))
def score(a, b, step, up=lambda s: 0, k=.30):
    s, i = a, 0
    while s < b: add(M, pulse((55, 55, 65.4, 55, 55, 82.4, 73.4, 55)[i % 8] * 2 ** (up(s) / 12)), s, k * (1 if i % 4 == 0 else .7)); add(M, tick(), s + step / 2, k * .28, .4 if i % 2 else -.4); s += step; i += 1
score(.05, g_('i1'), .30); score(g_('i1'), hush, .22, lambda s: sum(s > g_(f'm{i}') for i in (1, 2, 3)) * 2, .40); score(g_('buf'), g_('ref'), .20, k=.34); score(g_('ref') + .1, g_('then'), .40, k=.22)
def riser(d): x = t_(d); return norm(np.sin(np.cumsum(6.283 * (140 * (4.5 ** (x / d))) / R)) * .5 + .5 * bp(nz(d), 500, 5000)) * (x / d) ** 2
add(M, riser(hush - g_('m3')), g_('m3'), .22)
# deeds
rip = lambda d: norm(bp(nz(d), 700, 3800) * (.3 + .7 * np.abs(np.sin(6.283 * 17 * t_(d)))) * np.linspace(.4, 1, int(R * d)))      # cloth under strain
add(M, steps(g_('zid') + .1, 4.8), 0, .20, -.2); add(M, rip(.5), g_('tug1'), .20, .2); add(M, swish(.3), g_('swat'), .5); add(M, thump(190, .10), g_('swat') + .10, .95); add(M, bp(nz(.05), 1200, 6000), g_('swat') + .10, .22)
add(M, whoosh(.4, 300, 1200), g_('tug2') - .25, .3); add(M, rip(.7), g_('tug2'), .34, .2); add(M, thump(80, .25), g_('tug2') + .1, .6); add(M, steps(hush - g_('n3b'), 5.2), g_('n3b'), .22)
for i in (1, 2, 3): a, b = T[f'b{i}']; add(M, beep(b - a), a, .20 + .03 * i, .1); add(M, thump(62, .3), g_(f'i{i}') + .02, .7)
s, k = hush + .15, .75
while s < hit - .55: add(M, thump(50, .3), s, k); add(M, thump(46, .3), s + .2, k * .8); s += .85
add(M, whoosh(.40, 260, 1700), hit - .42, .30)
add(M, thump(44, .9), hit, 1.1); add(M, thump(105, .22), hit, .9); add(M, thump(210, .07), hit, .6); add(M, bp(nz(.05), 400, 5000), hit, .18); add(M, take('gasp'), hit + .18, .5); add(M, take('ooh_crowd')[:int(1.3 * R)], hit + .55, .45); add(M, whoosh(.6, 300, 1300), hit + .75, .3); add(M, thump(70, .3), g_('land'), .95); add(M, thump(120, .12), g_('land') + .24, .5)
add(M, steps(g_('ref') - g_('buf'), 7.2), g_('buf'), .42)
for i in range(6): q = g_('ref') + .1 + i * .56; q < g_('then') - .2 and add(M, thump(150, .16), q, .4, -.35)
def static(d): return norm(bp(nz(d), 900, 3600) * (g.random(int(d * 40) + 1).repeat(R // 40 + 1)[:int(R * d)] > .35))
add(M, static(.35), g_('radio'), .34, .3); add(M, beep(.07), g_('radio') + .30, .2, .3); add(M, static(.55), END - .75, .22, .3); add(M, thump(48, .5), g_('ear', 1) + .02, .8)
finish(out, M, S, [(0, -2), (g_('i1'), -1), (g_('m3'), 0), (hush, 0), (hush + .1, -5), (hit - .5, -6), (hit - .42, -4), (hit - .01, -5), (hit, 0), (g_('ref') - .1, -1), (g_('ref') + .1, -3), (g_('then'), -4), (END, -3)])
T['end'] = [END]; json.dump(T, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'story_{who}.json'), 'w')); print(who, round(END, 2), {k: v for k, v in T.items()})
