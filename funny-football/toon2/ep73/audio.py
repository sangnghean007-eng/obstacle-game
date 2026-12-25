"""Ep73 THE WRONG BOOT: the whole sound mix, made from script times. python3 audio.py [out_dir]
Reads script.json (line and cue times) from the shared folder when it is there; writes the lines, lens.json and mix.wav (48 kHz)."""
import os, sys, json, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt
H = os.path.dirname(os.path.abspath(__file__)); EL = os.path.join(H, '..', 'sfx', 'el'); P = '/mnt/project-files/messi-mot-giay'; OUT = sys.argv[1] if len(sys.argv) > 1 else P + '/audio'
S = 48000; SC = json.load(open(P + '/script.json')) if os.path.exists(P + '/script.json') else {'dur': 24, 'lines': [], 'cues': []}
D = float(SC['dur']); N = int(D * S); TL = {l['id']: l['t'] for l in SC['lines']}; Q = {c['id']: c['t'] for c in SC['cues']}
TAKE = {'c1': (0, 3.72), 'c2': (3.98, 6.8), 'c3': (7.94, 10.5)}   # pieces of the single commentator take
def rd(f, *a): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', *a, '-i', os.path.join(EL, f), '-ac', '1', '-ar', str(S), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def cut(x, a, b, fi=.01, fo=.05):
    y = x[int(a * S):int(b * S)].copy(); i, o = int(fi * S), int(fo * S); y[:i] *= np.linspace(0, 1, i); y[-o:] *= np.linspace(1, 0, o); return y
def nrm(x, r): e = x[np.abs(x) > .02 * np.abs(x).max()]; return x / np.sqrt((e ** 2).mean()) * r
B = {k: np.zeros(N) for k in ('voice', 'fx', 'crowd', 'music')}
def put(b, x, t, g=1.): i = int(t * S); j = max(0, -i); i = max(0, i); n = min(len(x) - j, N - i); B[b][i:i + n] += x[j:j + n] * g if n > 0 else 0
def lp(x, f): return sosfiltfilt(butter(2, f, fs=S, output='sos'), x)
def loop(x, d, xf=.8):
    n, k = int(d * S), int(xf * S); r = np.sin(np.linspace(0, np.pi / 2, k)); o = x.copy()
    while len(o) < n: o = np.concatenate([o[:-k], o[-k:] * r[::-1] + x[:k] * r, x[k:]])
    return o[:n]
# ---- voices
take = rd('ep73/c_take1.mp3'); take = take / np.abs(take).max() * .9; os.makedirs(OUT, exist_ok=True); LEN = {}
V = {k: cut(take, a, b, .012, .06) for k, (a, b) in TAKE.items()}; V['c3'] = V['c3'] * 1.9            # the whisper is lifted a little, still clearly the quietest line
for n in ('n1', 'n2', 'n3'): V[n] = nrm(rd(f'ep73/nar/{n}.mp3'), .15)
for k, x in V.items():
    LEN[k] = round(len(x) / S, 3); put('voice', x, TL.get(k, 0))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-', f'{OUT}/{k}.wav'], input=(x / max(1, np.abs(x).max())).astype(np.float32).tobytes(), check=True)
json.dump(LEN, open(OUT + '/lens.json', 'w')); print(LEN)
# ---- crowd: whistling home crowd, a gasp at the goal, then nothing at all, one cough
sil, goal = Q['silence'], Q['goal']; t = np.arange(N) / S
bed = nrm(loop(rd('ep70/crowd_tense.mp3'), D), .05) + nrm(loop(rd('boo_stadium_8s.mp3'), D), .022)
B['crowd'] += bed * np.interp(t, [0, .1, 3.8, Q['pass'], goal, goal + .5, sil - .15, sil, Q['end'] - 5.2, D], [0, .8, .6, 1.35, 1.35, .55, .12, 0, 0, 0])
put('crowd', nrm(rd('../ooh_crowd.wav'), .10), goal + .02); put('crowd', nrm(rd('../gasp.wav'), .06), Q['boot_off'] + .3)
put('crowd', nrm(rd('cough_single.mp3'), .035), sil + .75); put('crowd', cut(nrm(rd('crickets_silence.mp3'), .016), 0, 3.6, .3, 1.2), sil + .1)
# ---- boot, sock, ball
sfx = lambda n: rd(f'ep73/{n}.wav'); bs, ss = sfx('boot_step'), sfx('sock_step')
put('fx', cut(sfx('boot_pop'), .22, .9, .004), Q['boot_off'] - .02, .62); put('fx', sfx('boot_spin'), Q['boot_off'] + .35, .22); put('fx', sfx('boot_spin'), Q['boot_land'] - 1.12, .42); put('fx', sfx('boot_land'), Q['boot_land'], .5)
k = 0; x = Q['run']
while x < Q['pass'] - .35: put('fx', bs if k % 2 == 0 else ss, x, .34 if k % 2 == 0 else (.62 if 5.3 < x < 6.9 else .42)); x += .27 - .0025 * k; k += 1   # clack, slap, a touch faster each step
for x in (Q['run'] + .3, Q['run'] + 1.7, Q['run'] + 3.1): put('fx', sfx('ball_touch'), x, .16)
put('fx', sfx('ball_touch'), Q['pass'], .6); w = cut(rd('fire_ball_whoosh.mp3'), .2, 1.3, .1, .5); put('fx', nrm(w, .05), Q['pass'] + .05)
pk = rd('penalty_kick_net.mp3'); put('fx', cut(nrm(pk, .16), 0, .3, .004, .12), Q['shot']); put('fx', cut(nrm(pk, .14), .3, 1.5, .02, .5), goal)
for i in range(4): put('fx', ss, sil + .12 + i * .36, .5 * (.9 ** i))                                # four lonely sock steps in the silence
put('fx', nrm(cut(rd('paper_flutter_wind.mp3'), 0, 3, .4, 1.2), .03), Q['lonely_boot'] + .3)
put('crowd', nrm(cut(rd('crowd_laugh_jeer.mp3'), 0, 1.7, .15, .6), .05), TL['n3'] + LEN['n3'] - .05)
put('fx', nrm(cut(rd('ep70/trailer_boom.mp3'), 0, 1.6, .003, 1.0), .10), Q['twist'])
# ---- music: sneaky plucked bass and muted strings in A minor, 126 bpm; stops dead for the silence, comes back alone for the twist
def pluck(m, d=.42, br=.5, g=1.):
    f = 440 * 2 ** ((m - 69) / 12); p = int(S / f); r = np.random.default_rng(m); b = lp(r.uniform(-1, 1, p * 3), 2600 * br + 500)[p:2 * p]; o = np.zeros(int(d * S)); n = len(o); buf = b.copy()
    for i in range(0, n, p): o[i:i + p] = buf[:min(p, n - i)]; buf = .496 * (buf + np.roll(buf, 1))
    return nrm(o * np.minimum(1, (n - np.arange(n)) / (.03 * S)), .1) * g
