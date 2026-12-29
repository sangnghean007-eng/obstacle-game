# python3 story.py out.wav      the sound of the whole film. The voice sets the clock: times go to story.json / story.js, the words on screen to say.json.
# match.json holds what is only known after the match: {"branch": "win|draw|loss", "place": 17, "scorer": "RASHFORD", "min": "51'", "score": "1-0"}; until then it is a guess for tests.
import sys, json, os, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../audio')); from lib import *
out = sys.argv[1]; MT = json.load(open(f'{H}/match.json')); BR, PLACE = MT['branch'], MT['place']; S, T, CAP = [], {}, []; t = .06
def squeeze(x, keep):                                                     # no hole inside a line longer than keep seconds; also returns where each second went
    n = int(.01 * R); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x), n)]); on = e > e.max() * .035; o, run, at = [], 0, []
    for i, v in enumerate(on): run = 0 if v else run + 1; at.append(len(o) * .01); (v or run <= keep * 100) and o.append(x[i * n:(i + 1) * n])
    return fade(np.concatenate(o), .004, .02), at + [len(o) * .01]
def say(name, a, b, words, k=1., gap=.10, keep=.12, tempo=1.1, y=300, size=150, hold=.08, f='a1'):
    """words: (text, second in the file) ...; a word shows when it is said; T[name] = [start, end, each word ...]"""
    global t; x, at = squeeze(voice(f'{H}/vo/{f}.mp3', a, b, tempo), keep); T[name] = [round(t, 2), round(t + len(x) / R, 2)]; S.append((x, t, k)); d = len(x) / R
    W = [[w, round(at[min(len(at) - 1, max(0, int((s - a) / tempo * 100)))], 2)] for w, s in words]; W[0][1] = min(W[0][1], .05)
    CAP.append(dict(who='narrator', scene='h1', at=round(t, 2), a=0, b=round(d, 2), words=W, y=y, size=size, hold=hold)); T[name] += [round(t + s, 2) for _, s in W]; t += d + gap
def mute(name, d, words, **q):                                            # a line that is recorded after the match: words on screen, no voice yet
    global t; T[name] = [round(t, 2), round(t + d, 2)] + [round(t + s, 2) for _, s in words]; CAP.append(dict(who='narrator', scene='h1', at=round(t, 2), a=0, b=d, words=[list(w) for w in words], y=q.get('y', 300), size=q.get('size', 170), hold=.1)); t += d + q.get('gap', .1)
