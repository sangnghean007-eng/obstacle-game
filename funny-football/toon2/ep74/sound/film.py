"""Ep74 "HE MISSED THE MEETING", the whole 26 s in stereo: python3 film.py [out_dir] -> mix.wav, mix-no-voice.mp3, lens.json
His whistle is the thread: behind the door, on drums, on brass, dead at the crossbar, slow at the end, and into frame one again."""
import sys, os, json; from kit import *; import bar
O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/e74/film'; os.makedirs(O, exist_ok=True); D = 26.; BT = 60 / 138
T = dict(knock=[1.31, 1.47], pen_signs=[3.42, 4.14, 4.70], pen_flies=[3.91, 4.63, 5.19], stamp=6.06, flush=6.5, sign_vacant=6.86, door_burst=7.0, paper_sticks=7.30, pitch=7.62, lullaby=8.2, rush=8.90, soft_ball=10.2, goal_kick=10.72, net=10.94, brass=11.15, slide=[11.35, 12.1], knees=[12.50, 13.04, 13.70, 13.94], loew_slides=[13.37, 13.70], mirror_cuts=[14.0, 14.5, 15.0], bar_shot=15.5, claps=[21.05, 21.45, 21.55, 21.85], all_clap=21.95, arms_up=22.8, paper=23.16, slow_steps=[24.05, 24.33], door_shuts=24.6, lock=24.72, slow_notes=[25.15, 25.57])      # from canh/canh.json; change a time here and the sound follows
V, X, C = Desk(D), Desk(D), Desk(D); LINES = {}
# ---- voices
nar, c3, c1 = rd('ep74/nar_take1.mp3'), rd('ep74/com_take3.mp3'), rd('ep74/com_take1.mp3')
def seg(x, a, b, lv): y = x[int(a * S):int(b * S)].copy(); k = int(.012 * S); y[:k] *= np.linspace(0, 1, k); y[-k * 2:] *= np.linspace(1, 0, k * 2); return nrm(y, lv)
def say(k, parts, t0, words, pan=0.):
    t = t0; ws = []
    for (x, a, b, lv, gap), w in zip(parts, words): y = seg(x, a, b, lv); V.put(y, t, 1, pan); ws.append([w, round(t, 3), round(t + b - a, 3)]); t += b - a + gap
    LINES[k] = {'t': round(t0, 3), 'end': ws[-1][2], 'parts': ws}
