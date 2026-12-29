# python3 story.py out.wav      the sound of the whole film (version 8: the headbutt comes first, then a guessing game; no music under the voice). The voice sets the clock: times go to story.json (film.js reads them as story.js), the words on screen to say.json.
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
T['hit'] = [.30]; T['land'] = [1.72]; CAP.append(dict(scene='h1', at=1.02, words=[['THUD!', 0]], y=1640, size=240, hold=.5)) if 0 else None; t = .04
K = lambda n, a, b, words, k=1., gap=.15, keep=.16, tempo=1.06, **q: say('titan4', a, b, k, gap, n, tempo, keep, words, **q)
K('world', .06, 2.76, [('REMEMBER', .08), ('*THIS?', .56), ('\nTHE', 1.18), ('WHOLE', 1.42), ('*WORLD', 1.92), ('\nSAW', 2.36), ('IT!', 2.6)], 1.15, .10, .14, 1.1, size=150)
N('him', 3.02, 4.58, [('EXCEPT...', 3.04), ('*HIM?', 4.08)], .9, .14, .12, 1.08, y=400, size=200, hold=.1)
K('who', 3.92, 5.86, [('SO...', 4.08), ('*WHO', 4.86), ('TOLD', 5.1), ('\nTHE', 5.34), ('*REF?', 5.5)], 1., .16, .12); K('guess', 6.06, 6.92, [('TAKE', 6.16), ('A', 6.36), ('*GUESS!', 6.46)], 1., .55, y=400, size=200, hold=.45)
T['blow'] = [round(t, 2)]; say('buffon', 1.44, 2.72, 1.1, .34, 'reef', words=[('*REEEEF!!!', 1.44)], who='buffon', y=430, size=235)
R_ = lambda n, a, b, words, k=1., gap=.12, keep=.2, tempo=1.08, **q: say('ref', a, b, k, gap, n, tempo, keep, words, who='ref', **q)
R_('lying', .22, 2.46, [('WHY', .24), ('IS', .48), ('HE...', .72), ('\n*LYING', 1.52), ('*DOWN?', 1.92)], .95, .16)
# 2. he asks everybody
R_('you1', 3.66, 4.24, [('*YOU?', 3.76)], .95, .22, y=400, size=200, hold=.1); say('lin1', .30, 1.84, .95, .24, 'no1', 1.1, .10, [("DIDN'T", .32), ('SEE', .8), ('*IT.', 1.12)], who='lin1', y=380, size=185, hold=.2)
R_('you2', 5.76, 6.02, [('*YOU?!', 5.8)], 1.05, .14, y=400, size=230, hold=.04, tempo=1.); say('lin2', .14, 1.62, .95, .22, 'no2', 1.06, .14, [("DIDN'T", .16), ('SEE', .56), ('IT', .72), ('\n*EITHER!', .88)], who='lin2', hold=.3)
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
curse(1, .98, 1.92, 1.34, 1.62, .72, 1.08, .06); curse(2, 3.42, 4.86, 4.14, 4.80, .88, 1.08, .06); curse(3, 6.62, 8.16, 6.98, 8.14, 1.0, 1.1, 0)
for i, w in ((1, '*ONCE.'), (2, '*TWICE.'), (3, '*THREE TIMES!')): CAP.append(dict(scene='h1', at=T[f'm{i}'][0], words=[[w, 0]], y=1690, size=(150, 175, 215)[i - 1], hold=round(T[f'm{i}'][1] - T[f'm{i}'][0] - .08, 2)))
T['hush'] = [round(t, 2)]; t += 1.15; T['hit2'] = [round(t, 2)]; CAP.append(dict(scene='h1', at=round(t, 2), words=[['*THUD!', 0]], y=450, size=280, hold=.6)); t += 1.0
# 5. now he knows; he must look as if he saw it
T['back'] = [round(t, 2)]; t += .10; K('nothing', 7.92, 9.6, [('BUT', 7.96), ('HE', 8.18), ('SAW...', 8.46), ('\n*NOTHING.', 9.0)], .95, .14, .12); K('admit', 10.0, 11.64, [('SO...', 10.1), ('DOES', 10.76), ('HE', 10.98), ('\n*ADMIT', 11.12), ('IT?', 11.4)], 1., .50, .14, 1.04, hold=.4)
K('acts', 12.38, 14.3, [('*NO!', 12.44), ('\nHE', 13.32), ('*ACTS!', 13.58)], 1.05, .34, .16, y=400, size=200, hold=.3)
Q_ = lambda n, a, b, words, k=1., gap=.12, keep=.2, tempo=1.04, **q: say('ref2', a, b, k, gap, n, tempo, keep, words, who='ref', **q)
Q_('look', .28, 1.95, [('LOOK', .4), ('LIKE', .7), ('WE', .9), ('\n*SAW', 1.26), ('IT!', 1.6)], .85, .16); Q_('focus', 2.94, 3.66, [('*FOCUSED!', 2.98)], 1.15, .16, y=430, size=230)
T['card'] = [round(t + .22, 2)]; t += 1.55
# 6. his last walk, past the cup; then the argument for the comments: the man in the headset, the replay, the French coach
T['cup'] = [round(t, 2)]; CAP.append(dict(scene='h1', at=round(t + .15, 2), words=[['HIS', 0], ['LAST', .16], ['MATCH.', .34], ['*EVER.', .9]], y=370, size=170, hold=1.25)); t += 1.75
K('swore', 15.28, 19.12, [('THE', 15.36), ('*4TH', 15.6), ('*OFFICIAL', 15.98), ('\nSWORE', 16.62), ('HE', 17.0), ('SAW', 17.16), ('IT', 17.4), ('*LIVE.', 17.6), ('\nNO', 18.28), ('*REPLAY!', 18.5)], 1., .30, .16, 1.06, size=140, y=335, hold=.2)
K('coach', 20.1, 21.72, [("FRANCE'S", 20.2), ('COACH', 20.6), ("\nDIDN'T", 21.0), ('*BUY', 21.28), ('IT.', 21.5)], 1., .22, .14, 1.04); K('you', 22.26, 22.86, [('DO', 22.32), ('*YOU?', 22.52)], 1.1, 0, .2, 1., y=430, size=250, hold=.5); t += .35; END = t
# every knock is a dry noise, not a pitched drum: drums under a voice are heard as music
def thump(f=70, d=.28): x = t_(d); return norm(lp(nz(d), f * 4.5) * np.exp(-x * (7 / d)) + .35 * bp(nz(d), 300, 2600) * np.exp(-x * 75))
def steps(d, rate=4.4):
    x = np.zeros(int(R * d))
    for q in range(int(d * rate)): v = bp(nz(.11), 180, 1500) * np.exp(-t_(.11) * 38) * (.6 + .4 * g.random()); i = int(R * (q + .16 * (g.random() - .5)) / rate); i = max(0, i); n = min(len(v), len(x) - i); x[i:i + n] += v[:n]
    return norm(x)
