#!/usr/bin/env python3
"""python3 ../tools/grid.py m/<name>.png out.png     the drawing under a 50 px grid (red = 100), to read pivots and polygons for rig.js"""
import sys, cv2, numpy as np
a = cv2.imread(sys.argv[1], -1); k = max(1, round(1100 / max(a.shape[:2]), 2)); al = a[..., 3:] / 255.; a = (a[..., :3] * al + np.array([200, 200, 200]) * (1 - al)).astype(np.uint8); a = cv2.resize(a, None, fx=k, fy=k, interpolation=3)
for ax, L in ((0, a.shape[1]), (1, a.shape[0])):
    for v in range(50, int(L / k), 50):
        p = int(v * k); c = (0, 0, 255) if v % 100 == 0 else (0, 200, 0); cv2.line(a, (p, 0) if ax == 0 else (0, p), (p, a.shape[0]) if ax == 0 else (a.shape[1], p), c, 1)
        if v % 100 == 0: cv2.putText(a, str(v), (p + 2, 12) if ax == 0 else (2, p - 2), 0, .42, (0, 0, 0), 1)
cv2.imwrite(sys.argv[2], a)
