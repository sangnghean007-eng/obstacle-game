"""Ep74, the long film (script v4), sound by shots: python3 film4.py [out_dir]. Every time is counted from its shot's start,
so one number in LEN moves everything after it. TEMP = a free computer voice that only holds the place of a line not yet recorded."""
import sys, os, json; from kit import *; import kit, bar
O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/e74/long'; os.makedirs(O, exist_ok=True)
LEN = dict(door=3.5, bench=3.4, g1=5.4, g2=4.6, g3=3.2, g4=2.7, g5=3.0, quiet=3.4, sprint=3.0, deal=4.8, sub=5.0, g6=5.4, mirror=3.0, bar=6.4, claps=3.8, oscar=3.6, paper=4.2)
AT, t = {}, 0.
for k, l in LEN.items(): AT[k] = round(t, 3); t += l
D = round(t, 3); X, V, C = Desk(D), Desk(D), Desk(D); BT = 60 / 138; LINES = {}; POINTS = {}
def P(k, name, t): POINTS.setdefault(k, {})[name] = round(AT[k] + t, 3); return AT[k] + t
# ---- voices
nar, c1, c3 = rd('ep74/nar_take1.mp3'), rd('ep74/com_take1.mp3'), rd('ep74/com_take3.mp3'); _tts = []
def temp(text, speed):
    import sherpa_onnx as so
    if not _tts: M = '/tmp/tts/kokoro-multi-lang-v1_0/'; _tts.append(so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=M + 'model.onnx', voices=M + 'voices.bin', tokens=M + 'tokens.txt', data_dir=M + 'espeak-ng-data', lexicon=M + 'lexicon-us-en.txt')))))
    a = _tts[0].generate(text, sid=9, speed=speed); y = np.array(a.samples); y = np.interp(np.arange(0, len(y), a.sample_rate / S), np.arange(len(y)), y); q = np.where(np.abs(y) > .02 * np.abs(y).max())[0]; return y[q[0]:q[-1] + 1]
def say(k, t0, text, y, lv=.17, tmp=False, pa=False):
    y = y.copy(); n = int(.012 * S); y[:n] *= np.linspace(0, 1, n); y[-2 * n:] *= np.linspace(1, 0, 2 * n)
    if pa: y = filt(y, 250, 5500); y = y + np.pad(y, (int(.11 * S), 0))[:len(y)] * .12
    V.put(nrm(y, lv), t0); LINES[k + '_' + str(len(LINES))] = {'text': text, 't': round(t0, 3), 'end': round(t0 + len(y) / S, 3), 'temp': tmp}