mark = lambda k, d=0.: T.__setitem__(k, [round(t + d, 2)])
# 1. the frozen shot, and the question
say('six', .02, 2.8, [('REMEMBER', .08), ('WHEN', .56), ('\nMAN', .84), ('UNITED', 1.04), ('WERE', 1.6), ('\n*SIXTH...', 1.92)], 1.1, .04, y=300, size=165)
say('sack', 2.82, 4.4, [('AND', 2.85), ('*SACKED', 3.04), ('\nTHE', 3.44), ('MANAGER?!', 3.6)], 1.15, .16, y=300, size=175)
# 2. Amorim, 4 and 5 January 2026
mark('amo'); t += .06
say('sun', 5.45, 8.85, [('ON', 5.5), ('SUNDAY', 5.6), ('HE', 6.4), ('SAID', 6.64), ('\nHE', 6.8), ('CAME', 7.0), ('TO', 7.24), ('BE', 7.44), ('THE', 7.68), ('*MANAGER.', 7.88)], .95, .10, y=205, size=122)
mark('mon'); say('mon', 9.0, 10.85, [('ON', 9.04), ('MONDAY...', 9.6), ('\nHE', 10.08), ("*WASN'T.", 10.32)], .95, .16, .22, y=205, size=128)
# 3. Carrick, 13 January to May
mark('car'); say('incar', 11.75, 12.8, [('IN', 11.79), ('CAME', 11.92), ('*CARRICK!', 12.2)], 1.05, .02, y=260, size=170)
say('beat', 12.8, 14.88, [('BEAT', 12.88), ('CITY!', 13.04), ('\nARSENAL!', 13.52), ('LIVERPOOL!', 14.08)], 1.1, .03, y=250, size=145)
say('third', 14.9, 15.7, [('*THIRD!', 14.96)], 1.2, .16, y=280, size=230, hold=.12)
mark('con'); say('two', 16.35, 17.9, [('TWO-YEAR', 16.4), ('CONTRACT.', 16.88)], .9, .06, y=260, size=150)
say('champ', 17.95, 20.3, [('SO...', 18.0), ('*CHAMPIONS', 18.8), ('*NEXT?', 19.36)], .95, .26, .22, y=260, size=150)
# 4. the rain: Hull 2-0, one win in ten, out after ten months in all, under six of the new contract
mark('hul'); say('hull', 20.75, 22.5, [('HULL.', 20.8), ('*TWO-NIL.', 21.6)], 1.05, .10, .2, y=260, size=175)
say('ten', 22.75, 25.1, [('ONE', 22.8), ('WIN...', 23.12), ('IN', 23.76), ('*TEN.', 24.08)], 1., .10, .2, y=260, size=160)
say('mths', 25.4, 28.6, [('TWO', 25.44), ('YEARS...', 25.68), ('\nLASTED', 26.56), ('SIX', 27.12), ('*MONTHS.', 27.44)], .95, .14, .16, y=205, size=128)
mark('bye'); t += .30
# 5. Pochettino, from 18 November
mark('poc'); say('inpoc', 28.85, 30.5, [('IN', 28.88), ('CAME', 29.12), ('*POCHETTINO!', 29.36)], 1.05, .08, y=260, size=155)
say('four', 30.6, 31.95, [('FOUR-NIL', 30.64), ('DOWN.', 31.12)], 1.05, .16, y=260, size=170); say('twice', 32.2, 33.3, [('*TWICE.', 32.28)], 1.1, .18, y=270, size=220)
mark('xms'); say('xmas', 33.6, 36.4, [('CHRISTMAS', 33.68), ('DAY...', 34.16), ('\nDEAD', 35.12), ('*LAST.', 35.44)], .95, .12, .2, y=205, size=128)
say('first', 36.6, 39.45, [('FIRST', 36.64), ('TIME', 36.96), ('SINCE', 37.28), ('\n*1936.', 37.6)], .9, .20, .16, y=205, size=128)
# 6. back to the frozen shot
mark('froz'); say('last', 39.9, 41.45, [('LAST', 39.92), ('MATCH', 40.24), ('OF', 40.48), ('THE', 40.6), ('*YEAR.', 40.72)], 1., .06, y=300, size=140)
say('guess', 41.5, 45.3, [('SO', 41.52), ('GUESS...', 41.68), ('\n*WHERE', 42.43), ('DO', 42.56), ('THEY', 42.64), ('FINISH', 43.08), ('\n2026?', 43.44)], 1.05, .22, y=290, size=145, hold=.2)
# 7. what happened (recorded after the match)
mark('go'); t += .5; mark('hit')
if BR == 'win': mute('sco', 1.1, [('*%s!' % MT['scorer'], .02)], size=215, y=420); mute('two2', 1.5, [('TWO', .05), ('LEAGUE', .2), ('WINS', .5), ('\nIN', .7), ('A', .8), ('*ROW!', .9)]); mute('seas', 1.5, [('FIRST', .05), ('TIME', .3), ('\nALL', .6), ('*SEASON.', .8)])
elif BR == 'draw': mute('sco', 1.0, [('THE', .02), ('*POST!', .2)], size=215, y=420); mute('two2', 1.1, [('ONE', .05), ('POINT.', .4)]); mute('seas', 1.5, [('DOES', .05), ('IT', .3), ('*MOVE', .6), ('THEM?', .9)])
else: mute('sco', .8, [('*SAVED.', .02)], size=215, y=420); mute('two2', 2.0, [('AND', .05), ('AT', .2), ('THE', .3), ('OTHER', .45), ('END...', .7), ('\n*%s!' % MT['scorer'], 1.2)], size=150); mute('seas', 1.1, [('FOR', .05), ('*SUNDERLAND.', .3)])
# 8. the lift counts the year out: from 20 (Christmas) to the real place
mark('lift'); t += .10; F = []
CT = {20: (.04, .92), 19: (.92, 1.86), 18: (1.88, 2.72), 17: (2.76, 3.72)}; NM = {20: 'TWENTY', 19: 'NINETEEN', 18: 'EIGHTEEN', 17: 'SEVENTEEN', 16: 'SIXTEEN', 15: 'FIFTEEN', 14: 'FOURTEEN'}
for n in ([17, 18, 19, 20][:PLACE - 16] if BR == 'loss' and PLACE > 16 else range(20, PLACE - 1, -1)):
    F.append([round(t, 2), n]); last = n == PLACE; h = '*' if last else ''
    if n in CT: say(f'n{n}', *CT[n], [(h + NM[n] + ('!' if last else '...'), CT[n][0] + .04)], 1.1, .05 if not last else .12, y=300, size=190, f='n2', tempo=1.15, hold=.02)
    else: mute(f'n{n}', .7, [(h + NM[n] + '!', .02)], size=200)
