# python3 story.py out.wav      the sound of the whole film. The voice sets the clock: times go to story.json (film.js reads them as story.js), the words on screen to say.json. Same method as ep76/story.py.
import sys, json, os, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../audio')); from lib import *
out = sys.argv[1]; S, T, CAP = [], {}, []; t = .08
def squeeze(x, keep):                                                     # no hole inside a line longer than keep seconds; also returns where each second went
    n = int(.01 * R); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x), n)]); on = e > e.max() * .035; o, run, at = [], 0, []
    for i, v in enumerate(on): run = 0 if v else run + 1; at.append(len(o) * .01); (v or run <= keep * 100) and o.append(x[i * n:(i + 1) * n])
    return fade(np.concatenate(o), .004, .02), at + [len(o) * .01]
def say(f, a, b, k=1., gap=.15, name=None, tempo=1., keep=9., words=None, y=352, size=165, hold=.12, who='narrator', fx=None):
    """words: (text, second in the file) ... ; a word shows when it is said"""
    global t; x, at = squeeze(voice(f'vo/{f}.mp3', a, b, tempo), keep); x = fx(x) if fx else x; T[name] = [round(t, 2), round(t + len(x) / R, 2)]; S.append((x, t, k)); d = len(x) / R
    if words: W = [[w, round(at[min(len(at) - 1, max(0, int((s - a) / tempo * 100)))], 2)] for w, s in words]; W[0][1] = min(W[0][1], .05); CAP.append(dict(who=who, scene='h1', at=round(t, 2), a=0, b=round(d, 2), words=W, y=y, size=size, hold=hold)); T[name] += [round(t + s, 2) for _, s in W]
    t += d + gap
