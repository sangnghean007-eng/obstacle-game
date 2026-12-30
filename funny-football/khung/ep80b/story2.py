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
    global t; x, at = squeeze(voice(f'{H}/../ep80/vo/{f}.mp3', a, b, tempo), keep); T[name] = [round(t, 2), round(t + len(x) / R, 2)]; S.append((x, t, k)); d = len(x) / R
    W = [[w, round(at[min(len(at) - 1, max(0, int((s - a) / tempo * 100)))], 2)] for w, s in words]; W[0][1] = min(W[0][1], .05)
    CAP.append(dict(who='narrator', scene='h1', at=round(t, 2), a=0, b=round(d, 2), words=W, y=y, size=size, hold=hold)); T[name] += [round(t + s, 2) for _, s in W]; t += d + gap
def mute(name, d, words, **q):                                            # a line that is recorded after the match: words on screen, no voice yet
    global t; T[name] = [round(t, 2), round(t + d, 2)] + [round(t + s, 2) for _, s in words]; CAP.append(dict(who='narrator', scene='h1', at=round(t, 2), a=0, b=d, words=[list(w) for w in words], y=q.get('y', 300), size=q.get('size', 170), hold=.1)); t += d + q.get('gap', .1)
mark = lambda k, d=0.: T.__setitem__(k, [round(t + d, 2)])
# BẢN SAU TRẬN: MU 2-0 Sunderland, hạng 15. Mốc T[...] dùng cho rap.py
say('six', .02, 2.8, [('REMEMBER', .08), ('WHEN', .56), ('\nMAN', .84), ('UNITED', 1.04), ('WERE', 1.6), ('\n*SIXTH...', 1.92)], 1.1, .04, y=1190, size=158)
say('sack', 2.82, 4.4, [('AND', 2.85), ('*SACKED', 3.04), ('\nTHE', 3.44), ('MANAGER?!', 3.6)], 1.15, .22, y=195, size=150)
mark('did'); say('did', 1.50, 2.75, [('DID', 1.52), ('IT', 1.76), ('*WORK?', 1.92)], 1.1, .16, y=290, size=210, f='did', tempo=1.0)
say('third', 14.9, 15.7, [('*THIRD!', 14.96)], 1.2, .42, y=1420, size=230, hold=.25)
mark('xms'); say('dead', 35.06, 36.4, [('DEAD', 35.12), ('*LAST.', 35.44)], 1.05, .42, .16, y=280, size=200, hold=.25)
mark('m1'); say('last', 39.9, 41.45, [('LAST', 39.92), ('MATCH', 40.24), ('\nOF', 40.48), ('THE', 40.6), ('*YEAR.', 40.72)], 1.05, .16, y=300, size=160, tempo=1.08)
mark('m2'); say('two', 0, .78, [('TWO', .04), ('*MINUTES.', .30)], 1.1, .12, y=1130, size=180, f='tran', tempo=1.05)
mark('kick'); t += .34; mark('g1'); t += .10; say('rash', 1.06, 1.98, [('*RASHFORD!', 1.12)], 1.2, .95, y=300, size=205, f='tran', tempo=1.0, hold=.5)
mark('pen'); t += .12; say('pen_', 1.90, 2.88, [('*PENALTY!', 1.94)], 1.2, .45, y=300, size=215, f='tran', tempo=1.0, hold=.3)
mark('cho'); t += .12; say('hai', .12, 1.24, [('*2-0?', .16)], 1.15, .0, y=300, size=240, f='them2', tempo=1.0, hold=.15); t = max(t, T['cho'][0] + 1.25); mark('chan'); t += .55; mark('sv')
t += .08; say('saved', 2.84, 3.80, [('*SAVED?!', 2.90)], 1.2, .30, y=290, size=230, f='tran', tempo=1.0, hold=.2)
mark('om'); t += .10; say('guess', 3.96, 4.76, [('GUESS', 4.02), ('*WHO?', 4.40)], 1.15, .10, y=290, size=210, f='tran', tempo=1.0, hold=.3)
mark('m3'); t += .12; say('mai', 1.40, 2.72, [('MAINOO', 1.44), ('WINS', 2.0), ('*IT!', 2.24)], 1.1, .0, y=300, size=170, f='them2', tempo=1.08); t = T['m3'][0] + 1.0; mark('cua'); t += .55; mark('g2'); t += .10; say('bruno', 4.82, 5.84, [('*BRUNO!', 4.90)], 1.25, .25, y=300, size=240, f='tran', tempo=1.0, hold=.5)
mark('truot'); t += .02; say('cao', 2.92, 5.2, [('SO...', 2.96), ('HOW', 3.8), ('*HIGH', 4.0), ('\nDOES', 4.16), ('THAT', 4.32), ('TAKE', 4.6), ('THEM?', 4.84)], 1.1, .04, y=1450, size=130, f='them2', tempo=1.08, keep=.25, hold=.05); e_ = max(t, T['truot'][0] + 2.0); t = T['truot'][0] + 1.15; mark('dau'); t = e_
mark('lift'); t += .06; F = []
CT = {20: (.04, .92), 19: (.92, 1.86), 18: (1.88, 2.72), 17: (2.76, 3.72), 16: (5.82, 6.84), 15: (6.88, 7.90)}
for n in range(20, 14, -1):
    F.append([round(t, 2), n]); a = t; f = 'n2' if n > 16 else 'tran'; hh = {20: .40, 19: .40, 18: .40, 17: .46, 16: .50, 15: .70}[n]
    x = voice(f'{H}/../ep80/vo/{f}.mp3', *CT[n], 1.25 if n > 15 else 1.05); x = fade(x[:int((hh + .10) * R)] if n > 15 else x, .004, .05); S.append((x, t, 1.0 if n > 15 else 1.2)); t += hh
