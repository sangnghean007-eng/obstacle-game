"""Ep74, the long film (script v4), sound by shots: python3 film4.py [out_dir]. Every time is counted from its shot's start,
so one number in LEN moves everything after it. Commentator: one voice, thrilled at goal one and worn out by goal five (takes 5-7)."""
import sys, os, json; from kit import *; import kit, bar
O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/e74/long'; os.makedirs(O, exist_ok=True)
PRE = dict(g1=.867, g2=1.4, g3=.8, g4=.8, g5=1.2)      # how long we see the bench before each goal
LEN = dict(door=3.8, bench=3.4, g1=5.4, g2=5.2, g3=3.2, g4=2.7, g5=3.4, quiet=3.4, sprint=3.0, deal=4.8, sub=5.0, g6=5.4, mirror=3.0, bar=6.4, claps=3.8, oscar=3.6, paper=4.2)
AT, t = {}, 0.
for k, l in LEN.items(): AT[k] = round(t, 3); t += l
D = round(t, 3); X, V, C = Desk(D), Desk(D), Desk(D); BT = 60 / 138; LINES = {}; POINTS = {}
def P(k, name, t): POINTS.setdefault(k, {}).setdefault(name, round(AT[k] + t, 3)); return AT[k] + t      # a repeated sound keeps its first time
for _k in PRE: P(_k, 'cut_to_pitch', PRE[_k])
def step(k, name, t, g=.3, pan=0., echo=False):
    x = Desk(.3); x.boom(0, 170, 90, .014, g); x.hiss(0, .008, 900, 4500, g); y = x.y[0] * .7; X.put(tiles(y, .5, .2) if echo else y, P(k, name, t), 1, pan)
def water(k, t, l, g, name='water_poured'):      # poured from high up into a cup: a hiss and a crowd of small bubbles, the cup filling
    n = int(l * S); y = filt(R.normal(size=n), 1400, 6000) * .22
    for _ in range(int(l * 75)):
        i = int(R.random() * n); u = tt(.03); f = R.uniform(500, 1500) * (1 + .5 * i / n); b = np.sin(2 * np.pi * (f * u + f * 6 * u * u)) * np.exp(-u / .008) * R.uniform(.2, .6); m = min(len(b), n - i); y[i:i + m] += b[:m]
    e = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (.03 * S)); X.put(y * e, P(k, name, t), g, .5)
# ---- voices
nar, c1, c3 = rd('ep74/nar_take1.mp3'), rd('ep74/com_take1.mp3'), rd('ep74/com_take3.mp3')
def say(k, t0, text, y, lv=.17, tmp=False, pa=False):
    y = y.copy(); n = int(.012 * S); y[:n] *= np.linspace(0, 1, n); y[-2 * n:] *= np.linspace(1, 0, 2 * n)
    if pa: y = filt(y, 250, 5500); y = y + np.pad(y, (int(.11 * S), 0))[:len(y)] * .12
    V.put(nrm(y, lv), t0); LINES[k + '_' + str(len(LINES))] = {'text': text, 't': round(t0, 3), 'end': round(t0 + len(y) / S, 3), 'temp': tmp}
cut = lambda x, a, b: x[int(a * S):int(b * S)]
c5, c6, c7 = (rd(f'ep74/com_take{q}.mp3') for q in (5, 6, 7)); _k = c5.copy(); _a, _b = int(8.86 * S), int(9.22 * S); _k[_a:_b] *= 1 + 2.4 * np.sin(np.pi * np.linspace(0, 1, _b - _a)) ** .5      # his own breath out before "five", brought up: the sigh
def parts(*p):      # (take, from, to, silence after): the pieces of a line, closed up
    o = []
    for x, a, b, g in p: y = cut(x, a, b).copy(); n = int(.01 * S); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); o += [y, np.zeros(int(g * S))]
    return np.concatenate(o[:-1])
