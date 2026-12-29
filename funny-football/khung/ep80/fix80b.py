"""One-time repairs of the drawings bought on 29 December: python3 fix80b.py <sheet folder>. Raya's mint kit (holes, mirrored), Lammens in mint (Hull) and yellow (Anfield), missing shirt sponsors."""
import cv2, numpy as np, sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont
H = sys.argv[1]
# Raya: only the green that touches the outside is background
q = cv2.imread(H + '/ban-thang-1.png')[:, 850:]; q = cv2.resize(q, None, fx=2.4, fy=2.4, interpolation=cv2.INTER_LANCZOS4); f = q.astype(np.float32); k = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
bg = (k > 120).astype('uint8'); c, l, st, _ = cv2.connectedComponentsWithStats(bg); L = [i for i in range(1, c) if st[i, 4] > 9000]; bg = np.isin(l, L).astype('uint8')
fg = 1 - bg; c, l, st, _ = cv2.connectedComponentsWithStats(fg); fg = (l == 1 + np.argmax(st[1:, 4])).astype('uint8'); fg = cv2.erode(fg, np.ones((3, 3))); a = cv2.GaussianBlur(fg * 255., (0, 0), 1.2)
band = (cv2.erode(fg, np.ones((9, 9))) == 0) & (f[..., 1] > np.maximum(f[..., 0], f[..., 2]) + 75); f[..., 1][band] = np.maximum(f[..., 0], f[..., 2])[band]
o = np.dstack([np.clip(f, 0, 255), a]).astype('uint8'); y, x = np.where(fg); o = o[max(0, y.min() - 6):y.max() + 6, max(0, x.min() - 6):x.max() + 6][:, ::-1].copy(); cv2.imwrite('m/KR_1.png', o); print('KR_1', o.shape)
# Lammens
q = cv2.imread('m/ML_1.png', -1); h = cv2.cvtColor(q[..., :3], cv2.COLOR_BGR2HSV); hu, sa, va = [h[..., i].astype(np.float32) for i in range(3)]
core = (hu > 6) & (hu < 17) & (sa > 190) & (va > 70); core = cv2.morphologyEx(core.astype('uint8'), cv2.MORPH_OPEN, np.ones((3, 3))); c, l, st, _ = cv2.connectedComponentsWithStats(core); core = np.isin(l, [i for i in range(1, c) if st[i, 4] > 1500]).astype('uint8')
near = cv2.dilate(core, np.ones((15, 15))) > 0; m = near & (hu < 24) & (sa > 95); skin = cv2.erode(((cv2.dilate(core, np.ones((7, 7))) == 0) & (sa > 60) & (sa < 185)).astype('uint8'), np.ones((5, 5))); skin = cv2.dilate(skin, np.ones((9, 9))) > 0; m &= ~(skin & (core == 0))
w = np.where(m, np.clip(sa / 215, 0, 1), 0); w = cv2.GaussianBlur(w.astype(np.float32), (0, 0), .7)[..., None]; v = (va / 238)[..., None]
for n, col in (('ML_2', (165, 222, 120)), ('ML_3', (60, 225, 250))):
    t = np.clip(np.array(col, np.float32) * v, 0, 255); white = np.clip(255 * v, 0, 255); o = q.copy(); o[..., :3] = np.where(m[..., None], np.clip(t * w + white * (1 - w), 0, 255), q[..., :3]).astype('uint8'); cv2.imwrite(f'm/{n}.png', o)
