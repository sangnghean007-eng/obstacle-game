#!/usr/bin/env python3
"""Cuts a sheet of figures on one flat background into m/<name>.png + m/<name>_n.jpg (light map) and prints a rig.js line for each.
In the episode folder:  python3 ../tools/cut.py <sheet.png> name1 name2 ...      names go left to right, upper row first
Best background: flat cyan #B8E8F5. White needs --keep: then only background joined to the picture edge is removed (white shirts stay)."""
import sys, os, cv2, numpy as np
keep = '--keep' in sys.argv; a = [x for x in sys.argv[1:] if x != '--keep']; f, names = a[0], a[1:]; os.makedirs('m', exist_ok=True)
S = cv2.imread(f, -1)
if S is None: sys.exit('cannot read ' + f)
if S.ndim == 3 and S.shape[2] == 4 and S[5, 5, 3] < 10: Q = S
else:
    S = S[..., :3]; lab = cv2.cvtColor(S, cv2.COLOR_BGR2LAB).astype(np.float32); edge = np.r_[S[2:8].reshape(-1, 3), S[-8:-2].reshape(-1, 3), S[:, 2:8].reshape(-1, 3), S[:, -8:-2].reshape(-1, 3)]; B = np.median(edge, 0).astype(np.float32); bg = cv2.cvtColor(B.astype(np.uint8)[None, None], cv2.COLOR_BGR2LAB)[0, 0].astype(np.float32)
    d = np.linalg.norm((lab - bg) * np.float32([.7, 1.3, 1.3]), axis=2); n, l, st, _ = cv2.connectedComponentsWithStats((d < 17).astype(np.uint8), connectivity=4); H, W = l.shape
    out = lambda i: st[i, 0] == 0 or st[i, 1] == 0 or st[i, 0] + st[i, 2] == W or st[i, 1] + st[i, 3] == H
    m = np.isin(l, [i for i in range(1, n) if (out(i) if keep else st[i, 4] > 220)]); band = cv2.dilate(m.astype(np.uint8), np.ones((5, 5))) > 0; A = np.where(m, 0, np.where(band, np.clip((d - 10) / 26, 0, 1), 1)).astype(np.float32)
    C = S.astype(np.float32); e = (A > 0) & (A < 1); C[e] = ((C[e] - B * (1 - A[e][:, None])) / np.maximum(A[e][:, None], .12)).clip(0, 255); Q = np.dstack([C, A * 255]).astype(np.uint8)
n, l, st, ce = cv2.connectedComponentsWithStats((Q[..., 3] > 40).astype(np.uint8)); big = sorted(range(1, n), key=lambda i: -st[i, 4])[:len(names)]
found = len([i for i in big if st[i, 4] > st[big[0], 4] * .12])
if found < len(names): sys.exit(f'found {found} separate figures, {len(names)} names: figures touch each other, or the background is not flat')
rows = []
for i in sorted(big, key=lambda i: ce[i][1]):                              # same row = centres closer than half a figure
    if rows and ce[i][1] - ce[rows[-1][0]][1] < st[rows[-1][0], 3] * .5: rows[-1].append(i)
    else: rows.append([i])
order = [i for r in rows for i in sorted(r, key=lambda i: ce[i][0])]
for i, nm in zip(order, names):
    x, y, w, h = st[i][:4]; m = cv2.dilate((l == i).astype(np.uint8), np.ones((3, 3))) > 0; q = Q.copy(); q[~m, 3] = 0; q = q[max(0, y - 8):y + h + 8, max(0, x - 8):x + w + 8]; cv2.imwrite(f'm/{nm}.png', q)
    o = (q[..., 3] > 128).astype(np.uint8); d = np.minimum(cv2.distanceTransform(o, cv2.DIST_L2, 5), 60.); z = cv2.GaussianBlur(np.sqrt(d * (120. - d)).astype(np.float32), (0, 0), 6) + cv2.GaussianBlur(cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3) * .10
    N = np.dstack([-cv2.Sobel(z, 5, 1, 0) / 8, -cv2.Sobel(z, 5, 0, 1) / 8, np.ones_like(z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); cv2.imwrite(f'm/{nm}_n.jpg', ((N[..., ::-1] * .5 + .5) * 255).astype(np.uint8), [1, 92])
    print(f'  {nm}: {{ size: [{q.shape[1]}, {q.shape[0]}], bones: [] }},')
