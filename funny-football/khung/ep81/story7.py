# python3 story.py out.wav      the sound of the whole film; the voice sets the clock. Times go to story81.js (WT), the words on screen to say.json
import sys, json, os, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../audio')); from lib import *
out = sys.argv[1]; S, T, CAP = [], {}, []; t = .06; VO = f'{H}/vo/v.mp3'; W0 = json.load(open(f'{H}/vo/v.json')) if os.path.exists(f'{H}/vo/v.json') else {}
def squeeze(x, keep):
    n = int(.01 * R); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x), n)]); on = e > e.max() * .05; o, run, at = [], 0, []
    for i, v in enumerate(on): run = 0 if v else run + 1; at.append(len(o) * .01); (v or run <= keep * 100) and o.append(x[i * n:(i + 1) * n])
    return fade(np.concatenate(o), .004, .02), at + [len(o) * .01]
def say(name, words, k=1., gap=.10, keep=.07, tempo=1.27, y=265, size=150, hold=.10, d=1., show=None):
    """words on screen; times come from vo/v.json {name: [start, end, word, word ...]}; before the voice exists d seconds are guessed"""
    global t
    if name in W0: a, b, *q = W0[name]; x, at = squeeze(voice(VO, a, b, tempo), keep); S.append((x, t, k)); d = len(x) / R; W = [[w, round(at[min(len(at) - 1, max(0, int((s - a) / tempo * 100)))], 2)] for w, s in zip(words, q)]; W[0][1] = min(W[0][1], .05); W = [[w, h] for (w, _), h in zip(W, show)] if show else W
    else: W = [[w, round(.04 + d * .85 * i / max(1, len(words)), 2)] for i, w in enumerate(words)]
    T[name] = [round(t, 2), round(t + d, 2)] + [round(t + s, 2) for _, s in W]; CAP.append(dict(who='narrator', scene='h', at=round(t, 2), a=0, b=round(d, 2), words=W, y=y, size=size, hold=hold, mid=1)); t += d + gap
mark = lambda k, d=0.: T.__setitem__(k, [round(t + d, 2)])
say('who', ['WHO', 'DO', '*YOU', 'THINK', '\nIS', '*BETTER?'], y=215, size=135, gap=0.); say('who2', ['MAN', 'UNITED...', '\nOR', '*SUNDERLAND?'], y=215, size=135, gap=.05)
mark('r1'); say('go', ['*GOALS!'], size=200, gap=.04); say('gon', ['TWENTY-THREE...', '\nTO', 'SIXTEEN.'], size=140, gap=.04); say('gow', ['*UNITED!'], size=200, gap=.10)
mark('r2'); say('let', ['GOALS', '*LET', '*IN?'], size=180, gap=.12); say('len', ['*THIRTY-FIVE!'], size=170, gap=.05); mark('r2b'); say('ltw', ['SUNDERLAND,', '\nTWENTY-FIVE.'], size=150, gap=.05); say('one', ['ONE', '*ALL.'], size=190, gap=.12)
mark('r3'); say('cl', ['CLEAN', 'SHEETS!'], size=180, gap=.04); say('six', ['SUNDERLAND,', '*SIX!'], size=165, gap=.12); mark('r3b'); say('uone', ['UNITED...', '*ONE.'], size=180, gap=.05); say('sun', ['AND', 'IT', 'TOOK', 'TILL', '\n*SUNDAY!'], size=155, gap=.12)
mark('r4'); say('top', ['TOP', 'SCORER!'], size=180, gap=.04); say('bru', ['BRUNO,', '*SEVEN!'], size=175, gap=.06); mark('r4b'); say('thr', ['THEIR', 'BEST?', '\nTHREE', 'MEN...', 'ON', '*THREE.'], size=150, gap=.05); say('tw', ['TWO', '*ALL!'], size=190, gap=.12)
mark('r5'); say('hi', ['SO', "WHO'S", '*HIGHER', '\nIN', 'THE', 'TABLE?'], size=150, gap=.22); say('sev', ['UNITED:', '\nSEVENTEENTH.'], size=150, gap=.10); say('fif', ['SUNDERLAND...', '\n*FIFTEENTH!'], size=150, gap=.14)
mark('r6'); say('last', ['LAST', 'WIN', 'AT', '\nOLD', 'TRAFFORD?'], size=155, gap=.08); say('usun', ['UNITED:', '*SUNDAY!'], size=165, gap=.08); mark('r6b'); say('y14', ['SUNDERLAND...', '\nTWENTY', '*FOURTEEN!'], size=145, gap=.05); say('all', ['*THREE', '*ALL!'], size=210, gap=.10)
mark('ask'); say('q', ['SO...', 'WHO', 'WINS', '\n*THIS', '*ONE?'], size=175, gap=.35, hold=.4); END = t; mark('end')
json.dump(T, open(f'{H}/story.json', 'w')); open(f'{H}/story81.js', 'w').write('// written by story.py\nconst WT = ' + json.dumps(T) + ';\n'); json.dump(CAP, open(f'{H}/say.json', 'w'), indent=0, ensure_ascii=False)
exec(open(f'{H}/snd.py').read()) if S and os.path.exists(f'{H}/snd.py') else finish(out, np.zeros((int(R * END), 2)), S or [(np.zeros(100), 0, 1)], [(0, 0), (END, 0)]); print(round(END, 2))