COM = {'Müller! One-nil!': parts((c7, 3.37, 4.13, .03), (c6, .75, 1.64, 0)), 'Klose! Two!': parts((c5, 2.02, 2.80, .02), (c5, 2.85, 3.41, 0)), 'Kroos. Three.': parts((c5, 3.93, 4.68, .06), (c5, 5.0, 5.42, 0)),
       'Kroos. Again.': parts((c5, 5.96, 6.66, .05), (c5, 6.90, 7.44, 0)), 'Khedira... five.': parts((_k, 8.09, 9.76, 0)), 'GOAL! BRAZIL!': parts((c5, 10.10, 11.85, 0)), '...one.': parts((c5, 12.38, 12.93, 0))}
def com(k, t0, text, lv=.19): say(k, t0, text, COM[text], lv, False, True)
cr = nrm(rd('ep70/crowd_tense.mp3'), .05); cr = np.concatenate([cr] * 8); groan = nrm(rd('../ooh_crowd.wav'), .09); roar = nrm(rd('../cheer_crowd.wav'), .10)
def crowd(a, b, g0, g1): n = int((b - a) * S); C.put(cr[int(a * S) % (10 * S):][:n] * np.linspace(g0, g1, n) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 400), a)
# 1 door
def tin(k, name, t, g, f=1., tau=.05):      # a bucket with a foot in it: loud, and choked at once
    u = tt(.5); y = sum(a * np.sin(2 * np.pi * 520 * f * m * u) * np.exp(-u / (tau * q)) for m, a, q in ((1, .7, 1.2), (1.52, .8, 1.), (2.31, .6, .9), (3.17, .5, .7), (4.42, .4, .5), (6.1, .3, .3))); X.put(y, P(k, name, t), g); X.hiss(AT[k] + t, .006, 1500, 9000, g * 1.6)
k = 'door'; w = tiles(whistle(TUNE, BT)); a, b = int(3.02 * S), int(3.48 * S); f = np.ones(a); f[-int(.01 * S):] = np.linspace(1, 0, int(.01 * S)); X.put(w[:a] * f, 0, .17, 0, 'whistle')
tin(k, 'lahm_steps_into_the_bucket', 2.98, .62); P(k, 'silence_everybody_holds_his_breath', 3.02); X.put(w[a:a + int(LEN[k] * S) - b], P(k, 'whistle_goes_on', 3.48), .17)
for q, h in enumerate((3.44, 3.55, 3.65, 3.75)): tin(k, 'bucket_runs_off', h, .16 - .025 * q, (1.1, 1.0)[q % 2], .03)
say(k, .06, 'Legend says...', cut(nar, .19, 1.32)); say(k, 1.58, 'this man missed a meeting.', cut(nar, 1.73, 3.08))      # the two knocks sit in the pause      # over before the bucket
for h in (1.31, 1.47): X.boom(h, 330, 170, .022, .45, None, -.2); X.hiss(h, .006, 800, 3500, .5, -.2)
P(k, 'knock', 1.31)
# 2 rewind, bench, bottle
k = 'bench'; t = tt(.62); y = np.sin(2 * np.pi * np.cumsum(500 + 1700 * np.sin(np.pi * t / .62) + 300 * np.sin(2 * np.pi * 13 * t)) / S) * .5 + filt(R.normal(size=len(t)), 1500, 7000); X.put(y * np.sin(np.pi * t / .62) ** .4, P(k, 'rewind', -.08), .14)
X.boom(P(k, 'picture_lands', .55), 160, 60, .05, .7); crowd(AT[k] + .55, AT[k] + LEN[k], .7, .8)
for q in range(5): t = tt(.17); X.put(np.sin(2 * np.pi * np.cumsum(190 + 260 * (t / .17) ** 2) / S) * np.sin(np.pi * t / .17), P(k, f'gulp_{q + 1}', 1.0 + q * .30), .34)
X.boom(P(k, 'bottle_empty', 2.62), 420, 260, .03, .5); X.hiss(AT[k] + 2.62, .01, 900, 4000, .4)
for q in range(3): X.boom(P(k, 'knees_press' if q == 0 else 'knees_press_again', 2.92 + q * .13), 190, 120, .015, .35)
# 3-7 the five goals. He rises, one note more each time; the goal cuts him off
def rise(k, n, beat, t0=.0):
    squeak(X, P(k, 'he_gets_up', t0), .10); y = tiles(whistle(TUNE[:n], beat)); m = int(sum(l for _, l in TUNE[:n]) * beat * S); X.put(y[:m], P(k, 'whistle', t0 + .12), .20); return t0 + .12 + m / S
