"""Pose the one-piece body: positions of hips, hands and feet in, smooth (dual quaternion) skinning out."""
import numpy as np
from body import J, BONES, HEAD0
from scipy.spatial.transform import Rotation as R
nz = lambda v: v / max(np.linalg.norm(v), 1e-9)
def rx(e): return R.from_euler('ZXY', [e[2], e[0], e[1]], degrees=True).as_matrix()   # e = (pitch forward-back about x, roll about y, yaw about z)
def frame(d, p): d = nz(d); p = nz(p - d * (p @ d)); return np.stack([d, p, np.cross(d, p)], 1)
def two(S, T, a, b, pole):
    d = T - S; L = np.linalg.norm(d); mx = (a + b) * .998
    if L > mx: T = S + d * mx / L; d = T - S; L = mx
    L = max(L, abs(a - b) * 1.02 + 1e-4); u = nz(d); p = nz(pole - u * (pole @ u)); c = (a * a + L * L - b * b) / (2 * a * L); return S + u * a * c + p * a * np.sqrt(max(1 - c * c, 0)), T
def solve(p):
    """p: pel (3), pelR, cheR (relative to pelvis), heaR (relative to chest) in degrees; handL/R in chest space from the shoulder (x outwards, y forward = -y, z up), elbow poles elL/R (chest space);
    footL/R ankle in world, knL/R knee pole (world), ftL/R foot pitch in degrees (+ toe down) relative to shin-following ground foot"""
    D = {}; Rp = rx(p['pelR']); C = np.array(p['pel'], float); D['pel'] = (Rp, C - Rp @ J['pel']); Rc = Rp @ rx(p['cheR']); half = R.from_matrix(np.stack([Rp, Rc])).mean().as_matrix()
    b0 = C + Rp @ (J['bel'] - J['pel']); D['bel'] = (half, b0 - half @ J['bel']); c0 = b0 + half @ (J['che'] - J['bel']); D['che'] = (Rc, c0 - Rc @ J['che']); n0 = c0 + Rc @ (J['nec'] - J['che']); Rh = Rc @ rx(p['heaR']); D['hea'] = (Rh, n0 - Rh @ J['nec'])
    if p.get('look') is not None:      # the head turns to what he watches, as far as a neck can
        o = n0 + Rc @ np.array([0, -.05, .3]); f = nz(np.array(p['look'], float) - o); f = nz(f + 0 * f); up = nz(np.array([0, 0, 1.]) * .75 + Rc @ np.array([0, 0, 1.]) * .7); y = -f; x = nz(np.cross(y, up)); z = np.cross(x, y); W = np.stack([x, y, z], 1); rel = R.from_matrix(Rc.T @ W).as_rotvec(); a = np.linalg.norm(rel); mx = np.radians(p.get('neck', 62)); a2 = mx * np.tanh(a / mx) if a > 1e-6 else 0
        Rh = Rc @ R.from_rotvec(rel * a2 / max(a, 1e-6)).as_matrix() @ rx(p['heaR']); D['hea'] = (Rh, n0 - Rh @ J['nec'])
    for s, m in (('L', 1), ('R', -1)):
        M = np.array([m, 1, 1]); q = lambda k: J[k] * M; S = c0 + Rc @ (q('sho') - J['che'] + np.array(p.get('shr' + s, (0, 0, 0))) * M); T = S + Rc @ (np.array(p['hand' + s]) * np.array([m, -1, 1])); la = np.linalg.norm(J['elb'] - J['sho']); lb = np.linalg.norm(J['wri'] - J['elb'])
        E, T = two(S, T, la, lb, Rc @ (np.array(p.get('el' + s, (.4, -1, -.3))) * np.array([m, -1, 1]))); bend = nz(np.cross(E - S, T - E)) if np.linalg.norm(np.cross(nz(E - S), nz(T - E))) > .02 else Rc @ np.array([-1. * 0, 0, 1]); rb = nz(np.cross(q('elb') - q('sho'), q('wri') - q('elb') + np.array([0, -.05, 0]))) ; 
        Ra = frame(E - S, bend) @ frame(q('elb') - q('sho'), rb).T; Rf = frame(T - E, bend) @ frame(q('wri') - q('elb'), rb).T; D['ua' + s] = (Ra, S - Ra @ q('sho')); D['fa' + s] = (Rf, E - Rf @ q('elb')); tw = rx((0, 0, 0)); Rw = Rf @ R.from_rotvec(nz(q('wri') - q('elb')) * np.radians(p.get('tw' + s, 0) * m)).as_matrix(); D['ha' + s] = (Rw, T - Rw @ q('wri'))
        H = C + Rp @ (q('hip') - J['pel']); la = np.linalg.norm(J['kne'] - J['hip']); lb = np.linalg.norm(J['ank'] - J['kne']); fwd = Rp @ np.array([0, -1., 0]); K, N = two(H, np.array(p['foot' + s], float), la, lb, np.array(p.get('kn' + s, fwd), float) + fwd * .15)
        pole = nz((K - H) - nz(N - H) * ((K - H) @ nz(N - H))) if np.linalg.norm(np.cross(nz(K - H), nz(N - K))) > .02 else np.array(p.get('kn' + s, fwd), float); rp = np.array([0, -1., 0]); Rt = frame(K - H, pole) @ frame(q('kne') - q('hip'), rp).T; Rs = frame(N - K, pole) @ frame(q('ank') - q('kne'), rp).T
        D['th' + s] = (Rt, H - Rt @ q('hip')); D['sh' + s] = (Rs, K - Rs @ q('kne')); Rf = Rs @ rx((p.get('ft' + s, 0), 0, 0)); D['fo' + s] = (Rf, N - Rf @ q('ank'))
    return D
