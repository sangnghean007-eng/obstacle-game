# python3 story.py out.wav      the sound of the whole film (version 7: the headbutt comes first). The voice sets the clock: times go to story.json (film.js reads them as story.js), the words on screen to say.json.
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
beep = lambda d, f=1000: fade(np.sin(6.283 * f * t_(d)), .004, .006)
quiet = False
# 1. the hit comes first, then the question who missed it
BLOW0 = 4.5657; T['hit'] = [.30]; T['land'] = [1.72]; CAP.append(dict(scene='h1', at=.30, words=[['THUD!', 0]], y=1640, size=240, hold=.6)); t = .46
N('world', .06, 1.94, [('THE', .1), ('WHOLE', .32), ('*WORLD', .8), ('\nSAW', 1.28), ('*THIS!', 1.68)], 1.15, .10)
N('him', 3.02, 4.58, [('EXCEPT...', 3.04), ('*HIM?', 4.08)], .85, .10, .12, 1.08, y=400, size=200, hold=.1)
N('q', 3.18, 5.36, [('SO', 3.2), ('*WHY', 3.6), ('DID', 3.92), ('HE', 4.08), ('\nSEND', 4.24), ('ZIDANE', 4.48), ('*OFF?!', 5.04)], f='titan2')
t = BLOW0 + math.ceil((t - BLOW0) * 30) / 30      # a whole number of frames later than the first cut of this film, so the scenes after it stay as drawn
T['blow'] = [round(t, 2)]; say('buffon', 1.44, 2.72, 1.1, .34, 'reef', words=[('*REEEEF!!!', 1.44)], who='buffon', y=430, size=235)
R_ = lambda n, a, b, words, k=1., gap=.12, keep=.2, tempo=1.08, **q: say('ref', a, b, k, gap, n, tempo, keep, words, who='ref', **q)
R_('lying', .22, 2.46, [('WHY', .24), ('IS', .48), ('HE...', .72), ('\n*LYING', 1.52), ('*DOWN?', 1.92)], .95, .16)
# 2. he asks everybody
R_('you1', 3.66, 4.24, [('*YOU?', 3.76)], .95, .22, y=400, size=200, hold=.1); say('lin1', .30, 1.84, .95, .24, 'no1', 1.1, .10, [("DIDN'T", .32), ('SEE', .8), ('*IT.', 1.12)], who='lin1', y=380, size=185, hold=.2)
R_('you2', 5.76, 6.02, [('*YOU?!', 5.8)], 1.05, .14, y=400, size=230, hold=.04, tempo=1.); say('lin2', .14, 1.62, .95, .22, 'no2', 1.06, .14, [("DIDN'T", .16), ('SEE', .56), ('IT', .72), ('\n*EITHER!', .88)], who='lin2', hold=.2)
N('away', 5.64, 7.56, [('SO', 5.68), ('ZIDANE', 5.92), ('GETS', 6.48), ('\n*AWAY', 6.8), ('WITH', 7.12), ('IT?!', 7.28)], 1., .18, hold=.2)
# 3. a voice in his ear
radio = lambda x: norm(np.tanh(3.2 * bp(x, 480, 2900)) + .05 * bp(nz(len(x) / R + .01)[:len(x)], 900, 3600), .30)
T['radio'] = [round(t, 2)]; t += .34; say('radio', .06, 1.92, 1.05, .16, 'butt', 1.08, .12, [('*HEADBUTT!', .08), ('\nRIGHT', .96), ('IN', 1.16), ('THE', 1.28), ('*CHEST!', 1.44)], who='fourth', fx=radio)
R_('why', 6.66, 7.44, [('*WHY?!', 6.72)], 1.1, .20, y=430, size=250); say('radio', 3.10, 5.36, .95, .22, 'idea', 1.10, .16, [('HONESTLY?', 3.12), ('\n*NO', 4.48), ('*IDEA.', 4.72)], who='fourth', fx=radio, hold=.1); t -= .08
# 4. back to where it began: the answer to WHY
T['rew'] = [round(t, 2)]; t += .20; N('this', 9.66, 10.9, [('*THIS...', 9.68), ('IS', 10.24), ('WHY.', 10.48)], .95, .10, y=400, size=200); T['tug1'] = [round(t - .5, 2)]
T['swat'] = [t + .22]; t += .42; say('zid2', .72, 3.56, .85, .08, 'zid', 1.1, .14, [('MY', .8), ('*SHIRT?', 1.04), ('\nAFTER', 2.08), ('THE', 2.44), ('*MATCH...', 2.56), ('\nMONSIEUR.', 3.12)], who='zidane', size=140, y=335); T['ding'] = [t - .06]; t += .06
T['tug2'] = [round(t, 2)]; T['tug3'] = [round(t + .35, 2)]
def curse(i, a, b, c, d, k, tempo=1., gap=.10):                             # the swearing is only ever a beep
    global t; s = t; say('mat3', a, b, k, gap, f'm{i}', tempo); q = [s + (c - a) / tempo, s + (d - a) / tempo]; T[f'b{i}'] = [round(v, 2) for v in q]
    x, at, kk = S[-1]; i0, i1 = [int((v - at) * R) for v in q]; x[max(0, i0):i1] *= .12
