"""Ep73 test scene "FALLING OFF MESSI", 5.6 s (film 10.6-16.2): stereo sound seen from inside the boot, 0 credits. python3 canh_thu.py [out_dir]
Dread, three laces snap, the world is sucked away, it comes back upside down and spinning, then a fanfare for the wrong thing."""
import os, sys, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); EL = os.path.join(H, '..', 'sfx', 'el'); OUT = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/messi-mot-giay/audio/canh-thu'
_a = sys.argv; sys.argv = [_a[0], '/tmp/_waltz']; from waltz import filt, pizz, hz, creak; sys.argv = _a
S = 48000; D = 5.6; N = int(D * S); T = np.arange(N) / S; R = np.random.default_rng(73); tt = lambda d: np.arange(int(d * S)) / S
SNAP = (1.84, 2.02, 2.22); VOID, BACK, UP = 2.34, 3.4, 4.6
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, f), '-ac', '1', '-ar', str(S), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def nrm(x, r): e = x[np.abs(x) > .02 * np.abs(x).max()]; return x / np.sqrt((e ** 2).mean()) * r
def trim(x, th=.02, fo=.04): i = np.where(np.abs(x) > th)[0]; x = x[max(0, i[0] - 400):i[-1] + 1500].copy(); n = int(fo * S); x[-n:] *= np.linspace(1, 0, n); return x
B = {k: np.zeros((2, N)) for k in ('voice', 'world', 'close', 'music')}      # world = what the boot hears from outside, bent by the spin
def put(b, x, t, g=1., pan=0.):
    i = int(t * S); n = min(len(x), N - i)
    if n > 0:
        for c, s in ((0, -1), (1, 1)): B[b][c, i:i + n] += x[:n] * g * np.cos(np.pi / 4 * (1 - s * pan)) * 1.414
LEN = {}
def say(k, x, t, b='voice'): put(b, x, t); LEN[k] = {'t': t, 'len': round(len(x) / S, 3)}; assert t + len(x) / S <= D, k
# ---- 0-1.8 the shadow of the studs: the heist band winds down like a dying record while a low note opens under it
say('b4', trim(nrm(rd('ep73/boot/b4.wav'), .15)), .04); say('b4x', trim(nrm(rd('ep73/boot/b4x.wav'), .19)), 1.12)
bt = 60 / 128; dry = np.zeros(N)
for i, m in enumerate((40, 43, 47, 46, 45, 43)): x = pizz(m, .42) + .3 * np.pad(pizz(m + 12, .3), (0, int(.42 * S) - int(.3 * S))); j = int(i * bt * S); dry[j:j + len(x)] += x[:N - j] * .16
v = np.interp(T, [0, .5, 1.75], [1, 1, .3]); put('music', np.interp(np.cumsum(v), np.arange(N), dry) * np.interp(T, [0, 1.6, 1.82], [1, .9, 0]), 0)
f = np.interp(T, [0, 1.8], [62, 41]); ph = np.cumsum(f) / S; put('close', filt(2 * (ph % 1) - 1 + 2 * (ph * 1.007 % 1) - 1, 260) * np.interp(T, [0, 1.75, 1.84, D], [0, .16, 0, 0]), 0)
put('close', nrm(creak(.6, 240, 520, 40), .05), 1.25, pan=.2)
# ---- 1.8-2.3 the laces: each a plucked cable, higher each time; the last one is left ringing
def cable(m, d, dec):
    t = tt(d); fr = hz(m) * (1 + .05 * np.exp(-t / .03)); p = 2 * np.pi * np.cumsum(fr) / S
    y = sum(np.sin(p * k * (1 + .0006 * k * k)) / k ** .8 * np.exp(-t * (dec + 1.6 * k)) for k in range(1, 9)); c = filt(R.normal(size=len(t)), 1200, 9000) * np.exp(-t / .006) * 2.2
    return (y * .32 + c) * np.minimum(1, (d - t) / .04)