N = lambda n, a, b, words, k=1., gap=.15, keep=.16, tempo=1.1, **q: say(q.pop('f', 'titan3'), a, b, k, gap, n, tempo, keep, words, **q)
def P(n, a, b, words, k=1., gap=.12, keep=.2, tempo=1.05, f='po', who='pochettino', **q): say(f, a, b, k, gap, n, tempo, keep, words, who=who, **q)
N = lambda n, a, b, words, k=1., gap=.15, keep=.16, tempo=1.06, **q: say(q.pop('f', 'n1'), a, b, k, gap, n, tempo, keep, words, **q)
O = lambda n, a, b, words, **q: P(n, a, b, words, f='ol', who='oldman', **q)
# 1. the goal first, the crowd goes mad, and then the question
T['shot'] = [.22]; T['ping'] = [.62]
N('rash', .10, 1.12, [('*RASHFORD!', .16)], 1.15, .04, y=415, size=215)
N('goes', 1.16, 2.30, [('OLD', 1.2), ('TRAFFORD', 1.44), ('GOES', 1.92)], 1.05, .02, .08, 1.1, hold=.02)
N('crazy', 3.16, 4.0, [('*CRAZY!!', 3.2)], 1.2, .05, y=400, size=250, hold=.05)
N('place', 4.52, 6.80, [('FOR...', 4.56), ('\n*SEVENTEENTH', 5.44), ('\nPLACE?!', 6.16)], 1., .22, .14, y=350, size=175, hold=.2)
# 2. two days earlier: the lift goes down
T['rew'] = [round(t, 2)]; t += .16
N('days', 8.22, 9.60, [('TWO', 8.28), ('DAYS', 8.4), ('EARLIER.', 8.8)], .85, .06, .14, y=245, size=155)
N('rock', 11.38, 14.16, [('MANCHESTER', 11.44), ('UNITED...', 12.0), ('\nROCK', 13.04), ('*BOTTOM.', 13.6)], .9, .34, .20, 1.04, y=245, size=155, hold=.25)
N('nobody', 14.80, 18.2, [('NOBODY', 14.88), ('HAD', 15.36), ('BEEN', 15.52), ('\nDOWN', 15.68), ('HERE', 16.0), ('SINCE', 16.24), ('\n*1936.', 16.56)], .8, .16, .16, 1.08, y=232, size=135, hold=.12)
# 2b. what everybody said, and it was true: 30 of the 34 teams that were bottom at Christmas went down; rival fans were enjoying it; the first goal did not count
F3 = dict(f='n3')
N('d1', .22, 1.52, [('BOTTOM', .24), ('AT', .56), ('*CHRISTMAS?', .8)], 1.0, .10, .10, 1.06, y=250, size=150, hold=.05, **F3)
N('d2', 2.52, 5.60, [('30', 2.56), ('OF', 2.96), ('34', 3.2), ('TEAMS...', 4.0), ('\n*WENT', 4.8), ('*DOWN!', 5.2)], 1.1, .16, .10, 1.06, y=250, size=165, hold=.15, **F3)
T['san'] = [round(t, 2)]; CAP.append(dict(who='narrator', scene='h1', at=round(t, 2), a=0, b=.62, words=[['WAIT...', .05], ['*SANTA?', .3]], y=250, size=175, hold=0)); t += .72
P('fan', .60, 1.62, [('*HAALAND', .64), ('*HAALAND!!', .8)][1:], k=1.1, gap=.04, keep=.08, f='fan', who='fan', y=250, size=215, hold=.02)
T['quo'] = [round(t, 2)]; CAP.append(dict(who='fan', scene='h1', at=round(t, 2), a=0, b=1.55, words=[['"THEY', .03], ['STRUGGLE', .14], ['A BIT...', .42], ["\n*DON'T", .80], ['*THEY?"', .96]], y=250, size=160, hold=.25)); t += 1.86
N('sc', 6.04, 7.88, [('AND', 6.08), ('NOW...', 6.32), ('\nTHEY', 7.04), ('*SCORE!', 7.2)], 1.1, .16, .10, 1.06, y=360, size=190, hold=.1, **F3)
T['flag'] = [round(t, 2)]; t += .12; N('off', 8.46, 9.40, [('OFFSIDE.', 8.5)], .95, .22, y=390, size=230, hold=.2, **F3)
# 3. the first corner
N('cor1', 21.88, 22.70, [('A', 21.92), ('*CORNER!', 22.0)], 1.1, .05, y=380, size=200, hold=.04)
N('tie', 22.76, 24.42, [('TIELEMANS...', 22.8), ('\nFROM', 23.52), ('*THERE?!', 23.84)], 1.05, .16, .16, y=340, size=165, hold=.1)
T['shot1'] = [round(t - .10, 2)]; t += .34; N('yes', 24.98, 25.95, [('*YES!!', 25.03)], 1.2, .10, y=425, size=260, hold=.3); t = max(t, T['yes'][0] + .95)
# 4. the second corner, and 756 days
N('cor2', 25.95, 27.28, [('ANOTHER', 26.0), ('*CORNER.', 26.72)], .95, .14, .14, y=380, size=185, hold=.08)
N('man', 27.56, 29.90, [('AND', 27.6), ('A', 27.9), ('MAN', 27.96), ('WHO', 28.16), ("HADN'T", 28.4), ('\nSCORED', 28.72), ('FOR', 29.04), ('UNITED...', 29.2)], .8, .10, .14, 1.06, y=335, size=140, hold=.05)
N('days2', 29.98, 32.5, [('IN', 30.0), ('SEVEN', 30.32), ('HUNDRED', 30.6), ('\nAND', 31.0), ('FIFTY-SIX', 31.23), ('\n*DAYS.', 31.84)], .85, .10, .16, 1.04, y=330, size=135, hold=.3)
T['hush'] = [round(t, 2)]; t += .92; T['shot2'] = [round(t, 2)]; t += .52; T['ping2'] = [round(t, 2)]; t += .22
N('post', 33.32, 34.55, [('IN', 33.36), ('OFF', 33.52), ('THE', 33.76), ('\n*POST!!', 33.92)], 1.2, .16, y=400, size=215, hold=.3)
T['roar'] = [round(t - .30, 2)]; t += .55
# 5. going up
N('up', 35.24, 36.10, [('GOING', 35.28), ('*UP!', 35.68)], 1.1, .10, y=300, size=230, hold=.75); T['f19'] = [round(T['up'][0] + .55, 2)]; T['f18'] = [round(T['up'][0] + 1.0, 2)]; T['f17'] = [round(T['up'][0] + 1.5, 2)]; t = T['f17'][0] + .42; T['door'] = [round(t, 2)]; t += .30
P('no', 9.22, 11.70, [('NO', 9.28), ('NO', 9.44), ('*NO!', 9.68), ("\nI DON'T", 10.08), ('WANT', 10.48), ('TO', 10.6), ('SEE', 10.72), ('\nTHE', 10.88), ('*TABLE!', 11.16)], k=1.1, gap=.24, y=232, size=135, hold=.2)
# 6. the argument for the comments, then back to the first picture
N('dis', 38.98, 40.22, [('A', 39.0), ('*DISASTER?', 39.04)][1:], .95, .10, .14, y=480, size=210, hold=.05); N('cb', 40.50, 41.80, [('OR', 40.56), ('A', 40.72), ('\n*COMEBACK?', 40.9)], 1.05, 0, .16, y=440, size=205, hold=.42); T['loop'] = [round(t + .06, 2)]; t += .44; END = t
M = np.zeros((int(R * END), 2)); g_ = lambda k, i=0: T[k][i]
def bed(a, b, br, k): add(M, fade(crowd(b - a, br), .10, .25), a, k); add(M, fade(crowd(b - a, br), .10, .25), a, k * .5, -.6)
bed(0, .7, .5, .22); bed(.62, g_('place', 0) + .3, 1., .50); bed(g_('place') + .2, g_('rew'), .3, .10); bed(g_('cor1') - .1, g_('tie', 3), .5, .20); bed(g_('tie', 3), g_('shot1') + .3, .7, .28); bed(g_('shot1') + .28, g_('cor2'), 1., .50); bed(g_('cor2') - .05, g_('man'), .45, .18); bed(g_('man'), g_('hush'), .2, .07); bed(g_('ping2'), g_('up') + .1, 1., .55); bed(g_('loop'), END, .5, .2)
def pulse(f, d=.30): x = t_(d); return norm(np.tanh(2 * np.sin(6.283 * f * x)) * np.exp(-x * 9) + .4 * np.sin(12.566 * f * x) * np.exp(-x * 13))
def tick(d=.05): x = t_(d); return norm(bp(nz(d), 3500, 9000) * np.exp(-x * 90))
def score(a, b, step, up=0, k=.30):
    s, i = a, 0
    while s < b: add(M, pulse((55, 55, 65.4, 55, 55, 82.4, 73.4, 55)[i % 8] * 2 ** (up / 12)), s, k * (1 if i % 4 == 0 else .7)); add(M, tick(), s + step / 2, k * .28, .4 if i % 2 else -.4); s += step; i += 1