cut = lambda x, a, b: x[int(a * S):int(b * S)]
SPELL = {'Müller! One-nil!': 'Miller! One nil!', 'Klose! Two!': 'Closer! Two!', 'Kroos. Three.': 'Cruise. Three.', 'Kroos. Again.': 'Cruise. Again.', 'Khedira... five.': 'Kay dear uh. Five.', 'GOAL! BRAZIL!': 'Goal! Brazil!', '...one.': 'One.'}      # how the free voice has to read them
def com(k, t0, text, speed=1., lv=.19): say(k, t0, text, temp(SPELL[text], speed), lv, True, True)
cr = nrm(rd('ep70/crowd_tense.mp3'), .05); cr = np.concatenate([cr] * 8); groan = nrm(rd('../ooh_crowd.wav'), .09); roar = nrm(rd('../cheer_crowd.wav'), .10)
def crowd(a, b, g0, g1): n = int((b - a) * S); C.put(cr[int(a * S) % (10 * S):][:n] * np.linspace(g0, g1, n) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 400), a)
# 1 door
k = 'door'; w = tiles(whistle(TUNE, BT)); X.put(w[:int(3.42 * S)], 0, .17, 0, 'whistle')
say(k, .06, 'Legend says...', cut(nar, .19, 1.32)); say(k, 1.55, 'this man missed a meeting.', cut(nar, 1.73, 3.08))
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
k = 'g1'; e = rise(k, 1, .5); crowd(AT[k], AT[k] + 2.35, .8, 1.3); kick(X, P(k, 'corner', e + .25), .35); whoosh(X, AT[k] + e + .35, .75, .07); kick(X, P(k, 'muller_side_foot', e + 1.25), 1.); net(X, P(k, 'net', e + 1.45), .55)
C.put(roar[:int(2.0 * S)] * np.linspace(1, 0, len(roar[:int(2.0 * S)])), AT[k] + e + 1.5, 1.); com(k, P(k, 'voice', e + 1.62), 'Müller! One-nil!', 1.05); X.boom(P(k, 'cut_bench_he_jumps', 3.65), 130, 60, .04, .5); crowd(AT[k] + 2.35, AT[k] + 5.4, 1.3, .7)
squeak(X, P(k, 'he_freezes', 4.45), .12, False, .22); X.boom(P(k, 'sits', 4.95), 120, 60, .04, .5)
k = 'g2'; e = rise(k, 2, .46); crowd(AT[k], AT[k] + LEN[k], .7, .5); kick(X, P(k, 'klose_shot', e + .5), .9); X.boom(P(k, 'cesar_saves', e + .72), 200, 90, .03, .7); kick(X, P(k, 'rebound', e + 1.12), 1.); net(X, P(k, 'net', e + 1.30), .5)
C.put(groan[:int(1.6 * S)], AT[k] + e + 1.35, 1.3, -.2); com(k, P(k, 'voice', e + 1.45), 'Klose! Two!', 1.0); squeak(X, P(k, 'cut_bench_he_sits_AFTER_THIS_ONE', 3.35), .12, False, .25); X.boom(AT[k] + 3.6, 120, 60, .04, .5)
k = 'g3'; e = rise(k, 3, .40); crowd(AT[k], AT[k] + e + .5, .35, .3); kick(X, P(k, 'kroos_left_foot', e + .35), .9); net(X, P(k, 'net', e + .58), .5); com(k, P(k, 'voice', e + .80), 'Kroos. Three.', .95, .17); squeak(X, P(k, 'cut_bench_sits', 2.65), .14, False, .3)
k = 'g4'; e = rise(k, 4, .23); X.boom(P(k, 'khedira_robs_fernandinho', e + .12), 170, 80, .03, .6); kick(X, P(k, 'kroos_taps_in', e + .47), .6); net(X, P(k, 'net', e + .64), .4); com(k, P(k, 'voice', e + .82), 'Kroos. Again.', .9, .16)
for q in range(4): X.put(bdrum(), P(k, 'drum_falls_over', e + .92) + (0, .19, .31, .38)[q], (.35, .2, .12, .07)[q], .6)
k = 'g5'; e = rise(k, 5, .21); kick(X, P(k, 'khedira', e + .28), .4); X.hiss(P(k, 'net_tick', e + .48), .006, 2500, 8000, .30); com(k, P(k, 'voice', e + .75), 'Khedira... five.', .85, .14)
# 8 nothing
k = 'quiet'; n = tt(LEN[k]); X.put(filt(R.normal(size=len(n)), 200, 700) * (.6 + .4 * np.sin(2 * np.pi * .4 * n)) * np.sin(np.pi * n / LEN[k]) ** .5, AT[k], .035, 0, 'wind')
for q in (0, .2): t = tt(.16); X.put(filt(R.normal(size=len(t)), 1200, 4500) * np.sin(np.pi * t / .16) ** 2, P(k, 'sniff', 1.25 + q), .10, -.3)
for q in range(9): X.boom(P(k, 'cut_his_knees_knock' if q == 0 else 'knees_go_on', 2.05 + q * .13), 260, 170, .014, .30 + .02 * q)
# 9 half-time, the tune whole at last
k = 'sprint'
for a, l in ((.12, .16), (.34, .16), (.56, .42)): t = tt(l); X.put((np.sin(2 * np.pi * 2350 * t + 5 * np.sin(2 * np.pi * 42 * t)) + .2 * filt(R.normal(size=len(t)), 2000, 6000)) * np.minimum(1, np.minimum(t, l - t) / .01), P(k, 'referee' if a < .2 else 'referee_goes_on', a), .10, .4)
b = .30; X.put(whistle(A[:11], b), P(k, 'he_runs_with_whole_tune', 1.0), .20)
for q in range(13): X.boom(AT[k] + 1.0 + q * .15, 150, 80, .02, .5 * (1 - q / 18), None, -q / 14); X.put(snare(), AT[k] + 1.0 + q * .15, .10 * (1 - q / 16), -q / 14)
X.boom(P(k, 'toilet_door_slams', LEN[k] - .16), 130, 60, .06, .9)
# 10 the deal
k = 'deal'; far = filt(tiles(whistle(TUNE, BT)), 1500); X.put(far[:int((LEN[k] - .05) * S)], AT[k], .045, .5, 'whistle_behind_the_wall'); say(k, P(k, 'line_the_deal', .45), 'The deal?', cut(nar, 4.92, 5.45)); say(k, P(k, 'line_dont', 1.30), "Don't humiliate Brazil.", cut(nar, 5.88, 7.42))
for q, h in enumerate((.95, 1.75, 2.45)): pen(X, P(k, f'pen_signs_{q + 1}', h), .36, (-.5, 0, .5)[q]); X.hiss(P(k, f'pen_flies_{q + 1}', h + .45), .012, 700, 3500, .35, (-.4, .1, .6)[q])
h = P(k, 'stamp', 3.45); X.boom(h, 150, 50, .09, 1.1); X.hiss(h, .012, 400, 3000, .9); P(k, 'empty_line_alone', 3.75)
# 11 out, 58', the sleepers
k = 'sub'; t = tt(1.0); X.put(tiles(filt(R.normal(size=len(t)), 250, 2600) * np.interp(t, [0, .06, .45, 1.], [0, 1, .7, 0]) * (1 + .5 * np.sin(2 * np.pi * (7 + 9 * t) * t))), P(k, 'flush', 0), .30); h = P(k, 'door_bursts', .55); X.boom(h, 170, 60, .07, 1.); X.hiss(h, .03, 300, 4000, .9); flap(X, P(k, 'paper_sticks', .90), 3, .4)
P(k, 'cut_to_pitch_58', 1.25); LU = P(k, 'cut_to_sleepers_lullaby', 2.15); crowd(AT[k] + 1.25, AT['g6'] + .9, .5, .5); T0 = h + .02; END = P('g6', 'schurrle_kick', .95); RUSH = P(k, 'he_rushes_past', 3.55)
for q in range(int((END - T0) / BT)):
    u = T0 + q * BT; g = np.interp(u, [T0, LU - .1, LU, RUSH - .35, RUSH, RUSH + .4, END], [1, 1, .10, .16, .9, .2, .5])
    for f, a in ((0, .22), (.333, .08), (.667, .11)): X.put(snare(), u + f * BT, a * g)
    X.put(bdrum(), u, .6 * g); X.put(tuba((48, 43)[q % 2], .3), u, .22 * g)
