# the sound round the voice: no music, only feet, kicks, cloth, clicks and the crowd (read by story.py)
M = np.zeros((int(R * END), 2)); g_ = lambda k, i=0: T[k][i]
def slap(d=.05, a=500, b=4500): return norm(bp(nz(d), a, b) * np.exp(-t_(d) * 90))
def clack(): return norm(bp(nz(.06), 900, 6000) * np.exp(-t_(.06) * 110))
def flap(): return norm(bp(nz(.12), 800, 6000) * np.exp(-t_(.12) * 30))
def net(h, k=1): add(M, bp(nz(.16), 1800, 7000) * np.exp(-t_(.16) * 22), h, .05 * k)
def run(a, b, k=.16, st=.215):                                            # two men on wet grass: each their own beat
    for off, r, p in ((0, st, -.25), (.09, st * 1.04, .25)):
        for q in np.arange(a + off, b - .03, r): add(M, slap(.05, 300, 2600), q, k * (.8 + .4 * np.random.rand()), p)
def num(q, k=.5): add(M, clack(), q, k)                                    # a number lands on the board
def cr(a, b, k): add(M, fade(crowd(b - a, .7), .10, .20), a, k)
np.random.seed(4)
run(0, g_('r2')); run(g_('r2b'), g_('r3')); run(g_('r4'), g_('r5')); run(g_('r6'), END); add(M, whoosh(.35, 2600, 300), .0, .3)
num(g_('gon', 2)); num(g_('gon', 4)); add(M, take('cheer_crowd')[:int(.7 * R)], g_('gow') + .05, .14); add(M, slap(.08, 300, 2500), g_('gow', 2), .8)
b = g_('len', 2); add(M, slap(.06, 400, 3000), b - .30, 1.); net(b + .02, 1.); add(M, take('ooh_crowd')[:int(.6 * R)], b + .05, .12); num(b, .7)
for i in range(17): add(M, slap(.05, 250, 1800), b + .06 + i * .035 + .66, .22 * np.random.rand() + .08, np.random.rand() - .5)
num(g_('one', 2), .8); s = g_('six', 2) + .08; add(M, slap(.07, 400, 3000), s - .34, 1.); add(M, slap(.06, 700, 3500), s, .9)
for i in range(6): add(M, flap(), s + .10 + i * .07, .55, .5 - i * .2)
num(g_('six', 3), .7); add(M, flap(), g_('uone', 3), .7); num(g_('uone', 3), .5); num(g_('sun', 5), .7)
num(g_('bru', 3), .7); num(g_('thr', 5), .7); num(g_('tw', 2), .8); add(M, whoosh(.3, 400, 2200), g_('thr') - .1, .2)
num(g_('sev', 3), .7); add(M, slap(.08, 300, 2500), g_('fif', 3), .9); num(g_('fif', 3), .8); add(M, take('ooh_crowd')[:int(.6 * R)], g_('fif', 3) + .05, .10)
num(g_('y14', 3), .9); add(M, slap(.08, 300, 2500), g_('all', 2), .9); add(M, take('cheer_crowd')[:int(.8 * R)], g_('all') + .1, .14)
finish(out, M, S, [(0, 0), (g_('r2'), -1), (g_('r3'), -1), (g_('r5'), -2), (g_('fif'), 0), (g_('ask'), 0), (END, 0)])