def bell(f, d=.5): x = t_(d); return norm(np.sin(6.283 * f * x) * np.exp(-x * 7) + .35 * np.sin(6.283 * f * 2.76 * x) * np.exp(-x * 13))
def muzak(a, b, k=.12, step=.19):                                         # lift music: a soft little bossa that knows only one tune
    s, i = a, 0; mel = (659, 0, 784, 0, 988, 880, 0, 784, 0, 659, 0, 587, 659, 0, 0, 0, 587, 0, 698, 0, 880, 784, 0, 698, 0, 587, 0, 523, 587, 0, 0, 0); bas = (131, 0, 0, 131, 98, 0, 0, 98, 131, 0, 0, 131, 98, 0, 0, 98, 147, 0, 0, 147, 98, 0, 0, 98, 131, 0, 0, 131, 98, 0, 98, 0)
    while s < b - .1:
        f = mel[i % 32]; f and add(M, bell(f, min(.5, b - s)), s, k, .25); f = bas[i % 32]; f and add(M, fade(np.sin(6.283 * f * t_(.26)) * np.exp(-t_(.26) * 6), .004, .05), s, k * 1.7, -.15); (i % 2) and add(M, tick(.03), s, k * .35, -.4); s += step; i += 1
def riser(d): x = t_(d); return norm(np.sin(np.cumsum(6.283 * (140 * (4.5 ** (x / d))) / R)) * .5 + .5 * bp(nz(d), 500, 5000)) * (x / d) ** 2
ding = lambda f=1320: norm(bell(f, 1.0) + .8 * np.concatenate([np.zeros(int(.16 * R)), bell(f * .8, 1.0)])[:R])
ping = lambda: norm(np.sin(6.283 * 1180 * t_(.9)) * np.exp(-t_(.9) * 6) + .6 * np.sin(6.283 * 2710 * t_(.9)) * np.exp(-t_(.9) * 9) + .4 * np.sin(6.283 * 4380 * t_(.9)) * np.exp(-t_(.9) * 14))
def boot(h, k=1): add(M, thump(62, .4), h, 1.0 * k); add(M, thump(170, .08), h, .8 * k); add(M, bp(nz(.04), 600, 6000), h, .20 * k); add(M, whoosh(.35, 1800, 500), h + .02, .30 * k)
def net(h, k=1): add(M, swish(.45), h, .55 * k); add(M, thump(90, .2), h, .3 * k)
hum = lambda d: norm(np.sin(6.283 * 50 * t_(d)) + .5 * np.sin(6.283 * 100 * t_(d)) + .25 * bp(nz(d), 90, 300))
creak = lambda d: norm(np.sin(np.cumsum(6.283 * (240 + 90 * np.sin(6.283 * 2.3 * t_(d)) + 40 * lp(nz(d), 9) * 6) / R)) * np.exp(-((t_(d) / d - .45) / .3) ** 2))
# goal one of the film
boot(.22); add(M, ping(), .62, .55, -.4); net(.70); add(M, take('cheer_crowd')[:int(2.3 * R)], .66, .75); score(g_('goes'), g_('place') - .05, .24, k=.34)
cut = g_('place', 3); add(M, fade(np.sin(np.cumsum(6.283 * (900 * np.exp(-t_(.34) * 7) + 60) / R)), .003, .05), g_('place') + .02, .30); add(M, bell(784, .9), g_('place', 4) - .02, .16); add(M, tick(), g_('place', 1) + .02, .9); add(M, bell(2093, .5), g_('place', 1) + .06, .22); add(M, bell(1568, .4), g_('place', 1) + .22, .12)      # the handle of the cup falls off
# the lift down
add(M, whoosh(.40, 2600, 300), g_('rew') - .08, .5); muzak(g_('days'), g_('rock', 5) - .05, .11); add(M, fade(hum(g_('rock', 5) - g_('rew')), .2, .02), g_('rew'), .16); add(M, creak(.9), g_('days') + .9, .10, .3); B0 = g_('rock', 5)
for q in (1, 2, 3): add(M, bell(1046 * .84 ** q, .4), g_('rew') + .3 + q * (B0 - g_('rew') - .3) / 3.6, .16)
add(M, thump(40, .8), B0, 1.2); add(M, thump(95, .3), B0, .8); add(M, bp(nz(.5), 200, 2500) * np.exp(-t_(.5) * 8), B0, .30); add(M, creak(.7), B0 + .35, .12, -.3)
add(M, fade(bp(nz(g_('d1') - B0 - .3), 300, 700), .4, .1), B0 + .3, .05); add(M, thump(60, .4), g_('nobody', 8) - .02, .5)
# the doubters
def laugh(a, d, k=.3): add(M, crowd(d, .8), a, k * .5)
add(M, thump(55, .5), g_('d1'), .6)
for q in range(30): add(M, tick(.03), g_('d2') + .1 + q * .03, .3, .6 * math.sin(q))
add(M, thump(40, .9), g_('d2', 7), 1.2); add(M, whoosh(.7, 2400, 200), g_('d2', 7), .5)
for q in range(5): add(M, bell(2349 if q % 2 else 2093, .3), g_('san') + .04 + q * .13, .16, .3 * (-1) ** q)      # sleigh bells
add(M, whoosh(.30, 500, 3000), g_('fan') - .16, .6); add(M, thump(90, .3), g_('fan') - .05, .9)
ha = voice('vo/fan.mp3', .60, 1.62, 1.05); low = lambda f: np.interp(np.arange(0, len(ha) - 1, f), np.arange(len(ha)), ha)      # three of them laugh: the same laugh, deeper and higher
for at, f, k, pan in ((.10, .80, .34, .6), (.22, 1.10, .26, -.6), (1.06, 1.0, .50, 0), (1.30, .82, .32, .6), (1.42, 1.12, .24, -.6), (2.02, .97, .45, 0), (2.24, .80, .30, .6)): add(M, fade(low(f), .004, .05), g_('fan') + at, k, pan)
score(g_('quo'), g_('sc'), .22, 0, .26); add(M, thump(60, .4), g_('quo') + .80, .7)
add(M, take('cheer_crowd')[:int(1.1 * R)], g_('sc', 5) - .02, .8); net(g_('sc', 5) - .06); score(g_('sc'), g_('flag'), .22, 2, .30)
add(M, whistle(.45), g_('flag') - .04, .34); add(M, fade(np.sin(np.cumsum(6.283 * (620 * np.exp(-t_(.8) * 2) + 70) / R)), .003, .1), g_('flag') + .1, .16); add(M, thump(60, .4), g_('off'), .7)
# Tielemans
add(M, whistle(.35), g_('cor1') - .10, .16); boot(g_('cor1') + .10, .55); score(g_('cor1') + .1, g_('shot1'), .22, 2, .34); add(M, steps(g_('shot1') - g_('tie'), 5), g_('tie'), .26, .3); add(M, riser(g_('shot1') - g_('tie')), g_('tie'), .16)
h = g_('shot1'); boot(h, 1.1); net(h + .22); add(M, take('cheer_crowd')[int(.1 * R):int(1.4 * R)], h + .22, .7)
# 756 days: hardly a sound, a counter and a heart
boot(g_('cor2', 3) + .30, .5)
c0, c1 = g_('man'), g_('days2', 7) ; s, q = c0 + .2, 0
while s < c1: add(M, tick(.03), s, .20 + .25 * (s - c0) / (c1 - c0), .3 if q % 2 else -.3); s += .16 - .115 * (s - c0) / (c1 - c0); q += 1
add(M, thump(46, .7), c1, 1.0); add(M, bell(523, 1.2), c1, .16)
s = g_('hush') - .05
while s < g_('shot2') - .12: add(M, thump(50, .3), s, .75); add(M, thump(46, .3), s + .17, .6); s += .5
h = g_('shot2'); boot(h, 1.3); add(M, ping(), g_('ping2'), .85, -.3); add(M, thump(120, .15), g_('ping2'), .8); net(g_('ping2') + .16, 1.2); add(M, take('cheer_crowd')[:int(2.6 * R)], g_('ping2') + .16, .95); score(g_('ping2') + .2, g_('up'), .20, 3, .38)
# going up
u, e = g_('up'), g_('f17'); add(M, riser(e - u), u, .34); add(M, whoosh(e - u, 200, 1600), u, .4); add(M, fade(hum(e - u), .05, .02), u, .22); score(u, e - .05, .15, 5, .36)
for q, f in (('f19', 880), ('f18', 1047), ('f17', 1319)): add(M, ding(f), g_(q), .34); add(M, thump(70, .2), g_(q), .5)
add(M, thump(44, .6), e, 1.0); muzak(e + .15, g_('no') + .02, .13); add(M, whoosh(.45, 300, 900), g_('door') - .05, .35); add(M, bell(392, 1.1), g_('no') - .06, .22); add(M, bell(311, 1.1), g_('no') + .04, .20); add(M, thump(60, .4), g_('no', 10), .7)
def horn(f0, f1, d): x = t_(d); f = f0 + (f1 - f0) * (x / d) ** 2; p = np.cumsum(6.283 * f * (1 + .012 * np.sin(6.283 * 6 * x)) / R); return fade(norm(sum(np.sin(h * p) / h for h in range(1, 9)) * (.55 + .45 * np.sin(6.283 * 3.2 * x - 1.2))), .02, .08)
score(g_('dis') - .05, END, .30, 0, .30); add(M, horn(196, 139, .6), g_('dis', 1) - .22, .22, -.3); add(M, thump(48, .5), g_('dis') + .04, .8); add(M, thump(48, .5), g_('cb', 4), 1.0); add(M, sum(np.concatenate([np.zeros(int(i * .07 * R)), bell(f, .9 - i * .07)])[:int(.85 * R)] for i, f in enumerate((523, 659, 784, 1047))), g_('cb', 4) + .04, .12, .3); add(M, whoosh(.40, 300, 1700), END - .42, .30); add(M, steps(.4, 6), END - .42, .25)
hu = g_('hush')
finish(out, M, S, [(0, 0), (g_('place'), 0), (g_('place') + .1, -4), (g_('rew'), -4), (g_('days'), -5), (B0 - .03, -5), (B0, -1), (B0 + .5, -6), (g_('d1'), -4), (g_('d2'), -2), (g_('fan'), -1), (g_('sc'), 0), (g_('flag'), -3), (g_('cor1') - .05, -2), (g_('tie'), -1), (g_('shot1'), 0), (g_('cor2'), -3), (g_('man'), -5), (c1, -4), (hu, -7), (g_('shot2') - .02, -7), (g_('shot2'), 0), (g_('up'), 0), (e, -1), (e + .3, -4), (g_('door'), -4), (g_('no'), -1), (g_('dis'), -3), (g_('cb'), -1), (END, 0)])
T['end'] = [round(END, 2)]; json.dump(T, open(f'{H}/story.json', 'w')); open(f'{H}/story.js', 'w').write('// written by story.py: when everything is said and done, in film seconds\nconst ST = ' + json.dumps(T) + ';\n'); json.dump(CAP, open(f'{H}/say.json', 'w'), indent=0, ensure_ascii=False); print(round(END, 2), T)