T['floors'] = F; mark('stop')
say('hny', 3.80, 5.12, [('*HAPPY', 3.84), ('*NEW', 4.2), ('\n*YEAR!', 4.5)], 1.1, .75, y=290, size=190, f='n2', tempo=1.05, hold=.5)
mark('ask'); say('ask', 47.95, 51.0, [('SO...', 48.0), ('WOULD', 48.96), ('*YOU', 49.36), ('\nTAKE', 49.68), ('*SIXTH', 50.0), ('NOW?', 50.48)], 1.1, .0, y=290, size=165, hold=.3); t += .22; END = t; T['end'] = [round(END, 2)]
json.dump(T, open(f'{H}/story2.json', 'w')); open('/dev/null', 'w').write('// written by story.py: when everything is said and done, in film seconds\nconst MATCH = ' + json.dumps(MT) + ', ST = ' + json.dumps(T) + ';\n'); json.dump(CAP, open(f'{H}/say2.json', 'w'), indent=0, ensure_ascii=False)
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
def boot(h, k=1): add(M, slap(), h, .75 * k); add(M, slap(.03, 1500, 8000), h, .25 * k); add(M, whoosh(.25, 2600, 900), h + .02, .06 * k)   # dry leather: a round thump is heard as a drum
def net(h, k=1): add(M, bp(nz(.16), 1800, 7000) * np.exp(-t_(.16) * 22), h, .05 * k)
def ping(): x = t_(.9); return norm(np.sin(6.283 * 1180 * x) * np.exp(-x * 6) + .6 * np.sin(6.283 * 2710 * x) * np.exp(-x * 9) + .4 * np.sin(6.283 * 4380 * x) * np.exp(-x * 14))
def tick(k=1): return norm(bp(nz(.03), 2500, 9000) * np.exp(-t_(.03) * 160)) * k
def heart(a, b, step=.62, k=.6):                                          # the frozen moment: a stadium clock (a heartbeat is heard as music and stops Instagram's translation)
    s = a
    while s < b: add(M, tick(), s, k * .30); s += step * 2
