# the sound round the voice, version 8: every shot has its own sound; three real holes of silence, three explosions. No music. (read by story.py)
M = np.zeros((int(R * END), 2)); g_ = lambda k, i=0: T[k][i]
def slap(d=.05, a=500, b=4500): return norm(bp(nz(d), a, b) * np.exp(-t_(d) * 90))
def clack(): return norm(bp(nz(.06), 900, 6000) * np.exp(-t_(.06) * 110))
def flap(): return norm(bp(nz(.12), 800, 6000) * np.exp(-t_(.12) * 30))
def net(h, k=1): add(M, bp(nz(.16), 1800, 7000) * np.exp(-t_(.16) * 22), h, .05 * k)
def run(a, b, k=.16, st=.215):                                            # two men on wet grass: each their own beat
    for off, r, p in ((0, st, -.25), (.09, st * 1.04, .25)):
        for q in np.arange(a + off, b - .03, r): add(M, slap(.05, 300, 2600), q, k * (.8 + .4 * np.random.rand()), p)
def num(q, k=.5): add(M, clack(), q, k)                                    # a number lands on the board
def cr(a, b, k, br=.7): add(M, fade(crowd(b - a, br), min(.12, (b - a) / 3), min(.25, (b - a) / 3)), a, k)
def cut(n, a, d, at, k, p=0.): x = take(n); x = x if x.ndim == 1 else x.mean(1); x = x[int(a * R):int((a + d) * R)]; add(M, fade(x / (np.abs(x).max() + 1e-9), .01, min(.25, d / 2)), at, k, p)
def kick(q, k=1.): add(M, slap(.09, 200, 3200), q, k); add(M, clack(), q, .5 * k)
np.random.seed(4)
# 1, 2, 3 the race and the lunge: feet, ball touches, a crowd that swells
run(0, 2.49, .20); cr(0, 2.6, .055); [kick(q, .30) for q in (.42, 1.10, 1.78, 2.3)]; cr(1.6, 3.25, .10, 1.); add(M, whoosh(.40, 2400, 300), g_('r1') + .12, .32); add(M, slap(.25, 300, 2200), g_('r1') + .30, .25)
# 4 the shot: the crowd holds its breath, one kick, the ball flies at us; 5 a gasp; 6 the roof comes off
s0 = g_('gon'); kick(s0 + .50, 1.5); add(M, whoosh(.36, 300, 3400), s0 + .52, .55); cut('gasp', 0, .5, g_('gon', 3) + .06, .22); num(g_('gon', 2), .6); num(g_('gon', 4), .6)
cut('goal_roar', .2, 1.05, g_('gow'), .62); num(g_('gow') + .22, .8)
# 7 behind the net: his grunt of leather and gloves, one ball, a hole; then thirty-five
d0 = g_('r2'); add(M, whoosh(.34, 500, 1800), d0 + .02, .22); kick(d0 + .06, .35); add(M, slap(.06, 400, 3000), d0 + .34, .8); net(d0 + .35, 1.6); add(M, slap(.12, 200, 1500), d0 + .76, .5); n0 = g_('len', 2); num(n0, 1.); cut('ooh_crowd', 0, .9, n0 + .05, .20)
for i in range(34): q = n0 - .10 + i * .032 + .30; add(M, slap(.05, 250, 1800), q, .30 + .35 * np.random.rand(), np.random.rand() * 1.4 - .7); i % 3 == 0 and net(q, 1.2)
# 8 two men blame each other: the crowd is far away
cr(g_('r2b'), g_('r3'), .020, .3); [add(M, flap(), g_('r2b') + q, .22, -.4) for q in (.22, .62, 1.02, 1.62)]; num(g_('ltw', 3), .7); num(g_('one', 2), 1.)
# 9 washing day: a peg, a flap of cloth, six times; 10 nobody makes a sound; he laughs
k0 = g_('r3')
for i in range(6): add(M, clack(), k0 + .10 + i * .19, .55, .5 - i * .2); add(M, flap(), k0 + .16 + i * .19, .5, .5 - i * .2)
num(g_('six', 3), .9); u1 = g_('uone', 3); add(M, flap(), u1, .55, .3); num(u1, .6); cut('laugh_m', 0, 1.35, u1 + .10, .30, -.35); num(g_('uone', 1) + .05, .7)
# 11 Sunday: they run to the flag and the crowd falls on them
o0 = g_('r6'); cr(o0, g_('usun'), .06, .8); cut('goal_roar', .1, 1.2, g_('usun') - .02, .55); num(g_('usun', 3), .8)
# 12 2014: an old projector, far cheering
y0 = g_('r6b'); [add(M, clack(), q, .10 + .05 * np.random.rand()) for q in np.arange(y0, g_('ask'), .058)]; cut('cheer_crowd', 0, 1.6, y0 + .1, .06); num(g_('y14', 4), .9); add(M, slap(.10, 200, 2600), g_('tw', 3), 1.3); num(g_('tw', 3), 1.)
# 13 the tunnel: nothing but studs on concrete and breath; then the referee
z0 = g_('ask'); [add(M, clack(), z0 + q, .5, p) for q, p in ((.05, -.4), (.30, .4))]; [add(M, bp(nz(.45), 500, 2600) * np.hanning(int(R * .45)) * .05, z0 + q, .8, p) for q, p in ((.45, -.4), (1.0, .4), (1.55, -.4))]; add(M, whistle(.42), END - .42, .16)
finish(out, M, S, [(0, 0), (g_('gon') + .05, 0), (g_('gow'), 1.5), (g_('r2'), -1), (n0, 1.), (g_('r2b'), -3), (g_('r3'), -1), (g_('r3b'), -4), (g_('uone', 3) + .1, -2), (g_('usun'), 1.), (g_('r6b'), -4), (g_('tw'), 0), (g_('ask'), -5), (END - .5, -3), (END, 0)])
