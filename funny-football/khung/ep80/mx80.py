"""Mixamo motion capture (kho/khung-xuong, 30 a second) -> mx80.js: MXD.<name> = screen angles for posed drawings (keeper dive), and extra side-view tracks for rig80 in the ACTR columns."""
import numpy as np, json, os
K = os.environ.get('MX', '/tmp/mx/'); AN = 'trunk head RT RS RF LT LS LF RU RO LU LO tw ptw y v CR CL'.split()
def load(n, az):
    D = np.load(K + n + '.npz'); N = {str(x).split(':')[1]: i for i, x in enumerate(D['N'])}; P = D['P'].astype(float); a = np.deg2rad(az); X = P[..., 0] * np.cos(a) + P[..., 1] * np.sin(a); Z = P[..., 2]; return lambda k: (X[:, N[k]], Z[:, N[k]]), X, Z, N
def ang(J, p, q): (x0, z0), (x1, z1) = J(p), J(q); return np.degrees(np.unwrap(np.arctan2(-(x1 - x0), -(z1 - z0))))     # 0 = hanging down, + = to the left
out = {}
for nm, src in (('dive', 'Goalkeeper_Diving_Save'),):
    J, X, Z, N = load(src, 0); r = lambda v: [round(float(q), 2) for q in v]; low = Z[:, [N[k] for k in N if not k.startswith('LeftHand') and not k.startswith('RightHand') or k in ('LeftHand', 'RightHand')]].min(1)
    out[nm] = dict(tr=r(np.degrees(np.unwrap(np.arctan2(-(J('Neck')[0] - J('Hips')[0]), J('Neck')[1] - J('Hips')[1])))), hx=r(X[:, 0] - X[0, 0]), hz=r(Z[:, 0]), low=r(low - low.min()), **{s[0] + k: r(ang(J, s + a, s + b)) for s in ('Left', 'Right') for k, a, b in (('T', 'UpLeg', 'Leg'), ('S', 'Leg', 'Foot'), ('U', 'Arm', 'ForeArm'), ('O', 'ForeArm', 'Hand'))})
for nm, az in (('head', 45), ('head2', -45)):                       # the header: crouch 20-24, off the ground 27, top 34, landing 43
    J, X, Z, N = load('Soccer_Header', az); r = lambda v: [round(float(q), 2) for q in v]; sg = 1 if az > 0 else -1; low = np.minimum(np.minimum(J('LeftToeBase')[1], J('RightToeBase')[1]), np.minimum(J('LeftFoot')[1], J('RightFoot')[1]) - .06)
    out[nm] = dict(tr=r(sg * np.degrees(np.unwrap(np.arctan2(-(J('Neck')[0] - J('Hips')[0]), J('Neck')[1] - J('Hips')[1])))), hd=r(sg * np.degrees(np.unwrap(np.arctan2(-(J('HeadTop_End')[0] - J('Neck')[0]), J('HeadTop_End')[1] - J('Neck')[1])))), low=r(low - low.min()), hip=r(Z[:, 0]), **{(s[0] if sg > 0 else 'LR'[s == 'Left']) + k: r(sg * ang(J, s + a, s + b)) for s in ('Left', 'Right') for k, a, b in (('T', 'UpLeg', 'Leg'), ('S', 'Leg', 'Foot'), ('F', 'Foot', 'ToeBase'), ('U', 'Arm', 'ForeArm'), ('O', 'ForeArm', 'Hand'))})
    print(nm, {k: v[8:60:4] for k, v in out[nm].items()})
act = {}
for nm, src in (('stop', 'Run_To_Stop'), ('stop2', 'Running_To_Stop')):
    J, X, Z, N = load(src, 90); n = len(X); C = np.zeros((n, 18)); C[:, 0] = np.degrees(np.arctan2(-(J('Neck')[0] - J('Hips')[0]), J('Neck')[1] - J('Hips')[1]))
    for s, o in (('Right', 2), ('Left', 5)):
        C[:, o] = ang(J, s + 'UpLeg', s + 'Leg'); C[:, o + 1] = ang(J, s + 'Leg', s + 'Foot'); C[:, o + 2] = 90 - ang(J, s + 'Foot', s + 'ToeBase') - 25; q = 8 if s == 'Right' else 10; C[:, q] = ang(J, s + 'Arm', s + 'ForeArm'); C[:, q + 1] = ang(J, s + 'ForeArm', s + 'Hand')
        h = np.minimum(J(s + 'ToeBase')[1], J(s + 'Foot')[1] - .06); C[:, 16 if s == 'Right' else 17] = h < h.min() + .035
    v = -np.gradient(X[:, 0]) * 30; C[:, 15] = np.maximum(v, 0); C[:, 14] = 1; t = np.arange(0, n - 1, .5); C2 = np.stack([np.interp(t, np.arange(n), C[:, k]) for k in range(18)], 1); C2[:, 16:] = C2[:, 16:] > .5; act[nm] = [[round(float(x), 1) for x in r] for r in C2]
    print(nm, n, 'speed', v[::6].round(1), 'RT', C[::6, 2].round())
print('dive low', out['dive']['low'][10:70:4], 'hx', out['dive']['hx'][10:70:4], 'tr', out['dive']['tr'][10:70:4])
import re
A = {k: np.array(v) for k, v in json.loads(re.search(r'ACTR = (\{.*?\}), HIT', open('acts80.js').read(), re.S)[1]).items()}
def fast(M, k): t = np.arange(0, len(M) - 1, k); Q = np.stack([np.interp(t, np.arange(len(M)), M[:, c]) for c in range(18)], 1); Q[:, 15] *= k; return Q
R, S = A['chase'], fast(np.array(act['stop2']), 1.45); JO = [2, 3, 5, 6]; X_ = 10
cost = lambda i, j: np.abs(R[i:i + X_, JO] - S[j:j + X_, JO]).mean(); i, j = min(((i, j) for i in range(38, 75) for j in range(0, 24)), key=lambda q: cost(*q)); u = np.linspace(0, 1, X_)[:, None]; u = u * u * (3 - 2 * u)
act['mstop'] = [[round(float(x), 1) for x in r] for r in np.vstack([R[:i], R[i:i + X_] * (1 - u) + S[j:j + X_] * u, S[j + X_:]])]; print('mstop joined at', i, j, 'deg', cost(i, j).round(1), 'length', len(act['mstop']))
open('mx80.js', 'w').write('// made by mx80.py from motion capture\nconst MXD = ' + json.dumps(out) + ';\nObject.assign(ACTR, ' + json.dumps(act) + ');\n')