curse(1, .98, 1.92, 1.34, 1.62, .72, 1.08, .06); curse(2, 3.42, 4.86, 4.14, 4.80, .88, 1.08, .06); curse(3, 6.62, 9.0, 6.98, 8.62, 1.0, 1.1, 0)
for i, w in ((1, '*INSULT 1'), (2, '*INSULT 2'), (3, '*INSULT 3?!')): CAP.append(dict(scene='h1', at=T[f'm{i}'][0], words=[[w, 0]], y=1690, size=(150, 175, 215)[i - 1], hold=round(T[f'm{i}'][1] - T[f'm{i}'][0] - .08, 2)))
T['hush'] = [round(t, 2)]; t += 1.40; T['hit2'] = [round(t, 2)]; CAP.append(dict(scene='h1', at=round(t, 2), words=[['*THUD!', 0]], y=450, size=280, hold=.45)); t += .62
# 5. now he knows; he must look as if he saw it
T['back'] = [round(t, 2)]; t += .10; N('nothing', 13.26, 15.1, [('BUT', 13.28), ('HE', 13.44), ('SAW...', 13.72), ('\n*NOTHING.', 14.48)], .85, .16, .12, 1.1); N('acts', 15.9, 17.4, [('SO...', 15.92), ('HE', 16.52), ('*ACTS.', 16.72)], .9, .20, .14, 1.08, y=400, size=200)
R_('look', 8.6, 9.86, [('LOOK', 8.64), ('LIKE', 8.88), ('WE', 9.12), ('\n*SAW', 9.28), ('IT.', 9.52)], .7, .16); R_('focus', 10.86, 11.7, [('*FOCUSED!', 10.88)], 1.15, .16, y=430, size=230)
T['card'] = [round(t + .22, 2)]; t += 1.45
# 6. the argument for the comments
N('who', 18.22, 20.5, [('SO...', 18.24), ('*WHO', 19.12), ('SENT', 19.28), ('\nZIDANE', 19.52), ('*OFF?', 20.0)], .95, .16, .14, 1.08); N('ask', 20.86, 23.36, [('THE', 20.88), ('*REF?', 21.04), ('\nOR...', 21.84), ('*BUFFON?', 22.72)], .95, 0, .16, 1.08, hold=.3); t += .10; END = t
M = np.zeros((int(R * END), 2)); g_ = lambda k, i=0: T[k][i]; hit, hit2, hush = g_('hit'), g_('hit2'), g_('hush')
def bed(a, b, br, k): add(M, fade(crowd(b - a, br), .12, .25), a, k); add(M, fade(crowd(b - a, br), .12, .25), a, k * .5, -.6)
bed(.40, g_('him'), .6, .32); bed(g_('him') - .1, g_('blow'), .3, .12); bed(g_('blow') - .1, g_('lying'), .6, .28); bed(g_('lying') - .1, g_('rew'), .35, .13); bed(g_('this'), g_('m1'), .4, .16); bed(g_('m1') - .2, hush + .2, .6, .26); bed(hush, hit2, .1, .03); bed(g_('back'), g_('card') - .5, .3, .10); bed(g_('card') + .10, g_('who') + .1, .7, .34); bed(g_('who'), END, .3, .12)
def pulse(f, d=.30): x = t_(d); return norm(np.tanh(2 * np.sin(6.283 * f * x)) * np.exp(-x * 9) + .4 * np.sin(12.566 * f * x) * np.exp(-x * 13))
def tick(d=.05): x = t_(d); return norm(bp(nz(d), 3500, 9000) * np.exp(-x * 90))
def score(a, b, step, up=lambda s: 0, k=.30):
    s, i = a, 0
    while s < b: add(M, pulse((55, 55, 65.4, 55, 55, 82.4, 73.4, 55)[i % 8] * 2 ** (up(s) / 12)), s, k * (1 if i % 4 == 0 else .7)); add(M, tick(), s + step / 2, k * .28, .4 if i % 2 else -.4); s += step; i += 1
