"""Cuts hinh/sunderland.png (five men on flat green, 1280 px) into m/SD_1 (sliding), SI_1 (Isidor), SG_1..3 (keeper dive, ready, despair). Enlarged 2.4x first."""
import cv2, numpy as np, sys
q = cv2.imread(sys.argv[1]).astype(np.uint8); q = cv2.resize(q, None, fx=2.4, fy=2.4, interpolation=cv2.INTER_LANCZOS4); s = cv2.GaussianBlur(q, (0, 0), 1.6); q = cv2.addWeighted(q, 1.5, s, -.5, 0)
f = q.astype(np.float32); b, g, r = f[..., 0], f[..., 1], f[..., 2]; k = g - np.maximum(r, b); a = np.clip((150 - k) / 90, 0, 1) * 255
c, l, st, _ = cv2.connectedComponentsWithStats((a > 128).astype('uint8')); big = sorted([i for i in range(1, c) if st[i, 4] > 20000], key=lambda i: st[i, 0]); print(len(big), [st[i].tolist() for i in big])
for i, n in zip(big, ['SD_1', 'SI_1', 'SG_1', 'SG_2', 'SG_3']):
    x, y, w, h, _ = st[i]; p = 6; m = cv2.dilate((l == i).astype('uint8'), np.ones((5, 5))); o = np.dstack([q, np.where(m > 0, a, 0).astype('uint8')])[max(0, y-p):y+h+p, max(0, x-p):x+w+p]; cv2.imwrite(f'm/{n}.png', o); print(n, o.shape)