for t0, m, p, g in zip(SNAP, (50, 57, 65), (-.6, .6, 0), (.75, .85, .8)): put('close', cable(m, 1.1 if m == 65 else .35, 2.2 if m == 65 else 7), t0, g, p)
t = tt(.3); put('close', np.sin(2 * np.pi * np.cumsum(140 * np.exp(-t / .05) + 48) / S) * np.exp(-t / .08), SNAP[2], .5)
# ---- 2.34-3.4 the void: one long thin whine, and one heartbeat
t = tt(BACK - VOID); e = np.minimum(1, t / .12) * np.minimum(1, (BACK - VOID - t) / .05); fr = 3150 * 2 ** (-t * .25); p = 2 * np.pi * np.cumsum(fr) / S
put('close', np.sin(p) * e * .026, VOID, pan=-.4); put('close', np.sin(p * 1.004) * e * .026, VOID, pan=.4)
for a, g in ((2.72, .42), (2.9, .3)): t = tt(.2); put('close', np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t / .06) + 45) / S) * np.exp(-t / .05), a, g)
t = tt(.3); put('close', filt(R.normal(size=len(t)), 400, 5000) * (t / .3) ** 3 * .22, BACK - .3)       # the air rushes back in
# ---- the outside world: crowd, running sock, the commentator. It is swallowed at the last snap and returns bent and turning with the boot
w = np.zeros(N); c = rd('ep70/crowd_tense.mp3'); w += nrm(c[:N], .05) * np.interp(T, [0, 1.8, 2.24, VOID, BACK, BACK + .05, UP, D], [.7, 1, 1.5, 0, 0, 1.5, 1.2, .8])
def into(x, t, g=1.): i = int(t * S); n = min(len(x), N - i); w[i:i + n] += x[:n] * g
ss, bs = rd('ep73/sock_step.wav'), rd('ep73/boot_step.wav')
for k in range(5): into(ss if k % 2 else bs, BACK + .06 + k * .235, .5 * .78 ** k)                            # one boot, one sock, getting smaller
tk = rd('ep73/c_take1.mp3'); tk = tk / np.abs(tk).max(); x = trim(tk[int(.46 * S):int(1.62 * S)]); into(x, BACK + .02, .42); LEN['c_boot'] = {'t': BACK + .02, 'len': round(len(x) / S, 3)}
sp = np.interp(T, [0, BACK, BACK + .001, UP, UP + .001, D], [0, 0, 1, 1, 0, 0]); turn = 2 * np.pi * (T - BACK) / 1.2 * 1.25                  # 1.25 turns in 1.2 s
back = np.interp(T - sp * (.0045 * (1 - np.cos(turn * 2))), T, w); far = filt(back, 900); a = .5 + .5 * np.sin(turn)               # wow in pitch, dull when it faces away
q = np.where(sp > 0, back * (.55 + .45 * a) + far * .5 * (1 - a), back); pn = sp * .75 * np.cos(turn)
for ch, s in ((0, -1), (1, 1)): B['world'][ch] += q * np.cos(np.pi / 4 * (1 - s * pn)) * 1.414
L = int(.9 * S); d = int(.19 * S)
for ch, o in ((0, 0), (1, .03)): k = d + int(o * S); z = np.zeros(N); z[k:] = filt(q * sp, 2200)[:-k]; B['world'][ch] += z * .3                # a stadium echo, wide
put('close', rd('ep73/boot_spin.wav'), BACK - .05, .28, -.3)
# ---- 4.6 two hands, straight up, gold: the biggest, cheapest fanfare; the commentator, clear again, tells us it is for nothing
t = tt(.28); put('close', filt(R.normal(size=len(t)), 700, 7000) * (t / .28) ** 2 * .3, UP - .28)
t = tt(.5); put('close', np.sin(2 * np.pi * np.cumsum(120 * np.exp(-t / .06) + 50) / S) * np.exp(-t / .12), UP, .6)
def brass(ns, d):
    t = tt(d); y = 0
    for n in ns:
        for de in (-.07, .06): y = y + 2 * (np.cumsum(hz(n + de) * (1 + .004 * np.sin(2 * np.pi * 5.5 * t))) / S % 1) - 1
    return (filt(y, 1300) + .5 * filt(y, 1300, 4200)) * np.minimum(1, t / .015) * np.minimum(1, (d - t) / .05) * .045
for a, n, dd in ((0, (50, 62, 66, 69), .1), (.12, (50, 62, 66, 69), .1), (.24, (50, 62, 66, 69), .1), (.36, (50, 66, 69, 74, 78), .62)): put('music', brass(n, dd), UP + a, 1.5 if a > .3 else 1.1, -.15)
for a, p in ((0, -.7), (.13, .7), (.42, -.3), (.66, .5)): t = tt(.12); put('close', filt(R.normal(size=len(t)), 700, 6000) * np.exp(-t / .012), UP + a, .4, p)
t = tt(.95); put('close', filt(R.normal(size=len(t)), 5000, 14000) * np.exp(-t / .3) * np.minimum(1, t / .003), UP, .16)                  # cymbal
going = trim(tk[int(1.76 * S):int(2.76 * S)]); say('c_going', going[:int((D - UP - .01) * S)] * .6, UP + .005)
# ---- mix
vv = np.zeros(N)
for k in ('b4', 'b4x', 'c_going'): a, e = LEN[k]['t'], LEN[k]['t'] + LEN[k]['len']; vv = np.maximum(vv, np.interp(T, [a - .08, a, e, e + .15], [0, 1, 1, 0], left=0, right=0))
y = B['voice'] + B['world'] * (1 - .3 * vv) + B['close'] * (1 - .25 * vv) + B['music'] * (1 - .4 * vv); n = int(.03 * S); y[:, -n:] *= np.linspace(1, 0, n)
os.makedirs(OUT, exist_ok=True); json.dump(LEN | {'snaps': SNAP, 'void': VOID, 'back': BACK, 'fanfare': UP, 'turns': 1.25}, open(OUT + '/lens.json', 'w'), indent=1)
raw = y.T.astype(np.float32).tobytes(); I = ['-f', 'f32le', '-ar', str(S), '-ac', '2', '-i', '-']
o = subprocess.run(['ffmpeg', '-hide_banner', *I, '-af', 'highpass=f=38,ebur128', '-f', 'null', '-'], input=raw, capture_output=True).stderr.decode(errors='ignore'); lu = float(o.rsplit('I:', 1)[1].split()[0])
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-af', f'highpass=f=38,volume={-14 - lu:.2f}dB,alimiter=limit=.79:level=0:release=60', '-ar', str(S), '-c:a', 'pcm_s16le', OUT + '/mix.wav'], input=raw, check=True)
print('LUFS before gain', lu, json.dumps(LEN))
