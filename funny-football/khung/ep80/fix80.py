#!/usr/bin/env python3
"""Repairs after the review of the first draft (run once, on fresh drawings): Amorim's own coat, Carrick's own face in the rain, the paper crown as a separate drawing."""
import cv2, numpy as np, shutil
_s = open('prep80.py').read(); exec(_s[_s.index('def light'):_s.index('new = []')])
R = lambda n: cv2.imread(f'm/{n}.png', -1)
def W(n, q): cv2.imwrite(f'm/{n}.png', q); cv2.imwrite(f'm/{n}_n.jpg', light(q), [1, 92])
def over(q, p, x, y, a=None):                                             # p on q, with an extra mask
    h, w = p.shape[:2]; v = q[y:y + h, x:x + w].astype(np.float32); al = (p[..., 3] / 255. * (1 if a is None else a))[..., None]; v[..., :3] = v[..., :3] * (1 - al) + p[..., :3] * al; v[..., 3:] = np.maximum(v[..., 3:], al * 255); q[y:y + h, x:x + w] = v.astype(np.uint8)
# 1. the empty coat: as short as the one he wears, with the badge
am, co = R('AM_1'), R('CO_1'); top, low = co[:462], co[586:]; k = .895; lw = cv2.warpAffine(low, np.float32([[k, 0, 185 * (1 - k)], [0, 1, 0]]), (low.shape[1], low.shape[0])); co = np.vstack([top, lw]); bd = am[326:372, 246:294].copy(); yy, xx = np.mgrid[:46, :48]; m = np.clip((22.5 - np.hypot(xx - 24, yy - 22)) / 3, 0, 1); over(co, bd, 222, 176, m); W('CO_1', co)
# 2. the wet Carrick keeps the face of the dry one: mouth corners down, inner ends of the brows up
a, b = R('CK_1'), R('CK_3'); h, w = a.shape[:2]; yy, xx = np.mgrid[:h, :w].astype(np.float32); G = lambda x, y, s: np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * s * s)); dy = 9 * (G(150, 190, 10) + G(208, 188, 10)) - 6 * (G(163, 122, 9) + G(196, 121, 9)); f = cv2.remap(a, xx, (yy - dy).astype(np.float32), cv2.INTER_LINEAR)
DX, DY = -3, 14; f = cv2.warpAffine(f, np.float32([[1, 0, DX], [0, 1, DY]]), (b.shape[1], b.shape[0])); P = np.array([[122, 128], [238, 126], [236, 178], [222, 222], [196, 246], [166, 247], [138, 224], [124, 180]]); M = np.zeros(b.shape[:2], np.uint8); cv2.fillPoly(M, [P], 255); M = cv2.GaussianBlur(M, (0, 0), 5) / 255. * (f[..., 3] / 255.)
hair = cv2.GaussianBlur(((b[..., :3].max(2) < 62) & (np.arange(b.shape[0])[:, None] < 132)).astype(np.float32), (0, 0), 1); M *= 1 - hair; c = b.copy(); over(c, np.dstack([f[..., :3], np.full(f.shape[:2], 255, np.uint8)]), 0, 0, M); W('CK_3', c)
# 3. the paper crown comes off
p = R('PO_1'); hsv = cv2.cvtColor(p[..., :3], cv2.COLOR_BGR2HSV); red = (((hsv[..., 0] < 9) | (hsv[..., 0] > 168)) & (hsv[..., 1] > 150) & (p[..., 3] > 60) & (np.arange(p.shape[0])[:, None] < 150)).astype(np.uint8)
n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(red, cv2.MORPH_CLOSE, np.ones((7, 7)))); i = 1 + int(np.argmax(st[1:, 4])); cr = cv2.dilate((l == i).astype(np.uint8), np.ones((5, 5))); crown = p.copy(); crown[..., 3] = p[..., 3] * cr
bare = p.copy(); bare[..., 3] = p[..., 3] * (1 - cr); base = np.zeros_like(p)
xg = np.arange(p.shape[1])[None, :]; cap = bare.copy(); cap[170:] = 0; cap[..., 3] = (cap[..., 3] * np.clip(np.minimum(xg - 38, 196 - xg) / 10., 0, 1)).astype(np.uint8); cap[..., 3][bare[..., :3].max(2) > 110] = 0
for d in (16, 8): over(base, np.roll(cap, -d, 0), 0, 0)               # hair where the crown sat
over(base, bare, 0, 0); H_, W_ = p.shape[:2]
def put(name, dx, dy, rot, sc=1.):                                        # the same man, the crown lower on his head
    q = base.copy(); M = cv2.getRotationMatrix2D((120, 90), rot, sc); M[0, 2] += dx; M[1, 2] += dy; c = crown.astype(np.float32); c[..., :3] *= c[..., 3:] / 255; c = cv2.warpAffine(c, M, (W_, H_)); A = np.maximum(c[..., 3:], 1); c[..., :3] = np.clip(c[..., :3] * 255 / A, 0, 255); over(q, c.astype(np.uint8), 0, 0); W(name, q)
put('PQ_1', 4, 46, -6, 1.02); put('PR_1', 10, 152, -13, 1.10)