say('n1', [(nar, .19, 1.32, .17, .36), (nar, 1.73, 3.08, .17, 0)], .06, ['Legend says...', 'this man missed a meeting.'])
say('n2', [(nar, 3.84, 4.47, .17, .13), (nar, 4.92, 5.45, .17, .19), (nar, 5.88, 7.42, .17, 0)], 2.98, ['Five-nil up.', 'The deal?', "Don't humiliate Brazil."])
pa = lambda x: x + np.pad(filt(x, 400, 3000), (int(.11 * S), 0))[:len(x)] * .12            # the ground's loudspeaker, one slap of echo
say('c1', [(pa(c3), 2.5, 3.3, .21, .05), (pa(c1), .87, 1.78, .21, 0)], 10.98, ['Schürrle!', 'Six!'])
pres = nar + 1.1 * filt(nar, 1100, 5000)            # said quietly: lift what a phone can play
say('n3', [(pres, 8.03, 8.8, .21, 0)], 23.38, ['Would you tell him?'])
# ---- 0-6.5 the door, the deal. He never stops whistling, he only gets further away
w = whistle(TUNE, BT); near = tiles(w); i = int(3.0 * S); X.put(near[:i] * np.interp(np.arange(i) / S, [0, .1, .3, 2.9, 3.], [1.5, 1.5, 1, 1, .6]), 0, .17, 0, 'whistle_first_note')
far = filt(near[i:int(6.5 * S)], 1500); X.put(far, 3.0, .055, .5, 'whistle_far_behind_the_door')
for h in T['knock']: X.boom(h, 330, 170, .022, .45, 'knock' if h == T['knock'][0] else None, -.2); X.hiss(h, .006, 800, 3500, .5, -.2)
X.put(tiles(filt(R.normal(size=int(.2 * S)), 300, 1200) * np.exp(-tt(.2) / .03)), 3.0, .12)
def pen(t0, d, pan): t = tt(d); X.put(filt(R.normal(size=len(t)), 2200, 7000) * np.maximum(0, np.sin(2 * np.pi * 11 * t)) ** .5 * np.sin(np.pi * t / d) ** .5, t0, .16, pan)
for j, (a, h) in enumerate(zip(T['pen_signs'], T['pen_flies'])): pen(a + .06, h - a - .10, (-.5, 0, .5)[j]); X.hiss(h, .012, 700, 3500, .4, (-.4, .1, .6)[j]); X.cue += [(f'pen_signs_{j + 1}', a), (f'pen_flies_{j + 1}', h)]
X.boom(T['stamp'], 150, 50, .09, 1.1, 'loew_stamps'); X.hiss(T['stamp'], .012, 400, 3000, .9)
for h in (.07, .12, .16): X.hiss(T['stamp'] + h, .006, 1500, 6000, .22, .4)                 # everything on the table jumps
# ---- 6.5-10.9 he is out: flush, door, drums; the others get a lullaby
t = tt(1.0); fl = filt(R.normal(size=len(t)), 250, 2600) * np.interp(t, [0, .06, .45, 1.], [0, 1, .7, 0]) * (1 + .5 * np.sin(2 * np.pi * (7 + 9 * t) * t)); X.put(tiles(fl), T['flush'], .30, 0, 'flush')
for q in range(5): X.hiss(T['flush'] + .06 + q * .075, .008, 500, 2200, .25, (.2, -.2)[q % 2]); X.boom(T['flush'] + .06 + q * .075, 190, 120, .015, .2)
X.cue.append(('door_rattles', T['flush'])); X.hiss(T['sign_vacant'], .005, 1300, 5000, .5, 0, 'sign_turns_to_vacant')
def flap(t0, n, g, pan, name=None):
    for q in range(n): X.hiss(t0 + q * .055, .018, 1500, 7000, g * (1 - .1 * q), pan, name if q == 0 else None)
flap(T['paper_sticks'], 3, .4, .2, 'paper_sticks_to_boot'); X.boom(T['door_burst'], 170, 60, .07, 1., 'door_bursts_open'); X.hiss(T['door_burst'], .03, 300, 4000, .9)
t0 = T['door_burst'] + .02; nb = 8
for q in range(nb):
    u = q / nb; g, pn = np.interp(t0 + q * BT, [7, 8.1, 8.2, 8.55, 8.9, 9.3, 9.8, 10.7], [1, 1, .10, .16, .9, .22, .12, .5]), np.interp(t0 + q * BT, [7, 8.1, 8.2, 8.9, 9.7, 10.7], [0, .3, .8, 0, -.8, 0])
    for f, a in ((0, .22), (.333, .08), (.667, .11)): X.put(snare(), t0 + (q + f) * BT, a * g, pn)
    X.put(bdrum(), t0 + q * BT, .6 * g, pn * .5); X.put(tuba((48, 43)[q % 2], .3), t0 + q * BT, .22 * g, pn * .5)
X.cue.append(('his_drums', round(t0, 3))); X.cue.append(('he_rushes_past_the_team', T['rush'])); X.put(w[:int((T['lullaby'] - t0) * S)], t0, .22)
t = tt(.5); X.put(filt(R.normal(size=len(t)), 400, 3500) * np.sin(np.pi * (t / .5) ** 1.3), T['rush'] - .29, .14, 0)
def box(m, d): t = tt(d); f = hz(m); return (np.sin(2 * np.pi * f * t) * np.exp(-2.6 * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-9 * t) + .12 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-22 * t)) * np.minimum(1, (d - t) / .05)
L = Desk(D); h = T['lullaby']
for m, l in ((88, .5), (84, .25), (86, .5), (79, .25), (81, .5), (84, .25), (79, .5), (76, .25), (77, .5)): L.put(box(m, 1.4), h, .17, .1); L.put(box(m - 12, 1.4), h, .06, -.2); h += l * 1.04
for q, ch in enumerate(((60, 64, 67), (57, 60, 65))):
    for m in ch: t = tt(1.7); L.put(sum(np.sin(2 * np.pi * hz(m) * k * t * (1 + .001 * k)) / k ** 1.8 for k in (1, 2, 3)) * np.sin(np.pi * np.minimum(1, t / 1.7)) ** .6, T['lullaby'] + q * 1.5, .045)