M = np.zeros((int(R * END), 2)); g_ = lambda k, i=0: T[k][i]; hit, hit2, hush = g_('hit'), g_('hit2'), g_('hush')
def bed(a, b, br, k): add(M, fade(crowd(b - a, br), .12, .25), a, k); add(M, fade(crowd(b - a, br), .12, .25), a, k * .5, -.6)
bed(.40, g_('him'), .6, .26); bed(g_('him') - .1, g_('blow'), .3, .11); bed(g_('blow') - .1, g_('lying'), .6, .24); bed(g_('lying') - .1, g_('rew'), .35, .12); bed(g_('this'), g_('m1'), .4, .14); bed(g_('m1') - .2, hush + .2, .6, .22); bed(hush, hit2, .1, .05); bed(hit2 + .05, g_('back') + .1, .5, .20); bed(g_('back'), g_('card') - .3, .3, .10); bed(g_('card') + .05, g_('cup') + .4, .7, .32); bed(g_('cup'), g_('swore') + .2, .4, .22); bed(g_('swore') - .1, END, .3, .11)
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
def static(d): return norm(bp(nz(d), 900, 3600) * (g.random(int(d * 40) + 1).repeat(R // 40 + 1)[:int(R * d)] > .35))
ding = lambda: norm(np.sin(6.283 * 2350 * t_(.8)) * np.exp(-t_(.8) * 7) + .4 * np.sin(6.283 * 5200 * t_(.8)) * np.exp(-t_(.8) * 14))
rip = lambda d: norm(bp(nz(d), 700, 3800) * (.3 + .7 * np.abs(np.sin(6.283 * 17 * t_(d)))) * np.linspace(.4, 1, int(R * d)))
def blow(h, k): add(M, thump(72, .24), h, 1.0 * k); add(M, thump(120, .18), h, .9 * k); add(M, thump(210, .07), h, .6 * k); add(M, bp(nz(.06), 300, 5000), h, .30 * k)      # a dull body blow, no long boom (it was heard as music)
add(M, whoosh(.29, 260, 1700), .0, .22); blow(hit, 1); add(M, take('gasp'), hit + .16, .5); add(M, take('ooh_crowd')[:int(1.4 * R)], hit + .5, .42); add(M, whoosh(.6, 300, 1300), hit + .7, .3); add(M, thump(70, .3), g_('land'), .95); add(M, thump(120, .12), g_('land') + .24, .5)
add(M, steps(g_('who') - g_('him') + .1, 5.2), g_('him') - .1, .22); add(M, fade(bp(nz(1.25), 300, 2400), .15, .15), g_('blow'), .18, -.2)
for i in range(int((g_('who') - g_('him')) / .52)): add(M, thump(150, .16), g_('him') + .1 + i * .52, .4, -.35)
pop = lambda f: norm(np.sin(np.cumsum(6.283 * f * (1 + 1.6 * np.exp(-t_(.12) * 60)) / R)) * np.exp(-t_(.12) * 34))
stamp = lambda: thump(120, .16) + .5 * np.pad(bp(nz(.04), 900, 5000), (0, int(R * .16) - int(R * .04)))
for i in range(4): add(M, pop(420 + 90 * i), g_('guess') - .30 + i * .16, .30, (-.4, -.1, .1, .4)[i])
T['x1'] = [round(T['lying'][1] - .12, 2)]; T['x2'] = [round(T['no1'][1] - .05, 2)]; T['x3'] = [round(T['no2'][1] - .05, 2)]
for k in ('x1', 'x2', 'x3'): add(M, stamp(), T[k][0], .6)
for k in ('you1', 'you2'): add(M, swish(.3), g_(k) - .14, .35)
add(M, static(.40), g_('radio'), .36, .3); add(M, tick(), g_('radio') + .36, .3); add(M, static(.22), g_('idea') - .16, .24, .3)
add(M, whoosh(.42, 2600, 400), g_('rew') - .06, .5)
add(M, steps(g_('swat') - g_('this'), 4.8), g_('this'), .20, -.2); add(M, rip(.45), g_('tug1'), .22, .2); add(M, swish(.3), g_('swat'), .5); add(M, thump(190, .10), g_('swat') + .10, .95); add(M, bp(nz(.05), 1200, 6000), g_('swat') + .10, .22); add(M, fade(ding(), .001, .1), g_('ding'), .12, .2)
add(M, whoosh(.4, 300, 1200), g_('tug2') - .25, .3); add(M, rip(.7), g_('tug2'), .34, .2); add(M, thump(80, .25), g_('tug2') + .1, .6); add(M, rip(.5), g_('tug3'), .34, -.2); add(M, thump(90, .2), g_('tug3') + .05, .6)
beep = lambda d, f=1000: fade(np.sin(6.283 * f * t_(d)), .004, .006)
for i in (1, 2, 3): a, b = T[f'b{i}']; add(M, beep(b - a), a, .17 + .03 * i, .1); add(M, rip(.22), g_(f'm{i}') + .02, .2)
add(M, fade(lp(nz(.7), 900), .25, .3) * 3, hush + .35, .12); add(M, steps(.45, 6), hit2 - .5, .3)      # one breath in through the nose, two steps
add(M, whoosh(.40, 260, 1700), hit2 - .42, .34); blow(hit2, 1.1); add(M, take('gasp'), hit2 + .10, .35); add(M, thump(75, .3), hit2 + .62, .8)
add(M, thump(120, .10), g_('acts') + .1, .5); add(M, swish(.3), g_('card') - .10, .55); add(M, whistle(.62), g_('card') - .02, .42); blow(g_('card') + .02, .55); add(M, take('ooh_crowd')[:int(1.5 * R)], g_('card') + .30, .55); add(M, steps(2.0, 1.9), g_('cup') + .05, .30); add(M, static(.3), g_('swore') - .2, .2); add(M, swish(.3), g_('coach') - .1, .3); add(M, whoosh(.5, 300, 1500), END - .42, .25)
finish(out, M, S, [(0, 0), (hit + .5, 0), (g_('him') - .1, -2), (g_('him'), -3), (g_('blow') - .05, -3), (g_('blow'), 0), (g_('lying') - .1, -2), (g_('radio'), -1.5), (g_('rew'), -2), (g_('m1'), -1), (g_('m3'), 0), (hush, 0), (hush + .1, -4), (hit2 - .02, -4), (hit2, 0), (g_('back'), -2), (g_('focus'), -1), (g_('card') - .3, -2), (g_('card'), 0), (g_('cup') + .4, -3), (g_('swore'), -1), (END, 0)])
# two shots, two captions: NO REPLAY! stands alone, clear of his forehead; NO! HE ACTS! a little smaller
for i, c in enumerate(CAP):
    w = [x[0].strip() for x in c.get('words', [])]
    if '*REPLAY!' in w and len(w) > 2:
        k = w.index('NO'); d = c['words'][k][1] - .05; tail = dict(c, a=round(d, 2), at=round(c['at'] + d, 2), words=[['NO', c['words'][k][1]], ['*REPLAY!', c['words'][k + 1][1]]], y=365, size=185); c.update(words=c['words'][:k], b=round(d - .11, 2), hold=0, y=345, size=150); CAP.insert(i + 1, tail); break
for c in CAP:
    if [x[0].strip() for x in c.get('words', [])][:1] == ['*NO!']: c.update(y=365, size=180)
T['end'] = [round(END, 2)]; json.dump(T, open(f'{H}/story.json', 'w')); open(f'{H}/story.js', 'w').write('// written by story.py: when everything is said and done, in film seconds\nconst ST = ' + json.dumps(T) + ';\n'); json.dump(CAP, open(f'{H}/say.json', 'w'), indent=0, ensure_ascii=False); print(round(END, 2), T)
