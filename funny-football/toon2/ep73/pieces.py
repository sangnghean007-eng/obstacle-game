"""Ep73 v7 cast: every line cut from the recorded takes (one take per actor) plus the free far-away fan. piece(id) -> 48 kHz mono, speech tightened at the breaths."""
import os, subprocess, numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d      # evens out breath pops
EL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sfx', 'el'); S = 48000
from scipy.signal import butter, sosfiltfilt; PRES = butter(1, [1500, 6000], 'band', fs=48000, output='sos')
def rd(f, af='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, f), '-af', af, '-ac', '1', '-ar', str(S), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def nrm(x, r): e = x[np.abs(x) > .02 * np.abs(x).max()]; return x / np.sqrt((e ** 2).mean()) * r
CUTS = {     # v10 uses: q1 (opening question), leo, c_vidal, c_goal, b5, q2 (closing question)
 'q1': ('c2', 1.1, .01, [(.07, 2.22, .24), (2.86, 4.02, .26)]), 'q2': ('c2', 1, .16, [(6.9, 8.45, .2), (8.68, 10.32, .22)]),
 # id: (file, tempo, gap between parts, [(from, to, level)])
 'c0': ('c', 1, 0, [(2.74, 3.66, .22)]), 'b1': ('rb', 1, .16, [(.0, 1.6, .19), (1.77, 2.62, .18), (2.9, 4.1, .19)]), 'b4': ('rb', 1, 0, [(5.25, 6.36, .18)]), 'b4x': ('rb', 1, 0, [(6.7, 7.4, .23)]), 'no': ('rb', 1, 0, [(7.93, 9.95, .22)]), 'leo': ('rb', 1, 0, [(11.2, 11.86, .125)]),
 'b5': ('rb', 1, .25, [(12.86, 13.5, .22), (13.95, 15.36, .24)]), 'b6': ('rb', 1, .16, [(16.3, 17.26, .19), (17.7, 18.7, .19)]),
 'l1': ('lb', 1, 0, [(.45, 2.02, .22)]), 'l2': ('lb', 1, 0, [(3.78, 4.56, .33)]), 'l3': ('lb', 1, 0, [(6.36, 7.34, .22)]),
 'p1': ('tr', 1, .12, [(.12, 1.1, .2), (1.55, 2.66, .2)]), 'p2': ('tr', 1.04, .06, [(3.84, 5.0, .21), (5.26, 7.02, .22)]), 'pa': ('tr', 1.45, .02, [(8.2, 9.12, .2), (9.22, 10.18, .21)]),
 'c_boot': ('c', 1, 0, [(.46, 1.62, .2)]), 'c_vidal': ('c', 1, 0, [(3.98, 4.75, .2)]), 'c_goal': ('c', 1, 0, [(4.75, 5.71, .24)])}
def piece(k):
    f, tp, gap, parts = CUTS[k]; x = rd('ep73/c_take2.mp3' if f == 'c2' else f'ep73/{f}_take1.mp3'); o = []
    for a, b, lv in parts:
        y = x[int(a * S):int(b * S)].copy(); i = np.where(np.abs(y) > .015 * np.abs(x).max() * min(1, lv / .15) ** 2)[0]; y = y[max(0, i[0] - 500):i[-1] + 1200]; n = min(1100, len(y) // 4); y[:200] *= np.linspace(0, 1, min(200, len(y))); y[-n:] *= np.linspace(1, 0, n); y = nrm(y, lv); pk = maximum_filter1d(np.abs(y), 960); y *= uniform_filter1d(np.minimum(1, 3.4 * lv / np.maximum(pk, 1e-6)), 480); o += [y, np.zeros(int(gap * S * tp))]
    y = np.concatenate(o[:-1])
    if k in ('b4', 'b5', 'l1', 'l2', 'b6'): y = y + 1.1 * sosfiltfilt(PRES, y)      # quiet, low lines: lift the consonants a phone speaker can carry
    if tp == 1: return y
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-', '-af', f'rubberband=tempo={tp}:pitchq=quality:transients=smooth', '-f', 'f32le', '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)
if __name__ == '__main__':
    for k in CUTS: print(k, round(len(piece(k)) / S, 2))