bt = 60 / 126; seq = [45, None, 52, 45, None, 48, 47, None, 45, None, 52, 55, 53, None, 52, 47]
def riff(a, b, g, up=False, hits=True):
    i = 0
    while a + i * bt / 2 < b - .05:
        q = a + i * bt / 2; m = seq[i % 16]; lift = 0 if not up else 3 * int((q - a) / 2.2)
        if m: put('music', pluck(m + lift, .4, .5), q, g)
        if hits and i % 4 == 2: put('music', pluck(69 + lift, .12, 1), q, g * .4); put('music', pluck(72 + lift, .12, 1), q, g * .32)
        i += 1
riff(.1, Q['run'], .42); riff(Q['run'], Q['pass'], .6, True)
n = int((Q['shot'] - Q['pass']) * S); sw = lp(np.random.default_rng(5).normal(size=n), 1800) * np.linspace(0, 1, n) ** 2; put('music', nrm(sw, .05), Q['pass'])          # breath in before the shot
put('music', pluck(33, 1.6, .5), goal, 1.1); riff(TL['n2'] + LEN['n2'] + .1, TL['n3'] - .15, .34, False, False)
riff(TL['n3'] + LEN['n3'] + .12, D - .25, .4)
# ---- duck under the voices slowly (no pumping), light stadium echo on the commentator only
vv = np.zeros(N)
for k, x in V.items(): a = TL[k]; b = a + LEN[k]; vv = np.maximum(vv, np.interp(t, [a - .12, a, b, b + .45], [0, 1, 1, 0], left=0, right=0))
com = np.zeros(N)
for k in ('c1', 'c2'): i = int(TL[k] * S); n = min(len(V[k]), N - i); com[i:i + n] += V[k][:n]
r = np.random.default_rng(3); L = int(.5 * S); ir = r.normal(size=L) * np.exp(-np.arange(L) / S / .12); ir[:900] = 0; ir = lp(ir, 3500); ir /= np.sqrt((ir ** 2).sum()); m = 2 ** int(np.ceil(np.log2(N + L)))
wet = np.fft.irfft(np.fft.rfft(com, m) * np.fft.rfft(ir, m), m)[:N]
y = B['voice'] + .13 * wet + B['fx'] * (1 - .25 * vv) + B['crowd'] * (1 - .35 * vv) + B['music'] * (1 - .45 * vv)
f = int(.25 * S); y[-f:] *= np.linspace(1, 0, f)
raw = y.astype(np.float32).tobytes(); I = ['-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-']; CH = 'highpass=f=45,acompressor=threshold=-16dB:ratio=2:attack=12:release=220'
o = subprocess.run(['ffmpeg', '-hide_banner', *I, '-af', CH + ',ebur128', '-f', 'null', '-'], input=raw, capture_output=True).stderr.decode(errors='ignore'); lu = float(o.rsplit('I:', 1)[1].split()[0])
subprocess.run(['ffmpeg', '-v', 'error', '-y', *I, '-af', f'{CH},volume={-14 - lu:.2f}dB,alimiter=limit=.79:level=0:release=80', '-ac', '2', '-ar', str(S), '-c:a', 'pcm_s16le', OUT + '/mix.wav'], input=raw, check=True)