L.cut(T['goal_kick'], 3); X.y += L.y; X.cue.append(('lullaby', T['lullaby'])); X.cue.append(('lullaby_cut_dead', T['goal_kick']))
tb = rd('ep73/ball_touch.wav'); X.put(nrm(tb, .08), T['soft_ball'], 1, .3, 'lahm_soft_pass')
k = rd('penalty_kick_net.mp3'); k = k[np.argmax(np.abs(k) > .12 * np.abs(k).max()):][:int(.09 * S)]; k = k / np.abs(k).max(); X.put(k, T['goal_kick'], .7, 0, 'goal_6_kick'); X.boom(T['goal_kick'], 150, 48, .08, 1.); X.hiss(T['goal_kick'], .014, 700, 6000, .9)
def net(t0, g): t = tt(.34); X.put(filt(R.normal(size=len(t)), 1300, 6500) * (np.exp(-((t - .03) / .025) ** 2) + .55 * np.exp(-((t - .12) / .05) ** 2) + .2 * np.exp(-((t - .24) / .05) ** 2)), t0 - .01, g, .1, 'net')
net(T['net'], .55)
# ---- 10.9-15.5 only he is happy: brass from the pick-up; the stadium holds its breath behind it
cr = nrm(rd('ep70/crowd_tense.mp3'), .05); cr = np.concatenate([cr] * 4); f = lambda t, tp, g: np.interp(t, tp, g); n = np.arange(int((15.5 - T['pitch']) * S)) / S + T['pitch']; C.put(cr[:len(n)] * f(n, [T['pitch'], T['pitch'] + .05, 10.7, 10.95, 15.5], [0, .5, .5, 1.0, .9]), T['pitch'], 1, 0, 'cut_to_the_pitch')
oo = nrm(rd('../ooh_crowd.wav'), .09); C.put(oo[:int(1.4 * S)] * np.linspace(1, 0, len(oo[:int(1.4 * S)])), T['net'] + .85, 1, -.3, 'home_crowd_groans')
beat = (T['bar_shot'] - T['brass']) / 10; X.band(T['brass'], 10, beat, .95, start=14); lay = Desk(D); lay.put(filt(np.concatenate([np.pad(horn(m or 84, l * beat * .92, 1.2) * (.5 if m else 0), (0, max(0, int(l * beat * S) - int(l * beat * .92 * S)))) for m, l in (TUNE[-2:] + TUNE[:11])]), 900, 7000), T['brass'], .26, .1); X.y += lay.y; X.cue.append(('brass_band', T['brass'])); BEATS = [round(T['brass'] + q * beat, 3) for q in range(10)]
a, b = T['slide']; t = tt(b - a); X.put(filt(R.normal(size=len(t)), 300, 2800) * np.interp(t / (b - a), [0, .06, .5, 1], [0, 1, .6, 0]), a, .16, 0, 'knee_slide')
a, b = T['loew_slides']; t = tt(b - a); X.put(np.sin(2 * np.pi * np.cumsum(np.linspace(620, 300, len(t)) + 25 * np.sin(2 * np.pi * 31 * t)) / S) * np.sin(np.pi * t / (b - a)) ** .5, a, .10, -.2, 'loew_slides_down')
for q, h in enumerate(T['knees']): X.boom(h, 105, 52, .05, (.55, .55, .45, .8)[q], f'team_knees_{q + 1}', (-.6, .5, -.2, .7)[q]); X.hiss(h, .02, 250, 1600, .4, (-.6, .5, -.2, .7)[q])
for q, h in enumerate(T['mirror_cuts']):
    for e in range(3): X.boom(h + .04 + e * .13, 240, 125, .03, .6, f'dugout_banging_{q + 1}' if e == 0 else None, (.6, -.6)[e % 2]); X.hiss(h + .04 + e * .13, .012, 500, 2600, .5, (.6, -.6)[e % 2])
