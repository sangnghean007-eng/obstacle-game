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
say('six', .02, 2.8, [('REMEMBER', .08), ('WHEN', .56), ('\nMAN', .84), ('UNITED', 1.04), ('WERE', 1.6), ('\n*SIXTH...', 1.92)], 1.1, .04, y=345, size=158)
say('sack', 2.82, 4.4, [('AND', 2.85), ('*SACKED', 3.04), ('\nTHE', 3.44), ('MANAGER?!', 3.6)], 1.15, .16, y=300, size=175)
mark('did'); say('did', 1.50, 2.75, [('DID', 1.52), ('IT', 1.76), ('*WORK?', 1.92)], 1.1, .12, y=300, size=210, f='did', tempo=1.0)
# 2. Carrick: three real goals, then third
say('beat', 12.8, 14.88, [('BEAT', 12.88), ('CITY!', 13.04), ('\nARSENAL!', 13.52), ('\nLIVERPOOL!', 14.08)], 1.1, .03, y=250, size=145, tempo=1.0)
say('third', 14.9, 15.7, [('*THIRD!', 14.96)], 1.2, .08, y=280, size=230, hold=.08)
# 3. a new season: Hull
mark('hul'); t += .72; say('hull', 20.75, 22.5, [('HULL.', 20.8), ('*TWO-NIL.', 21.6)], 1.05, .10, .10, y=260, size=175)
# 4. Pochettino
mark('poc'); t += .12; say('inpoc', 28.85, 30.5, [('IN', 28.88), ('CAME', 29.12), ('*POCHETTINO!', 29.36)], 1.05, .04, y=260, size=155)
say('four', 30.6, 31.95, [('FOUR-NIL', 30.64), ('DOWN.', 31.12)], 1.05, .10, y=260, size=170); say('twice', 32.2, 33.3, [('*TWICE.', 32.28)], 1.1, .10, y=270, size=220)
mark('xms'); say('dead', 35.06, 36.4, [('DEAD', 35.12), ('*LAST.', 35.44)], 1.05, .22, .16, y=270, size=200)
# 5. the last match: one real chance, then the goal (both recorded after the match)
mark('froz'); say('last', 39.9, 41.45, [('LAST', 39.92), ('MATCH', 40.24), ('OF', 40.48), ('THE', 40.6), ('*YEAR.', 40.72)], 1., .06, y=345, size=140, tempo=1.08)
T['shot'] = [round(T['froz'][0] + .60, 2)]; mark('ch'); mute('chance', 1.30, [('*%s' % MT.get('chance', 'SAVED!'), .04), ('\n%s' % MT.get('chance2', 'LAMMENS!'), .50)], size=175, y=345, gap=.05)
mark('go'); t += .75; mark('hit')
if BR == 'win': mute('sco', 1.1, [('*%s!' % MT['scorer'], .02)], size=205, y=350, gap=0); mark('two2'); t += .75; T['two2'].append(round(t, 2))
elif BR == 'draw': mute('sco', 1.0, [('THE', .02), ('*POST!', .2)], size=205, y=350); mute('two2', 1.1, [('ONE', .05), ('POINT.', .4)])
else: mute('sco', 1.4, [('*%s!' % MT['scorer'], .02)], size=205, y=350); mute('two2', 1.1, [('FOR', .05), ('*SUNDERLAND.', .3)])
# 6. the lift counts the year out: from 20 (Christmas) to the real place, and the fireworks go off as it stops
mark('lift'); t += .06; F = []
CT = {20: (.04, .92), 19: (.92, 1.86), 18: (1.88, 2.72), 17: (2.76, 3.72)}; NM = {20: 'TWENTY', 19: 'NINETEEN', 18: 'EIGHTEEN', 17: 'SEVENTEEN', 16: 'SIXTEEN', 15: 'FIFTEEN', 14: 'FOURTEEN'}
for n in ([17, 18, 19, 20][:PLACE - 16] if BR == 'loss' and PLACE > 16 else range(20, PLACE - 1, -1)):
    F.append([round(t, 2), n]); last = n == PLACE; h = '*' if last else ''
    if n == 20: a = t; say('n20', *CT[20], [('TWENTY...', .08)], 1.0, 0, .06, f='n2', tempo=1.1); CAP.pop(); t = a       # one shout, the numbers run under it
    t += .42 if last else .35