def tune(a, b, step=.21, k=.16):                                            # the sly little walk of a man who knows nothing: plucked strings
    s, i = a, 0
    while s < b:
        f = (220, 0, 261.6, 220, 0, 311.1, 293.7, 0, 220, 0, 207.7, 220, 0, 164.8, 0, 0)[i % 16]
        if f: x = t_(.22); add(M, norm(sum(np.sin(6.283 * f * h * x) / h ** 1.4 * np.exp(-x * (11 + 5 * h)) for h in (1, 2, 3, 4))), s, k, .25)
        if i % 4 == 0: add(M, pulse(110, .18), s, k * .9, -.2)
        s += step; i += 1
def horn(f0, f1, d): x = t_(d); f = f0 + (f1 - f0) * (x / d) ** 2; p = np.cumsum(6.283 * f * (1 + .012 * np.sin(6.283 * 6 * x)) / R); return fade(norm(sum(np.sin(h * p) / h for h in range(1, 9)) * (.55 + .45 * np.sin(6.283 * 3.2 * x - 1.2))), .02, .08)       # wah-wah
def riser(d): x = t_(d); return norm(np.sin(np.cumsum(6.283 * (140 * (4.5 ** (x / d))) / R)) * .5 + .5 * bp(nz(d), 500, 5000)) * (x / d) ** 2
score(g_('world') + .1, g_('him') - .15, .26); tune(g_('him') + .02, g_('blow') - .1); tune(g_('lying') + .1, g_('you1') - .1); tune(g_('you1'), g_('away'), .20, .13); score(g_('away'), g_('radio'), .26, k=.32); score(g_('butt'), g_('why') - .05, .20, k=.30)
score(g_('this') + .1, g_('m1'), .26, k=.30); score(g_('m1'), hush, .20, lambda s: sum(s > g_(f'm{i}') for i in (2, 3)) * 3, .42); add(M, riser(hush - g_('m3')), g_('m3'), .22); tune(g_('acts'), g_('look') + .1, .20, .17); score(g_('who'), END, .36, k=.24)
def static(d): return norm(bp(nz(d), 900, 3600) * (g.random(int(d * 40) + 1).repeat(R // 40 + 1)[:int(R * d)] > .35))
ding = lambda: norm(np.sin(6.283 * 2350 * t_(.8)) * np.exp(-t_(.8) * 7) + .4 * np.sin(6.283 * 5200 * t_(.8)) * np.exp(-t_(.8) * 14))
rip = lambda d: norm(bp(nz(d), 700, 3800) * (.3 + .7 * np.abs(np.sin(6.283 * 17 * t_(d)))) * np.linspace(.4, 1, int(R * d)))
def blow(h, k): add(M, thump(44, .9), h, 1.1 * k); add(M, thump(105, .22), h, .9 * k); add(M, thump(210, .07), h, .6 * k); add(M, bp(nz(.05), 400, 5000), h, .18 * k)
add(M, whoosh(.29, 260, 1700), .0, .34); blow(hit, 1); add(M, take('gasp'), hit + .16, .5); add(M, take('ooh_crowd')[:int(1.4 * R)], hit + .5, .42); add(M, whoosh(.6, 300, 1300), hit + .7, .3); add(M, thump(70, .3), g_('land'), .95); add(M, thump(120, .12), g_('land') + .24, .5)
add(M, steps(g_('blow') - g_('him') + .8, 5.2), g_('him') - .1, .24); add(M, fade(bp(nz(1.25), 300, 2400), .15, .15), g_('blow'), .22, -.2)
for i in range(int((g_('lying') - g_('him')) / .52)): add(M, thump(150, .16), g_('him') + .1 + i * .52, .4, -.35)
for k, (a, b, d) in {'no1': (196, 147, .55), 'no2': (311, 196, .75)}.items(): add(M, horn(a, b, d), T[k][1] - .12, .20, .1)
for k in ('you1', 'you2'): add(M, swish(.3), g_(k) - .14, .35)
add(M, static(.40), g_('radio'), .36, .3); add(M, tick(), g_('radio') + .36, .3); add(M, thump(62, .4), g_('why'), .7); add(M, static(.22), g_('idea') - .16, .24, .3)
add(M, whoosh(.42, 2600, 400), g_('rew') - .06, .5); add(M, norm(np.sin(np.cumsum(6.283 * (900 + 1500 * np.abs(np.sin(6.283 * 9 * t_(.3)))) / R))) * np.linspace(1, .2, int(R * .3)), g_('rew'), .10)
add(M, steps(g_('swat') - g_('this'), 4.8), g_('this'), .20, -.2); add(M, rip(.45), g_('tug1'), .22, .2); add(M, swish(.3), g_('swat'), .5); add(M, thump(190, .10), g_('swat') + .10, .95); add(M, bp(nz(.05), 1200, 6000), g_('swat') + .10, .22); add(M, fade(ding(), .001, .1), g_('ding'), .30, .2)
add(M, whoosh(.4, 300, 1200), g_('tug2') - .25, .3); add(M, rip(.7), g_('tug2'), .34, .2); add(M, thump(80, .25), g_('tug2') + .1, .6); add(M, rip(.5), g_('tug3'), .34, -.2); add(M, thump(90, .2), g_('tug3') + .05, .6)
beep = lambda d, f=1000: fade(np.sin(6.283 * f * t_(d)), .004, .006)
for i in (1, 2, 3): a, b = T[f'b{i}']; add(M, beep(b - a), a, .17 + .03 * i, .1); add(M, thump(62, .3), g_(f'm{i}') + .02, .7)
s, k = hush + .15, .75
while s < hit2 - .5: add(M, thump(50, .3), s, k); add(M, thump(46, .3), s + .2, k * .8); s += .72
add(M, whoosh(.40, 260, 1700), hit2 - .42, .34); blow(hit2, 1.1); add(M, take('gasp'), hit2 + .10, .35)
add(M, thump(120, .10), g_('acts') + .1, .5); add(M, swish(.3), g_('card') - .10, .55); add(M, whistle(.62), g_('card') - .02, .42); blow(g_('card') + .02, .55); add(M, take('ooh_crowd')[:int(1.5 * R)], g_('card') + .30, .55); add(M, thump(48, .5), g_('ask', 3), .7); add(M, thump(48, .5), g_('ask', 5), .9)
finish(out, M, S, [(0, 0), (hit + .5, 0), (g_('him') - .1, -2), (g_('him'), -4), (g_('blow') - .05, -4), (g_('blow'), 0), (g_('lying') - .1, -3), (g_('radio'), -2), (g_('rew'), -3), (g_('m1'), -1), (g_('m3'), 0), (hush, 0), (hush + .1, -5), (hit2 - .42, -5), (hit2 - .01, -5), (hit2, 0), (g_('back'), -4), (g_('focus'), -1), (g_('card') - .3, -3), (g_('card'), 0), (g_('who'), -2), (END, -1)])
T['end'] = [round(END, 2)]; json.dump(T, open(f'{H}/story.json', 'w')); open(f'{H}/story.js', 'w').write('// written by story.py: when everything is said and done, in film seconds\nconst ST = ' + json.dumps(T) + ';\n'); json.dump(CAP, open(f'{H}/say.json', 'w'), indent=0, ensure_ascii=False); print(round(END, 2), T)