flap(T['mirror_cuts'][2] + .02, 6, .4, -.5, 'hummels_shakes_the_paper')
# ---- 15.5-21 the crossbar, as accepted
b = bar.build(True); i = int(T['bar_shot'] * S); X.y[:, i:] *= 0; C.y[:, i:] *= 0; X.y[:, i:i + b.N] += b.y; X.cue += [(n, round(T['bar_shot'] + t, 3)) for n, t in b.cue]
# ---- 21-23 one clap, then thousands
def clap(br=1.): t = tt(.09); e = sum(np.exp(-np.maximum(0, t - o) / .0035) * (t >= o) for o in (0, .007, .015)) * .5 + np.exp(-t / .016) * (t > .015); y = filt(R.normal(size=len(t)), 750 * br, 3000 * br) * e; return y / np.abs(y).max()
def hall(x): t = tt(.9); ir = filt(R.normal(size=len(t)), 300, 3500) * np.exp(-t / .22); ir /= np.sqrt((ir ** 2).sum()); return np.pad(x, (0, len(t)))[:len(x) + len(t)] + np.pad(fftconvolve(x, ir), (0, 1)) * .5
for q, h in enumerate(T['claps']): X.put(hall(clap((.95, .92, 1.12, 1.25)[q])), h, (.62, .5, .5, .5)[q], (0, 0, .2, -.3)[q], f'clap_{q + 1}')
K = Desk(D); cl = [clap(R.uniform(.8, 1.3)) for _ in range(40)]; u = R.random(3200)
for r in u: h = T['all_clap'] + 1.35 * r ** .45; K.put(cl[R.integers(40)], h, R.uniform(.05, .22) * .72, R.uniform(-1, 1))
gate = f(np.arange(K.N) / S, [21.9, 22.9, 23.0, 23.02, 23.02, 24.0], [1, 1, 1, 1, 0, 0]); out = [filt(K.y[c], 420) for c in (0, 1)]; g2 = f(np.arange(K.N) / S, [23.0, 23.02, 24.1], [0, 1.4, 0]); K.y = K.y * gate + np.array(out) * g2; X.y += K.y; X.cue.append(('thousands_clap', T['all_clap'])); X.cue.append(('cut_to_the_corridor', 23.0))
# ---- 23-26 the paper, the door, and two notes that need frame one
flap(T['paper'], 3, .4, -.2, 'he_finds_the_paper')
for h in T['slow_steps']: X.boom(h, 140, 70, .035, .3, 'slow_step' if h == T['slow_steps'][0] else None); X.hiss(h, .008, 900, 4000, .35)
X.boom(T['door_shuts'], 130, 60, .07, .8, 'door_shuts'); X.hiss(T['door_shuts'], .03, 200, 1500, .55)
for o, fr, g in ((0, 2100, .5), (.03, 1500, .7)): X.hiss(T['lock'] + o, .004, fr * .7, fr * 2.6, g, .2, 'lock_click' if o == 0 else None); X.boom(T['lock'] + o, 300, 180, .012, .3)
a, b2 = T['slow_notes']; e = tiles(whistle([(79, b2 - a - .06), (0, .06), (83, D - b2)], 1., .03, .012)); i = int((D - a) * S); X.put(e[:i], a, .22); X.cue += [('slow_note_G', a), ('slow_note_B', b2)]; tail = e[int((D - a + .3) * S):]; X.put(tail, 0, .22)      # what is left of the B rings on into second 0
# ---- desk
n = np.arange(V.N) / S; duck = np.zeros(V.N)
for k, l in LINES.items():
    for _, p, q in l['parts']: duck = np.maximum(duck, (1.6 if k == 'c1' else 1.4 if k == 'n1' else 1) * np.interp(n, [p - .06, p, q, q + .12], [0, 1, 1, 0], left=0, right=0))
def lufs(y): r = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-', '-af', 'highpass=f=38,ebur128', '-f', 'null', '-'], input=y.T.astype(np.float32).tobytes(), capture_output=True).stderr.decode(errors='ignore'); return float(r.rsplit('I:', 1)[1].split()[0])
M = Desk(D); M.y = V.y + X.y * (1 - .42 * duck) + C.y * (1 - .55 * duck); M.save(O + '/mix.wav', -13.4 - lufs(M.y), .8); M.y = X.y + C.y; M.save(O + '/mix-no-voice.mp3', -13.8 - lufs(M.y), .8)
json.dump({'dur': D, 'lines': LINES, 'sounds': sorted([[h, k] for k, h in X.cue + C.cue]), 'brass_beats': BEATS, 'opening_beat': round(BT, 4), 'times_used': T}, open(O + '/lens.json', 'w'), indent=1, ensure_ascii=False)