T['floors'] = F; mark('stop')
say('hny', 3.80, 5.12, [('*HAPPY', 3.84), ('*NEW', 4.2), ('*YEAR!', 4.5)], 1.1, .14, y=300, size=190, f='n2', tempo=1.05)
# 9. the button, and the same table
mark('btn'); t += .10; mark('press'); say('same', 45.3, 47.9, [('NEW', 45.36), ('YEAR...', 45.6), ('*SAME', 46.4), ('*TABLE?', 47.12)], 1., .16, .3, y=290, size=165)
# 10. the question for the comments, and round again
mark('ask'); say('ask', 47.95, 51.0, [('SO...', 48.0), ('WOULD', 48.96), ('*YOU', 49.36), ('\nTAKE', 49.68), ('*SIXTH', 50.0), ('NOW?', 50.48)], 1.1, 0, y=290, size=165, hold=.3); t += .35; mark('loop'); t += .42; END = t; T['end'] = [round(END, 2)]
json.dump(T, open(f'{H}/story.json', 'w')); open(f'{H}/story.js', 'w').write('// written by story.py: when everything is said and done, in film seconds\nconst MATCH = ' + json.dumps(MT) + ', ST = ' + json.dumps(T) + ';\n'); json.dump(CAP, open(f'{H}/say.json', 'w'), indent=0, ensure_ascii=False)
# ---------------------------------------------------------------- the sound round the voice: no music under words, only places and things
_th = thump
def thump(f, d): return norm(bp(nz(.07), 180, 900) * np.exp(-t_(.07) * 55)) * .75 if f < 100 else _th(f, d)
M = np.zeros((int(R * END), 2)); g_ = lambda k, i=0: T[k][i]
def bed(a, b, br, k): add(M, fade(crowd(b - a, br), .10, .20), a, k); add(M, fade(crowd(b - a, br), .10, .20), a, k * .5, -.6)
def bell(f, d=.5): x = t_(d); return norm(np.sin(6.283 * f * x) * np.exp(-x * 7) + .35 * np.sin(6.283 * f * 2.76 * x) * np.exp(-x * 13))
def wind(d): x = nz(d); s = np.linspace(0, 1, len(x)); return norm(bp(x, 250, 700) * (.6 + .4 * np.sin(6.283 * 1.1 * s * d)) + .3 * bp(nz(d), 900, 1500))
def rainy(d): x = nz(d); return norm(bp(x, 1200, 8000) + 1.2 * bp(x * (np.random.rand(len(x)) > .9985) * 9, 1500, 9000))
def flap(): return norm(bp(nz(.12), 800, 6000) * np.exp(-t_(.12) * 30)) 
def clack(): return norm(thump(210, .08)[:int(.08 * R)] + .7 * bp(nz(.08), 1500, 6000)[:int(.08 * R)] * np.exp(-t_(.08) * 60))
def boot(h, k=1): add(M, thump(62, .4), h, 1.0 * k); add(M, thump(170, .08), h, .8 * k); add(M, bp(nz(.04), 600, 6000), h, .20 * k); add(M, whoosh(.35, 1800, 500), h + .02, .30 * k)
def net(h, k=1): add(M, swish(.45), h, .55 * k); add(M, thump(90, .2), h, .3 * k)
def ping(): x = t_(.9); return norm(np.sin(6.283 * 1180 * x) * np.exp(-x * 6) + .6 * np.sin(6.283 * 2710 * x) * np.exp(-x * 9) + .4 * np.sin(6.283 * 4380 * x) * np.exp(-x * 14))
def tick(k=1): return norm(bp(nz(.03), 2500, 9000) * np.exp(-t_(.03) * 160)) * k
def heart(a, b, step=.62, k=.6):                                          # the frozen moment: a stadium clock (a heartbeat is heard as music and stops Instagram's translation)
    s = a
    while s < b: add(M, tick(), s, k * .30); s += step * 2
