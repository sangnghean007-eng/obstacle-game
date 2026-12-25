"""One-piece player body: skin, shirt, shorts, socks, boots, each a single smooth surface with bone weights. Metres, faces -y, his left is +x.
python3 body.py out.npz [keeper]"""
import numpy as np, sys
from sdf import *
J = dict(pel=(0, 0, .86), bel=(0, 0, .98), che=(0, .0, 1.12), nec=(0, .025, 1.40), sho=(.185, .015, 1.325), elb=(.40, .035, 1.13), wri=(.585, .0, .945), hip=(.095, 0, .84), kne=(.125, -.012, .465), ank=(.145, .025, .085), toe=(.155, -.12, .03))
J = {k: np.array(v, F) for k, v in J.items()}
BONES = ['pel', 'bel', 'che', 'hea'] + [b + s for s in 'LR' for b in ('ua', 'fa', 'ha', 'th', 'sh', 'fo')]
LO, HI = map(float, __import__("os").environ.get("SLEEVE", ".108 .155").split())   # how far from the arm the cloth still follows it
HS = .245                                    # head units -> metres
HEAD0 = np.array([0, -.012, 1.40 + 1.20 * HS], F)   # head origin in the rest pose
def lerp3(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
def arm(P, glove):
    A = [np.abs(P[0]), P[1], P[2]]; S, E, W = J['sho'], J['elb'], J['wri']; d = cap(A, S, E, .058, .043)
    m = lerp3(S, E, .5); d = smin(d, ell(A, (m[0] + .004, m[1] - .018, m[2] + .006), (.075, .043, .072)), .05); m = lerp3(S, E, .55); d = smin(d, ell(A, (m[0], m[1] + .022, m[2]), (.08, .038, .075)), .04)
    d = smin(d, cap(A, E, W, .042, .027), .03); m = lerp3(E, W, .28); d = smin(d, ell(A, (m[0], m[1] - .004, m[2] + .008), (.075, .046, .066)), .04)
    u = (W - E) / np.linalg.norm(W - E); f = np.array([0, -1, 0]); k = np.cross(u, f); k /= np.linalg.norm(k); f = np.cross(k, u)     # along the arm, palm side, across the hand
    at = lambda a, b, c: tuple(W + u * a + f * b + k * c)
    if glove:
        d = smin(d, cap(A, at(-.04, 0, 0), at(.02, 0, 0), .044, .05), .02); d = smin(d, cap(A, at(.05, 0, -.03), at(.05, 0, .03), .040), .03)
        for i, c in enumerate((-.052, -.018, .018, .052)): d = smin(d, cap(A, at(.07, 0, c * .8), at(.195 - .012 * abs(i - 1.4), .012, c * 1.45), .025, .021), .012)
        return smin(d, cap(A, at(.03, .01, -.045), at(.10, .035, -.11), .026, .021), .015)
    d = smin(d, cap(A, at(.0, 0, 0), at(.045, .0, 0), .029, .034), .02); d = smin(d, cap(A, at(.05, .0, -.022), at(.05, .0, .026), .031), .02)
    for i, c in enumerate((-.031, -.010, .011, .031)):      # a fist: each finger bends twice
        r = .0145 - .001 * abs(i - 1.3); a, b, e = at(.078, -.012, c), at(.090, .028, c), at(.052, .040, c * .95); d = smin(d, cap(A, a, b, r, r), .006); d = smin(d, cap(A, b, e, r, r * .95), .005)
    d = smin(d, cap(A, at(.025, .015, -.034), at(.062, .040, -.036), .0165, .015), .01); return smin(d, cap(A, at(.062, .040, -.036), at(.072, .056, -.004), .0145, .0135), .007)
def leg(P):
    A = [np.abs(P[0]), P[1], P[2]]; H, K, N = J['hip'], J['kne'], J['ank']; d = cap(A, H, K, .098, .055); d = smin(d, ell(A, (.118, -.035, .66), (.072, .068, .17)), .05); d = smin(d, ell(A, (.108, .035, .64), (.066, .058, .15)), .05); d = smin(d, ell(A, (.088, -.040, .525), (.034, .034, .055)), .03)
    d = smin(d, ell(A, (.126, -.046, .468), (.036, .026, .040)), .03); d = smin(d, cap(A, K, N, .050, .034), .03); d = smin(d, ell(A, (.132, .038, .335), (.056, .054, .115)), .05); return smin(d, cap(A, (.128, -.035, .43), (.145, -.012, .12), .026, .018), .03)
def fold(v, n, amp, fr, dirs, seed):
    """cloth folds: sharp ridges from a stretched, bent noise"""
    q = v @ np.array(dirs, F).T; w = noise(q * fr + seed + .6 * noise(v * 6 + seed)[:, None]); r = 1 - np.abs(w) * 2.2; return n * (amp * np.clip(r, -.6, 1) ** 1)[:, None]
def torso(P):
    d = ell(P, (0, .0, 1.20), (.200, .128, .185)); d = smin(d, ell(P, (0, .005, .98), (.158, .112, .22)), .12); A = [np.abs(P[0]), P[1], P[2]]
    d = smin(d, ell(A, (.075, -.075, 1.235), (.085, .055, .068)), .05); d = smin(d, sph(A, J['sho'], .086), .07); d = smin(d, cap(A, (.04, .03, 1.385), (.17, .025, 1.36), .055, .055), .06); return d
def shirt(P, off, inner=False):
    A = [np.abs(P[0]), P[1], P[2]]; S, E = J['sho'], J['elb']; k = .010 if not inner else -.004; d = torso(P) - k; hem = .785
    flare = np.clip((1.06 - P[2]) / .25, 0, 1); d2 = np.sqrt((P[0] / 1.28) ** 2 + (P[1] / .98) ** 2) - (.130 + .012 * flare + .030 * np.clip((.97 - P[2]) / .12, 0, 1)) - k * .8; d2 = np.maximum(d2, np.abs(P[2] - .92) - .18); d = smin(d, d2, .06)
    e = lerp3(S, E, .66); sl = cap(A, lerp3(S, E, .0), e, .080, .087) - k; d = smin(d, sl, .05)
    u = (E - S) / np.linalg.norm(E - S); along = sum((A[i] - S[i]) * u[i] for i in range(3)); L = np.linalg.norm(E - S); return d, along - L * .60 - (.0 if not inner else -.03) * 0, hem
def shirtf(P):
    d, sl, hem = shirt(P, 0); di, _, _ = shirt(P, 0, True); A = np.abs(P[0]); arm_ = A > .19
    d = np.maximum(d, np.where(arm_, sl, -1)); d = np.maximum(d, hem - P[2])
    hollow = np.maximum(di + .003, np.minimum(np.where(arm_, -(sl + .035), 1), P[2] - hem - .05)); d = np.maximum(d, -hollow)
    # neck opening and collar
    q = np.sqrt(P[0] ** 2 + (P[1] - .032) ** 2); zc = 1.397 + (P[1]) * .38; d = np.maximum(d, -np.maximum(q - .112, 1.33 - P[2])); d = np.maximum(d, P[2] - zc - .03)
    ringd = np.sqrt((q - .117) ** 2 + (np.abs(P[2] - zc) * .66) ** 2) - .013; return smin(d, ringd, .022)
def shortsf(P):
    A = [np.abs(P[0]), P[1], P[2]]; w = np.sqrt((P[0] / 1.30) ** 2 + P[1] ** 2) - .108 - .03 * np.clip((.93 - P[2]) / .2, 0, 1); w = np.maximum(w, np.abs(P[2] - .86) - .085); z = np.clip((.86 - P[2]) / .33, 0, 1.2)
    cx = .098 + .035 * z; lg = np.sqrt(((A[0] - cx) / 1.0) ** 2 + ((P[1] + .008) / 1.08) ** 2) - (.104 + .012 * z); lg = np.maximum(lg, np.abs(P[2] - .72) - .18); d = smin(w, lg, .035); hem = .575; d = np.maximum(d, hem - P[2]); return np.maximum(d, -np.maximum(lg + .013, P[2] - hem - .10))
def sockf(P):
    d = leg(P) - .006; z = P[2]; d = d - .004 * np.exp(-((z - .392) / .012) ** 2) - .0012 * np.sin(z * 420) * (z > .372); return np.maximum(np.maximum(d, z - .405), .055 - z)
def bootf(P):
    A = [np.abs(P[0]), P[1], P[2]]; X = A[0] - .150 + .10 * np.clip(-P[1] - .02, 0, .2) * .0; B = [X, P[1], P[2]]
    d = ell(B, (0, .045, .060), (.043, .056, .058)); d = smin(d, ell(B, (0, -.045, .046), (.045, .100, .046)), .04); d = smin(d, ell(B, (-.004, -.110, .036), (.046, .062, .032)), .03); d = smin(d, cap(B, (0, .03, .07), (0, .028, .112), .044, .043), .03); d = np.maximum(d, -np.maximum(cap(B, (0, .03, .08), (0, .028, .2), .036, .038), .085 - P[2])); d = smax(d, .012 - P[2], .008)
    for sx in (-.022, .022):
        for sy in (-.125, -.085, -.045, .035, .068): d = np.minimum(d, np.maximum(np.sqrt((X - sx) ** 2 + (P[1] - sy) ** 2) - .008 - .15 * np.clip(P[2], 0, .02), np.maximum(P[2] - .02, -P[2] - .002)))
    for i in range(5): d = np.minimum(d, cap([np.abs(X), P[1], P[2]], (.0, -.078 + i * .020, .083 + i * .0065 - (i == 0) * .004), (.021, -.074 + i * .020, .073 + i * .0065), .0042))
    return d
def weights(v, kind):
    N = len(v); W = np.zeros((N, len(BONES)), F); I = {b: i for i, b in enumerate(BONES)}; x, y, z = v.T; ax = np.abs(x); A = np.stack([ax, y, z], 1); L = x > 0
    def cut(j, a, b, w): u = (J[b] - J[a]) / np.linalg.norm(J[b] - J[a]); return ss(-w, w, (A - J[j]) @ u)
    if kind == 'arm' or kind == 'shirt':
        ua = (J['elb'] - J['sho']) / np.linalg.norm(J['elb'] - J['sho']); al = (A - J['sho']) @ ua; ds = np.linalg.norm(A - J['sho'] - np.maximum(al, 0)[:, None] * ua, axis=1); up = ss(-.075, .065, al) * (1 - ss(LO, HI, ds)) if kind == 'shirt' else np.ones(N, F); e = cut('elb', 'sho', 'wri', .045); h = cut('wri', 'elb', 'wri', .018) if kind == 'arm' else 0 * up
        for s, m in (('L', L), ('R', ~L)): W[:, I['ua' + s]] = up * (1 - e) * m; W[:, I['fa' + s]] = up * e * (1 - h) * m; W[:, I['ha' + s]] = up * e * h * m
        r = 1 - up; c = ss(.98, 1.18, z); p = 1 - ss(.86, 1.04, z); W[:, I['che']] = r * c; W[:, I['bel']] = r * (1 - c) * (1 - p); W[:, I['pel']] = r * (1 - c) * p
    else:
        t = 1 - ss(.70, .90, z + (.05 * (np.abs(y) < 9))) if kind == 'shorts' else np.ones(N, F); 
        if kind == 'shorts': t = t * ss(-.03, .05, ax) ** .5 if False else t
        k = 1 - ss(.415, .515, z) if kind == 'leg' else np.zeros(N, F) if kind == 'shorts' else np.ones(N, F); f = 1 - ss(.06, .12, z) if kind in ('leg',) else np.ones(N, F) if kind == 'boot' else np.zeros(N, F)
        side = ss(-.02, .02, x) if kind == 'shorts' else L.astype(F)
        for s, m in (('L', side), ('R', 1 - side)): W[:, I['th' + s]] = t * (1 - k) * m; W[:, I['sh' + s]] = t * k * (1 - f) * m; W[:, I['fo' + s]] = t * k * f * m
        W[:, I['pel']] = 1 - t
    return W / W.sum(1, keepdims=True)
def build(glove=False):
    out = {}
    def put(n, m, kind): out[n + '_v'], out[n + '_t'] = m; out[n + '_w'] = weights(m[0], kind)
    S = J['sho']; u = (J['elb'] - S) / np.linalg.norm(J['elb'] - S)
    m = mesh(lambda P: np.maximum(arm(P, glove), .135 - sum((([np.abs(P[0]), P[1], P[2]])[i] - S[i]) * u[i] for i in range(3))), (.15, -.16, .72), (.80, .16, 1.42), .0052); m2 = (m[0] * np.array([-1, 1, 1], F), m[1][:, ::-1]); put('arm', (np.concatenate([m[0], m2[0]]), np.concatenate([m[1], m2[1] + len(m[0])])), 'arm')
    def both(f, lo, hi, h): m = mesh(f, lo, hi, h); return np.concatenate([m[0], m[0] * np.array([-1, 1, 1], F)]), np.concatenate([m[1], m[1][:, ::-1] + len(m[0])])
    put('leg', both(lambda P: np.maximum(np.maximum(leg(P), P[2] - .665), .36 - P[2]), (-.02, -.15, .34), (.26, .16, .74), .006), 'leg'); put('sock', both(sockf, (.02, -.1, .04), (.24, .12, .42), .0055), 'leg'); put('boot', both(bootf, (.08, -.20, -.01), (.22, .12, .13), .0042), 'boot')
    def grad(f, v): e = .002; q = np.stack([f([v[:, k] + (e if k == i else 0) for k in range(3)]) - f([v[:, k] - (e if k == i else 0) for k in range(3)]) for i in range(3)], 1); return q / np.maximum(np.linalg.norm(q, axis=1, keepdims=True), 1e-9)
    # folds push both sides of the cloth the same way, so the cloth keeps its thickness
    m = mesh(shirtf, (-.40, -.23, .76), (.40, .23, 1.47), .0056); v = m[0]; n = grad(lambda P: shirt(P, 0)[0], v); amp = .0052 * (1 - ss(1.33, 1.37, v[:, 2])) * (.35 + .65 * np.clip((1.22 - v[:, 2]) / .25 + ss(.17, .25, np.abs(v[:, 0])), 0, 1))
    v = v + fold(v, n, 1, 1, ((5, 0, 3), (0, 5, 2), (1.5, 1, 13)), 3) * amp[:, None] + fold(v, n, 1, 1, ((13, 0, 5), (0, 9, 3), (3, 2, 4)), 11) * amp[:, None] * .6; put('shirt', (v, m[1]), 'shirt')
    m = mesh(shortsf, (-.32, -.19, .56), (.32, .19, .97), .0058); v = m[0]
    def soft(P): z = np.clip((.86 - P[2]) / .33, 0, 1.2); return np.sqrt((np.abs(P[0]) - .098 - .035 * z) ** 2 + (P[1] + .008) ** 2)
    n = grad(soft, v); v = v + fold(v, n, .0045, 1, ((15, 0, 3), (0, 11, 2), (1, 1, 3.5)), 5) + fold(v, n, .003, 1, ((5, 0, 6), (0, 5, 4), (4, 1, 10)), 9); put('shorts', (v, m[1]), 'shorts'); return out
if __name__ == '__main__': np.savez(sys.argv[1], **build(len(sys.argv) > 2))
