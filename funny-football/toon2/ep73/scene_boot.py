"""Ep73 test scene "HE LOSES THE BOOT AND ASSISTS ANYWAY", 10.6 s, stereo, 0 new credits (all lines from the recorded takes). python3 scene_boot.py [out_dir]
Dread, three laces snap, the world is sucked away and returns spinning; boot-sock-boot-sock run; hush; the left foot; a goal in a silent stadium; one lonely boot."""
import os, sys, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/messi-mot-giay/audio/canh-thu'
_a = sys.argv; sys.argv = [_a[0], '/tmp/_waltz']; from waltz import filt, pizz, hz, creak; sys.argv = _a
from pieces import piece, rd, nrm, S
D = 10.6; N = int(D * S); T = np.arange(N) / S; R = np.random.default_rng(73); tt = lambda d: np.arange(int(d * S)) / S
SNAP = (1.84, 2.02, 2.22); VOID, BACK, RUN, HUSH, HIT, FLY, NET, VIDAL, PLANT = 2.34, 3.4, 4.5, 6.4, 7.9, 8.5, 9.05, 8.75, 7.1
SOCK, BOOT = (4.66, 5.31, 5.96, 6.60), (4.99, 5.63, 6.28)
B = {k: np.zeros((2, N)) for k in ('voice', 'world', 'close', 'music')}      # world = what the boot hears from outside, bent by the spin
def put(b, x, t, g=1., pan=0.):
    i = int(t * S); n = min(len(x), N - i)
    if n > 0:
        for c, s in ((0, -1), (1, 1)): B[b][c, i:i + n] += x[:n] * g * np.cos(np.pi / 4 * (1 - s * pan)) * 1.414
def trim(x, th=.02, fo=.04): i = np.where(np.abs(x) > th)[0]; x = x[max(0, i[0] - 400):i[-1] + 1500].copy(); n = int(fo * S); x[-n:] *= np.linspace(1, 0, n); return x
LEN = {}
def say(k, x, t, b='voice'): put(b, x, t); LEN[k] = {'t': t, 'len': round(len(x) / S, 3)}; assert t + len(x) / S <= D, k
# ---- 0-1.8 the shadow of the studs: the heist band winds down like a dying record while a low note opens under it
say('b4', piece('b4'), .04); say('b4x', piece('b4x'), 1.17)
bt = 60 / 128; dry = np.zeros(N)
for i, m in enumerate((40, 43, 47, 46, 45, 43)): x = pizz(m, .42) + .3 * np.pad(pizz(m + 12, .3), (0, int(.42 * S) - int(.3 * S))); j = int(i * bt * S); dry[j:j + len(x)] += x[:N - j] * .08
v = np.interp(T, [0, .5, 1.75], [1, 1, .3]); put('music', np.interp(np.cumsum(v), np.arange(N), dry) * np.interp(T, [0, 1.6, 1.82], [1, .9, 0]), 0)
f = np.interp(T, [0, 1.8], [62, 41]); ph = np.cumsum(f) / S; put('close', filt(2 * (ph % 1) - 1 + 2 * (ph * 1.007 % 1) - 1, 260) * np.interp(T, [0, 1.75, 1.84, D], [0, .2, 0, 0]), 0)
t = tt(.5); put('close', np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t / .08) + 36) / S) * np.exp(-t / .14), 1.06, .75)       # the studs block out the sun
put('close', nrm(creak(.6, 240, 520, 40), .05), 1.25, pan=.2)
# ---- 1.8-2.3 the laces: each a plucked cable, higher each time; the last one is left ringing
def cable(m, d, dec):
    t = tt(d); fr = hz(m) * (1 + .05 * np.exp(-t / .03)); p = 2 * np.pi * np.cumsum(fr) / S
    y = sum(np.sin(p * k * (1 + .0006 * k * k)) / k ** .8 * np.exp(-t * (dec + 1.6 * k)) for k in range(1, 9)); c = filt(R.normal(size=len(t)), 1200, 9000) * np.exp(-t / .006) * 2.2
    return (y * .32 + c) * np.minimum(1, (d - t) / .04)
