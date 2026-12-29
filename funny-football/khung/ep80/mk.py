# film.js = the helpers kept from Ep77 (film77.js, unchanged) + film80.js (this episode)
s = open('film77.js').read().split('\n'); g = lambda a, b=None: s[a - 1:(b or a)]
keep = ["// Ep80, Manchester United v Sunderland, 30 December 2026. Made by mk.py from film77.js (helpers) and film80.js (scenes): edit film80.js.", "BACK = 'trafford.jpg';"] + g(4) + ["const AT0 = AT80, NXT = Object.keys(AT0), LENS = k => fr(AT0[NXT[NXT.indexOf(k) + 1]] - AT0[k]), when = (k, q, i = 0) => ST[q][i] - AT0[k];"] + g(8, 24) + g(27, 35) + g(67, 72 + 9) + [l.replace("'17TH'", 'lab').replace("'OUT OF 20'", 'sub').replace('(x, y, s, r, drop) =>', '(x, y, s, r, drop, lab, sub) =>') for l in g(51, 55)] + g(84, 89) + g(111, 112)
t = '\n'.join(keep).replace("const AT0 = AT80,", open('at80.js').read().strip() + "\nconst AT0 = AT80,")
t = t.replace("'FOREST', 150", "'SUNDERLAND', 150").replace("const FLAT2 = [", "const FLAT2 = [...NEW80, ")
open('film.js', 'w').write(t + '\n' + open('film80.js').read())
