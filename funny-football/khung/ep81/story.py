# python3 story.py out.wav      the sound of the whole film; the voice sets the clock. Times go to story81.js (WT), the words on screen to say.json
import sys, json, os, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../audio')); from lib import *
out = sys.argv[1]; S, T, CAP = [], {}, []; t = .06; VO = f'{H}/vo/v.mp3'; W0 = json.load(open(f'{H}/vo/v.json')) if os.path.exists(f'{H}/vo/v.json') else {}
def squeeze(x, keep):
    n = int(.01 * R); e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x), n)]); on = e > e.max() * .035; o, run, at = [], 0, []
    for i, v in enumerate(on): run = 0 if v else run + 1; at.append(len(o) * .01); (v or run <= keep * 100) and o.append(x[i * n:(i + 1) * n])
    return fade(np.concatenate(o), .004, .02), at + [len(o) * .01]
def say(name, words, k=1., gap=.10, keep=.12, tempo=1.06, y=265, size=150, hold=.10, d=1.):
    """words on screen; times come from vo/v.json {name: [start, end, word, word ...]}; before the voice exists d seconds are guessed"""
    global t
    if name in W0: a, b, *q = W0[name]; x, at = squeeze(voice(VO, a, b, tempo), keep); S.append((x, t, k)); d = len(x) / R; W = [[w, round(at[min(len(at) - 1, max(0, int((s - a) / tempo * 100)))], 2)] for w, s in zip(words, q)]; W[0][1] = min(W[0][1], .05)
    else: W = [[w, round(.04 + d * .85 * i / max(1, len(words)), 2)] for i, w in enumerate(words)]
    T[name] = [round(t, 2), round(t + d, 2)] + [round(t + s, 2) for _, s in W]; CAP.append(dict(who='narrator', scene='h', at=round(t, 2), a=0, b=round(d, 2), words=W, y=y, size=size, hold=hold)); t += d + gap
mark = lambda k, d=0.: T.__setitem__(k, [round(t + d, 2)])
say('who', ["WHO'S", '*BETTER', 'THIS', 'SEASON?'], d=1.3, gap=.05, size=165); say('two', ['MAN', 'UNITED...', '\nOR', '*SUNDERLAND?'], d=1.5, gap=.10)
mark('r1'); say('go', ['*GOALS!'], d=.6, size=200); say('gon', ['TWENTY-THREE...', '\nTO', 'SIXTEEN.'], d=1.3, size=140); say('gow', ['*UNITED!'], d=.5, gap=.16, size=200)
mark('r2'); say('let', ['GOALS', '*LET', '*IN?'], d=1.0, size=180, gap=.12); say('len', ['*THIRTY-FIVE!'], d=.9, size=170); mark('r2b'); say('one', ['ONE', 'ALL.'], d=.6, gap=.14, size=190)
mark('r3'); say('cl', ['CLEAN', 'SHEETS!'], d=.8, size=180); say('six', ['SUNDERLAND,', '*SIX.'], d=1.1, size=165); mark('r3b'); say('uone', ['UNITED...', '*ONE.'], d=1.1, size=180); say('sun', ['AND', 'THAT', 'WAS', '*SUNDAY.'], d=1.0, gap=.16, size=160)
mark('r4'); say('top', ['TOP', 'SCORER!'], d=.8, size=180); say('bru', ['BRUNO,', '*SEVEN.'], d=1.0, size=175); say('thr', ['THEIR', 'BEST', 'MAN?', '\n*THREE.'], d=1.1, size=160); say('tw', ['TWO', 'ALL!'], d=.6, gap=.14, size=190)
mark('r5'); say('hi', ['SO', "WHO'S", '*HIGHER', '\nIN', 'THE', 'TABLE?'], d=1.2, gap=.14, size=150); say('sev', ['UNITED:', 'SEVENTEENTH.'], d=1.3, size=140); say('fif', ['SUNDERLAND...', '\n*FIFTEENTH!'], d=1.4, gap=.14, size=145)
mark('r6'); say('last', ['LAST', 'SUNDERLAND', 'WIN', '\nAT', 'OLD', 'TRAFFORD?'], d=1.6, gap=.12, size=140); say('y14', ['TWENTY', '*FOURTEEN.'], d=1.0, size=165); mark('fin'); say('all', ['*THREE', '*ALL!'], d=.7, gap=.10, size=210)
mark('ask'); say('q', ['SO...', 'WHO', 'WINS', '\n*THIS', '*ONE?'], d=1.7, gap=.25, size=175, hold=.3); END = t; mark('end')
json.dump(T, open(f'{H}/story.json', 'w')); open(f'{H}/story81.js', 'w').write('// written by story.py\nconst WT = ' + json.dumps(T) + ';\n'); json.dump(CAP, open(f'{H}/say.json', 'w'), indent=0, ensure_ascii=False)
exec(open(f'{H}/snd.py').read()) if S and os.path.exists(f'{H}/snd.py') else finish(out, np.zeros((int(R * END), 2)), S or [(np.zeros(100), 0, 1)], [(0, 0), (END, 0)]); print(round(END, 2))
