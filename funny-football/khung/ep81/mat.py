#!/usr/bin/env python3
"""New faces on the whole-drawn runners: hinh/mat-chay.png (3 x 2 heads drawn over our own heads) -> m/VBh_i (delighted), VBf_i (angry), VBw_i (shocked), the same for VI."""
import cv2, numpy as np
G = cv2.imread('/mnt/project-files/mu-sunderland/hinh/mat-chay.png', -1)[..., :3].astype('f4'); K = 280 / 1080
CFG = [('VB', 1, 225, [(120, -20), (262, -20), (262, 60), (226, 78), (215, 87), (197, 100), (174, 112), (152, 124), (120, 124)]), ('VI', 6, 62, [(-20, -20), (200, -20), (200, 60), (160, 88), (143, 103), (118, 114), (100, 119), (90, 128), (82, 140), (-20, 140)])]
def key(c):
    bg = np.median(c[:20].reshape(-1, 3), 0); d = c - bg; k = np.sqrt((d ** 2).sum(2)); teal = (c[..., 1] - c[..., 2]) / max(bg[1] - bg[2], 1); a = np.clip((k - 28) / 60, 0, 1); a[teal < .25] = 1; n, l, s, _ = cv2.connectedComponentsWithStats((a < .5).astype('u1')); hole = np.isin(l, [i for i in range(1, n) if s[i, 4] < 6000]); a[hole] = 1
    a = np.minimum(a, cv2.erode(a, np.ones((3, 3)))); f = np.where(a[..., None] > .02, (c - bg * (1 - a[..., None])) / np.maximum(a[..., None], .1), 0); sp = np.maximum(0, np.minimum(f[..., 0], f[..., 1]) - f[..., 2] * 1.0) * (cv2.dilate((a < .98).astype('u1'), np.ones((9, 9))) > 0); f[..., 0] -= sp; f[..., 1] -= sp; return np.dstack([np.clip(f, 0, 255), a * 255])
def pm(p): q = p.copy(); q[..., :3] *= q[..., 3:] / 255; return q
def poly(sh, P, dx, dy, b=1.6): m = np.zeros(sh[:2], 'f4'); cv2.fillPoly(m, [np.int32([(2 * (x + 4) + dx, 2 * (y + 4) + dy) for x, y in P])], 1.); return cv2.GaussianBlur(m, (0, 0), b)
def gray(p): q = pm(p); return cv2.cvtColor(np.clip(q[..., :3] + 128 * (1 - q[..., 3:] / 255), 0, 255).astype('u1'), 6)
for r, (tag, i0, x0, P) in enumerate(CFG):
    base = cv2.imread(f'm/{tag}_{i0}.png', -1).astype('f4'); hair = (slice(20, 200), slice(330, 480)) if tag == 'VB' else (slice(20, 200), slice(170, 320)); T = gray(base)[hair]; F = {}
    for c, k in enumerate('hfw'):
        cell = pm(key(G[r * 1080:r * 1080 + 1080, c * 1280 + 4:c * 1280 + 1276])); best = (-1,)
        if tag == 'VB': cv2.fillPoly(cell, [np.int32(np.array([(140, 545), (150, 520), (178, 505), (236, 476), (256, 476), (268, 500), (274, 545)]) * 2 - [8, 0])], (0, 0, 0, 0))   # his far shoulder is not part of the head
        for s in np.arange(.94, 1.065, .01):
            M = np.float32([[K * s, 0, x0 + 4 * K], [0, K * s, -14]]); q = cv2.warpAffine(cell, M, (base.shape[1], 360), flags=cv2.INTER_AREA); q = cv2.resize(cv2.GaussianBlur(cell, (0, 0), 1.6), None, fx=K * s, fy=K * s, interpolation=cv2.INTER_AREA); g = np.clip(q[..., :3] + 128 * (1 - q[..., 3:] / 255), 0, 255).astype('u1'); R = cv2.matchTemplate(cv2.cvtColor(g, 6), T, cv2.TM_CCOEFF_NORMED); _, v, _, (mx, my) = cv2.minMaxLoc(R)
            if v > best[0]: best = (v, s, hair[1].start - mx, hair[0].start - my, q)
        print(tag, k, [round(float(z), 3) for z in best[:4]]); F[k] = best
    for i in range(1, 9):
        p = cv2.imread(f'm/{tag}_{i}.png', -1).astype('f4'); _, v, _, (mx, my) = cv2.minMaxLoc(cv2.matchTemplate(gray(p)[:320], T, cv2.TM_CCOEFF_NORMED)); dx, dy = mx - hair[1].start, my - hair[0].start
        for k, (_, s, ox, oy, q) in F.items():
            sh = p.shape; H = np.zeros(sh, 'f4'); X, Y = ox + dx, oy + dy; ys, xs = max(0, Y), max(0, X); h = q[ys - Y:ys - Y + sh[0] - ys, xs - X:xs - X + sh[1] - xs]; H[ys:ys + h.shape[0], xs:xs + h.shape[1]] = h
            if Y < 0 and q[:-Y, :, 3].max() > 30: pass
            m = poly(sh, P, dx, dy)[..., None]; low = np.array(P)[:, 1].max(); o = pm(p) * (1 - m) + H * m
            a = np.clip(o[..., 3:], 0, 255); n, l, st, _ = cv2.connectedComponentsWithStats((a[..., 0] > 40).astype('u1')); a *= cv2.dilate((l == 1 + st[1:, 4].argmax()).astype('u1'), np.ones((3, 3)))[..., None]; cv2.imwrite(f'm/{tag}{k}_{i}.png', np.dstack([np.clip(o[..., :3] / np.maximum(o[..., 3:] / 255, 1e-3), 0, 255), a]).astype('u1'))