for t0, m, p, g in zip(SNAP, (50, 57, 65), (-.6, .6, 0), (.42, .5, .6)): put('close', cable(m, 1.1 if m == 65 else .35, 2.2 if m == 65 else 7), t0, g, p)
t = tt(.3); put('close', np.sin(2 * np.pi * np.cumsum(140 * np.exp(-t / .05) + 48) / S) * np.exp(-t / .08), SNAP[2], .5)
no = piece('no')[int(1.33 * S):]; n = len(no); no = no * np.interp(np.arange(n), [0, .3 * S, n], [1, 1, .25])                  # one long clear NO as it flies off, not three chopped ones
say('no', no * 1.1, 2.24)
# ---- 2.34-3.4 the void: one long thin whine, and one heartbeat
t = tt(BACK - VOID); e = np.minimum(1, t / .12) * np.minimum(1, (BACK - VOID - t) / .05); e = e * np.interp(t, [0, .3, .5], [1, 1, .35]); fr = 3150 * 2 ** (-t * .25); p = 2 * np.pi * np.cumsum(fr) / S
put('close', np.sin(p) * e * .026, VOID, pan=-.4); put('close', np.sin(p * 1.004) * e * .026, VOID, pan=.4)
for a, g in ((2.86, .3),): t = tt(.2); put('close', np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t / .06) + 45) / S) * np.exp(-t / .05), a, g)
t = tt(.3); put('close', filt(R.normal(size=len(t)), 400, 5000) * (t / .3) ** 3 * .22, BACK - .3)       # the air rushes back in
leo = piece('leo'); say('leo', leo, 2.90)                                      # the smallest sound in the film: it calls after its foot
for k in (1, 2): put('close', filt(leo, 2500), 2.90 + .21 * k, .25 / k, (-.7, .7)[k - 1])
# ---- the outside world: crowd, running sock, the commentator. It is swallowed at the last snap and returns bent and turning with the boot
c = rd('ep70/crowd_tense.mp3'); amb = nrm(c[:N], .05)
w = amb * np.interp(T, [0, 1.8, 2.24, VOID, BACK, BACK + .05, RUN, D], [.15, .25, 1.5, 0, 0, 1.0, .9, .9]) * (T < RUN + .1)
def into(x, t, g=1.): i = int(t * S); n = min(len(x), N - i); w[i:i + n] += x[:n] * g
ss, bs = rd('ep73/sock_step.wav'), rd('ep73/boot_step.wav')
for k in range(4): into(ss if k % 2 else bs, BACK + .06 + k * .27, .5 * .78 ** k)                             # one boot, one sock, getting smaller
say('c_boot', nrm(trim(rd('ep73/c_take1.mp3')[:int(1.62 * S)]), .21), 3.5)                                                       # straight and clear: only the crowd spins
oo = nrm(rd('../ooh_crowd.wav'), .035); into(oo[:int(1.1 * S)], BACK + .05)
sp = np.interp(T, [0, BACK, BACK + .001, RUN - .25, RUN, D], [0, 0, 1, 1, 0, 0]); turn = 2 * np.pi * np.clip((T - BACK) / (RUN - BACK), 0, 1) * 1.25                  # 1.25 turns, then upright
back = np.interp(T - sp * (.0045 * (1 - np.cos(turn * 2))), T, w); far = filt(back, 900); a = .5 + .5 * np.sin(turn)               # wow in pitch, dull when it faces away
q = np.where(sp > 0, back * (.55 + .45 * a) + far * .5 * (1 - a), back); pn = sp * .75 * np.cos(turn)
for ch, s in ((0, -1), (1, 1)): B['world'][ch] += q * np.cos(np.pi / 4 * (1 - s * pn)) * 1.414
L = int(.9 * S); d = int(.19 * S)
for ch, o in ((0, 0), (1, .03)): k = d + int(o * S); z = np.zeros(N); z[k:] = filt(q * sp, 2200)[:-k]; B['world'][ch] += z * .3                # a stadium echo, wide
put('close', rd('ep73/boot_spin.wav'), BACK - .05, .28, -.3)
# ---- 4.5-6.6 the run: boot, sock, boot, sock, close and dry; a low string engine climbs under it, the home crowd swells
env = np.interp(T, [0, RUN, RUN + .3, HUSH - .05, HUSH, D], [0, .5, .8, 1.9, 0, 0]); B['world'][0] += amb * env; B['world'][1] += np.roll(amb, 900) * env
for t0 in BOOT: put('close', nrm(bs, .2), t0 - .012, 1., .25); t = tt(.12); put('close', filt(R.normal(size=len(t)), 1800, 7000) * np.exp(-t / .01), t0, .5, .25)      # studs: a hard clack
for t0 in SOCK[:3]: put('close', filt(nrm(ss, .2), 1600), t0 - .012, 1.35, -.25); t = tt(.1); put('close', filt(R.normal(size=len(t)), 250, 1400) * np.exp(-t / .022), t0, .6, -.25)   # a wet slap
st = .3235 / 2; k = 0                                                                                             # sixteenths locked to his feet
while RUN + .16 + k * st < HUSH - .1:
    m = (38, 50, 45, 50, 41, 53, 48, 53, 43, 55, 50, 55, 45, 57)[k % 14]; d = .15; t = tt(d); f = hz(m); y = filt(2 * (f * t % 1) - 1 + 2 * (f * 1.006 * t % 1) - 1, 900 + 130 * k) * np.minimum(1, t / .006) * np.exp(-t / .06)
    put('music', y, RUN + .16 + k * st, .10 + .009 * k, (-.3, .3)[k % 2]); k += 1