def boom(at, k=1, pan=0): add(M, whoosh(.45, 500, 2600), at - .45, .22 * k, pan); add(M, thump(48, .5), at, .8 * k, pan); add(M, norm(bp(nz(.9), 900, 7000) * np.exp(-t_(.9) * 5) * (nz(.9) > 1.2)), at + .03, .35 * k, pan)
hum = lambda d: norm(bp(nz(d), 150, 700) * (.8 + .2 * np.sin(6.283 * 7 * t_(d))))
ding = lambda f=1320: norm(bell(f, 1.0) + .8 * np.concatenate([np.zeros(int(.16 * R)), bell(f * .8, 1.0)])[:R])
boot(.03, 1.1); bed(0, .5, .8, .5); add(M, whoosh(.5, 2600, 200), .12, .4); heart(.7, g_('amo') - .2)
add(M, flap(), g_('amo') - .02, .6); add(M, fade(wind(g_('car') - g_('amo')), .1, .1), g_('amo'), .13); add(M, flap(), g_('mon'), 1.0); add(M, thump(60, .4), g_('mon') + .04, .8); add(M, thump(46, .6), g_('mon', 1) - .35, .5)
bed(g_('car') - .05, g_('con'), .9, .20); add(M, take('cheer_crowd')[:int(1.0 * R)], g_('third') - .02, .55)
for q in (g_('beat', 2), g_('beat', 4), g_('beat', 5)): add(M, clack(), q, .9); add(M, thump(70, .2), q, .5)
add(M, norm(bp(nz(.5), 2500, 7000) * np.abs(np.sin(6.283 * 5 * t_(.5)))), g_('two') + .25, .14)                                       # the pen
add(M, flap(), g_('champ', 3), .4)
add(M, thump(40, .9), g_('hul'), 1.0); add(M, fade(rainy(g_('poc') - g_('hul')), .05, .1), g_('hul'), .035); add(M, take('ooh_crowd')[:int(1.2 * R)], g_('hul') + .1, .3)
for q in (g_('ten'), g_('ten', 5)): add(M, clack(), q, 1.0); add(M, thump(60, .3), q, .6)
for q in range(5): add(M, swish(.12), g_('hull', 3) + .32 + q * .09, .28)
add(M, norm(bp(nz(.28), 900, 6500) * np.exp(-t_(.28) * 13)), g_('mths') + .78, .40)          # the sneeze
add(M, flap(), g_('first') + .05, .6); add(M, flap(), g_('first', 5), .9); add(M, clack(), g_('first', 5) + .03, .4)
add(M, steps(.7, 3.2), g_('bye') - .30, .08)
bed(g_('poc'), g_('four'), .5, .08)
for q in (g_('four'), g_('twice')): add(M, clack(), q, 1.0); add(M, thump(52, .4), q, .9); add(M, take('ooh_crowd')[:int(.8 * R)], q + .05, .35)
add(M, thump(40, .8), g_('xmas', 5), 1.1); add(M, clack(), g_('xmas', 5), .9)
add(M, whoosh(.4, 400, 2600), g_('froz') - .36, .4); heart(g_('froz') + .1, g_('go'), .56, .7)
h = g_('hit')
if BR == 'win': net(h, 1.1); add(M, take('cheer_crowd')[:int(2.8 * R)], h, .95); bed(h, g_('lift') - .1, 1., .5)
elif BR == 'draw': add(M, ping(), h, .8, -.3); add(M, take('ooh_crowd')[:int(1.6 * R)], h + .05, .8); bed(h, g_('lift') - .1, .5, .25)
else: add(M, thump(110, .2), h, .9); add(M, take('ooh_crowd')[:int(1.2 * R)], h + .05, .6); boot(g_('two2', 7) - .3, 1); net(g_('two2', 7)); bed(g_('two2', 7), g_('lift') - .1, .8, .18)
for i, (q, n) in enumerate(F): add(M, clack(), q, .55); add(M, tick(), q + .35, .15)
if BR != 'loss':
    for i in range(4 if BR == 'win' else 1): boom(g_('stop') + .06 + i * .32, .55 if BR == 'win' else .3, (-1) ** i * .5)
bed(g_('stop'), g_('btn'), .9, .16 if BR != 'loss' else .06)
add(M, clack(), g_('press'), 1.1); add(M, thump(56, .5), g_('press'), 1.0); add(M, whoosh(.4, 2200, 300), g_('press') + .04, .2)
for i in range(8): add(M, tick(), g_('same') + .3 + i * .07, .22)
add(M, clack(), g_('same', 5), 1.0); add(M, thump(48, .5), g_('same', 5), .8)
add(M, thump(50, .5), g_('ask'), .8); add(M, fade(wind(1.6), .1, .3), g_('ask'), .08, -.7); [boom(g_('ask') + .6 + i * .55, .3, .7) for i in range(3)]; add(M, whoosh(.40, 300, 1700), END - .42, .35)
finish(out, M, S, [(0, 0), (g_('amo'), -1), (g_('mon'), -3), (g_('car'), 0), (g_('con'), -3), (g_('hul'), -1), (g_('poc'), -1), (g_('xms'), -4), (g_('froz'), -3), (h - .02, -3), (h, 0), (g_('lift'), -1), (g_('stop'), 0), (g_('btn'), -3), (g_('ask'), -1), (END, 0)]); print(round(END, 2), json.dumps(T))