k = 'g1'; e = rise(k, 1, .5); step(k, 'one_step_to_the_door', .52, .45); crowd(AT[k], AT[k] + .58, .8, .9); crowd(AT[k] + .58, AT[k] + 2.35, 1.5, 1.6); C.put(roar[:int(.8 * S)] * np.sin(np.pi * np.linspace(0, 1, int(.8 * S))) ** .5, P(k, 'roar_turns_his_head', .58), .5)
kick(X, P(k, 'corner', e + .25), .35); whoosh(X, AT[k] + e + .35, .75, .07); kick(X, P(k, 'muller_side_foot', e + 1.25), 1.); net(X, P(k, 'net', e + 1.45), .55)
C.put(roar[:int(2.0 * S)] * np.linspace(1, 0, len(roar[:int(2.0 * S)])), AT[k] + e + 1.5, 1.); com(k, P(k, 'voice', e + 1.50), 'Müller! One-nil!'); P(k, 'cut_bench', 3.667); crowd(AT[k] + 2.35, AT[k] + LEN[k], 1.3, .7)
for q, h in enumerate((4.07, 4.45)): X.boom(P(k, f'leap_{q + 1}_lands', h), 130, 60, .04, .55); X.hiss(AT[k] + h, .015, 300, 2000, .3)
squeak(X, P(k, 'he_freezes', 4.47), .12, False, .22); squeak(X, P(k, 'sits', 5.25), .10, False, .2); X.boom(AT[k] + 5.36, 120, 60, .04, .45)
k = 'g2'; p = PRE[k]; squeak(X, P(k, 'he_gets_up', 0), .07)                                      # on tiptoe, so the tune tiptoes too
for q in range(5): step(k, f'tiptoe_{q + 1}', (.55 + q * .17), .20, .25 - .12 * q)
for q, (m, h) in enumerate(((84, .55), (88, .95))): y = tiles(whistle([(m, 1)], .24)); P(k, 'glances_back_at_loew', .15); X.put(y[:int(.34 * S)] * np.linspace(1, 0, int(.34 * S)) ** .4, P(k, ('whistle', 'whistle_note_2')[q], h), .15)
crowd(AT[k], AT[k] + p, .30, .30); crowd(AT[k] + p, AT[k] + LEN[k], .9, .5); kick(X, P(k, 'klose_shot', p + .59), .9); X.boom(P(k, 'cesar_saves', p + .81), 200, 90, .03, .7); kick(X, P(k, 'rebound', p + 1.21), 1.); net(X, P(k, 'net', p + 1.39), .5)
C.put(groan[:int(1.6 * S)], AT[k] + p + 1.44, .7, -.2); com(k, P(k, 'voice', p + 1.56), 'Klose! Two!'); P(k, 'cut_bench_caught_AFTER_THIS_ONE', 3.967)
for q in range(4): step(k, f'tiptoes_back_{q + 1}', 4.11 + q * .17, .22, -.2 + .13 * q)
squeak(X, P(k, 'sits', 4.85), .12, False, .22); X.boom(AT[k] + 4.95, 120, 60, .04, .45)
k = 'g3'; e = rise(k, 3, .40); t = tt(.22); X.put(np.sin(2 * np.pi * np.cumsum(180 + 60 * np.sign(np.sin(2 * np.pi * 45 * t))) / S) * np.sin(np.pi * t / .22), P(k, 'seat_comes_off_with_him', .06), .16)
for q in range(4): X.hiss(P(k, 'loose_seat_rattles', .22 + q * .14), .006, 700, 2600, .30, .1); X.boom(AT[k] + .22 + q * .14, 420, 300, .012, .16)
water(k, .12, .68, .30); crowd(AT[k] + .8, AT[k] + e + .5, .35, .3); kick(X, P(k, 'kroos_left_foot', e + .35), .9); net(X, P(k, 'net', e + .58), .5); com(k, P(k, 'voice', e + .66), 'Kroos. Three.', .17)
P(k, 'cut_bench', 2.667); squeak(X, P(k, 'lands_on_seat', 2.81), .12, False, .18); X.boom(AT[k] + 2.81, 130, 65, .035, .5); water(k, 2.60, .60, .55, 'water_louder'); P(k, 'he_hears_the_water', 2.87)
k = 'g4'; e = rise(k, 4, .23); t = tt(.70); X.put((np.sign(np.sin(2 * np.pi * np.cumsum(40 + 75 * t / .7) / S)) * filt(R.normal(size=len(t)), 700, 2600)) * np.linspace(.4, 1, len(t)), P(k, 'bib_stretches', .10), .16, .3)
for q in range(7): step(k, 'runs_on_the_spot', .12 + q * .095, .20)
X.boom(P(k, 'khedira_robs_fernandinho', e + .12), 170, 80, .03, .6); kick(X, P(k, 'kroos_taps_in', e + .47), .6); net(X, P(k, 'net', e + .64), .4); com(k, P(k, 'voice', e + .70), 'Kroos. Again.', .16)
for q in range(4): X.put(bdrum(), P(k, 'drum_falls_over', e + .92) + (0, .19, .31, .38)[q], (.35, .2, .12, .07)[q], .6)
k = 'g5'; p = PRE[k]; whoosh(X, P(k, 'loew_sighs', 0), .26, .07, .4, None, 300, 1600); whoosh(X, P(k, 'loew_points_at_the_tunnel_JUST_GO', .24), .16, .15, .4); squeak(X, P(k, 'he_gets_up', .45), .10); step(k, 'runs', .47, .4)
for q in range(5): step(k, 'runs_on', .60 + q * .12, .26, -.1 * q)
b = .19; y = tiles(whistle(TUNE[:5], b)); X.put(y[:int(3.67 * b * S)], P(k, 'whistle', .50), .20)
kick(X, P(k, 'khedira', p + .37), .4); X.hiss(P(k, 'net_tick', p + .57), .006, 2500, 8000, .30); com(k, P(k, 'voice', p + .72), 'Khedira... five.', .14)
for q in range(5): u = tt(.05); X.put(np.sin(2 * np.pi * (1250 + 130 * q) * u) * np.exp(-u / .009), P(k, f'ball_counted_{q + 1}', 2.25 + .19 * q), .16, -.4 + .2 * q)      # five balls, one light tick each
X.boom(P('g3', 'cesar_lands_too_late', 1.90), 115, 60, .04, .30); X.boom(P('oscar', 'long_ball_bounces', .38), 150, 80, .025, .35)
u = tt(.35); X.boom(P('oscar', 'one_party_popper', 1.12), 600, 250, .010, .5); X.hiss(AT['oscar'] + 1.12, .008, 1200, 9000, .7); X.put(filt(R.normal(size=len(u)), 3000, 9000) * (R.random(len(u)) > .8) * np.exp(-u / .12), AT['oscar'] + 1.14, .10)
# 8 nothing
k = 'quiet'; n = tt(LEN[k]); X.put(filt(R.normal(size=len(n)), 200, 700) * (.6 + .4 * np.sin(2 * np.pi * .4 * n)) * np.sin(np.pi * n / LEN[k]) ** .5, AT[k], .035, 0, 'wind')
for q in (0, .2): t = tt(.16); X.put(filt(R.normal(size=len(t)), 1200, 4500) * np.sin(np.pi * t / .16) ** 2, P(k, 'sniff', 1.25 + q), .10, -.3)
for q in range(5): X.boom(P(k, 'cut_his_knees_knock' if q == 0 else 'knees_go_on', 2.067 + q * .125), 260, 170, .014, .32)
t = tt(.12); X.put(tiles(np.sin(2 * np.pi * np.cumsum(900 + 1500 * (t / .12) ** 2) / S) * np.exp(-t / .03), .5, .2), P(k, 'one_drop_lands', 3.01), .20)
for q in range(3): X.boom(P(k, 'knees_again', 3.09 + q * .1), 260, 170, .014, .38)
# 9 half-time, the tune whole at last
k = 'sprint'
for a, l in ((.12, .16), (.34, .16), (.56, .42)): t = tt(l); X.put((np.sin(2 * np.pi * 2350 * t + 5 * np.sin(2 * np.pi * 42 * t)) + .2 * filt(R.normal(size=len(t)), 2000, 6000)) * np.minimum(1, np.minimum(t, l - t) / .01), P(k, 'referee' if a < .2 else 'referee_goes_on', a), .10, .4)
whoosh(X, P(k, 'shoots_up_bib_off', .16), .34, .14); X.hiss(P(k, 'bib_lands_on_loew', .56), .05, 300, 2200, .5, .4); X.boom(AT[k] + .56, 140, 80, .03, .35)
for q in range(9): step(k, 'feet_spin', .58 + q * .048, .20)
whoosh(X, P(k, 'gone', 1.0), .3, .2, -.4); X.put(whistle(A[:11], .20)[:int(1.76 * S)], P(k, 'he_runs_with_whole_tune', 1.02), .20)
for q in range(8): step(k, 'tunnel_steps', 1.30 + q * .125, .5 - .02 * q, (-.15, .15)[q % 2], True)
P(k, 'wc_room', 2.22); h = P(k, 'toilet_door_slams', 2.84); X.boom(h, 130, 60, .06, 1.); X.hiss(h, .03, 300, 2500, .7); X.hiss(h + .09, .004, 1500, 5500, .5)
# 10 the deal
k = 'deal'; far = filt(tiles(whistle(TUNE, BT)), 1500); X.put(far[:int(3.45 * S)], AT[k], .045, .5, 'whistle_behind_the_wall'); h = P(k, 'paper_slammed_down', .20); X.boom(h, 160, 80, .035, .7); X.hiss(h, .012, 700, 4500, .6); say(k, P(k, 'line_the_deal', .45), 'The deal?', cut(nar, 4.92, 5.45)); say(k, P(k, 'line_dont', 1.30), "Don't humiliate Brazil.", cut(nar, 5.88, 7.42))
for q, h in enumerate((.95, 1.75, 2.45)): pen(X, P(k, f'pen_signs_{q + 1}', h), .36, (-.5, 0, .5)[q]); X.hiss(P(k, f'pen_flies_{q + 1}', h + .45), .012, 700, 3500, .35, (-.4, .1, .6)[q])
h = P(k, 'stamp', 3.45); X.boom(h, 150, 50, .09, 1.1); X.hiss(h, .012, 400, 3000, .9); P(k, 'empty_line_alone', 3.75)
h = 3.75
for q in range(9): X.hiss(P(k, 'pen_rolls', h), .003, 1800, 6000, .20 - .012 * q, -.3 + .06 * q); X.boom(AT[k] + h, 620, 420, .006, .10); h += .045 + .006 * q
for q, (m, h) in enumerate(((84, 4.01), (88, 4.33))): X.put(filt(tiles(whistle([(m, 1)], .26)), 1900), P(k, f'faint_whistle_{q + 1}', h), .10, .5)
# 11 out, 58', the sleepers
k = 'sub'; t = tt(1.0); X.put(tiles(filt(R.normal(size=len(t)), 250, 2600) * np.interp(t, [0, .06, .45, 1.], [0, 1, .7, 0]) * (1 + .5 * np.sin(2 * np.pi * (7 + 9 * t) * t))), P(k, 'flush', 0), .30); h = P(k, 'door_bursts', .55); X.boom(h, 170, 60, .07, 1.); X.hiss(h, .03, 300, 4000, .9); flap(X, P(k, 'paper_sticks', .90), 3, .4)
P(k, 'cut_to_pitch_58', 1.25); LU = P(k, 'cut_to_sleepers_lullaby', 2.15); crowd(AT[k] + 1.25, AT['g6'] + .9, .5, .5); T0 = h + .02; END = P('g6', 'schurrle_kick', .95); RUSH = P(k, 'he_rushes_past', 3.55)
for q in range(int((END - T0) / BT)):
    u = T0 + q * BT; g = np.interp(u, [T0, LU - .1, LU, RUSH - .35, RUSH, RUSH + .4, END], [1, 1, .10, .16, .9, .2, .5])
    for f, a in ((0, .22), (.333, .08), (.667, .11)): X.put(snare(), u + f * BT, a * g)
    X.put(bdrum(), u, .6 * g); X.put(tuba((48, 43)[q % 2], .3), u, .22 * g)