for t0 in BOOT + SOCK[1:3]: t = tt(.35); put('music', np.sin(2 * np.pi * np.cumsum(85 * np.exp(-t / .05) + 46) / S) * np.exp(-t / .1), t0, .4)
say('c_going', nrm(trim(rd('ep73/c_take1.mp3')[int(1.76 * S):int(2.76 * S)]), .23), 5.3)
# ---- 6.6-7.3 the left boot: everything stops for it; one tiny sock-in-grass; nothing at all; then the loudest sound of the film
say('l2', trim(piece('l2'), .03, .06), 6.4)
put('close', filt(nrm(ss, .13), 1100), PLANT - .012, 1., -.15); t = tt(.3); put('close', filt(R.normal(size=len(t)), 250, 1100) * (R.random(len(t)) > .98) * np.exp(-t / .12), PLANT + .02, 2.2, -.15)      # the sock digs in, grass tears
for t0, g0 in ((7.34, .36), (7.5, .24)): t = tt(.24); put('close', (np.sin(2 * np.pi * np.cumsum(75 * np.exp(-t / .05) + 50) / S) + .25 * np.sin(2 * np.pi * np.cumsum(150 * np.exp(-t / .05) + 105) / S)) * np.exp(-t / .055), t0, g0)      # one heart, lub-dub, then .15 s of nothing
t = tt(1.5); put('close', np.sin(2 * np.pi * np.cumsum(150 * np.exp(-t / .07) + 34) / S) * np.exp(-t / .38), HIT, 1.5); put('close', filt(R.normal(size=len(t)), 300, 6000) * np.exp(-t / .03), HIT, 1.1)
put('close', nrm(rd('ep73/ball_touch.wav'), .3), HIT - .01); k1 = rd('penalty_kick_net.mp3'); put('close', nrm(k1[:int(.28 * S)], .32), HIT)
put('close', nrm(rd('ep70/trailer_boom.mp3'), .2)[:int(1.1 * S)] * np.linspace(1, 0, int(1.1 * S)), HIT)
slow = np.interp(np.arange(int(.7 * S)) * .45, np.arange(len(c)), c); slow = filt(nrm(slow, .07), 700) * np.sin(np.linspace(0, np.pi, len(slow))); put('world', slow, HIT + .02, 1.)       # the world at 45% speed
t = tt(.65); p = 2 * np.pi * np.cumsum(2100 * 2 ** (-t)) / S
for s_ in (-1, 1): put('close', np.sin(p * (1 + .003 * s_)) * np.exp(-t / .3) * np.minimum(1, t / .02), HIT + .03, .022, .5 * s_)
# ---- 7.95-9 the pass tears across; net; the home stadium says nothing, only the commentator does
t = tt(VIDAL - FLY); u = t / t[-1]; nz = R.normal(size=len(t)); y = (filt(nz, 500, 1600) * (1 - u) + filt(nz, 1800, 6500) * u) * u ** 1.2 * .5; pn = 2 * u - 1
for ch, s_ in ((0, -1), (1, 1)): i = int(FLY * S); B['close'][ch, i:i + len(y)] += y * np.cos(np.pi / 4 * (1 - s_ * pn)) * 1.2
put('close', nrm(k1[:int(.2 * S)], .24), VIDAL, 1., .5); put('close', nrm(rd('ep73/ball_touch.wav'), .16), VIDAL - .01, 1., .5)                       # Vidal meets it first time
t = tt(NET - VIDAL); u = t / t[-1]; put('close', filt(R.normal(size=len(t)), 1500, 6000) * (1 - u) * np.minimum(1, t / .02), VIDAL + .02, .2, .4)
put('close', nrm(k1[int(.3 * S):int(1.1 * S)], .15) * np.linspace(1, 0, int(1.1 * S) - int(.3 * S)), NET, 1., .4); t = tt(.4); put('close', np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t / .05) + 45) / S) * np.exp(-t / .1), NET, .6)
g = piece('c_goal'); say('c_goal', g, round(NET + .06, 2))
for k, pp in ((1, -.7), (2, .7), (3, -.4)): put('world', filt(g, 2400 - 500 * k), NET + .06 + .23 * k, .16 / k, pp)                      # it bounces round an empty-sounding ground
put('world', nrm(rd('cough_single.mp3'), .02), 10.05, 1., .6)
# ---- 9-10 the right boot alone: wind, one cricket
n = int(1.3 * S); y = filt(R.normal(size=n), 250, 900) * np.sin(np.linspace(0, np.pi, n)) * (1 + .5 * np.sin(np.linspace(0, 9, n))); put('close', y, 9.3, .05)
cr = nrm(rd('crickets_silence.mp3')[int(.5 * S):int(1.3 * S)], .02); cr[:4000] *= np.linspace(0, 1, 4000); cr[-9000:] *= np.linspace(1, 0, 9000); put('close', cr, 9.75, 1., -.3)
# ---- mix
vv = np.zeros(N)
for k in LEN: a, e = LEN[k]['t'], LEN[k]['t'] + LEN[k]['len']; vv = np.maximum(vv, np.interp(T, [a - .12, a, e, e + .2], [0, 1, 1, 0], left=0, right=0))
y = B['voice'] + B['world'] * (1 - .72 * vv) + B['close'] * (1 - .5 * vv) + B['music'] * (1 - .7 * vv); n = int(.03 * S); y[:, -n:] *= np.linspace(1, 0, n)
os.makedirs(OUT, exist_ok=True); json.dump(LEN | {'snaps': SNAP, 'void': VOID, 'back': BACK, 'sock': SOCK, 'boot': BOOT, 'plant': PLANT, 'hit': HIT, 'vidal': VIDAL, 'net': NET, 'turns': 1.25}, open(OUT + '/lens106.json', 'w'), indent=1)
raw = y.T.astype(np.float32).tobytes(); I = ['-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-']
o = subprocess.run(['ffmpeg', '-hide_banner', *I, '-af', 'highpass=f=38,ebur128', '-f', 'null', '-'], input=raw, capture_output=True).stderr.decode(errors='ignore'); lu = float(o.rsplit('I:', 1)[1].split()[0])
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-af', f'highpass=f=38,volume={-14 - lu:.2f}dB,alimiter=limit=.84:level=0:release=60', '-ar', str(S), '-c:a', 'pcm_s16le', OUT + '/mix106.wav'], input=raw, check=True)
print('LUFS before gain', lu, json.dumps(LEN))
