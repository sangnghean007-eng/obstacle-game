#!/usr/bin/env python3
"""A transparent pose sheet -> one picture per pose: python3 tam.py sheet.png TAG [bg]  (m/TAG_1.png .. left to right)"""
import cv2, numpy as np, sys
a = cv2.imread(sys.argv[1], -1); print(a.shape); A = a[..., 3]; n, l, s, c = cv2.connectedComponentsWithStats((A > 60).astype('u1')); I = sorted([i for i in range(1, n) if s[i, 4] > 9000], key=lambda i: s[i, 0]); L = []
for k, i in enumerate(I):
    x, y, w, h, _ = s[i]; x -= 4; y -= 4; w += 8; h += 8; p = a[max(y, 0):y + h, max(x, 0):x + w].copy(); m = cv2.dilate((l[max(y, 0):y + h, max(x, 0):x + w] == i).astype('u1'), np.ones((3, 3))); p[..., 3] *= m
    e = p[..., 3].astype('f4') / 255; p[..., 3] = np.clip((e - .35) / .5, 0, 1) * 255; print(k + 1, p.shape, (x, y)); cv2.imwrite(f'm/{sys.argv[2]}_{k + 1}.png', p); q = p[..., 3:] / 255.; L.append((p[..., :3] * q + np.array([70, 130, 80]) * (1 - q)).astype('u1'))
H = max(q.shape[0] for q in L); cv2.imwrite('/tmp/tam.jpg', np.hstack([cv2.copyMakeBorder(q, H - q.shape[0], 0, 6, 6, cv2.BORDER_CONSTANT, value=(70, 130, 80)) for q in L]))
if sys.argv[2] == 'VR':                                              # the two last pictures touch: boot against knee
    q = cv2.imread('m/VR_4.png', -1); h, w = q.shape[:2]; y = np.arange(h)[:, None]; x = np.arange(w)[None]; r = np.where(y < 640, x > 880, x > 1052)
    for k, m in ((4, ~r), (5, r)): p = q.copy(); p[..., 3] *= m.astype('u1'); n, l, s, _ = cv2.connectedComponentsWithStats((p[..., 3] > 60).astype('u1')); i = 1 + s[1:, 4].argmax(); p[..., 3] *= cv2.dilate((l == i).astype('u1'), np.ones((3, 3))); X, Y, W, H = s[i][:4]; cv2.imwrite(f'm/VR_{k}.png', p[max(0, Y - 2):Y + H + 2, max(0, X - 2):X + W + 2]); print(k, W, H)