def yawn(name, t, l, m, pan):      # a sleepy trombone, no real voice
    u = tt(l); f = hz(m) * np.interp(u / l, [0, .35, 1], [1, 1.35, .62]); p = 2 * np.pi * np.cumsum(f) / S; e = np.sin(np.pi * u / l) ** .8; X.put(sum(np.sin(n * p) / n ** (2.1 - .9 * e) for n in range(1, 9)) * e, P('sub', name, t), .13, pan)
yawn('hummels_yawns', 2.27, .63, 53, .4); yawn('lahm_yawns', 2.99, .50, 57, -.4); h = P(k, 'hummels_blown_over_lands', 3.80); X.boom(h, 120, 55, .05, .8, None, .4); X.hiss(h, .03, 250, 2000, .5, .4)
for m, pan in ((77, -.3), (83, .3), (84, 0)): X.put(horn(m, .15, 1.4), P(k, 'they_jump_with_fright', 4.03), .13, pan); t = tt(.26); X.put(np.sin(2 * np.pi * np.cumsum(hz(m) * (1 + .5 * np.sin(np.pi * t / .26))) / S) * np.sin(np.pi * t / .26) * .5, AT[k] + 4.12, .10, pan)
X.boom(P(k, 'they_land', 4.40), 130, 60, .035, .5); X.hiss(AT[k] + 4.40, .015, 300, 2000, .3)
for q in range(6): step(k, 'they_run_after_him', 4.37 + q * .10, .28, -.1 * q)
X.put(whistle(TUNE, BT)[:int((LU - T0) * S)], T0, .22); whoosh(X, RUSH - .29, .5, .14)
L = Desk(D); h = LU
for m, l in [(88, .5), (84, .25), (86, .5), (79, .25), (81, .5), (84, .25), (79, .5), (76, .25), (77, .5)] * 2: L.put(box(m, 1.4), h, .17, .1); L.put(box(m - 12, 1.4), h, .06, -.2); h += l * 1.04
L.cut(END, 3); X.y += L.y
# 12 goal six
k = 'g6'; X.put(nrm(rd('ep73/ball_touch.wav'), .08), P(k, 'lahm_soft_pass', .42)); kick(X, END); net(X, P(k, 'net', 1.17), .55); say(k, P(k, 'voice', 1.25), 'Schürrle!', cut(c3, 2.5, 3.3), .21, False, True); say(k, AT[k] + 2.10, 'Six!', cut(c1, .87, 1.78), .21, False, True)
BR = P(k, 'brass', 1.40); BE = AT['mirror']; nb = round((BE - BR) / .44); X.band(BR, nb, (BE - BR) / nb, .95, start=(16 - 0 - nb) % 16); crowd(AT[k] + .9, AT['bar'], 1., .8); C.put(groan[:int(1.4 * S)], AT[k] + 2.0, 1, -.3)
whoosh(X, P(k, 'knee_slide', 1.75), .9, .16, 0, None, 300, 2800)
for q, h in enumerate((3.20, 3.75, 4.64, 4.93)): X.boom(P(k, ('lahm', 'muller', 'loew', 'hummels')[q] + '_sinks', h), 105, 52, .05, .55); X.hiss(AT[k] + h, .02, 250, 1600, .4)
t = tt(.34); X.put(np.sin(2 * np.pi * np.cumsum(np.linspace(620, 300, len(t)) + 25 * np.sin(2 * np.pi * 31 * t)) / S) * np.sin(np.pi * t / .34) ** .5, P(k, 'loew_slides_down', 4.30), .10, -.2)
# 13 mirror
k = 'mirror'
for q in range(3):
    h = P(k, f'joke_{q + 1}', q * 1.0)
    X.put(whistle([(84 + 3 * q, .35), (88 + 3 * q, .65)], .36), P(k, f'he_answers_{q + 1}', q + .56), .17, -.4); X.boom(h, 100, 50, .06, .6)
    for e in range(3): X.boom(h + .08 + e * .15, 240, 125, .03, .55, None, (.6, -.6)[e % 2]); X.hiss(h + .08 + e * .15, .012, 500, 2600, .45, (.6, -.6)[e % 2])