T['floors'] = F; mark('stop')
say('hny', 3.80, 5.12, [('*HAPPY', 3.84), ('*NEW', 4.2), ('*YEAR!', 4.5)], 1.1, .12, y=300, size=190, f='n2', tempo=1.1)
# 7. the question for the comments, and round again
mark('ask'); say('ask', 47.95, 51.0, [('SO...', 48.0), ('WOULD', 48.96), ('*YOU', 49.36), ('\nTAKE', 49.68), ('*SIXTH', 50.0), ('NOW?', 50.48)], 1.1, 0, y=290, size=165, hold=.3); t += .30; mark('loop'); t += 0; END = t; T['end'] = [round(END, 2)]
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
def clack(): return norm(bp(nz(.06), 900, 6000) * np.exp(-t_(.06) * 110))
def slap(d=.05, a=500, b=4500): return norm(bp(nz(d), a, b) * np.exp(-t_(d) * 90))
def boot(h, k=1): add(M, slap(), h, .75 * k); add(M, slap(.03, 1500, 8000), h, .25 * k); add(M, whoosh(.25, 2600, 900), h + .02, .16 * k)   # dry leather: a round thump is heard as a drum
def net(h, k=1): add(M, bp(nz(.16), 1800, 7000) * np.exp(-t_(.16) * 22), h, .05 * k)
def ping(): x = t_(.9); return norm(np.sin(6.283 * 1180 * x) * np.exp(-x * 6) + .6 * np.sin(6.283 * 2710 * x) * np.exp(-x * 9) + .4 * np.sin(6.283 * 4380 * x) * np.exp(-x * 14))
def tick(k=1): return norm(bp(nz(.03), 2500, 9000) * np.exp(-t_(.03) * 160)) * k
def heart(a, b, step=.62, k=.6):                                          # the frozen moment: a stadium clock (a heartbeat is heard as music and stops Instagram's translation)
    s = a
    while s < b: add(M, tick(), s, k * .30); s += step * 2
def boom(at, k=1, pan=0): add(M, whoosh(.45, 500, 2600), at - .45, .22 * k, pan); add(M, thump(48, .5), at, .8 * k, pan); add(M, norm(bp(nz(.9), 900, 7000) * np.exp(-t_(.9) * 5) * (nz(.9) > 1.2)), at + .03, .35 * k, pan)
hum = lambda d: norm(bp(nz(d), 150, 700) * (.8 + .2 * np.sin(6.283 * 7 * t_(d))))
ding = lambda f=1320: norm(bell(f, 1.0) + .8 * np.concatenate([np.zeros(int(.16 * R)), bell(f * .8, 1.0)])[:R])
boot(.03, 1.1); bed(0, .5, .8, .5); add(M, whoosh(.5, 2600, 200), .12, .4); heart(.7, g_('sack') - .2)
add(M, clack(), g_('sack', 3) + .02, .9); add(M, flap(), g_('sack', 3) + .05, .8); add(M, flap(), g_('did') - .35, .5)
for i, q in enumerate((g_('beat') - .02, g_('beat', 4) - .06, g_('beat', 5) - .06)): boot(q, .9); net(q + .36, .7); add(M, take('ooh_crowd')[int(.05 * R):int(.30 * R)], q + .36, .05)
add(M, take('cheer_crowd')[:int(.8 * R)], g_('third') + .30, .16)
add(M, clack(), g_('hul'), .4); boot(g_('hull') - .10, .8); add(M, slap(.06, 400, 2500), g_('hull', 3) - .06, .9); net(g_('hull', 3) + .22, .8); add(M, take('ooh_crowd')[:int(.5 * R)], g_('hull', 3) + .22, .10)
add(M, steps(1.3, 3.4), g_('poc') + .05, .10)
for q in (g_('four'), g_('twice')): boot(q + .02, .9); net(q + .30, .8); add(M, take('ooh_crowd')[:int(.4 * R)], q + .34, .07)
add(M, slap(.07, 400, 3000), g_('dead', 3), .9); add(M, clack(), g_('dead', 3), .8); add(M, bp(nz(.10), 500, 2500) * np.exp(-t_(.10) * 40), g_('dead', 3) + .42, .35)
# nothing at all under the last-match line: any bed or click here is heard as music
boot(g_('shot'), 1.); add(M, slap(.06, 300, 2200), g_('chance', 2) - .04, 1.); add(M, take('ooh_crowd')[:int(1.1 * R)], g_('chance', 2) + .05, .11)
h = g_('hit'); boot(h - .45, 1.1)
if BR == 'win': net(h, 1.1); add(M, take('cheer_crowd')[:int(2.4 * R)], h, .95); bed(h, g_('lift') - .1, 1., .4)
elif BR == 'draw': add(M, ping(), h, .8, -.3); add(M, take('ooh_crowd')[:int(1.4 * R)], h + .05, .8)
else: net(h, 1.); add(M, take('ooh_crowd')[:int(1.4 * R)], h + .05, .6)
for i, (q, n) in enumerate(F): add(M, clack(), q, .16)
for q in np.arange(g_('lift') + .1, g_('stop') - .05, .21): add(M, clack(), q, .05)      # the lift rattles, so no dead silence before the stop
for i, q in enumerate((.02, .55, .93)): add(M, norm(bp(nz(.5), 1500, 8000) * np.exp(-t_(.5) * 9) * (nz(.5) > 1.0)), g_('stop') + q, .22, (-1) ** i * .5)      # fireworks far away: crackle only
add(M, thump(180, .1), g_('ask'), .8); add(M, whoosh(.40, 300, 1700), END - .42, .10)
finish(out, M, S, [(0, 0), (g_('did'), -2), (g_('beat'), 0), (g_('hul'), -1), (g_('xms'), -3), (g_('froz'), -2), (h - .02, -2), (h, 0), (g_('ask'), -1), (END, 0)]); print(round(END, 2), json.dumps(T))