def dq(D):
    q = R.from_matrix(np.stack([D[b][0] for b in BONES])).as_quat(); t = np.stack([D[b][1] for b in BONES])
    for i, b in enumerate(BONES):
        par = {'bel': 'pel', 'che': 'bel', 'hea': 'che'}.get(b) or ({'ua': 'che', 'fa': 'ua', 'ha': 'fa', 'th': 'pel', 'sh': 'th', 'fo': 'sh'}[b[:2]] + ('' if b[:2] in ('ua', 'th') else b[2]) if b != 'pel' else None)
        if par and q[i] @ q[BONES.index(par)] < 0: q[i] = -q[i]
    x, y, z, w = q.T; a, b, c = t.T; d = .5 * np.stack([a * w + b * z - c * y, -a * z + b * w + c * x, a * y - b * x + c * w, -a * x - b * y - c * z], 1); return q, d
def skin(v, W, D):
    q, d = dq(D); Q = W @ q; E = W @ d; n = np.linalg.norm(Q, axis=1, keepdims=True); Q = Q / n; E = E / n; r, w = Q[:, :3], Q[:, 3:]
    o = v + 2 * np.cross(r, np.cross(r, v) + w * v); t = 2 * (w * E[:, :3] - E[:, 3:] * r + np.cross(r, E[:, :3])); return (o + t).astype(np.float32)
STAND = dict(pel=(0, 0, .85), pelR=(0, 0, 0), cheR=(0, 0, 0), heaR=(0, 0, 0), handL=(.24, .10, -.33), handR=(.24, .10, -.33), footL=(.15, .02, .085), footR=(-.15, .02, .085))

def place(p, pos, yaw):
    """a pose written facing -y at the origin, put on the pitch"""
    a = np.radians(yaw); c, s = np.cos(a), np.sin(a); r = lambda v: np.array([c * v[0] - s * v[1] + pos[0], s * v[0] + c * v[1] + pos[1], v[2] + (pos[2] if len(pos) > 2 else 0)]); q = dict(p)
    for k in ('pel', 'footL', 'footR'): q[k] = r(p[k])
    for k in ('knL', 'knR'):
        if k in p: v = p[k]; q[k] = np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], v[2]])
    q['pelR'] = np.array(p['pelR'], float) + (0, 0, yaw); return q
from scipy.interpolate import PchipInterpolator, CubicSpline
class Track:
    """pose keys (time, dict) -> smooth pose at any time"""
    def __init__(s, keys):
        full = []; cur = dict(STAND)
        for t, k in keys: cur = dict(cur, **k); full.append((t, cur))
        s.t = [t for t, _ in full]; s.f = {n: PchipInterpolator(s.t, np.array([np.atleast_1d(k[n]) for _, k in full], float), axis=0) for n in full[0][1]}
        for k in ('ftL', 'ftR'): s.f.setdefault(k, None)
    def __call__(s, t): t = min(max(t, s.t[0]), s.t[-1]); r = {n: f(t) for n, f in s.f.items() if f is not None}; [r.__setitem__(k, float(r[k][0])) for k in ('ftL', 'ftR', 'twL', 'twR') if k in r]; return r
_k = np.array([0, .10, .20, .30, .42, .56, .72, .88, 1.0]); _y = [-.36, -.10, .17, .43, .58, .36, -.16, -.46, -.36]; _z = [.085, .085, .085, .13, .36, .47, .40, .22, .085]; _p = [-8, 0, 8, 38, 45, 25, 5, -12, -8]
_f = CubicSpline(_k, np.c_[_y, _z, _p], bc_type='periodic')
def run(ph, lean=13, amp=1.):
    """one moment of a sprint; ph counts strides"""
    a = _f(ph % 1); b = _f((ph + .5) % 1); s = np.sin(2 * np.pi * (ph + .08)); bob = .795 + .035 * np.cos(4 * np.pi * (ph - .40)); u = .5 + .5 * s; h = lambda u: np.array([.12 - .12 * u + .09 * np.sin(np.pi * u), -.27 + .56 * u, -.17 + .20 * u + .05 * np.sin(np.pi * u)])
    return dict(pel=np.array([0, 0, bob]), pelR=np.array([lean, 3 * s, 11 * s]), cheR=np.array([2, -3 * s, -24 * s]), heaR=np.array([0, 0, 0.]), footL=np.array([.075, a[0] * amp, max(a[1], .083)]), footR=np.array([-.075, b[0] * amp, max(b[1], .083)]), ftL=a[2], ftR=b[2], handL=h(1 - u), handR=h(u), elL=np.array([.35, -1, -.35]), elR=np.array([.35, -1, -.35]))
STAND.update(ftL=0., ftR=0., elL=(.4, -1, -.3), elR=(.4, -1, -.3))