def boom(at, k=1, pan=0): add(M, whoosh(.45, 500, 2600), at - .45, .22 * k, pan); add(M, thump(48, .5), at, .3 * k, pan); add(M, norm(bp(nz(.9), 900, 7000) * np.exp(-t_(.9) * 5) * (nz(.9) > 1.2)), at + .03, .35 * k, pan)
hum = lambda d: norm(bp(nz(d), 150, 700) * (.8 + .2 * np.sin(6.283 * 7 * t_(d))))
ding = lambda f=1320: norm(bell(f, 1.0) + .8 * np.concatenate([np.zeros(int(.16 * R)), bell(f * .8, 1.0)])[:R])
boot(.03, 1.0); bed(0, g_('sack', 3), .7, .30); add(M, whoosh(.4, 300, 1600), .15, .3)
add(M, clack(), g_('sack', 3) + .05, .8); add(M, bp(nz(.12), 600, 4000) * np.exp(-t_(.12) * 25), g_('sack', 4), .7)
add(M, take('cheer_crowd')[:int(.9 * R)], g_('third') + .05, .28); add(M, wind(1.3), g_('xms'), .16); add(M, flap(), g_('dead', 3) + .1, .6)
bed(g_('m1'), g_('g1'), .8, .30); add(M, steps(1.4, 6.5), g_('m1'), .04); boot(g_('m2') + .30, .8); boot(g_('kick') + .12, 1.2); add(M, whoosh(.30, 3000, 900), g_('kick') + .15, .12)
h = g_('g1'); net(h, 1.2); add(M, slap(.08, 250, 1600), h, .7); add(M, fade(take('cheer_crowd')[:int(2.2 * R)], .02, .4), h, .75); bed(h, g_('pen'), 1., .3)
add(M, slap(.07, 300, 2200), g_('pen'), .8)
wh = lambda d: norm(np.sin(6.283 * (2750 * t_(d) + 14 * np.sin(6.283 * 32 * t_(d)))) * np.minimum(1, (d - t_(d)) * 30))
add(M, wh(.22), g_('pen') + .02, .06, .3); add(M, take('ooh_crowd')[:int(.9 * R)], g_('pen') + .1, .30)
boot(g_('chan') + .28, 1.2); add(M, slap(.09, 180, 1500), g_('sv'), 1.2); add(M, slap(.12, 120, 900), g_('sv') + .28, .7); add(M, take('ooh_crowd')[:int(1.4 * R)], g_('sv') + .03, .9)
bed(g_('m3'), g_('g2'), .9, .34); add(M, steps(1.0, 7), g_('m3'), .04); boot(g_('m3') + .30, .7); boot(g_('cua') + .10, 1.2); add(M, whoosh(.45, 3000, 700), g_('cua') + .12, .12)
h = g_('g2'); net(h, 1.7); add(M, slap(.08, 250, 1600), h, .7); add(M, fade(take('cheer_crowd')[:int(3.3 * R)], .02, .5), h, 1.0); bed(h, g_('lift'), 1., .55); add(M, fade(norm(bp(nz(.7), 700, 4000)), .04, .5), g_('truot') + .05, .22)
for q, n in F: add(M, slap(.06, 400, 3000), q, .12)
for i, q in enumerate((.0, .32, .62, .95, 1.3, 1.65)): add(M, slap(.16, 90, 900), g_('stop') + q, .3, (-1) ** i * .5); add(M, norm(bp(nz(.5), 1500, 8000) * np.exp(-t_(.5) * 8) * (nz(.5) > .9)), g_('stop') + q + .04, .35, (-1) ** i * .5)
add(M, fade(take('cheer_crowd')[:int(1.9 * R)], .02, .4), g_('stop'), .30)
add(M, rainy(END - g_('ask')), g_('ask'), .055); add(M, slap(.08, 250, 1800), g_('ask') + .02, .7)
for q in (.55, 1.25, 1.95): add(M, bp(nz(.16), 500, 3500) * np.exp(-t_(.16) * 18), g_('ask') + q, .22)
finish(out, M, S, [(0, -2), (g_('did'), -4), (g_('third') - .02, 0), (g_('xms'), -4), (g_('m1'), -2), (g_('g1') - .02, -3), (g_('g1'), 0), (g_('pen'), -1), (g_('cho'), -8), (g_('sv') - .02, -8), (g_('sv'), 0), (g_('m3'), -2), (g_('g2') - .02, -2), (g_('g2'), 0), (g_('lift'), -3), (g_('stop'), 0), (g_('ask'), -4), (END, -3)]); print(round(END, 2), json.dumps(T))
