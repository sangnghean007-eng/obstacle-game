#!/usr/bin/env python3
"""Measured movements for rig80.js -> acts80.js. Broadcast runs (kho/dokhop/that) and CMU soccer kicks (kho/ma/chay-that.npz). Pieces are joined where the two poses are most alike."""
import numpy as np, json
from scipy.ndimage import gaussian_filter1d as gf
K = '/tmp/kho/'; AN = 'trunk head RT RS RF LT LS LF RU RO LU LO tw ptw y v CR CL'.split(); I = {k: i for i, k in enumerate(AN)}; CM = np.load(K + 'ma/chay-that.npz')
def load(n):
    M = (CM[n] if n in CM else np.load(K + f'dokhop/that/{n}.npz')['M']).astype(float).copy()
    for k in 'RU LU RO LO RT LT RS LS RF LF'.split(): c = I[k]; M[:, c] = np.degrees(np.unwrap(np.radians(M[:, c]))); M[:, c] -= 360 * np.round((np.median(M[:, c]) - (50 if k[1] == 'O' else 0)) / 360)
    for k in ('RO', 'LO'):                                    # an elbow only bends forwards: forearm between 0 and 140 degrees ahead of the upper arm
        u = I[k[0] + 'U']; M[:, I[k]] = M[:, u] + np.clip((M[:, I[k]] - M[:, u] + 60) % 360 - 60, 8, 135)
    for a, b in (('RT', 'RS'), ('LT', 'LS')): M[:, I[b]] = np.minimum(M[:, I[b]], M[:, I[a]] - 2)
    M[:, :14] = gf(M[:, :14], 1.3, axis=0); return M
JO = [I[k] for k in 'RT RS LT LS RU LU trunk'.split()]
def join(A, B, a_min, X=9, bmax=1):                              # cut A somewhere after a_min so that it runs into B (B may lose its first bmax frames)
    cost = lambda i, j: np.abs(A[i:i + X, JO] - B[j:j + X, JO]).mean() + 5 * np.abs(np.diff(A[i:i + X, JO], axis=0) - np.diff(B[j:j + X, JO], axis=0)).mean()
    best, j = min(((i, j) for i in range(a_min, len(A) - X) for j in range(0, bmax)), key=lambda q: cost(*q)); B = B[j:]; print('  joined at', best, 'skip', j, round(float(np.abs(A[best:best + X, JO] - B[:X, JO]).mean()), 1), 'deg'); u = np.linspace(0, 1, X)[:, None]; u = u * u * (3 - 2 * u); M = A[best:best + X] * (1 - u) + B[:X] * u; M[:, 16:] = np.where(u < .5, A[best:best + X, 16:], B[:X, 16:]); return np.vstack([A[:best], M, B[X:]]), best - j
def cyc(M, a, b, n):                                              # one whole step pair, repeated without a jump
    C = M[a:b].copy(); d = M[b] - M[a]; C[:, :14] -= np.linspace(0, 1, b - a, endpoint=False)[:, None] * d[:14]; return np.vstack([C] * n)
def slow(M, k): n = int(len(M) / k); t = np.linspace(0, len(M) - 1, n); return np.stack([np.interp(t, np.arange(len(M)), M[:, c]) for c in range(M.shape[1])], 1)
def swing(M, a0=-14):                                             # broadcast tracks lose the far arm: every arm swings with the opposite thigh (as in all sprinters), half of the measured detail stays
    for s, o in (('L', 'R'), ('R', 'L')):
        t = gf(M[:, I[o + 'T']], 2); u = M[:, I[s + 'U']]; el = M[:, I[s + 'O']] - u; U = a0 + 1.05 * (t - t.mean()) + .25 * (u - u.mean()); M[:, I[s + 'U']] = U; M[:, I[s + 'O']] = U + 88 + .35 * (t - t.mean()) + .15 * (el - el.mean())
    return M