X.put(whistle(TUNE, BT)[:int((LU - T0) * S)], T0, .22); whoosh(X, RUSH - .29, .5, .14)
L = Desk(D); h = LU
for m, l in [(88, .5), (84, .25), (86, .5), (79, .25), (81, .5), (84, .25), (79, .5), (76, .25), (77, .5)] * 2: L.put(box(m, 1.4), h, .17, .1); L.put(box(m - 12, 1.4), h, .06, -.2); h += l * 1.04
L.cut(END, 3); X.y += L.y
# 12 goal six
k = 'g6'; X.put(nrm(rd('ep73/ball_touch.wav'), .08), P(k, 'lahm_soft_pass', .42)); kick(X, END); net(X, P(k, 'net', 1.17), .55); say(k, P(k, 'voice', 1.25), 'Schürrle!', cut(c3, 2.5, 3.3), .21, False, True); say(k, AT[k] + 2.10, 'Six!', cut(c1, .87, 1.78), .21, False, True)
BR = P(k, 'brass', 1.40); BE = AT['mirror']; nb = round((BE - BR) / .44); X.band(BR, nb, (BE - BR) / nb, .95, start=(16 - 0 - nb) % 16); crowd(AT[k] + .9, AT['bar'], 1., .8); C.put(groan[:int(1.4 * S)], AT[k] + 2.0, 1, -.3)
whoosh(X, P(k, 'knee_slide', 1.75), .9, .16, 0, None, 300, 2800)
for q, h in enumerate((3.05, 3.60, 4.25, 4.75)): X.boom(P(k, ('lahm', 'muller', 'loew', 'hummels')[q] + '_sinks', h), 105, 52, .05, .55); X.hiss(AT[k] + h, .02, 250, 1600, .4)
# 13 mirror
k = 'mirror'
for q in range(3):
    h = P(k, f'joke_{q + 1}', q * 1.0)
    X.put(whistle([(84 + 3 * q, .35), (88 + 3 * q, .65)], .36), P(k, f'he_answers_{q + 1}', q + .56), .17, -.4); X.boom(h, 100, 50, .06, .6)
    for e in range(3): X.boom(h + .08 + e * .15, 240, 125, .03, .55, None, (.6, -.6)[e % 2]); X.hiss(h + .08 + e * .15, .012, 500, 2600, .45, (.6, -.6)[e % 2])
