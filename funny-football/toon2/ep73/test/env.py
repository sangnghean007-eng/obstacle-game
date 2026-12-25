# mouth curve from the voice: energy of the speech band at 60 values a second, plus the line times
import json, sys, numpy as np, subprocess
from scipy.signal import butter, sosfilt
mix, lens, out = sys.argv[1:4]; L = json.load(open(lens)); HOLD, AT = float((sys.argv + [0])[4]), 7.25
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', mix, '-ac', '1', '-ar', '24000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); y = sosfilt(butter(4, [300, 3400], 'band', fs=24000, output='sos'), x); n = 400
e = np.array([np.sqrt((y[max(0, i * n - 400):i * n + 400] ** 2).mean() + 1e-12) for i in range(len(y) // n)]); r = np.zeros_like(e)
for k in ('b4', 'b4x', 'no', 'leo', 'l2'):
    if k in L: a, b = int(L[k]['t'] * 60), int((L[k]['t'] + L[k]['len']) * 60) + 2; w = e[a:b]; lo, hi = np.percentile(w, 12), np.percentile(w, 94); r[a:b] = np.clip((w - lo) / (hi - lo + 1e-9), 0, 1) ** .8
for v in L.values():
    if isinstance(v, dict) and v['t'] > AT: v['t'] = round(v['t'] + HOLD, 3)
json.dump({'lens': L, 'env': [round(float(v), 3) for v in np.convolve(r, [.25, .5, .25], 'same')]}, open(out, 'w'))