# 14 the bar, with a longer hang: the last part of the accepted sound comes HANG later
k = 'bar'; HANG = LEN[k] - 5.5; bar.NET = 3.95; b = bar.build(True); i, a, m = int(AT[k] * S), int(3.75 * S), int(HANG * S); X.y[:, i:] = 0; C.y[:, i:] = 0; X.y[:, i:i + a] += b.y[:, :a]; X.y[:, i + a + m:i + b.N + m] += b.y[:, a:][:, :X.N - i - a - m]
X.put(whistle([(84, .5), (91, .5)], .50), P(k, 'time_stops_only_his_whistle', 3.30), .13)
for n, h in (('he_waves', .15), ('muller_hides_ball', .75), ('squirts_out', 1.55), ('touch', 2.3), ('shot_total_stop', 2.75), ('DING', 3.1), ('PLEASE', 3.86), ('STAY', 4.19), ('OUT', 4.52), ('ball_drops_in', 3.95 + HANG), ('mullers_knees', 4.4 + HANG), ('grin', 4.95 + HANG)): P(k, n, h)
# 15 applause
k = 'claps'
for q, h in enumerate((.10, .50, .62, .95, 1.15)): X.put(hall(clap((.95, .92, 1.12, 1.25, .88)[q])), P(k, f'clap_{q + 1}', h), .55, (0, 0, -.5, .1, .5)[q])
cl = [clap(R.uniform(.8, 1.3)) for _ in range(40)]; K = Desk(D); a, b2 = P(k, 'all_clap', 1.38), AT[k] + LEN[k]
for r in R.random(4200): K.put(cl[R.integers(40)], a + (b2 - a) * r ** .5, R.uniform(.05, .22) * .72, R.uniform(-1, 1))
squeak(X, P(k, 'kiss', 3.15), .22, True, .09); whoosh(X, P(k, 'kiss_blown', 3.37), .3, .16, .3, None, 900, 5000); K.cut(b2, 300); X.y += K.y
# 16 Oscar
k = 'oscar'; crowd(AT[k], AT[k] + LEN[k], .5, .5); kick(X, P(k, 'oscar_shot', .75), .9); net(X, P(k, 'net', .95), .5); com(k, P(k, 'voice', 1.0), 'GOAL! BRAZIL!', .22); com(k, P(k, 'voice_small', 2.98), '...one.', .10); whoosh(X, P(k, 'loew_breathes_out_THANK_YOU', 2.62), .5, .10)
# 17 paper, door, loop
k = 'paper'; flap(X, P(k, 'finds_paper', .20), 3, .4); P(k, 'cut_to_empty_line', .65); n2 = rd('ep74/nar_take2.mp3'); pr = n2 + 1.1 * filt(n2, 1100, 5000); P(k, 'smile_dies', 1.15); say(k, P(k, 'line', .80), 'Would YOU have told him?', cut(pr, .13, 1.17), .21)
for q, (h, l) in enumerate(((1.83, .12), (1.98, .14))): t = tt(l); X.put((filt(R.normal(size=len(t)), 1300, 4800) + .5 * filt(R.normal(size=len(t)), 1000, 1150)) * np.sin(np.pi * t / l) ** .5, P(k, 'dry_whistle_only_air', h), .30 - .06 * q)
t = tt(.13); X.put(np.sin(2 * np.pi * np.cumsum(330 - 190 * np.sin(np.pi * t / .13)) / S) * np.sin(np.pi * t / .13), P(k, 'gulp', 2.10), .30)
for h in (2.61, 2.87): X.boom(P(k, 'slow_steps_back', h), 140, 70, .035, .3); X.hiss(AT[k] + h, .008, 900, 4000, .3)
h = P(k, 'door_shuts', 2.92); X.boom(h, 130, 60, .07, .8); X.hiss(h, .03, 200, 1500, .55)
h = P(k, 'lock', 3.04); X.hiss(h, .004, 1500, 5500, .5); X.hiss(h + .03, .004, 1000, 3900, .7)
a, b2 = P(k, 'note_G', LEN[k] - .85), P(k, 'note_B', LEN[k] - .43); y = tiles(whistle([(79, b2 - a - .06), (0, .06), (83, D - b2)], 1., .03, .012)); X.put(y, a, .22); X.put(y[int((D - a + .3) * S):], 0, .22)
# ---- desk
n = np.arange(V.N) / S; duck = np.zeros(V.N)
for l in LINES.values(): u = 1.9 if l['t'] < 1 else 2.05 if l['t'] < 3 else 1.4; duck = np.maximum(duck, np.interp(n, [l['t'] - .06, l['t'], l['end'], l['end'] + .12], [0, u, u, 0], left=0, right=0))
def lufs(y): r = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-', '-af', 'highpass=f=38,ebur128', '-f', 'null', '-'], input=y.T.astype(np.float32).tobytes(), capture_output=True).stderr.decode(errors='ignore'); return float(r.rsplit('I:', 1)[1].split()[0])
M = Desk(D); tone = filt(R.normal(size=V.N), 120, 900); tone *= .0016 / tone.std(); tone[int((POINTS['bar']['DING'] + .8) * S):int(POINTS['bar']['ball_drops_in'] * S)] = 0; tone[int(3.04 * S):int(3.41 * S)] = 0      # a little air everywhere except in the long hang
M.y = tone + V.y + X.y * (1 - .42 * duck) + C.y * (1 - .55 * duck); M.save(O + '/mix.wav', -13.6 - lufs(M.y), .8)
json.dump({'dur': D, 'shots': {k: {'from': AT[k], 'to': round(AT[k] + LEN[k], 3), 'len': LEN[k], 'points': POINTS.get(k, {})} for k in LEN}, 'lines': LINES}, open(O + '/lens.json', 'w'), indent=1, ensure_ascii=False)
print(D); [print(v['t'], v['end'], v['text'], 'TEMP' if v['temp'] else '') for v in LINES.values()]
print({k: [round(POINTS[k]['net_tick' if k == 'g5' else 'net'] - AT[k], 2), LEN[k]] for k in ('g1', 'g2', 'g3', 'g4', 'g5')})
