"""Tiny sculpting kit: signed distance shapes on a numpy grid, blended smoothly, then meshed with marching cubes."""
import numpy as np
from skimage import measure
F = np.float32
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def smax(a, b, k): return -smin(-a, -b, k)
def ell(P, c, r):
    """ellipsoid (good near the surface)"""
    q = [(P[i] - F(c[i])) / F(r[i]) for i in range(3)]; k0 = np.sqrt(q[0] ** 2 + q[1] ** 2 + q[2] ** 2)
    k1 = np.sqrt(sum((q[i] / F(r[i])) ** 2 for i in range(3))); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def sph(P, c, r): return np.sqrt(sum((P[i] - F(c[i])) ** 2 for i in range(3))) - F(r)
def cap(P, a, b, ra, rb=None):
    rb = ra if rb is None else rb; ab = [b[i] - a[i] for i in range(3)]; L = sum(v * v for v in ab)
    t = np.clip(sum((P[i] - F(a[i])) * F(ab[i]) for i in range(3)) / F(L), 0, 1)
    return np.sqrt(sum((P[i] - F(a[i]) - t * F(ab[i])) ** 2 for i in range(3))) - (F(ra) + t * F(rb - ra))
def rot(P, c, ax, deg):
    """points seen from a frame turned by deg about axis ax through c"""
    a = np.radians(deg); s, k = F(np.sin(a)), F(np.cos(a)); Q = [P[i] - F(c[i]) for i in range(3)]; i, j = [(1, 2), (2, 0), (0, 1)][ax]
    Q[i], Q[j] = k * Q[i] + s * Q[j], -s * Q[i] + k * Q[j]; return [Q[n] + F(c[n]) for n in range(3)]
def grid(lo, hi, h):
    ax = [np.arange(lo[i], hi[i] + h, h, dtype=F) for i in range(3)]; return np.meshgrid(*ax, indexing='ij', sparse=True), ax
def mesh(f, lo, hi, h):
    """f(P) -> distance; P is a sparse grid, so shapes cost little memory"""
    P, ax = grid(lo, hi, h); d = np.broadcast_to(f(P), [len(a) for a in ax]).astype(F)
    v, t, n, _ = measure.marching_cubes(d, 0, spacing=(h,) * 3); v = v + np.array(lo); return v.astype(F), t.astype(np.int32)
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
_rng = np.random.default_rng(7); _L = _rng.random((32, 32, 32)).astype(F)
def noise(p):
    """value noise in [-1, 1], p (n, 3)"""
    i = np.floor(p).astype(int); f = p - i; f = f * f * (3 - 2 * f); r = 0
    for c in range(8):
        o = [(c >> k) & 1 for k in range(3)]; w = np.prod([f[:, k] if o[k] else 1 - f[:, k] for k in range(3)], axis=0); r = r + w * _L[tuple(((i[:, k] + o[k]) % 32) for k in range(3))]
    return (r * 2 - 1).astype(F)
def normals(v, t):
    n = np.zeros_like(v); fn = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]])
    for k in range(3): np.add.at(n, t[:, k], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