O = {}; mark = {}
d1, d2, d3, db, dv, bl = [swing(load(n), a) for n, a in (('duoi-ve-1', -14), ('duoi-ve-2', -20), ('duoi-ve-3', -8), ('dan-bong-nhanh', -18), ('dan-bong-vua', -10), ('bang-len', -16))]
O['chase'] = np.vstack([d1[36:107], cyc(d1, 36, 107, 2)]); O['chase2'] = d2[20:]; O['chase3'] = d3[10:]
def quick(M, hit, k=1.35):                                     # a footballer hits it at match speed: the run-up is played k times faster, the follow-through eases back to real time
    f = [0.]
    while f[-1] < len(M) - 2: f.append(f[-1] + 1 + (k - 1) * (1 - np.clip((f[-1] - hit - 2) / 16, 0, 1)))
    f = np.array(f); Q = np.stack([np.interp(f, np.arange(len(M)), M[:, c]) for c in range(M.shape[1])], 1); h = int(np.argmin(np.abs(f - hit))); Q[:h, 15] = np.maximum(Q[:h, 15], np.linspace(7.5, 4.5, h)); return Q, h
def kick(n, a):                                                  # from a frames before the right boot goes through the ball; hit = the shin passing the vertical at full speed
    M = load(n); w = M[:, I['RT']] + M[:, I['RS']]; p = int(np.argmax(np.gradient(w))); h = p + int(np.argmax(M[p:p + 20, I['RS']] > -8)); print(n, 'hit frame', h, 'highest thigh', M[h:h + 40, I['RT']].max().round(), 'shin', M[h:h + 40, I['RS']].max().round()); return quick(M[h - a:h + 110], a)
def shot(run, a, kk, hit, name, tail=None, at=0):
    M, j = join(run, kk, a, bmax=34); h = j + hit
    if tail is not None: M, _ = join(M[:h + at + 16], tail, h + at, bmax=70 if name == 'shotO' else 40)
    mark[name] = h; O[name] = M; print(name, len(M), 'hit', h)
[kick(n, 54) for n in ('m10_01', 'm10_02', 'm10_03', 'm10_05', 'm10_06')]
kA, hA = kick('m11_01', 54); kB, hB = kick('m10_05', 54); go = swing(load('nhip-roi-chay')[55:], -10); q8 = swing(load('quay-duoi')[60:], -12)
shot(cyc(dv, 34, 69, 5), 70, kA, hA, 'shotA', np.vstack([go, cyc(q8, 5, 39, 1)[:0]]), 20)       # Rashford: dribble at 5 m/s, the kick of CMU 11_01, then off he goes (a broadcast start from a jog)
_t = slow(cyc(d1, 36, 107, 2), .72); _t[:, 15] *= .72
shot(cyc(dv, 34, 69, 5), 70, kA, hA, 'shotO', _t, 16)                            # the opening: the same kick, he lands and is at once in a measured full sprint, arms and knees included
shot(cyc(bl, 2, 40, 5), 114, kB, hB, 'shotB')       # Isidor: 8 m/s, then the kick of CMU 10_05
for nm, src in (('kC', 'm10_02'), ('kD', 'm10_01'), ('kE', 'm10_06')): O[nm], mark[nm] = kick(src, 54)
O['drib'] = cyc(db, 29, 103, 3); O['run5'] = cyc(dv, 34, 69, 6); O['run6'] = cyc(d3, 40, 75, 6); O['run8'] = cyc(bl, 2, 40, 5)
json.dump(1, open('/dev/null', 'w'))
open('acts80.js', 'w').write('// real movements, 60 a second, made by acts80.py; columns ' + ' '.join(AN) + '\nconst ACTR = {' + ','.join(f'"{k}":' + json.dumps([[round(float(x), 1) for x in r] for r in M], separators=(',', ':')) for k, M in O.items()) + '}, HIT = ' + json.dumps(mark) + ';\n')
