#!/usr/bin/env python3
"""Sprints for Ep81 from recorded runners (CMU takes in kho/ma/chay-that.npz), one whole stride pair looped -> runs81.js. Check: kho/khop-chay/kiem_chay.py runs81.js"""
import json, numpy as np
from scipy.ndimage import gaussian_filter1d as gf
AN = 'trunk head RT RS RF LT LS LF RU RO LU LO tw ptw y v CR CL'.split(); I = {k: i for i, k in enumerate(AN)}; CM = np.load('/tmp/kho/ma/chay-that.npz')
JO = [I[k] for k in 'RT RS LT LS RU RO LU LO'.split()]
def loop(n, reps):
    M = CM[n].astype(float).copy()
    for c in JO + [I['RF'], I['LF']]: M[:, c] = np.degrees(np.unwrap(np.radians(M[:, c]))); M[:, c] -= 360 * np.round(np.median(M[:, c]) / 360)
    M[:, :14] = gf(M[:, :14], .8, axis=0); V = np.gradient(M[:, JO], axis=0)
    best = min(((np.abs(M[a, JO] - M[b, JO]).mean() + 3 * np.abs(V[a] - V[b]).mean(), a, b) for a in range(1, len(M) - 32) for b in range(a + 30, min(len(M) - 1, a + 56))))
    _, a, b = best; C = M[a:b].copy(); d = M[b] - M[a]; C[:, :14] -= np.linspace(0, 1, b - a, endpoint=False)[:, None] * d[:14]; C[:, 15] = C[:, 15].mean(); print(n, 'loop', a, b, 'seam', round(best[0], 1)); R = np.vstack([C] * reps); R[:, :14] = gf(R[:, :14], .8, axis=0); return R
def sprint(R, a0, thigh=1.18, fold=1.14, tempo=1.16, arm=1.15):
    """the recorded runner is at a fast jog: a sprint lifts the knee and folds the leg a little more, turns over quicker, and each arm swings from the hip to the face against its opposite leg"""
    for s in 'RL':
        T, S = R[:, I[s + 'T']].copy(), R[:, I[s + 'S']].copy(); f = T - S; T2 = T.mean() + thigh * (T - T.mean()); R[:, I[s + 'T']] = T2; R[:, I[s + 'S']] = T2 - np.where(f > 35, 35 + (f - 35) * (fold + .06), f)
    for s, o in (('L', 'R'), ('R', 'L')):
        t = gf(R[:, I[o + 'T']], 2, mode='wrap'); U = a0 + arm * (t - t.mean()); R[:, I[s + 'U']] = U; R[:, I[s + 'O']] = U + 88 + .35 * (t - t.mean())
    n = int(len(R) / tempo); q = np.linspace(0, len(R) - 1, n); Q = np.stack([np.interp(q, np.arange(len(R)), R[:, c]) for c in range(18)], 1); Q[:, 16:] = np.round(Q[:, 16:]); Q[:, 15] *= tempo; return Q
O = {'spB': sprint(loop('m16_46', 8), -14), 'spI': sprint(loop('m09_06', 8), -10, tempo=1.22)}
open('runs81.js', 'w').write('// recorded sprints, made by runs81.py\nObject.assign(ACTR, ' + json.dumps({k: [[round(float(x), 1) for x in r] for r in M]for k, M in O.items()}, separators=(',', ':')) + ');\n')