# 14 the bar, with a longer hang: the last part of the accepted sound comes HANG later
k = 'bar'; HANG = LEN[k] - 5.5; b = bar.build(True); i, a, m = int(AT[k] * S), int(3.75 * S), int(HANG * S); X.y[:, i:] = 0; C.y[:, i:] = 0; X.y[:, i:i + a] += b.y[:, :a]; X.y[:, i + a + m:i + b.N + m] += b.y[:, a:][:, :X.N - i - a - m]
for n, h in (('he_waves', .15), ('muller_hides_ball', .75), ('squirts_out', 1.55), ('touch', 2.3), ('shot_total_stop', 2.75), ('DING', 3.1), ('ball_drops_in', 4.0 + HANG), ('mullers_knees', 4.4 + HANG), ('grin', 4.95 + HANG)): P(k, n, h)
# 15 applause
k = 'claps'
for q, h in enumerate((.10, .62, .95, 1.15, 1.45)): X.put(hall(clap((.95, .92, 1.12, .93, 1.25)[q])), P(k, f'clap_{q + 1}', h), .55, (0, 0, -.5, .1, .5)[q])
cl = [clap(R.uniform(.8, 1.3)) for _ in range(40)]; K = Desk(D); a, b2 = P(k, 'all_clap', 1.6), AT[k] + LEN[k]
for r in R.random(4200): K.put(cl[R.integers(40)], a + (b2 - a) * r ** .5, R.uniform(.05, .22) * .72, R.uniform(-1, 1))
K.cut(b2, 300); X.y += K.y
# 16 Oscar
k = 'oscar'; crowd(AT[k], AT[k] + LEN[k], .5, .5); kick(X, P(k, 'oscar_shot', .75), .9); net(X, P(k, 'net', .95), .5); com(k, P(k, 'voice', 1.0), 'GOAL! BRAZIL!', .95, .22); com(k, P(k, 'voice_small', 2.65), '...one.', .85, .10); whoosh(X, P(k, 'loew_breathes_out_THANK_YOU', 2.2), .5, .05)
# 17 paper, door, loop
k = 'paper'; flap(X, P(k, 'finds_paper', .20), 3, .4); P(k, 'cut_to_empty_line', .65); pr = nar + 1.1 * filt(nar, 1100, 5000); P(k, 'smile_dies', 1.15); say(k, P(k, 'line', 1.35), 'Would you tell him?', cut(pr, 8.03, 8.8), .21)
for h in (2.35, 2.68): X.boom(P(k, 'slow_step', h), 140, 70, .035, .3); X.hiss(AT[k] + h, .008, 900, 4000, .3)
h = P(k, 'door_shuts', 2.92); X.boom(h, 130, 60, .07, .8); X.hiss(h, .03, 200, 1500, .55)
h = P(k, 'lock', 3.04); X.hiss(h, .004, 1500, 5500, .5); X.hiss(h + .03, .004, 1000, 3900, .7)
a, b2 = P(k, 'note_G', LEN[k] - .85), P(k, 'note_B', LEN[k] - .43); y = tiles(whistle([(79, b2 - a - .06), (0, .06), (83, D - b2)], 1., .03, .012)); X.put(y, a, .22); X.put(y[int((D - a + .3) * S):], 0, .22)
# ---- desk
n = np.arange(V.N) / S; duck = np.zeros(V.N)
for l in LINES.values(): u = 1.9 if l['t'] < 3 else 1.4; duck = np.maximum(duck, np.interp(n, [l['t'] - .06, l['t'], l['end'], l['end'] + .12], [0, u, u, 0], left=0, right=0))
def lufs(y): r = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-', '-af', 'highpass=f=38,ebur128', '-f', 'null', '-'], input=y.T.astype(np.float32).tobytes(), capture_output=True).stderr.decode(errors='ignore'); return float(r.rsplit('I:', 1)[1].split()[0])
M = Desk(D); tone = filt(R.normal(size=V.N), 120, 900); tone *= .0016 / tone.std(); tone[int((POINTS['bar']['DING'] + .4) * S):int(POINTS['bar']['ball_drops_in'] * S)] = 0      # a little air everywhere except in the long hang
M.y = tone + V.y + X.y * (1 - .42 * duck) + C.y * (1 - .55 * duck); M.save(O + '/mix.wav', -13.6 - lufs(M.y), .8)
json.dump({'dur': D, 'shots': {k: {'from': AT[k], 'to': round(AT[k] + LEN[k], 3), 'len': LEN[k], 'points': POINTS.get(k, {})} for k in LEN}, 'lines': LINES}, open(O + '/lens.json', 'w'), indent=1, ensure_ascii=False)
print(D); [print(v['t'], v['end'], v['text'], 'TEMP' if v['temp'] else '') for v in LINES.values()]
print({k: [round(POINTS[k]['net_tick' if k == 'g5' else 'net'] - AT[k], 2), LEN[k]] for k in ('g1', 'g2', 'g3', 'g4', 'g5')})
