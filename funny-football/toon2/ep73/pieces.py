"""Ep73 v7 cast: every line cut from the recorded takes (one take per actor) plus the free far-away fan. piece(id) -> 48 kHz mono, speech tightened at the breaths."""
import os, subprocess, numpy as np
EL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sfx', 'el'); S = 48000
def rd(f, af='anull'): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(EL, f), '-af', af, '-ac', '1', '-ar', str(S), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def nrm(x, r): e = x[np.abs(x) > .02 * np.abs(x).max()]; return x / np.sqrt((e ** 2).mean()) * r
CUTS = {     # id: (file, tempo, gap between parts, [(from, to, level)])
 'b1': ('rb', 1.2, .07, [(.0, 1.6, .15), (1.77, 2.62, .13), (2.95, 3.82, .13)]), 'b4': ('rb', 1.05, 0, [(5.25, 6.36, .105)]), 'b4x': ('rb', 1, 0, [(6.7, 7.4, .23)]), 'no': ('rb', 1, 0, [(7.93, 9.95, .22)]), 'leo': ('rb', 1, 0, [(11.2, 11.86, .09)]),
 'b5': ('rb', 1, .34, [(12.86, 13.4, .1), (14.0, 15.24, .125)]), 'b6': ('rb', 1.06, .16, [(16.3, 17.26, .11), (17.7, 18.7, .11)]),
 'l1': ('lb', 1.2, 0, [(.45, 2.02, .14)]), 'l2': ('lb', 1, 0, [(3.78, 4.56, .17)]), 'l3': ('lb', 1, 0, [(6.36, 7.34, .1)]),
 'p1': ('tr', 1.18, .1, [(.12, 1.1, .1), (1.55, 2.66, .11)]), 'p2': ('tr', 1.22, .06, [(3.84, 5.0, .17), (5.26, 7.02, .2)]), 'pa': ('tr', 1.25, .07, [(8.2, 9.12, .2), (9.22, 10.18, .21)]),
 'c_boot': ('c', 1, 0, [(.46, 1.62, .2)]), 'c_vidal': ('c', 1, 0, [(3.98, 4.75, .2)]), 'c_goal': ('c', 1, 0, [(4.75, 5.71, .24)])}
def piece(k):
    f, tp, gap, parts = CUTS[k]; x = rd(f'ep73/{f}_take1.mp3'); o = []
    for a, b, lv in parts:
        y = x[int(a * S):int(b * S)].copy(); i = np.where(np.abs(y) > .015 * np.abs(x).max() * min(1, lv / .15) ** 2)[0]; y = y[max(0, i[0] - 500):i[-1] + 1200]; n = min(1100, len(y) // 4); y[:200] *= np.linspace(0, 1, min(200, len(y))); y[-n:] *= np.linspace(1, 0, n); o += [nrm(y, lv), np.zeros(int(gap * S * tp))]
    y = np.concatenate(o[:-1])
    if tp == 1: return y
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-', '-af', f'rubberband=tempo={tp}:pitchq=quality:transients=smooth', '-f', 'f32le', '-'], input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)
if __name__ == '__main__':
    for k in CUTS: print(k, round(len(piece(k)) / S, 2))
